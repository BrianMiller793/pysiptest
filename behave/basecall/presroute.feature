Feature: Calls are routed according to presence information
 set environment FS_CONTAINER to Docker container name
 Hunt Group members: Dave
 Auto Attendant members: Dave
 ACD Queue members: Dave

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Dialed Extension
    Given Bob rings to Bob
    Given Alice won't answer
    Given Bob won't answer
    Then Bob expects a call
    Then pause for 1 seconds
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension
    Given Bob rings to Charlie
    Then Bob unregisters
    Then Charlie expects a call
    Then Alice calls Bob
    Then Charlie answers the call
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob's phone has not rung
    Then Bob registers

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  # Fail
  @skip
  Scenario: Ring to Auto Attendant
    Given Bob rings to AutoAttendant
    Given Alice won't answer
    Given Bob won't answer
    Given Dave won't answer
    Then pause for 1 seconds
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
    Then Bob's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Hunt Group
    Given Bob rings to HuntGroup
    # TODO make good alias name for step
    Given Alice won't answer
    Given Bob won't answer
    Given Dave won't answer
    Then Bob expects a call
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
    Then Bob's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to ACD Queue
    Given Bob rings to ACDQueue
    Given Alice won't answer
    Given Bob won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
    Then Bob's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and Extension (ring same ext twice)
    Given Bob rings to Bob then Bob
    Given Alice won't answer
    Given Bob won't answer
    Then pause for 1 seconds
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed 2 calls

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and Other Extension
    Given Bob rings to Bob and Charlie
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Charlie has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and Unregistered Extension
    Given Bob rings to Bob and Charlie
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Charlie unregisters
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Charlie's phone has not rung
    Then Charlie registers

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and Auto Attendant (AA Ignored)
    Given Bob rings to Bob then AutoAttendant
    Given Alice won't answer
    Given Bob won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Dave's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and Hunt Group (HG Ignored)
    Given Bob rings to Bob then HuntGroup
    Given Alice won't answer
    Given Bob won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Dave's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Extension and ACD Queue (expect ACD Queue Ignored)
    Given Bob rings to Bob then ACDQueue
    Given Alice won't answer
    Given Bob won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Dave's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension and Dialed Extension
    Given Bob rings to Charlie and Bob
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie has missed a call
    Then Bob has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension then Other Extension (ring same ext twice)
    Given Bob rings to Charlie then Charlie
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie has missed 2 calls

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension and Unregistered Other Extension
    Given Bob rings to Charlie and Dave
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Dave unregisters
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie has missed a call
    Then Dave's phone has not rung
    Then Dave registers

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension and Auto Attendant
    Given Bob rings to Charlie and AutoAttendant
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie has missed a call
    Then Dave has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension and Hunt Group
    Given Bob rings to Charlie and HuntGroup
    Given Alice won't answer
    Given Bob won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Dave has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Other Extension and ACD Queue
    Given Bob rings to Charlie and ACDQueue
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie has missed a call
    Then Dave has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Unregistered Other Extension and Extension
    Given Bob rings to Charlie and Bob
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Charlie unregisters
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Bob has missed a call
    Then Charlie's phone has not rung
    Then Charlie registers

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Unregistered Other Extension and Unregistered Other Extension
    Given Bob rings to Charlie and Dave
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Then Dave unregisters
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie's phone has not rung
    Then Dave's phone has not rung
    Then Dave registers

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Unregistered Other Extension and Auto Attendant
    Given Bob rings to Charlie and AutoAttendant
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
    Then Charlie's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Unregistered Other Extension and Hunt Group
    Given Bob rings to Charlie and HuntGroup
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
    Then Charlie's phone has not rung

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Unregistered Other Extension and ACD Queue
    Given Bob rings to Charlie and ACDQueue
    Given Alice won't answer
    Given Bob won't answer
    Given Charlie won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Charlie's phone has not rung
    Then Dave has missed a call

# teo_presroute.c:138 destination_parser: NO DESTINATION FOR THIS ROUTE
  @skip
  Scenario: Ring to Auto Attendant and Extension
    Given Bob rings to AutoAttendant and Bob
    Given Alice won't answer
    Given Bob won't answer
    Given Dave won't answer
    Then Alice calls Bob
    Then pause for 10 seconds
    Then Alice hangs up
    Then Dave has missed a call
