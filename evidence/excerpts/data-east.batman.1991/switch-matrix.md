# Batman (Data East 1991): switch matrix

Source: `Data_East_1991_Batman_Manual.pdf`, PDF pages 28 (printed 24, `Switch Matrix Chart`), 29 (printed 25, `Switch Part Numbers` and the location drawing) and 52 (printed 48, `Playfield Switch Wiring Diagram`). The file has no text layer. Read from renders at native resolution.

The wiring diagram draws the contacts SW9 to SW64 open, each with a diode. It has the same wires and connector pins as the chart.

## Columns

| Column | Wire | CPU connector | Transistor |
| --- | --- | --- | --- |
| 1 | GRN-BRN | CN8-1 | Q55 |
| 2 | GRN-RED | CN8-2 | Q54 |
| 3 | GRN-ORN | CN8-3 | Q53 |
| 4 | GRN-YEL | CN8-4 | Q52 |
| 5 | GRN-BLK | CN8-5 | Q51 |
| 6 | GRN-BLU | CN8-7 | Q50 |
| 7 | GRN-VIO | CN8-8 | Q49 |
| 8 | GRN-GRY | CN8-9 | Q48 |

## Rows

| Row | Wire | CPU connector |
| --- | --- | --- |
| 1 | WHT-BRN | CN10-9 |
| 2 | WHT-RED | CN10-8 |
| 3 | WHT-ORN | CN10-7 |
| 4 | WHT-YEL | CN10-6 |
| 5 | WHT-GRN | CN10-5 |
| 6 | WHT-BLU | CN10-3 |
| 7 | WHT-VIO | CN10-2 |
| 8 | WHT-GRY | CN10-1 |

## Switch matrix

Address = (column - 1) x 8 + row.

| Address | Printed name |
| --- | --- |
| 1 | Plumb Tilt |
| 2 | Not Used |
| 3 | Credit Button |
| 4 | Right Coin |
| 5 | Center Coin |
| 6 | Left Coin |
| 7 | Slam Tilt |
| 8 | Not Used |
| 9 | Not Used |
| 10 | Outhole |
| 11 | Trough #1 Left |
| 12 | Trough #2 Center |
| 13 | Trough #3 Right |
| 14 | Shooter Lane |
| 15 | Left EOS |
| 16 | Right EOS |
| 17 | Left Top Lane |
| 18 | Center Top Lane |
| 19 | Right Top Lane |
| 20 | Not Used |
| 21 | Left Return |
| 22 | Right Return |
| 23 | Left Outlane |
| 24 | Right Outlane |
| 25 | Not Used |
| 26 | Not Used |
| 27 | Not Used |
| 28 | Ramp Entrance |
| 29 | Ramp Exit |
| 30 | Not Used |
| 31 | Not Used |
| 32 | Not Used |
| 33 | Left 3 Bank Top |
| 34 | Left 3 Bank Middle |
| 35 | Left 3 Bank Bottom |
| 36 | Joker Left Eye |
| 37 | Joker Right Eye |
| 38 | Joker Mouth |
| 39 | Left VUK |
| 40 | Not Used |
| 41 | Right 3 Bank Top |
| 42 | Right 3 Bank Middle |
| 43 | Right 3 Bank Bottom |
| 44 | Not Used |
| 45 | Not Used |
| 46 | Not Used |
| 47 | Left Slingshot |
| 48 | Right Slingshot |
| 49 | Bat Bar Standup |
| 50 | Museum Motor Up |
| 51 | Museum Motor Down |
| 52 | Right VUK Top |
| 53 | Right VUK Bottom |
| 54 | Left Turbo Bumper |
| 55 | Center Turbo Bumper |
| 56 | Right Turbo Bumper |
| 57 | Not Used |
| 58 | Not Used |
| 59 | Not Used |
| 60 | Not Used |
| 61 | Not Used |
| 62 | Not Used |
| 63 | Not Used |
| 64 | Not Used |

## Switch list

The list prints one line for 57 to 64: `Not Used Through 64`. A star marks a cabinet switch.

| Address | Printed name | Part number | Star |
| --- | --- | --- | --- |
| 1 | Plumb Tilt | See Cabinet | * |
| 2 | Not Used | - |  |
| 3 | Credit Button | 500-5097-02 | * |
| 4 | Right Coin | 180-5024-00 | * |
| 5 | Center Coin | 180-5024-00 | * |
| 6 | Left Coin | 180-5024-00 | * |
| 7 | Slam Tilt | 180-5022-00 | * |
| 8 | Not Used | - |  |
| 9 | Not Used | - |  |
| 10 | Out Hole | 180-5011-00 |  |
| 11 | Trough #1 (Left) | 180-5009-00 |  |
| 12 | Trough #2 (Center) | 180-5009-00 |  |
| 13 | Trough #3 (Right) | 180-5010-00 |  |
| 14 | Shooter Lane | 500-5303-00 |  |
| 15 | Left Flip. Cab. Switch | 180-5067-00 | * |
| 16 | Right Flip. Cab. Switch | 180-5067-00 | * |
| 17 | Left Top Lane | 515-5138-00 |  |
| 18 | Center Top Lane | 515-5138-00 |  |
| 19 | Right Top Lane | 515-5138-00 |  |
| 20 | Not Used | - |  |
| 21 | Left Return Lane | 515-5138-00 |  |
| 22 | Right Return Lane | 500-5142-00 |  |
| 23 | Left Outlane | 500-5142-00 |  |
| 24 | Right Outlane | 500-5142-00 |  |
| 25 | Not Used | - |  |
| 26 | Not Used | - |  |
| 27 | Not Used | - |  |
| 28 | Ramp Entrance | 180-5085-00 |  |
| 29 | Ramp Exit | 180-5085-00 |  |
| 30 | Not Used | - |  |
| 31 | Not Used | - |  |
| 32 | Not Used | - |  |
| 33 | Left Bank Top | 515-5124-13 |  |
| 34 | Left Bank Middle | 515-5124-13 |  |
| 35 | Left Bank Bottom | 515-5124-13 |  |
| 36 | Joker Left Eye | 180-5010-00 |  |
| 37 | Joker Right Eye | 180-5010-00 |  |
| 38 | Joker Mouth | 180-5010-00 |  |
| 39 | Left VUK | 180-5072-00 |  |
| 40 | Not Used | - |  |
| 41 | Right 3 Bank Top | 515-5124-13 |  |
| 42 | Right 3 Bank Middle | 515-5124-13 |  |
| 43 | Right 3 Bank Bottom | 515-5124-13 |  |
| 44 | Not Used | - |  |
| 45 | Not Used | - |  |
| 46 | Not Used | - |  |
| 47 | Left Slingshot Sw. (2) | 180-5054-00 |  |
| 48 | Right Slingshot Sw. (2) | 180-5054-00 |  |
| 49 | Bat Bar StandupTarget | 515-5262-00 |  |
| 50 | Museum Motor Up | 180-5052-00 |  |
| 51 | Museum Motor Down | 180-5052-00 |  |
| 52 | Right VUK Top | 180-5072-00 |  |
| 53 | Right VUK Bottom | 180-5072-00 |  |
| 54 | Bumper Left | 180-5015-00 |  |
| 55 | Bumper Center | 180-5015-00 |  |
| 56 | Bumper Right | 180-5015-00 |  |
