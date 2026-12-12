# vim: set ai ts=4 sw=4 et:

import logging

from behave import fixture, use_fixture, capture
from behave.capture import capture_output
from behave.log_capture import capture

LOGGER = None

@fixture(name='logger')
def test_logger(context):
    '''Provide access to Behave logger'''
    context.logger = LOGGER

@capture_output(show_on_success=True)
def before_all(context):
    '''Set up configuration'''
    global LOGGER
    # pylint: disable=C0301
    #log_format = '%(asctime)s.%(msecs)03d %(levelname)-8s [%(filename)s:%(funcName)s:%(lineno)d] %(message)s'
    context.config.setup_logging()
    #logging.basicConfig(level=context.config.logging_level)
    #context.config.logging_format = log_format
    #context.config.logging_datefmt='%Y-%m-%d:%H:%M:%S'
    #context.config.setup_logging(filename='logtest.log', format=log_format)
    LOGGER = logging.getLogger()

@capture
def before_scenario(context, scenario):
	use_fixture(test_logger, context)
