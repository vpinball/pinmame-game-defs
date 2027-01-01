# Literal transcription - Gilligan's Island switch circuits

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-01.
Source: `manual.bally.gilligan-s-island.1991`, `Bally_1991_Gilligan_s_Island_Manual.pdf`, operations manual 16-20003-101, PDF 95 (printed 2-36), 105 (3-5) and 107 (3-7).

## SWITCH MATRIX (PDF 95, printed 2-36)

The sketch above the table reads `White -|>|- switch - Green`.

| Row | Column 1, Green-Brown, J206-1, U20-18 | Column 2, Green-Red, J206-2, U20-17 | Column 3, Green-Orange, J206-3, U20-16 | Column 4, Green-Yellow, J206-4, U20-15 | Column 5, Green-Black, J206-5, U20-14 | Column 6, Green-Blue, J206-6, U20-13 | Column 7, Green-Violet, J206-7, U20-12 | Column 8, Green-Gray, J206-8, U20-11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1, White-Brown, J208-1, U18-11 | Right Flipper (11) | Slam Tilt (21) | Payoff Middle Left (31) | Left Jet (41) | Lagoon N (51) | Island Entrance (61) | Payoff Top Left (71) | Not Used (81) |
| 2, White-Red, J208-2, U18-9 | Left Flipper (12) | Coin Door Closed (22) | Right 10 Points (32) | Right Jet (42) | Lagoon O (52) | Ramp Status (62) | Payoff Top Right (72) | Not Used (82) |
| 3, White-Orange, J208-3, U18-5 | Start Button (13) | Ticket Opto (23) | Left Lock (33) | Bottom Jet (43) | Lagoon O (53) | Left Loop (63) | Payoff Bottom Right (73) | Top Left Loop (83) |
| 4, White-Yellow, J208-4, U18-7 | Plumb Bob Tilt (14) | Always Closed (24) | Not Used (34) | Left Sling (44) | Lagoon G (54) | Right Loop (64) | Payoff Bottom Left (74) | Top Right Loop (84) |
| 5, White-Green, J208-5, U19-11 | Not Used (15) | Left Out Lane (25) | Left Stand Up (35) | Right Sling (45) | Lagoon A (55) | S Turn (65) | Lock Lane (75) | Not Used (85) |
| 6, White-Blue, J208-7, U19-9 | Trough Left (16) | Left Return Lane (26) | Left Bank Left (36) | Right Bank Left (46) | Lagoon L (56) | Ball Popper (66) | Wheel Lock (76) | Not Used (86) |
| 7, White-Violet, J208-8, U19-5 | Trough Right (17) | Right Return Lane (27) | Left Bank Middle (37) | Right Bank Middle (47) | Ramp Stand Up (57) | Top Eject (67) | Wheel Opto (77) | Not Used (87) |
| 8, White-Gray, J208-9, U19-7 | Outhole (18) | Right Out Lane (28) | Left Bank Right (38) | Right Bank Right (48) | Jet 10 Points (58) | Top Right (68) | Shooter (78) | Not Used (88) |

The diagram above the table numbers the pins of both connectors 1 to 8 in order.

Column `Dedicated Grounded Switches`:

| Cell | Wire | Normal function | Test function |
| --- | --- | --- | --- |
| D1 | Orange-Brown | Left Coin Chute |  |
| D2 | Orange-Red | Center Coin Chute |  |
| D3 | Orange-Black | Right Coin Chute |  |
| D4 | Orange-Yellow | 4th Coin Chute |  |
| D5 | Orange-Green | Service Credits | Escape |
| D6 | Orange-Blue | Volume Down | Down |
| D7 | Orange-Violet | Volume Up | Up |
| D8 | Orange-Gray | Begin Test | Enter |

## Interboard wiring, switches (PDF 107, printed 3-7)

| Signal | To the playfield | To the cabinet | Chip |
| --- | --- | --- | --- |
| Column 1, Green-Brown | J207-1 | J212-1 | U20-18 |
| Column 2, Green-Red | J207-2 | J212-2 | U20-17 |
| Column 3, Green-Orange | J207-3 |  | U20-16 |
| Column 4, Green-Yellow | J207-4 |  | U20-15 |
| Column 5, Green-Black | J207-5 |  | U20-14 |
| Column 6, Green-Blue | J207-6 |  | U20-13 |
| Column 7, Green-Violet | J207-7 |  | U20-12 |
| Column 8, Green-Gray | J207-9 |  | U20-11 |
| Row 1, White-Brown | J209-1 | J212-4 | U18-11 |
| Row 2, White-Red | J209-2 | J212-6 | U18-9 |
| Row 3, White-Orange | J209-3 | J212-7 | U18-5 |
| Row 4, White-Yellow | J209-4 | J212-8 | U18-7 |
| Row 5, White-Green | J209-5 |  | U19-11 |
| Row 6, White-Blue | J209-7 |  | U19-9 |
| Row 7, White-Violet | J209-8 |  | U19-5 |
| Row 8, White-Gray | J209-9 |  | U19-7 |

| Direct switch | Cabinet pin | Chip |
| --- | --- | --- |
| 1, Orange-Brown | J205-1 | U17-5 |
| 2, Orange-Red | J205-2 | U17-7 |
| 3, Orange-Black | J205-3 | U17-11 |
| 4, Orange-Yellow | J205-4 | U17-9 |
| 5, Orange-Green | J205-6 | U16-9 |
| 6, Orange-Blue | J205-7 | U16-11 |
| 7, Orange-Violet | J205-8 | U16-7 |
| 8, Orange-Gray | J205-9 | U16-5 |
| Ground, Black | J205-10 |  |
| Enable, Orange-White | J205-12 |  |

This page and the opto circuit below print J207 and J209, where the matrix page prints J206 and J208.

## Opto board A-14534 (PDF 105, printed 3-5)

The transmitter takes +12 V from J118-2 and ground from J118-3. The phototransistor lies between row 7, J209-8, and column 7, J207-7, with a
diode: switch 77.
