# vim: set ai ts=4 sw=4 et:

import logging
from behave import given, then

LOGGER = logging.getLogger()


@given(u'Some logging from a given')
def step_impl(context):
    global LOGGER
    context.logger.debug('given logging from context debug')
    LOGGER.debug('given LOGGER logging from context debug')
    assert True

@then(u'Some logging from a then')
def step_impl(context):
    global LOGGER
    context.logger.debug('then logging from context debug')
    LOGGER.debug('then LOGGER logging from context debug')
    print('then print logging')
    assert False
