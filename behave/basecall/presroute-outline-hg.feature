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
# hg - hunt group. The 'hg' is not checked, and the hunt group member is checked.
# aa - auto attendant

Feature: Calls are routed according to presence information
  Scenario Outline: Destinations will ring
    Given "Franklin" is registered
    Given "<cfgext>" is registered
    Given "<dest1>" is registered
    Given "<dest2>" is registered
    Given "<dest3>" is registered
    #Given "<dest4>" is registered
    Given "Dave" is registered
    And "<cfgext>" will ring "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "<ss3>" "<dest4>"
    Then Dave expects a call
    Then Franklin calls <cfgext>
    Then Dave answers the call
    Then pause for 10 seconds between Franklin and Dave
    Then Franklin hangs up
    Then pause for 1 seconds
    Then  "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "" "" rang

# Scenario: Some destinations will only ring
# Scenario: Some destinations are not registered or offline
# Scenario: Some extensions have multiple endpoints

  Examples: Sequential and Simultaneous
    | cfgext | dest1 | ss1 | dest2 | ss2 | dest3   | ss3 | dest4 |
# hg is at the end of the sequence, 
    | Eunice | hg    |     |       |     |         |     |       |
    | Eunice | Alice |  -  | hg    |     |         |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | hg      |     |       |
    | Eunice | Alice |  +  | Bob   |  -  | hg      |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |  -  | hg    |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |  -  | hg    |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |  -  | hg    |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |  -  | hg    |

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
