'''Define steps for presence routing tests.'''

from asyncio import sleep
import os
import subprocess
import threading
from assertpy import assert_that
from behave import given, then      # pylint: disable=E0611, E1102
from behave.api.async_step import async_run_until_complete

import step_common as sc

# pylint: disable=E0102,W0613,C0116,C0301

@given('{extension} rings to {receiver1} and {receiver2} then {receiver3}')
def step_impl(context, extension, receiver1, receiver2, receiver3):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    assert receiver3 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:0,{context.test_users[receiver2]["extension"]}:6,{context.test_users[receiver3]["extension"]}:6,'
    sc.update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)

@given('{extension} rings to {receiver1} and {receiver2}')
def step_impl(context, extension, receiver1, receiver2):
    #context.test_users[receiver1]["extension"]}
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:0,{context.test_users[receiver1]["extension"]}:6,,'
    sc.update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)

@given('{extension} rings to {receiver1} then {receiver2}')
def step_impl(context, extension, receiver1, receiver2):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:6,{context.test_users[receiver1]["extension"]}:6,,'
    sc.update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)

# Bob rings to Charlie
@given('{extension} rings to {receiver}')
def step_impl(context, extension, receiver):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    assert extension in context.test_users
    assert receiver in context.test_users
    routing = f'{context.test_users[receiver]["extension"]}:6,,,'
    sc.update_routing_config(context.test_users[receiver]["domain"],
        context.test_users[extension]["extension"], routing)

@then('{name} has missed {num_calls} calls')
async def step_impl(context, name, num_calls):
    await sleep(0.5)
    user_protocol = context.sip_xport[name][1]
    recvd_msgs = user_protocol.get_rcvd('INVITE')
    assert_that(len(recvd_msgs)).is_equal_to(int(num_calls))

@then('{name} has missed a call')
async def step_impl(context, name):
    await sleep(0.5)
    user_protocol = context.sip_xport[name][1]
    assert_that(user_protocol.get_prev_rcvd('INVITE'))\
        .described_as(f'{name} checks for a missed call, INVITE').is_not_none()
    assert_that(user_protocol.get_prev_rcvd('CANCEL'))\
        .described_as(f'{name} checks for a missed call, CANCEL').is_not_none()

@then('{name}\'s phone has not rung')
async def step_impl(context, name):
    await sleep(0.5)
    user_protocol = context.sip_xport[name][1]
    assert_that(user_protocol.get_prev_rcvd('INVITE'))\
        .described_as(f'{name} checks for a missed call, INVITE').is_none()

@given('"" is registered')
def step_impl(context):
    pass

@given('"" is not registered')
def step_impl(context):
    pass

@given('"{user_ext}" is registered')
def step_impl(context, user_ext):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    # Voice mail, hunt groups, etc, are not registered
    if user_ext in context.sip_xport.keys():
        docker_host = os.environ['FS_CONTAINER']
        command = f'docker exec {docker_host} fs_cli -x'.split()
        command.append('sofia status profile internal reg')
        result = subprocess.run(command, check=False, capture_output=True)
        assert context.test_users[user_ext]['domain'] in result.stdout.decode('utf-8')

#                is not registered
@given('"{name}" is not registered')
@async_run_until_complete(async_context='net_transport')
async def step_impl(context, name):
    # Slight modification of '{name} unregisters' step
    assert 'net_transport' in context
    if not name:
        return
    user_protocol = context.sip_xport[name][1]

    await sleep(0.5) # Necessary pause
    context.logger.debug('unregisters %s: wait=loop.create_future()', name)
    user_protocol.wait = context.net_transport.loop.create_future()
    user_protocol.start_registration(expires=0)
    #if not user_protocol.wait.done():
    await user_protocol.wait
    assert_that(user_protocol.wait.result())\
        .described_as('__ unregisters').is_true()
    user_protocol.wait = None

# The "will ring" functions must be in this order for step matching
@given('"{user_ext}" will ring "{user1}" "" "" "" "" "" ""')
def step_impl(context, user_ext, user1):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    context.presroute_sequence = {}
    route = sc.gen_xml_route([(context.test_users[user1]['extension'], None)])
    context.pr_route = route
    context.logger.debug(route)
    sc.update_routing_config('teo', context.test_users[user_ext]['extension'], route)
    # Some extensions have no SIP user (group voice mail, hunt group, auto answer, etc)
    if user1 in context.sip_xport.keys():
        user_protocol = context.sip_xport[user1][1]
        sc.set_not_available(user_protocol)
    
