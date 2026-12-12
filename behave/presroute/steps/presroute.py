'''Define steps for presence routing tests.'''

import os
import subprocess
from behave import given, then      # pylint: disable=E0611

# pylint: disable=E0102,W0613,C0116,C0301

def update_routing_config(domain, extension, routing):
    path = f'/opt/freeswitch/conf/directory/{domain}/{extension}.xml'
    sed_expression = f'sed -i -e /routes_available/s/value="[^"]*"/value="{routing}"/'
    docker_host = os.environ['FS_CONTAINER']
    command = f'docker exec {docker_host} {sed_expression} {path}'
    subprocess.run(command.split(), check=False)
    subprocess.run(f'docker exec {docker_host} fs_cli -x reloadxml'.split(), check=False)

@given('{extension} rings to {receiver1} and {receiver2} then {receiver3}')
def step_impl(context, extension, receiver1, receiver2, receiver3):
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    assert receiver3 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:0,{context.test_users[receiver2]["extension"]}:6,{context.test_users[receiver3]["extension"]}:6,'
    update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)


@given('{extension} rings to {receiver1} and {receiver2}')
def step_impl(context, extension, receiver1, receiver2):
    #context.test_users[receiver1]["extension"]}
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:0,{context.test_users[receiver1]["extension"]}:6,,'
    update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)


@given('{extension} rings to {receiver1} then {receiver2}')
def step_impl(context, extension, receiver1, receiver2):
    assert receiver1 in context.test_users
    assert receiver2 in context.test_users
    routing = f'{context.test_users[receiver1]["extension"]}:6,{context.test_users[receiver1]["extension"]}:6,,'
    update_routing_config(context.test_users[receiver1]["domain"],
        context.test_users[receiver1]["extension"], routing)


@given('{extension} rings to {receiver}')
def step_impl(context, extension, receiver):
    assert receiver in context.test_users
    routing = f'{context.test_users[receiver]["extension"]}:6,,,'
    update_routing_config(context.test_users[receiver]["domain"],
        context.test_users[receiver]["extension"], routing)


@given('{name} is registered and waiting')
def step_impl(context, name):
    pass

@given('{name} is unregistered')
def step_impl(context, name):
    pass


@then('{caller} dials {receiver}')
def step_impl(context, caller, receiver):
    user_protocol = context.sip_xport[caller][1]
    logging.debug('calls %s, %s: wait=loop.create_future()', caller, receiver)
    user_protocol.wait = context.udp_transport.loop.create_future()


@then('{name} waits {waitsec} seconds')
@async_run_until_complete(async_context='udp_transport')
async def step_impl(context, waitsec):
    assert name in context.sip_xport
    user_protocol = context.sip_xport[name][1]
    await sleep(int(waitsec))
    user_protocol.cancel()


@then('{ext_name}\'s phone has rung')
def step_impl(context, ext_name):
    pass


@then('{ext_name}\'s phone has not rung')
def step_impl(context, ext_name):
    pass


@then('{ext_name}\'s phone has rung twice')
def step_impl(context, ext_name):
    pass

# vi: ts=4 sw=4 et ai
