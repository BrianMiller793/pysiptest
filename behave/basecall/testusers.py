# vim: set ai ts=4 sw=4 expandtab:

'''Test data for Behave test steps.'''
import socket
import subprocess

from pysiptest.sipphone import AutoAnswer
from pysiptest.support import available_ips, get_stun_address

hostname_a = subprocess\
    .run('hostname -A', shell=True, capture_output=True, check=False)\
    .stdout.decode('ASCII')\
    .split()
TEST_LOCALHOSTNAME = '' if not hostname_a else hostname_a[0]
TEST_LOCALHOSTIP = None
if TEST_LOCALHOSTNAME:
    try:
        TEST_LOCALHOSTIP = socket.gethostbyname(TEST_LOCALHOSTNAME)
    except socket.gaierror:
        pass

if not TEST_LOCALHOSTIP:
    TEST_LOCALHOSTIP = available_ips()[0]

if '0.0.0.0' in TEST_LOCALHOSTIP:
    TEST_LOCALHOSTIP = get_stun_address()

TEST_HOSTNAME = 'nuc2.localdomain'
#TEST_HOSTNAME = 'raymes.duckdns.org'
TEST_HOSTIP = socket.gethostbyname(TEST_HOSTNAME)
TEST_SERVERS = {
    'UC': ('192.168.3.70', 5060),
    'Vanilla': ('50.106.21.108', 5080),
    'Docker': (TEST_HOSTIP, 5080)} # Docker running with --network=host
PASSWORD_DEFAULT = 'hownowbrowncow123'
server = TEST_SERVERS['Vanilla']
TEST_USERS = {
    'Alice': {
        'domain': 'teo',
        'name': 'AliceNorton',
        'extension': '2010',
        'sipuri': 'sip:2010@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Bob': {
        'domain': 'teo',
        'name': 'BobBall',
        'extension': '2011',
        'sipuri': 'sip:2011@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Charlie': {
        'domain': 'teo',
        'name': 'CharlieOliver',
        'extension': '2012',
        'sipuri': 'sip:2012@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Dave': {
        'domain': 'teo',
        'name': 'DaveMedina',
        'extension': '2013',
        'sipuri': 'sip:2013@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
#   'DupAlice': {
#       'domain': 'teo',
#       'name': 'AliceNorton',
#       'extension': '2010',
#       'sipuri': 'sip:2010@teo',
#       'password': PASSWORD_DEFAULT,
#       'server': 'Docker',
#       'transport': AutoAnswer,
#       'header_fields': {
#           'Expires': '300',
#           'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Eunice': {
        'domain': 'teo',
        'name': 'EuniceBriggs',
        'extension': '2014',
        'sipuri': 'sip:2014@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Franklin': {
        'domain': 'teo',
        'name': 'FranklinSteele',
        'extension': '2015',
        'sipuri': 'sip:2015@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Garrett': {
        'domain': 'teo',
        'name': 'GarrettDavidson',
        'extension': '2016',
        'sipuri': 'sip:2016@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Henry': {
        'domain': 'teo',
        'name': 'HenryHarvey',
        'extension': '2017',
        'sipuri': 'sip:2017@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Iris': {
        'domain': 'teo',
        'name': 'IrisYoung',
        'extension': '2018',
        'sipuri': 'sip:2018@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'Jeanne': {
        'domain': 'teo',
        'name': 'JeanneHughes',
        'extension': '2019',
        'sipuri': 'sip:2019@teo',
        'password': PASSWORD_DEFAULT,
        'server': 'Docker',
        'transport': AutoAnswer,
        'header_fields': {
            'Expires': '300',
            'User-Agent': 'pysip/123456_DEADBEEFCAFE'}},
    'gvm': {
        'domain': 'teo',
        'name': 'Group VM 590',
        'extension': '590',
        'sipuri': None,
        'password': None,
        'server': None,
        'transport': None,
        'header_fields': {}},
    'hg': {
        'domain': 'teo',
        'name': 'HuntGroup',
        'extension': '552',
        'sipuri': None,
        'password': None,
        'server': None,
        'transport': None,
        'header_fields': {}},
    'AutoAttendant': {
        'domain': 'teo',
        'name': 'AutoAttendant',
        'extension': '102',
        'sipuri': None,
        'password': None,
        'server': None,
        'transport': None,
        'header_fields': {}},
    'ACDQueue': {
        'domain': 'teo',
        'name': 'ACDQueue',
        'extension': '104',
        'sipuri': None,
        'password': None,
        'server': None,
        'transport': None,
        'header_fields': {}}}
