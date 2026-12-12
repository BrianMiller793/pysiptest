'''Non-step functions used by Behave steps'''

from datetime import datetime
import os
import subprocess

from assertpy import assert_that
from pysiptest import sipmsg

def route_to_groups(presence_route):
    '''Convert UC presence route to sequence of ring groups
    Returns: array of arrays. Each group has at least one extension.'''
    sequence = []
    ring_group = []
    for ext in presence_route.split(','):
        ext_type_time = ext.split(':')
        if len(ext_type_time) == 3:
            ring_group.append(ext_type_time[0])
            if ext_type_time[2] != '0': # end of a ring group
                sequence.append(ring_group)
                ring_group = []
    return sequence

def gen_xml_route(routes, ringtime=10):
    '''Generate a UC route string for presence routing.
    :param routes: An array of pairs for routing as (extension, next).
        A voicemail extension ends with "vm", like 1234-vm.
        The "next" is either "+", "-", or None.
        "+" denotes a ring group, and "-" is for sequential ring.
        The last pair must have None for "next".
    :param ringtime: Set the ring time for the extension, default 10 seconds.'''

    full_route = ''
    for route in routes:
        if route[0] is not None:
            ext = route[0].split('-', 1)[0]
            extring = 0 if route[1] is not None and route[1] == '+' else ringtime
            exttype = 'voicemail-user' \
                if route[1] is not None and 'vm' in route[1] else 'extension-callee'
            full_route += f'{ext}:{exttype}:{extring},'
        else:
            full_route += ','
    return full_route[0:-1]

def update_routing_config(domain, extension, routing):
    '''Update the routing in a Docker container.
    The container name is set by shell variable FS_CONTAINER.'''
    path = f'/opt/freeswitch/conf/directory/{domain}/{extension}.xml'
    sed_expression = f'sed -i -e /routes_available/s/value="[^"]*"/value="{routing}"/'
    docker_host = os.environ['FS_CONTAINER']
    subprocess.run(f'docker exec {docker_host} {sed_expression} {path}'.split(), check=False)
    subprocess.run(f'docker exec {docker_host} fs_cli -x reloadxml'.split(), check=False)

def check_ring(context, extensions):
    # time delta: (a - b) if (a - b).days == 0 else (b - a)
    '''Check that the extension have rung in the expected sequence.'''
    ring_groups = route_to_groups(context.pr_route)
    # ring group is based on routes, which contain extension numbers
    history = {}
    for rg in ring_groups:
        history.clear()
        for ext in rg:
            # match user_name to given extension number
            name_matches = [k for k,v in context.test_users.items() if v['extension']==ext]
            if len(name_matches) > 0:
                user_name = name_matches[0]
                context.logger.debug('check_ring: user_name={}, keys={}, in={}'.format(user_name, str(context.sip_xport.keys()), user_name in context.sip_xport.keys()))
                if user_name in context.sip_xport.keys():
                    user_protocol = context.sip_xport[user_name][1]
                    if user_protocol.is_registered:
                        history[user_name] = user_protocol.get_rcvd('CANCEL') # list of (packet,datetime)
                        assert history[user_name] is not None, 'check_ring: history for {} is None'.format(user_name)
                        assert len(history[user_name]) > 0, 'check_ring: No calls for {}'.format(user_name)
                        context.logger.debug('check_ring: len(history[user_name])={}'.format(len(history[user_name])))

        rg_users = list(history.keys())
        context.logger.debug('check_ring: len(rg_users)={}'.format(len(rg_users)))

        i = 0
        while i + 1 < len(rg_users):
            context.logger.debug('check_ring: compare {} to {}'.format(rg_users[i], rg_users[i+1]))
            t1 = history[rg_users[i]][0][1]
            assert isinstance(t1, datetime), 't1 is not type datetime'
            t2 = history[rg_users[i+1]][0][1]
            tdelta = (t1 - t2) if (t1 - t2).days == 0 else (t2 - t1) # abs() for time
            context.logger.debug('check_ring: tdelta.microseconds={}'.format(tdelta.microseconds))
            assert tdelta.microseconds < 500000, 'tdelta greater than 500ms'
            i += 1

    context.logger.debug('check ring done')

def set_not_available(ext_protocol):
    '''Set an extension to not answer'''
    assert hasattr(ext_protocol, 'is_available')
    ext_protocol.is_available = False

async def wait_for_response(protocol, expected_codes):
    '''Wait for a response, and assert its value.'''
    response = None
    if not protocol.wait.done():
        response = await protocol.rcv_queue.get()
    while response is not None:
        code = int(sipmsg.Response.get_code(response))
        if code in expected_codes:
            return response
        assert_that(code).described_as('response').is_less_than(300)
        if code >= 200:
            break
        if not protocol.wait.done():
            response = await protocol.rcv_queue.get()

    assert_that(sipmsg.Response.get_code(response)).is_in(*expected_codes)
    return response

# vi: ts=4 sw=4 et ai
