# Time Machine lamp matrix, lamp list and lamp wiring

Source: the English manual of 64 pages from IPDB (SHA-256 `93b6594b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 6. Lamp chart on PDF page 30 (printed 24), list and location drawing on 31 (25), lamp wiring on 41 (35).

## Lamp chart (PDF page 30)

A column of the table is a drive, a row a return.

| Row / return | YEL-BRN | YEL-RED | YEL-ORN | YEL-BLK | YEL-GRN | YEL-BLU | YEL-VIO | YEL-GRY |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RED-BRN | 1 Starwarp #1 | 9 Center Square | 17 Special | 25 2x Scores | 33 Left Triangle | 41 Right Square | 49 Lane1 | 57 Top Right Arrow |
| RED-BLK | 2 Starwarp #2 | 10 Center Circle | 18 3 Ball Jackpot | 26 Extra Ball | 34 Left Circle | 42 Right Circle | 50 Lane2 | 58 Right EMC²SR |
| RED-ORN | 3 Starwarp #3 | 11 Center Triangle | 19 Left EMC²SR | 27 Bonus Hold | 35 Left Square | 43 Right Triangle | 51 Lane3 | 59 Right 1950 |
| RED-YEL | 4 Starwarp #4 | 12 Left 1970 | 20 Left Mini Jackpot | 28 100K | 36 Left Extra Ball | 44 Right Hotdog | 52 Pop Left | 60 Right 1960 |
| RED-GRN | 5 Starwarp #5 | 13 Left 1960 | 21 Center Mini Jackpot | 29 50K | 37 Laser Kick | 45 Right Return | 53 Pop Center | 61 Right 1970 |
| RED-BLU | 6 Starwarp #6 | 14 Left 1950 | 22 Right Mini Jackpot | 30 25K | 38 Left Return | 46 Right Extra Ball | 54 Pop Right | 62 Insert |
| RED-VIO | 7 Starwarp #7 | 15 5x | 23 3x | 31 Targets Lite Special | 39 Extra Ball | 47 Left Hotdog | 55 1980 | 63 1960 |
| RED-GRY | 8 Starwarp #8 | 16 4x | 24 2x | 32 All Scores 2x | 40 Bonus Hold Over | 48 Starwarp | 56 1970 | 64 1950 |

## Lamp list (PDF pages 31 and 41, alike)

- 1: "S"tarwarp *
- 2: s"T"arwarp *
- 3: st"A"rwarp *
- 4: sta"R"warp *
- 5: star"W"arp *
- 6: starw"A"rp *
- 7: starwa"R"p *
- 8: starwar"P" *
- 9: Center Square
- 10: Center Circle
- 11: Center Triangle
- 12: Left Ramp 1970
- 13: Left Ramp 1960
- 14: Left Ramp 1950
- 15: 5X
- 16: 4X
- 17: Special
- 18: 3 Ball Jackpot
- 19: Left Ramp E=MC²
- 20: Left Mini Jackpot
- 21: Center Mini Jackpot
- 22: Right Mini Jackpot
- 23: 3X
- 24: 2X
- 25: 2X All Scores Cntr Plyfld
- 26: Extra Ball Back Panel
- 27: Bonus Hold Back Panel
- 28: 100K Back Panel
- 29: 50K Back Panel
- 30: 25K Back Panel
- 31: Targets Light Special
- 32: 2X All Scores
- 33: Left Triangle
- 34: Left Circle
- 35: Left Square
- 36: Left Extra Ball
- 37: Laser Kick
- 38: Left Return
- 39: Extra Ball Center Playfield
- 40: Bonus Hold Center Plyfld
- 41: Right Square
- 42: Right Circle
- 43: Right Triangle
- 44: Right Hotdog
- 45: Right Return
- 46: Right Extra Ball
- 47: Left Hotdog
- 48: Starwarp Center Playfield
- 49: Lane1
- 50: Lane2
- 51: Lane3
- 52: Left Pop Bumper
- 53: Center Pop Bumper
- 54: Right Pop Bumper
- 55: 1980
- 56: 1970
- 57: Top Right Arrow
- 58: Right Ramp E=MC²
- 59: Right Ramp 1950
- 60: Right Ramp 1960
- 61: Right Ramp 1970
- 62: Engine *
- 63: 1960
- 64: 1950

Footnote of page 31: `*Indicates Insert Lamp`; of page 41: `* Indicates insert board lamps.` The insert board is the one behind the back glass.

The location drawing of page 31 has no callout for 25 to 30. In the middle of the board it has 48, and in front of it a row of four round inserts: 31, 32, 39 and 40. So the lamp `2X All Scores` on the board is 32, and 25 is the one that the list does not place where it stands: the chart calls it `2x Scores`, and the words `Cntr Plyfld` belong to the other lamp of the pair, as `Extra Ball Back Panel` 26 and `Extra Ball Center Playfield` 39 show. The program lights 25 in turn with 26 to 30 and answers it with 32 (runtime evidence), and photographs show ALL SCORES DOUBLE as the sixth legend of the back panel.

## Lamp wiring (PDF page 41)

| Drive | Transistor | CPU connector | Wire | Return | Transistor | CPU connector | Wire |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Q71 | CN7-1 | YEL-BRN | 1 | Q72 | CN6-1 | RED-BRN |
| 2 | Q70 | CN7-2 | YEL-RED | 2 | Q73 | CN6-2 | RED-BLK |
| 3 | Q69 | CN7-3 | YEL-ORN | 3 | Q74 | CN6-3 | RED-ORN |
| 4 | Q68 | CN7-4 | YEL-BLK | 4 | Q75 | CN6-5 | RED-YEL |
| 5 | Q67 | CN7-6 | YEL-GRN | 5 | Q76 | CN6-6 | RED-GRN |
| 6 | Q66 | CN7-7 | YEL-BLU | 6 | Q77 | CN6-7 | RED-BLU |
| 7 | Q65 | CN7-8 | YEL-VIO | 7 | Q78 | CN6-8 | RED-VIO |
| 8 | Q64 | CN7-9 | YEL-GRY | 8 | Q79 | CN6-9 | RED-GRY |

The general illumination of the playfield is drawn as two strings at plug 4M/F6: YEL (1) and WHT-YEL (2), VIO (3) and WHT-VIO (4), `TO G.I. FUSES`.
