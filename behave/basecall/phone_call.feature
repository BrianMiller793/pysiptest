Feature: Alice Makes Calls

  Scenario: Alice calls Bob
    Given Alice registers
    Given Bob registers
    Then pause for 1 seconds

    Then Bob expects a call
    Then Alice calls Bob
    Then Bob answers the call
    Then pause for 240 seconds between Alice and Bob
    Then Bob hangs up
    Then pause for 1 seconds
