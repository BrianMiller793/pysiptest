# vim: set ai ts=4 sw=4 expandtab:

'''Test data for Behave test steps.'''
from pysiptest.sipphone import AutoAnswer, AutoReply

TEST_HOST = '192.168.1.115'
TEST_SERVERS = {
    'UC': ('192.168.3.70', 5060),
    'Docker': ('192.168.1.115', 5060)} # Docker running with --network=host
PASSWORD_DEFAULT = 'hownowbrowncow123'
TEST_USERS = {
    'Alice': {
        'domain': 'teo',
        'name': 'Alice',
        'extension': '2006',
        'sipuri': 'sip:2006@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'UC',
        'transport': AutoAnswer,
        'header_fields': {
            'Session-Expires': '1800',
            'Min-SE': '1800',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Bob': {
        'domain': 'teo',
        'name': 'Bob',
        'extension': '2007',
        'sipuri': 'sip:2007@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'UC',
        'transport': AutoAnswer,
        'header_fields': {
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Charlie': {
        'domain': 'teo',
        'name': 'Charlie',
        'extension': '2008',
        'sipuri': 'sip:2008@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'UC',
        'transport': AutoAnswer,
        'header_fields': {
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Dave': {
        'domain': 'teo',
        'name': 'Charlie',
        'extension': '2009',
        'sipuri': 'sip:2009@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'UC',
        'transport': AutoReply,
        'header_fields': {
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}}}
