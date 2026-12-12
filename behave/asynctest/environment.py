# vim: set ai ts=4 sw=4 et:

import asyncio

from behave import fixture, use_fixture
from behave.api.async_step import use_or_create_async_context

ASYNC_CONTEXT = None

async def sleeper():
    await asyncio.sleep(0.5)

def before_feature(context, feature): # pylint: disable=W0613
    global ASYNC_CONTEXT
    async_context = use_or_create_async_context(context, 'net_transport')
    ASYNC_CONTEXT = async_context

def before_scenario(context, scenario):
    await sleeper()

def after_scenario(context, scenario): # pylint: disable=W0613
    pass

def after_feature(context, feature):
    pass

