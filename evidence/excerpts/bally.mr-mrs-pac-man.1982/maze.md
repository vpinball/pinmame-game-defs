# Mr. & Mrs. Pac-Man maze board

Sources: schematics PDF half-sheets 25 and 26, the maze board; manual PDF page 24, parts list: Pac Lite Matrix AS-2518-98; the pictures maze-board-bulb-side and maze-board-solder-side, both of the factory board.

One board under the 25 inserts of the maze carries 50 bulbs: a yellow one for Pac-Man and his dots and a red one for the monster in each space. The spaces are numbered row by row from the rear left corner, as the player sees it.

| space | row | column | yellow, public | red, public |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 49 | 113 |
| 2 | 1 | 2 | 33 | 97 |
| 3 | 1 | 3 | 17 | 81 |
| 4 | 1 | 4 | 1 | 65 |
| 5 | 1 | 5 | 50 | 114 |
| 6 | 2 | 1 | 34 | 98 |
| 7 | 2 | 2 | 18 | 82 |
| 8 | 2 | 3 | 2 | 66 |
| 9 | 2 | 4 | 51 | 115 |
| 10 | 2 | 5 | 35 | 99 |
| 11 | 3 | 1 | 19 | 83 |
| 12 | 3 | 2 | 3 | 67 |
| 13 | 3 | 3 | 52 | 116 |
| 14 | 3 | 4 | 36 | 100 |
| 15 | 3 | 5 | 20 | 84 |
| 16 | 4 | 1 | 4 | 68 |
| 17 | 4 | 2 | 53 | 117 |
| 18 | 4 | 3 | 37 | 101 |
| 19 | 4 | 4 | 21 | 85 |
| 20 | 4 | 5 | 5 | 69 |
| 21 | 5 | 1 | 54 | 118 |
| 22 | 5 | 2 | 38 | 102 |
| 23 | 5 | 3 | 22 | 86 |
| 24 | 5 | 4 | 6 | 70 |
| 25 | 5 | 5 | 55 | 119 |

The yellow bulbs are on the lamp driver A5, the red ones on the auxiliary lamp driver A9. Their common side is fed from A2J1-5 (wire 38) through a 10 A fuse and the wire 78 (5.4 VDC).

On the board the two bulbs of a space stand diagonally: the red one in front and to the left of the middle of the insert, the yellow one behind it and to the right. Read on the pictures against the 25 holes of the playfield, each is about 0.0055 in x and 0.003 in y from the middle. Both light the whole insert, so the definition places both on its middle.

Space 13, the safety zone, is the middle one. The ROM starts Pac-Man there.
