# Ship, trough and knocker tests, and the coin meter and ticket dispenser wiring (manual transcription)

Literal extracts from the rendered factory pages; not independently reviewed.

| Field | Value |
| --- | --- |
| Source | `Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf` (IPDB machine 5163) |
| PDF SHA-256 | `faa493698371d4e6d2d821c9f6489ce780d50cfd92c5a0ed71c50a99df1875be` |
| Locator | PDF pages **41** and **43** (printed Section 3, Chapter 2, pages 17 and 19), **165** and **166** (printed pages 141 and 142) |
| Method | Visual transcription of 110-300 dpi renders; the text layer of these pages is garbled |

## Ship Test (PDF page 41)

"This Menu is provided to allow the technician a simple method of testing coils: Q5 [ RAISE SAILS ], Q28 [ LOWER SAILS LATCH ], Q21 [ SHIP MOTOR ], Q27 [ SHIP MOTOR RELAY ], SWITCH 63 [ SHIP HOME ] & SWITCH 62 [ SHIP FULLY SUNK ]."

"OPERATION NOTE : If upon entering this test, the Black Button was pushed to SINK THE SHIP with the Power Interlock Switch still pushed in, then the Power Interlock Switch was pulled out (required to run the test), the motor will cycle the ship down (sink ship) without dropping the sails. The ship will "get stuck" with the motor running then will stop. The motor has a clutch which will keep the motor from burning out. Press the Black Button again to raise the ship so the sails can be lowered properly. Now, when the Black Button is pressed for the 3rd time, the Sails will be lowered and ship can continue all the way down."

- "Upon entering the SHIP TEST MENU, Switch 63 [ SHIP HOME ] is indicated as closed. Press the Black Button to energize momentarily Q5 [ RAISE SAILS ], then to pulse Q28 [ LOWER SAILS LATCH ] and to energize Q21 [ SHIP MOTOR ] + Q27 [ SHIP MOTOR RELAY ] until the ship is "sunk" or fully down into the hole (if a switch detection is not made, the test will time-out stopping the motor)."
- "While the ship is "sinking," neither Switch 63 or Switch 62 is indicated as closed (they're in the open state)."
- "When the ship is "sunk" (fully down with lowered sails), Switch 62 [ SHIP SUNK ] is indicated as closed. Press the Black Button to energize Q21 [ SHIP MOTOR ] + Q27 [ SHIP MOTOR RELAY ] to raise the ship. Q5 [ RAISE SAILS ] will be energized when the game detects Switch 63 [ SHIP HOME ] as closed."
- "While the ship is "raising," neither Switch 63 or Switch 62 is indicated as closed (they're in the open state)."

## Ball Trough Test (PDF page 41)

"Upon entering Ball Trough Test, you will notice that four switches are already indicated as closed. In the example, the 4-Ball Trough Switches #18, #19, #20 & #21 are shown closed (pinballs at rest in the ball trough)."

"Press the Black [ SELECT ] Button to eject the ball in the first position Switch #21 (VUK OPTO Trough #1 (R)). Simultaneously, the Dot Matrix Display and the playfield will eject the ball to the Trough Up-Kicker, eject from the Trough Up-Kicker into the Shooter Lane, momentarily closing Switch #23 (Shooter Lane), and is ejected onto the playfield ... The Dot Matrix Display indicates Switch #18 (4-Ball Trough #4 (L)) as open as the remaining three (3) pinballs shift over one (1) position to the right. ... REMINDER: Switch #22 is the stacking OPTO switch; If more than five (5) pinballs are used, the additional switches will be noted. In this game, four (4) pinballs are used and required for proper operation."

## Knocker Test (PDF page 43)

"The digitally mastered "Knocker" is sounded. ... FACTOID: The knocker got it's name from the 'original knocker' (20th century pinball games), which used a coil and when energized (fired), the plunger would strike a wood panel inside the cabinet."

## Auxiliary (3X Transistor) Driver PCB (in Backbox) with the Coin/Ticket Meter and Ticket Dispenser Wiring Diagram (PDF page 165)

Board 520-5068-01, connector J2:

| Pin | Wire | Printed destination |
| ---: | --- | --- |
| 1 | NC | |
| 2 | KEY | |
| 3 | WHT | terminal strip 500-6640-00 with a 1K resistor to 5V, "(TIX. ENABLE)", then the dispenser's "Drive Signal (Tix. Enable)" |
| 4 | BRN | the Ticket Meter (RED and BLK on the meter side) |
| 5 | NC | |
| 6 | BLK | ground |
| 7 | BLK-WHT | the dispenser's "Switched Ground" |

Coin Meter: +5VDC RED, and VIO-GRY from Q24 at J7-P10. Ticket notch: LT. GRN-ORG, dedicated switch 19 at J13-P4. The dispenser is a Deltronics DL-1275 or compatible.

## Auxiliary board schematic (PDF page 166)

Q1's drain goes to J2-3 (WHT), Q2's to J2-4 (RED) and Q3's to J2-7 (ORG).
