# Mr. & Mrs. Pac-Man displays

Sources: schematics PDF half-sheet 8, W-1255-7 revision b, the panel feature display; manual PDF page 24 (printed 20), parts list, and page 7 (printed 4), rules.

The parts list has four display drivers AS-2518-58, seven digits wide, and two AS-2518-21, six digits wide. Four show the players' scores and one the credits and the ball in play, all in the back box. The sixth, 6A1, is the display in the playfield, in front of the maze.

## Panel feature display 6A1, plug J1

| J1 pin | wire | to |
| --- | --- | --- |
| 1 | 10 | A3J3-8 |
| 2 |  | N/U |
| 3 |  | N/U |
| 4 | 80 | A4J1-1 |
| 5 | 20 | A4J1-2 |
| 6 | 30 | A4J1-3 |
| 7 | 40 | A4J1-4 |
| 8 | 50 | A4J1-5 |
| 9 | 58 | A4J1-6 |
| 10 | 70 | A4J1-10 |
| 11 |  | N/U |
| 12 |  | N/U |
| 13 | 60 | A3J3-20 |
| 14 |  | KEY |
| 15 | 36 | A4J4-8 |
| 16 | 54 | A4J1-28 |
| 17 | 38 | A4J1-27 |
| 18 | 25 | A4J1-26 |
| 19 | 51 | A4J1-25 |
| 20 | 45 | A3J3-17 |

The rules name its three pairs: the two left digits are the time to complete the maze, the two centre ones the number of mazes completed, the two right ones the moves of Pac-Man. The artwork in front of the window reads the same from left to right: TIME TO BEAT, MAZES COMPLETED, PAC-MAN MOVES.

PinMAME gives the pairs as three areas of two digits, from segments 42, 44 and 46 ([driver source](driver-source.md)). In the runs the area at 42 counts down in the maze, the one at 44 counts the finished mazes and the one at 46 the moves.
