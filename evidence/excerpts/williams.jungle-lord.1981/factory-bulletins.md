# Jungle Lord — Summary of Features and Tech Talk

## Summary of Features `16P-503-102`, February 1981

PDF pages 3 and 4 of the retained schematic scan; the same sheet is photographed in the Pinside gallery.

- Double Trouble: "The five bank drop targets located on the upper playfield start with one target showing. Hit that target and two targets appear; knock those down and three emerge, and on to four and then five. Demolishing the last sequence of five targets qualifies the player for Double Trouble scoring. A single target pops up; make it for 10,000 and Double Trouble targets pop up one at a time at random and must be hit within a certain time period before they drop. The first target hit collects 20,000 points, doubles to 40,000 for the second target, on to 80,000 for the third, to a maximum of 160,000. Any target not hit in time drops the scoring back to 10,000."
- Multi-Ball: "The mini-playfield with a captive mini-ball and four lanes spell out LORD. Making one of the two upper playfield eject holes kicks the mini-ball out to roll down one of the four lanes lighting a letter in LORD. Going down the #4 inside rollover lights the red arrow at the bottom of the right ramp; going up the ramp into the eject hole gives two kicks on the mini-playfield." "When LORD is completely lit, Multi-Ball play is enabled. A shot to either of the two top playfield eject holes locks up the ball in play. A second ball is released to be shot onto the playfield. As soon as the second ball is shot, the eject hole releases the locked up ball for 2-ball, 35 second (adjustable) Multi-Ball play. Should one of the two balls drain with time left, then another shot to the eject hole will kick out the drained ball for more Multi-Ball shooting time. Completely re-lighting LORD during Multi-Ball play scores Special."
- Magna-Save: "Build up to five time units on each side"; "Players direct the number of seconds used for Magna Save via the left and right red control buttons forward of the flipper control buttons".
- Bonus X and Drain Shield: "inside bottom rollover lanes, marked 4 and 5, light the timed green arrow located in front of the turnaround for bonus multiplier." "When 10X is made, if the ball rolls down either rollover lane again, the amber arrow in front of the horseshoe is lit and that spots the left or right drain shield." "Making the horseshoe through the difficult left entrance shot gives a player an automatic drain shield."

Technical features and play adjustments, PDF page 4:

- "5-Bank targets are individually reset and simultaneously released similar to Alien Poker drop targets to allow drop target memory."
- "The power for the upper playfield flippers is routed through the lower flipper EOS switches. No power to an upper flipper until the lower flipper EOS switch opens means stronger lower playfield flippers. Power for the upper flippers is in series with the low-impedance lower flipper pull-in winding, providing weaker action appropriate to the small upper playfield."
- Function 31: Multi-Ball timer, 15 to 99 seconds, factory 35.
- Function 32: "The moderate factory setting of 00 allows letters in LORD to be spotted during Multi-Ball play by completing a 3-bank, with the conservative 01 setting, letters in LORD are spotted only from the mini-playfield during Multi-ball play." Table 2 of the booklet prints the values the other way round, 00 = Conservative and 01 = Moderate, factory 01.
- Function 33: "controls the time a player has to make the Double Trouble drop target before it is released."
- Function 34: "controls the "penalty" time before a target is reset when not made before it is released during a Double Trouble scoring sequence."
- Function 35: "With conservative 01 setting, the last letter in LORD cannot be spotted by completing a 3-bank of drop targets."

## Williams Tech Talk, April 1981

Photographed in the Pinside gallery (`de8b7f10efa8.jpg`).

- "With sound-select outputs direct from the CPU Board, five more solenoids are available than in previous games. JUNGLE LORD, the latest Williams flipper now on test, has a bell, buzzer, magnets, memory drop targets, and a general illumination "Blackout" relay. JUNGLE LORD is an exciting, profitable game that makes use of every available solenoid."
- "MULTI-BALL™ play and new drop target design with switches closed with the targets down necessitated a circuit change on Driver Boards used in BLACK KNIGHT and JUNGLE LORD games." Its remedy: "resistors R204 thru R211 must be removed and replaced with jumpers or zero-ohm resistors."