@given('"{user_ext}" will ring "{user1}" "{ss1}" "{user2}" "" "" "" ""')
def step_impl(context, user_ext, user1, ss1, user2):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    last_ext = context.test_users[user2]['extension'] if user2 in context.test_users.keys() else user2
    route = sc.gen_xml_route([
        (context.test_users[user1]['extension'], ss1),
        (last_ext, None)])
    context.pr_route = route
    context.logger.debug(route)
    sc.update_routing_config('teo', context.test_users[user_ext]['extension'], route)
    for user in [user1, user2]:
        # Some extensions have no SIP user (group voice mail, hunt group, auto answer, etc)
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            sc.set_not_available(user_protocol)

@given('"{user_ext}" will ring "{user1}" "{ss1}" "{user2}" "{ss2}" "{user3}" "" ""')
def step_impl(context, user_ext, user1, ss1, user2, ss2, user3):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    last_ext = context.test_users[user3]['extension'] if user3 in context.test_users.keys() else user3
    route = sc.gen_xml_route([
        (context.test_users[user1]['extension'], ss1),
        (context.test_users[user2]['extension'], ss2),
        (last_ext, None)])
    context.pr_route = route
    context.logger.debug(route)
    sc.update_routing_config('teo', context.test_users[user_ext]['extension'], route)
    for user in [user1, user2, user3]:
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            sc.set_not_available(user_protocol)

@given('"{user_ext}" will ring "{user1}" "{ss1}" "{user2}" "{ss2}" "{user3}" "{ss3}" "{user4}"')
def step_impl(context, user_ext, user1, ss1, user2, ss2, user3, ss3, user4):
    assert 'FS_CONTAINER' in os.environ, 'Missing FS_CONTAINER environmental variable'
    last_ext = context.test_users[user4]['extension'] if user4 in context.test_users.keys() else user4
    route = sc.gen_xml_route([
        (context.test_users[user1]['extension'], ss1),
        (context.test_users[user2]['extension'], ss2),
        (context.test_users[user3]['extension'], ss3),
        (last_ext, None)])
    context.pr_route = route
    context.logger.debug(route)
    sc.update_routing_config('teo', context.test_users[user_ext]['extension'], route)
    for user in [user1, user2, user3, user4]:
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            sc.set_not_available(user_protocol)

@then('Second ext {user} rang')
async def step_impl(context, user):
    # Did the extension receive an INVITE-CANCEL? Expected: INVITE->CANCEL
    if user in context.sip_xport.keys():
        user_protocol = context.sip_xport[user][1]
        invite = user_protocol.get_prev_rcvd('INVITE')
        assert invite is not None, 'step %s rang, no INVITE received'.format(user1)
        cancel = user_protocol.get_prev_rcvd('CANCEL')
        assert cancel is not None, 'step %s rang, no CANCEL received'.format(user1)
        context.logger.debug('msg time=%s', str(cancel[1]))
        user_protocol.clear_recvd_msgs()

@then('"{user1}" "" "" "" "" "" "" rang')
async def step_impl(context, user1):
    # Did the extension receive an INVITE? Expected: INVITE->CANCEL
    if user1 not in context.sip_xport.keys():
        return
    ring_groups = sc.route_to_groups(context.pr_route)
    assert len(ring_groups) == 1
    user_protocol = context.sip_xport[user1][1]
    msg = user_protocol.get_prev_rcvd('CANCEL')
    assert msg is not None, 'step %s rang, no CANCEL received'.format(user1)
    context.logger.debug('msg time=%s', str(msg[1]))
    user_protocol.clear_recvd_msgs()
    context.logger.debug('user rang, %s', str(context.presroute_sequence))

@then('"{user1}" "{ss1}" "{user2}" "" "" "" "" rang')
async def step_impl(context, user1, ss1, user2):
    # ring_groups may be 1 or 2
    # [ x for x in a if x in b]
    group = [ x for x in [user1, user2] if x in context.sip_xport.keys() ]
    context.logger.debug('then 2 users rang, group=%s', str(group))
    sc.check_ring(context, group)
    for user in group:
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            user_protocol.clear_recvd_msgs()

@then('"{user1}" "{ss1}" "{user2}" "{ss2}" "{user3}" "" "" rang')
async def step_impl(context, user1, ss1, user2, ss2, user3):
    # ring_groups may be 1 to 3
    group = [ x for x in [user1, user2, user3] if x in context.sip_xport.keys() ]
    sc.check_ring(context, group)
    for user in group:
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            user_protocol.clear_recvd_msgs()

@then('"{user1}" "{ss1}" "{user2}" "{ss2}" "{user3}" "{ss3}" "{user4}" rang')
async def step_impl(context, user1, ss1, user2, ss2, user3, ss3, user4):
    # ring_groups may be 1 to 4
    group = [ x for x in [user1, user2, user3, user4] if x in context.sip_xport.keys() ]
    sc.check_ring(context, group)
    for user in group:
        if user in context.sip_xport.keys():
            user_protocol = context.sip_xport[user][1]
            user_protocol.clear_recvd_msgs()

# vi: ts=4 sw=4 et ai
