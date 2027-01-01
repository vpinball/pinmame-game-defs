# Time Machine switch matrix, switch list and switch wiring

Source: the English manual of 64 pages from IPDB (SHA-256 `93b6594b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 6. Switch chart on PDF page 28 (printed 22), list and location drawing on 29 (23), switch wiring on 40 (34).

## Switch chart (PDF page 28)

A column of the table is a drive, a row a return. Labels and `Not Used` cells are as printed.

| Row / return | GRN-BRN | GRN-RED | GRN-ORN | GRN-YEL | GRN-BLK | GRN-BLU | GRN-VIO | GRN-GRY |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WHT-BRN | 1 Plumb Tilt | 9 Not Used | 17 Left Outlane | 25 1 Lane | 33 Left Bank1 | 41 Center Bank1 | 49 Right Bank1 | 57 Not Used |
| WHT-RED | 2 Not Used | 10 Outhole | 18 Left Return | 26 2 Lane | 34 Left Bank2 | 42 Center Bank2 | 50 Right Bank2 | 58 Not Used |
| WHT-ORN | 3 Credit Button | 11 Trough #1 | 19 Right Outlane | 27 3 Lane | 35 Left Bank3 | 43 Center Bank3 | 51 Right Bank3 | 59 Not Used |
| WHT-YEL | 4 Right Coin | 12 Trough #2 | 20 Right Return | 28 Left Ramp | 36 Wireform1 | 44 Wireform4 | 52 Not Used | 60 Not Used |
| WHT-GRN | 5 Center Coin | 13 Trough #3 | 21 Left Slingshot | 29 Center Ramp | 37 Wireform2 | 45 Super VUK | 53 Not Used | 61 Not Used |
| WHT-BLU | 6 Left Coin | 14 Shooter Lane | 22 Right Slingshot | 30 Right Ramp | 38 Wireform3 | 46 Left Pop Bumper | 54 Not Used | 62 Not Used |
| WHT-VIO | 7 Slam Tilt | 15 Left EOS | 23 Not Used | 31 Left Rollover | 39 Not Used | 47 Center Pop Bumper | 55 Not Used | 63 Not Used |
| WHT-GRY | 8 Not Used | 16 Right EOS | 24 Not Used | 32 Right Rollover | 40 Not Used | 48 Right Pop Bumper | 56 Not Used | 64 Not Used |

## Switch list (PDF page 29)

- 1: Plumb Tilt — `500-5023-00`
- 2: Not Used
- 3: Credit Button — `500-5097-00`
- 4: Right Coin — `180-5024-00`
- 5: Center Coin — `180-5024-00`
- 6: Left Coin — `180-5024-00`
- 7: Slam Tilt — `180-5022-00`
- 8: Not Used
- 9: Not Used
- 10: Out Hole — `180-5011-00`
- 11: Trough #1 — `180-5009-00`
- 12: Trough #2 — `180-5009-00`
- 13: Trough #3 — `180-5010-00`
- 14: Shooter Lane — `500-5143-00`
- 15: Left Flip. Instant Info. — `180-5026-00`; Left EOS — `180-5018-00`
- 16: Right Flip. Instant Info. — `180-5026-00`; Right EOS — `180-5018-00`
- 17: Left Outlane — `500-5144-00`
- 18: Left Return Lane — `180-5003-00`
- 19: Right Outlane — `500-5142-00`
- 20: Right Return Lane — `180-5003-00`
- 21: Left Slingshot Trigger Sw.; Point Sw. — `180-5023-00 / 180-5035-00`
- 22: Right Slingshot Trigger Sw.; Point Sw. — `180-5023-00 / 180-5035-00`
- 23: Not Used
- 24: Not Used
- 25: Left Top Lane — `500-5142-00`
- 26: Center Top Lane — `500-5142-00`
- 27: Right Top Lane — `500-5142-00`
- 28: Left Ramp — `180-5002-00`
- 29: Center Ramp — `180-5002-00`
- 30: Right Ramp — `180-5002-00`
- 31: Left Star Rollover — `180-5003-00`
- 32: Right Star Rollover — `180-5003-00`
- 33: Left 3 Bank Bottom — `515-5161-02`
- 34: Left 3 Bank Center — `515-5124-06`
- 35: Left 3 Bank Top — `515-5162-05`
- 36: Lock Ball #1 — `180-5028-00`
- 37: Lock Ball #2 — `180-5028-00`
- 38: Lock Ball #3 — `180-5028-00`
- 39: Not Used
- 40: Not Used
- 41: Center 3 Bank Left — `515-5161-02`
- 42: Center 3 Bank Middle — `515-5124-06`
- 43: Center 3 Bank Right — `515-5162-05`
- 44: Ramp Sw. Under Plyfld — `180-5030-00`
- 45: Right Super VUK — `180-5041-00`
- 46: Left Pop Bumper — `180-5036-00`
- 47: Center Pop Bumper — `180-5036-00`
- 48: Right Pop Bumper — `180-5036-00`
- 49: Right 3 Bank Top — `515-5161-02`
- 50: Right 3 Bank Center — `515-5124-06`
- 51: Right 3 Bank Bottom — `515-5162-05`
- 52: Not Used Thru 64

The list marks 1, 4, 5, 6 and 7 with a star: `*INDICATES CABINET SWITCHES.`

The location drawing has 10, 11, 12 and 13 in front of the board from left to right, with 10 at the front edge below the middle, 11 and 12 to its right and 13 at the shooter lane. 36, 37 and 38 stand at the left edge, 36 in front. 44 stands on the dashed wire ramp below the board, between the drain of the centre ramp and the Super VUK, 45.

## Switch wiring (PDF page 40)

| Drive | Transistor | CPU connector | Wire | Return | CPU connector | Wire |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Q55 | CN8-1 (cabinet page) | GRN-BRN | 1 | CN10-9 | WHT-BRN |
| 2 | Q54 | CN8-2 | GRN-RED | 2 | CN10-8 | WHT-RED |
| 3 | Q53 | CN8-3 | GRN-ORG | 3 | CN10-7 | WHT-ORN |
| 4 | Q52 | CN8-4 | GRN-YEL | 4 | CN10-6 | WHT-YEL |
| 5 | Q51 | CN8-5 | GRN-BLK | 5 | CN10-5 | WHT-GRN |
| 6 | Q50 | CN8-7 | GRN-BLU | 6 | CN10-3 | WHT-BLU |
| 7 | Q49 | CN8-8 | GRN-VIO | 7 | CN10-2 | WHT-VIO |
| 8 | Q48 | CN8-9 | GRN-GRY | 8 | CN10-1 | WHT-GRY |

Every switch from 9 to 64 is drawn as an open contact with a diode, also the ones that the list calls Not Used. The cabinet page (excerpt cabinet-and-power) numbers the pins of CN10 the other way round; wires and functions agree.
