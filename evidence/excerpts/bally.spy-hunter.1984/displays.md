# Spy Hunter displays

Sources: schematics PDF sheets 1, 7, 12 and 13; manual PDF page 24 (printed 20), parts list.

The parts list has four display drivers AS-2518-58, seven digits wide, for the four players (1A1 to 4A1), and one AS-2518-21, six digits wide, for the credits and the ball in play or match (5A1). All stand in the back box.

## Plug J1 of the display drivers (back box sheet)

| J1 pin | wire | to |
| --- | --- | --- |
| 1 | 10 | A3J3-8 |
| 4 | 80 | A4J1-1 |
| 5 | 20 | A4J1-2 |
| 6 | 30 | A4J1-3 |
| 7 | 40 | A4J1-4 |
| 8 | 50 | A4J1-5 |
| 9 | 58 | A4J1-6 |
| 10 | 70 | A4J1-10 |
| 12 | 84 | A4J1-7 |
| 13 | 60 | A3J3-20 |
| 14 |  | KEY |
| 15 | 85 / 31 / 72 / 67 / 18 | A4J1-20 / -21 / -22 / -23 / -24, one line per display |
| 16 | 54 | A4J1-28 |
| 17 | 38 | A4J1-27 |
| 18 | 25 | A4J1-26 |
| 19 | 51 | A4J1-25 |
| 20 | 45 | A3J3-17 |

PinMAME gives four areas of seven digits from segments 1, 9, 17 and 25, the credits from 35 and the ball in play from 38 ([driver source](driver-source.md)).
