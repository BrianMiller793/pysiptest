# Voicemail tests require that client to hang up after connecting to
# voicemail. The only way for a Behave script to know that voicemail
# has connected is via DEBUG statements in the script. These tests
# must connect to the FS event socket.
#
# Environment variables:
# FS_CONTAINER -- FreeSWITCH Docker container name
# FSEV_PASSWORD -- FreeSWITCH Event socket password
# 
# ext - ext means call extension, then next extension
# ext + ext means call exenstion and extension at the same time
# voicemail is always sequential after an extension, at the end of the call.
# vm - user voice mail
# gvm - group voice mail. User extension, user never registers.
# hg - hunt group
# aa - auto attendant

Feature: Calls are routed according to presence information
  Scenario Outline: Destinations will ring
    Given "Franklin" is registered
    Given "<cfgext>" is registered
    Given "<dest1>" is registered
    Given "<dest2>" is registered
    Given "<dest3>" is registered
    Given "<dest4>" is registered
    And "<cfgext>" will ring "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "<ss3>" "<dest4>"
    Then connect to server Docker event socket
    Then monitor log for "pres-route: voicemail"
    Then Franklin calls <cfgext>
    Then wait for log event
    Then Franklin hangs up
    Then  "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "<ss3>" "<dest4>" rang
    Then stop event background task

# Scenario: Some destinations will only ring
# Scenario: Some destinations are not registered or offline
# Scenario: Some extensions have multiple endpoints

  Examples: Sequential and Simultaneous
    | cfgext | dest1 | ss1 | dest2 | ss2 | dest3   | ss3 | dest4 |
    | Eunice | Alice |  -  | vm    |     |         |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | vm      |     |       |
    | Eunice | Alice |  +  | Bob   |  -  | vm      |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |  -  | vm    |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |  -  | vm    |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |  -  | vm    |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |  -  | vm    |
# gvm is a separate user extension, always offline, always at the end
    | Eunice | gvm   |     |       |     |         |     |       |
    | Eunice | Alice |  -  | gvm   |     |         |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | gvm     |     |       |
    | Eunice | Alice |  +  | Bob   |  -  | gvm     |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |  -  | gvm   |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |  -  | gvm   |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |  -  | gvm   |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |  -  | gvm   |

# t t t t
# f t t t
# t f t t
# f f t t
# t t f t
# f t f t
# t f f t
# f f f t
# t t t f
# f t t f
# t f t f
# f f t f
# t t f f
# f t f f
# t f f f
# f f f f
