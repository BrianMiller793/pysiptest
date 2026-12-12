# vim: ai ts=4 sw=4 et
'''
Protocol factory supporting SIP phone.
'''

import asyncio
import copy
import logging

from pysiptest.digestauth import SipDigestAuth
from pysiptest import support
import pysiptest.headerfield as hf
from pysiptest import sipmsg
from pysiptest.sipphone import AutoReply


class RingOnly(AutoReply):
    # State machine is currently implicit between steps and handler.
    '''Answer an incoming call.
       The RTP socket has been allocated, and the client is waiting for
       an INVITE.
    '''
    # wait for INVITE
    # send 100 Trying
    # send 180 Ringing
    # send 200 OK
    # wait for ACK
    def __init__(self, **kwargs):
        '''Initialization

        :param rtp_endpoint: RTP endpoint object, for echo or playback
        '''
        super().__init__(**kwargs)
        logging.debug('AutoAnswer:INITIALIZING')
        self.rtp_endpoint = kwargs['rtp_endpoint'] \
            if 'rtp_endpoint' in kwargs else None
        self.in_a_call = False
        self.dialog = {}

    def datagram_received(self, data, addr):    # pylint: disable=W0613
        '''Process datagram for INVITE or ACK.'''
        sip_msg = data.decode()
        method = sip_msg.split(maxsplit=1)[0]
        fields = hf.HeaderFieldValues(sip_msg)
        logging.debug('AutoAnswer:datagram_received:method=%s', method)
        if method == 'INVITE':
            if 'call_id' not in self.dialog:
                self.dialog['call_id'] = fields.getfield('Call-ID')[0]
            if 'contact' not in self.dialog:
                self.dialog['contact'] = fields.getfield('Contact')[0].strip('<>')
            self.state_callback[fields.getfield('Call-ID')[0]] = self.answer_invite
        if method == 'BYE':
            self.state_callback[fields.getfield('Call-ID')[0]] = self.bye_dialog

        super().datagram_received(data, addr)

    #
    # STATE MACHINE
    #
    def answer_invite(self, sip_msg:str):
        '''Send the responses for a received INVITE message.
        The RTP client must already be started.'''
        logging.debug('AutoAnswer:answer_invite:Call-ID=%s', self.dialog['call_id'])
        assert self.rtp_endpoint is not None
        # TODO: get destination RTP port
        # State:
        #  From: UAS user <sip:ext@dom>;tag=jfjfjfjf
        #  To: UAC user <sip:ext@dom>
        logging.debug('AutoAnswer:answer_invite:INVITE')
        self.dialog['req_uri'] = sip_msg.split(maxsplit=2)[1]
        self.rtp_endpoint.dest_addr = rtp_sockname_from_sdp(sip_msg)

        logging.debug('AutoAnswer:answer_invite:sending:Trying')
        response = sipmsg.Response(
            prev_msg=sip_msg, status_code='100', reason_phrase='Trying')
        support.insert_behave_fields(self.header_fields, response)
        response.sort()
        self.sendto(response)

        self.dialog['uas_tag'] = response.field('From').tag
        self.dialog['uac_tag'] = hf.gen_tag()
        self.dialog['uas_user'] = response.field('From').value
        self.dialog['uac_user'] = response.field('To').value

        logging.debug('AutoAnswer:answer_invite:sending:Ringing')
        response = sipmsg.Response(
            prev_msg=sip_msg, status_code='180', reason_phrase='Ringing')
        response.field('To').tag = self.dialog['uac_tag']
        support.insert_behave_fields(self.header_fields, response)
        response.sort()
        self.sendto(response)

        logging.debug('AutoAnswer:answer_invite:sending:Ringing:rtp_endpoint.begin, local_addr=%s, dest_addr=%s',
            str(self.rtp_endpoint.local_addr), str(self.rtp_endpoint.dest_addr))
        self.rtp_endpoint.begin()

        logging.debug('AutoAnswer:answer_invite:sending:OK')
        response = sipmsg.Response(
            prev_msg=sip_msg, status_code='200', reason_phrase='OK')
        response.field('To').tag = self.dialog['uac_tag']
        response.body = support.sip_sdp(username=self.user_info['name'],
            sockname=self.rtp_endpoint.local_addr)
        response.hdr_fields.append(hf.Content_Type(value='application/sdp'))
        support.insert_behave_fields(self.header_fields, response)
        response.sort()
        self.sendto(response)

        self.state_callback[response.field('Call_ID').value] = self.answer_ack

    def answer_ack(self, sip_msg:str):  # pylint: disable=W0613
        '''ACK state for received call'''
        logging.debug('AutoAnswer:answer_ack:Call-ID=%s', self.dialog['call_id'])
        self.in_a_call = True
        logging.debug('answer_ack: self.wait= %s', 'None' if self.wait is None else 'not None')
        # The user *should* be waiting on this
        if self.wait is not None:
            try:
                self.wait.set_result(True)
            except asyncio.InvalidStateError:
                logging.warning(
                    'AutoAnswer:answer_ack:set_result InvalidStateError:Call-ID=%s',
                    self.dialog['call_id'])

    def hangup(self):
        '''Initiate end connection. Send BYE, wait for OK.'''
        logging.debug('AutoAnswer:hangup')
        assert 'call_id' in self.dialog
        assert 'req_uri' in self.dialog
        assert 'contact' in self.dialog
        assert 'uas_tag' in self.dialog
        assert 'uac_tag' in self.dialog
        assert 'uas_user' in self.dialog
        assert 'uac_user' in self.dialog
        bye = sipmsg.Bye(request_uri=self.dialog['req_uri'])
        bye.init_mandatory()
        bye.field('Via').via_params['transport'] = 'udp'
        bye.field('Via').via_params['address'] = \
            f'{self.local_addr[0]}:{self.local_addr[1]}'
        bye.field('From').value = \
            f'{self.user_info["name"]} <{self.user_info["sipuri"]}>'
        bye.field('To').value = self.dialog['uas_user']
        bye.field('To').tag = self.dialog['uas_tag']
        bye.field('From').value = self.dialog['uac_user']
        bye.field('From').tag = self.dialog['uac_tag']
        bye.field('CSeq').value = self.cseq_out_of_dialog
        bye.field('CSeq').method = bye.method
        bye.field('Call_ID').value = self.dialog['call_id']
        bye.hdr_fields.append(hf.Contact(value=\
            f'<sip:{self.user_info["extension"]}@{self.local_addr[0]}:{self.local_addr[1]}>'))
        support.insert_behave_fields(self.header_fields, bye)
        bye.sort()

        self.sendto(bye)
        self.state_callback[self.dialog['call_id']] = self.bye_200ok

    def bye_200ok(self, sip_msg:str):   # pylint: disable=W0613
        '''Response from UAS after sending BYE.'''
        logging.debug('AutoAnswer:bye_200ok')
        self.clear_endpoint()
        # The user *should* be waiting on this.
        logging.debug('bye_200ok: self.wait= %s', 'None' if self.wait is None else 'not None')
        if self.wait is not None:
            self.wait.set_result(True)

    def bye_dialog(self, sip_msg:str):
        '''Received request from UAS to end dialog.'''
        logging.debug('AutoAnswer:bye_dialog')
        bye_resp = sipmsg.Response(prev_msg=sip_msg, status_code=200, reason_phrase='OK')
        support.insert_behave_fields(self.header_fields, bye_resp)
        bye_resp.sort()
        self.sendto(bye_resp)

        self.clear_endpoint()
        # A user may, or may not, be waiting on the BYE.
        # This can happen in the background of a task, and the `wait` may
        # be None.
        logging.debug('bye_dialog: self.wait= %s', 'None' if self.wait is None else 'not None')
        if self.wait is not None:
            self.wait.set_result(True)

    def clear_endpoint(self):
        '''End state, clear endpoint data.'''
        logging.debug('AutoAnswer:clear_endpoint')
        self.rtp_endpoint.end()
        self.in_a_call = False
        self.dialog = {}
