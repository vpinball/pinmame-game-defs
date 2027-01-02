# Spirit (Gottlieb 1982) - switch chart

Source: Pinitech, "Spirit Switch Matrix", https://www.pinitech.com/switch_database.php?name=Gottlieb_Spirit, retained as `pinitech-switch-chart.html`. The shop publishes the switch charts of 394 games for its matrix tester; it does not say from which copy of the manual this one was typed. Each cell has the switch number (strobe, then return); complete.

| Return | strobe 0 | strobe 1 | strobe 2 | strobe 3 |
| --- | --- | --- | --- | --- |
| 0 | 00 `#1 ROLLOVER` | 10 `#2 ROLLOVER` | 20 `#3 ROLLOVER` | 30 `LEFT HOLE` |
| 1 | 01 `#1 DROP TARGET` | 11 `#2 DROP TARGET` | 21 `#3 DROP TARGET` | 31 `RIGHT HOLE` |
| 2 | 02 `LEFT TOP HOLE` | 12 `CENTER TOP HOLE` | 22 `LEFT TOP ROLLOVER` | 32 `CENTER SPOT TARGET` |
| 3 | 03 `#1 SPOT TARGET` | 13 `#2 SPOT TARGET` | 23 `#3 SPOT TARGET` | 33 `#4 SPOT TARGET` |
| 4 | 04 `NOT USED` | 14 `NOT USED` | 24 `NOT USED` | 34 `OUTHOLE` |
| 5 | 05 `#1 DROP TARGET (UPPER PLAYFIELD)` | 15 `#2 DROP TARGET (UPPER PLAYFIELD)` | 25 `#3 DROP TARGET (UPPER PLAYFIELD)` | 35 `NOT USED` |
| 6 | 06 `SPOT TARGET (UPPER PLAYFIELD)` | 16 `ROLLUNDER (UPPER PLAYFIELD)` | 26 `100 PT. (UPPER PLAYFIELD)` | 36 `NOT USED` |
| 7 | 07 `PLAY/TEST` | 17 `LEFT COIN` | 27 `RIGHT COIN` | 37 `CENTER COIN` |

| Return | strobe 4 | strobe 5 | strobe 6 | strobe 7 |
| --- | --- | --- | --- | --- |
| 0 | 40 `LEFT OUTSIDE ROLLOVER` | 50 `LEFT RETURN ROLLOVER` | 60 `LEFT BALL SAVE TARGET` | 70 `NOT USED` |
| 1 | 41 `RIGHT OUTSIDE ROLLOVER` | 51 `RIGHT RETURN ROLLOVER` | 61 `RIGHT BALL SAVE TARGET` | 71 `NOT USED` |
| 2 | 42 `POP BUMPER` | 52 `NOT USED` | 62 `ROUNDABOUT` | 72 `NOT USED` |
| 3 | 43 `10 PT. (5)` | 53 `NOT USED` | 63 `RIGHT ROLLUNDER` | 73 `NOT USED` |
| 4 | 44 `TROUGH` | 54 `NOT USED` | 64 `ON RIGHT FLIPPER` | 74 `NOT USED` |
| 5 | 45 `NOT USED` | 55 `NOT USED` | 65 `NOT USED` | 75 `NOT USED` |
| 6 | 46 `NOT USED` | 56 `NOT USED` | 66 `NOT USED` | 76 `NOT USED` |
| 7 | 47 `REPLAY` | 57 `TILT (3)` | 67 `NOT USED` | 77 `NOT USED` |

## Checks against other sources

- The table script binds the same 35 positions of returns 0 to 6 and leaves the same ones free. The chart is not a copy of it: it also gives counts, the sides of the coin switches and the place of switch 64.
- The game PROM 673-2 has one entry for every position of strobes 0 to 6 and returns 0 to 6 (see the ROM excerpt). The entry for "do nothing" stands at exactly the positions the chart calls `NOT USED`, and at 34 and 44, which the operating ROM handles itself.
- Before the chart was found, the ROM runs had shown no response at 22 positions during a ball. The chart calls all of them `NOT USED`, and 67 as well.
