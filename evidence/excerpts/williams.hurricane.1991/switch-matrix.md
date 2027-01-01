# Literal transcription - Hurricane switch circuits

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-01.
Source: `manual.williams.hurricane.1991`, `Williams_1991_Hurricane_Manual.pdf`, operations manual 16-50012, PDF 94 (printed 3-2), 102 (3-10), 108 (3-16) and 110 (3-18).

## Switch Martix Table (PDF 94, printed 3-2)

The heading is spelled so. The sketch above the table reads `White -|>|- switch - Green`.

| Row | Column 1, Green-Brown, J207-1, U20-18 | Column 2, Green-Red, J207-2, U20-17 | Column 3, Green-Orange, J207-3, U20-16 | Column 4, Green-Yellow, J207-4, U20-15 | Column 5, Green-Black, J207-5, U20-14 | Column 6, Green-Blue, J207-6, U20-13 | Column 7, Green-Violet, J207-7, U20-12 | Column 8, Green-Gray, J207-8 (the last digit is blurred), U20-11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1, White-Brown, J209-1, U18-11 | Right Flipper (11) | Slam Tilt (21) | Ferris Wheel (31) | Not Used (41) | Left Jet Bumper (51) | Hurricane Entry (61) | Not Used (71) | Not Used (81) |
| 2, White-Red, J209-2, U18-9 | Left Flipper (12) | Coin Door Closed (22) | Not Used (32) | Right Stand-up 1 (42) | Right Jet Bumper (52) | Hurricane Exit (62) | Not Used (72) | Not Used (82) |
| 3, White-Orange, J209-3, U18-5 | Start Button (13) | Ticket Dispenser (23) | Left Drop Target 1 (33) | Right Stand-up 2 (43) | Bottom Jet Bumper (53) | Comet Entry (63) | Not Used (73) | Not Used (83) |
| 4, White-Yellow, J209-4, U18-7 | Plumb Bob Tilt (14) | Test Position, Always Closed (24) | Left Drop Target 2 (34) | Right Stand-up 3 (44) | Not Used (54) | Comet Exit (64) | Not Used (74) | Not Used (84) |
| 5, White-Green, J209-5, U19-11 | Outhole (15) | Right Slingshot (25) | Left Drop Target 3 (35) | Right Stand-up 4 (45) | Dunk the Dummy (55) | Not Used (65) | Not Used (75) | Not Used (85) |
| 6, White-Blue, J209-7, U19-9 | Trough 1 (16) | Right Return (26) | Left Slingshot (36) | Not Used (46) | Left Juggler (56) | Not Used (66) | Not Used (76) | Not Used (86) |
| 7, White-Violet, J209-8, U19-5 | Trough 2 (17) | Right Outlane (27) | Left Return (37) | Not Used (47) | Right Juggler (57) | Not Used (67) | Not Used (77) | Not Used (87) |
| 8, White-Gray, J209-9, U19-7 | Trough 3 (18) | Ball Shooter (28) | Left Outlane (38) | Not Used (48) | Not Used (58) | Not Used (68) | Not Used (78) | Not Used (88) |

Column `Dedicated Grounded Switches`:

| Cell | Wire | Normal function | Test function |
| --- | --- | --- | --- |
| D1 | Orange-Brown | Left Coin Chute | |
| D2 | Orange-Red | Center Coin Chute | |
| D3 | Orange-Black | Right Coin Chute | |
| D4 | Orange-Yellow | 4th Coin Chute | |
| D5 | Orange-Green | Service Credits | Escape |
| D6 | Orange-Blue | Volume Down | Down |
| D7 | Orange-Violet | Volume Up | Up |
| D8 | Orange-Gray | Begin Test | Enter |

`Dedicated Switch Circuit`, truth table: `Open`, A H, B H, C L, `Off`; `Closed`, A L, B L, C H, `On`.

## Interboard wiring, switches (PDF 102, printed 3-10)

| Signal | To the playfield | To the cabinet | Chip |
| --- | --- | --- | --- |
| Column 1, Green-Brown | J207-1 | J212-1 | U20-18 |
| Column 2, Green-Red | J207-2 | J212-2 | U20-17 |
| Column 3, Green-Orange | J207-3 | | U20-16 |
| Column 4, Green-Yellow | J207-4 | | U20-15 |
| Column 5, Green-Black | J207-5 | | U20-14 |
| Column 6, Green-Blue | J207-6 | | U20-13 |
| Column 7, Green-Violet | Not Used | | U20-12 |
| Column 8, Green-Gray | Not Used | | U20-11 |
| Row 1, White-Brown | J209-1 | J212-4 | U18-11 |
| Row 2, White-Red | J209-2 | J212-6 | U18-9 |
| Row 3, White-Orange | J209-3 | J212-7 | U18-5 |
| Row 4, White-Yellow | J209-4 | J212-8 | U18-7 |
| Row 5, White-Green | J209-5 | | U19-11 |
| Row 6, White-Blue | J209-7 | | U19-9 |
| Row 7, White-Violet | J209-8 | | U19-5 |
| Row 8, White-Gray | J209-9 | | U19-7 |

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
| Ground, Black | J205-10 | |
| Enable, Orange-White | J205-12 | |

## 3-bank opto board C-13205 (PDF 108, printed 3-16)

J1-1 `Green-Orange` to J207-3, column 3. J1-4 `White-Orange` to J209-3, row 3. J1-5 `White-Yellow` to J209-4, row 4.
J1-7 `White-Green` to J209-5, row 5. J2-1 `+12VDC Gray-Yellow` from J116-2. J2-3 `Ground Black` from J116-3. The board
carries three optos and an LM339.

## Ramp opto switch board A-13901-3 (PDF 110, printed 3-18)

J1-6 `White-Brown` to J209-1, row 1. J1-7 `Green-Orange` to J207-3, column 3. `+12 Gray-Yellow` from J116-2, `Black`
from J116-3. `Ramp Opto Switches`: `A-14724*` at J5-4 `Gry` and J5-1 `Blk`, `*Left Side`; `A-14725**` at J2-3 `Grn` and J2-1 `Wht`,
`**Right Side`. The matrix contact it serves is column 3, row 1, switch 31.
