# Laser War switch chart, part list, location drawing and playfield wiring

Sources: `A` is the English instruction manual (42 pages), `B` the second scan with complete wiring pages (51 pages). Read from renders; the text layer of `A` gave a second reading.

## Switch I.D. Chart (A, PDF page 19, printed page 17)

Columns are switch drives, rows are switch returns. Each cell prints the number below its name.

| Return | 1 GRN-BRN | 2 GRN-RED | 3 GRN-ORN | 4 GRN-YEL | 5 GRN-BLK | 6 GRN-BLU | 7 GRN-VIO | 8 GRN-GRY |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 WHT-BRN | 1 Plumb Tilt | 9 Playfield Tilt | 17 Laser Kick | 25 Red Eject | 33 Yellow Eject | 41 "A" | 49 Star Yellow (Upper Right) | 57 Not Used |
| 2 WHT-RED | 2 Ball Roll Tilt | 10 Ball Trough 3 | 18 Left Flipper Return Lane | 26 Star Red | 34 Yellow Star | 42 "R" | 50 Star Blue (Upper Right) | 58 Not Used |
| 3 WHT-ORN | 3 Start Button | 11 Ball Trough 2 | 19 Right Flipper Return Lane | 27 Red Spinner | 35 Blue Target (Left) | 43 Pop Bumper Red | 51 Yellow Spinner | 59 Not Used |
| 4 WHT-YEL | 4 Right Coin | 12 Ball Trough 1 | 20 Right Outlane | 28 Not Used | 36 Blue Target (Center) | 44 Pop Bumper Yellow | 52 Shooter Lane | 60 Not Used |
| 5 WHT-GRN | 5 Center Coin | 13 Outhole | 21 10 Point Rubber Right (2 Switches) | 29 Ramp | 37 Blue Target (Right) | 45 Pop Bumper Blue | 53 Not Used | 61 Not Used |
| 6 WHT-BLU | 6 Left Coin | 14 Sling Shot Right | 22 Red Target (Left) | 30 Yellow Target (Left) | 38 Blue Eject | 46 Right E.O.S. | 54 Not Used | 62 Not Used |
| 7 WHT-VIO | 7 Slam Tilt | 15 Sling Shot Left | 23 Red Target (Center) | 31 Yellow Target Spot (Center) | 39 Star Blue | 47 Left E.O.S. | 55 Not Used | 63 Not Used |
| 8 WHT-GRY | 8 Not Used | 16 Not Used | 24 Red Target (Right) | 32 Yellow Target (Right) | 40 "W" | 48 Star Red (Upper Right) | 56 Not Used | 64 Not Used |

The page's words: `Use Active Switch Test to check for stuck switches or switches normally closed by balls.`

## Part list (A, PDF page 20, printed page 18)

| Item | Description | Part No. |
| --- | --- | --- |
| 9 | PLAYFIELD TILT | 180-5021-00 |
| 10 | BALL THROUGH 3 | 180-5009-00 |
| 11 | BALL THROUGH 2 | 180-5009-00 |
| 12 | BALL THROUGH 1 | 180-5010-00 |
| 13 | OUTHOLE | 180-5011-00 |
| 14 | SLING SHOT RIGHT | 180-5014-00 |
| 15 | SLING SHOT LEFT | 180-5014-00 |
| 16 | NOT USED | NOT USED |
| 17 | LASER KICK | 180-5003-00 |
| 18 | LEFT FLIPPER RETURN LANE | 180-5003-00 |
| 19 | RIGHT FLIPPER RETURN LANE | 180-5003-00 |
| 20 | RIGHT OUTLANE | 180-5003-00 |
| 21 | 10 POINT RUBBER RIGHT (2 SWITCHES) | 500-5033-00 |
| 22 | RED TARGET (LEFT) | 500-5035-02 |
| 23 | RED TARGET (CENTER) | 500-5035-02 |
| 24 | RED TARGET (RIGHT) | 500-5035-02 |
| 25 | RED EJECT | 180-5006-00 |
| 26 | STAR RED | 180-5003-00 |
| 27 | RED SPINNER | 180-5004-00 |
| 28 | NOT USED | NOT USED |
| 29 | RAMP | 180-5002-00 |
| 30 | YELLOW TARGET (LEFT) | 500-5035-06 |
| 31 | YELLOW TARGET SPOT (CENTER) | 500-5035-06 |
| 32 | YELLOW TARGET (RIGHT) | 500-5035-06 |
| 33 | YELLOW EJECT | 180-5006-00 |
| 34 | YELLOW STAR | 180-5003-00 |
| 35 | BLUE TARGET (LEFT) | 500-5035-05 |
| 36 | BLUE TARGET (CENTER) | 500-5035-05 |
| 37 | BLUE TARGET (RIGHT) | 500-5035-05 |
| 38 | BLUE EJECT | 180-5006-00 |
| 39 | STAR BLUE | 180-5003-00 |
| 40 | "W" | 180-5003-00 |
| 41 | "A" | 180-5003-00 |
| 42 | "R" | 180-5003-00 |
| 43 | POP BUMPER RED | 180-5015-01 |
| 44 | POP BUMPER YELLOW | 180-5015-01 |
| 45 | POP BUMPER BLUE | 180-5015-01 |
| 46 | RIGHT E.O.S. | 180-5018-00 |
| 47 | LEFT E.O.S. | 180-5018-00 |
| 48 | STAR RED (UPPER RIGHT) | 180-5003-00 |
| 49 | STAR YELLOW (UPPER RIGHT) | 180-5003-00 |
| 50 | STAR BLUE (UPPER RIGHT) | 180-5003-00 |
| 51 | YELLOW SPINNER | 180-5004-00 |
| 52 | SHOOTER LANE | 180-5019-00 |
| 53-64 | NOT USED | NOT USED |

`BALL THROUGH` is printed so. The list does not show 1-8.

## Playfield Switch Location Illustration (same page)

- Each of 10-15, 17-27 and 29-52 has a callout; 21 has two, at the two rubbers on the right side, and 46 and 47 point at the flippers. 9 has none.
- From the outhole (13) at the front centre the trough runs to the right: 10, 11 and, at its end beside the shooter lane, 12.

## Playfield switch wiring (B, PDF pages 33-34, printed page 27)

| Plug 2M/4F pin | Wire | CPU connector |
| --- | --- | --- |
| 2 | GRN-RED | CN8-2 |
| 3 | GRN-ORG | CN8-3 |
| 4 | GRN-YEL | CN8-4 |
| 5 | GRN-BLK | CN8-5 |
| 6 | GRN-BLU | CN8-7 |
| 7 | GRN-VIO | CN8-8 |
| 8 | GRN-GRY | CN8-9 |
| 9 | WHT-BRN | CN10-9 |
| 10 | WHT-RED | CN10-8 |
| 11 | WHT-ORN | CN10-7 |
| 12 | WHT-YEL | CN10-6 |
| 13 | WHT-GRN | CN10-5 |
| 14 | WHT-BLU | CN10-3 |
| 15 | WHT-VIO | CN10-2 |
| 16 | WHT-GRY | CN10-1 |

Every switch is drawn as an open contact in series with a diode, and the page has no opto. It draws a contact at every position of the matrix, also at 16, 28 and 53-64, which its list calls `NOT USED`. It uses the names of the chart, except 17 `KICK BACK` and 31 `YELLOW TARGET (CENTER)`.

The cabinet page and the back box page number the same eight returns on CN10 in the opposite order, WHT-BRN at pin 1 and WHT-GRY at pin 9 (excerpt cabinet-and-power). Wires, names and matrix numbers agree.
