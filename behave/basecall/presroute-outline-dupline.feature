# Environment variables:
# FS_CONTAINER -- FreeSWITCH Docker container name
#
# ext - ext means call extension, then next extension
# ext + ext means call exenstion and extension at the same time
#
# The testusers.py file must have DupAlice uncommented.
# Remember to comment out DupAlice for other tests.

Feature: Calls are routed according to presence information
  Scenario Outline: Destinations will not pick up, route to end
    Given "Franklin" is registered
    Given "DupAlice" is registered
    Given DupAlice won't answer
    Given "<cfgext>" is registered
    Given "<dest1>" is registered
    Given "<dest2>" is registered
    Given "<dest3>" is registered
    Given "<dest4>" is registered
    And "<cfgext>" will ring "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "<ss3>" "<dest4>"
    Then Franklin calls <cfgext>
    Then  "<dest1>" "<ss1>" "<dest2>" "<ss2>" "<dest3>" "<ss3>" "<dest4>" rang
    Then Second ext DupAlice rang

# Scenario: Some destinations will only ring
# Scenario: Some destinations are not registered or offline
# Scenario: Some extensions have multiple endpoints

  Examples: Sequential and Simultaneous
    | cfgext | dest1 | ss1 | dest2 | ss2 | dest3   | ss3 | dest4 |
    | Eunice | Alice |     |       |     |         |     |       |
    | Eunice | Alice |  -  | Bob   |     |         |     |       |
    | Eunice | Alice |  +  | Bob   |     |         |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |     |       |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |     |       |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |     |       |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |     |       |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |  -  | Dave  |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |  -  | Dave  |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |  -  | Dave  |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |  -  | Dave  |
    | Eunice | Alice |  -  | Bob   |  -  | Charlie |  +  | Dave  |
    | Eunice | Alice |  +  | Bob   |  -  | Charlie |  +  | Dave  |
    | Eunice | Alice |  -  | Bob   |  +  | Charlie |  +  | Dave  |
    | Eunice | Alice |  +  | Bob   |  +  | Charlie |  +  | Dave  |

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
