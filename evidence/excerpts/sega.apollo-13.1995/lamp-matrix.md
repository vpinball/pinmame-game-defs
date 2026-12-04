# Apollo 13 — Lamp Matrix Grid and lamp location legend

Read from `Apollo_13_Manual.pdf` (IPDB 3592). The Lamp Matrix Grid is on PDF page 36 (printed page 26, Section 3
Chapter 2 "Portals Service Menu Diagnostics"); the lamp location drawing and bulb notes are on PDF page 37 (printed
page 27). Read from 200 dpi renders and 300 dpi crops (the scan is low resolution, extra dpi adds no detail), with the
Windows OCR text used only to find the pages.

## Matrix drives and returns (PDF 36)

Grid header: "Column (18v)" across the top and "Row (GND)" down the side.

| Column | Driver IC | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | U10 | YEL-BRN | J13-1 |
| 2 | U11 | YEL-RED | J13-3 |
| 3 | U12 | YEL-ORG | J13-4 |
| 4 | U13 | YEL-BLK | J13-5 |
| 5 | U14 | YEL-GRN | J13-6 |
| 6 | U15 | YEL-BLU | J13-7 |
| 7 | U16 | YEL-VIO | J13-8 |
| 8 | U17 | YEL-GRY | J13-9 |

| Row | Transistor | Return wire | Connector |
| --- | --- | --- | --- |
| 1 | Q33 | RED-BRN | J12-1 |
| 2 | Q34 | RED-BLK | J12-2 |
| 3 | Q35 | RED-ORG | J12-3 |
| 4 | Q36 | RED-YEL | J12-4 |
| 5 | Q37 | RED-GRN | J12-5 |
| 6 | Q38 | RED-BLU | J12-6 |
| 7 | Q39 | RED-VIO | J12-8 |
| 8 | Q40 | RED-GRY | J12-9 |
| 9 | Q41 | RED-WHT | J12-10 |
| 10 | Q42 | RED | J12-11 |

No column prints `J13-2` and no row prints `J12-7`. Typical Lamp Schematic text: "YEL -XXX 18V COL" to the lamp,
diode, "RED -XXX GND ROW"; side view labels `COMMON`, `YEL`, `RED`, "Diode 1N4001".

## Lamp cells (PDF 36)

Lamp number = (row − 1) × 8 + column. Each cell prints its name, its bulb type (`#555 Bulb` or `#44 Bulb`) and its
number in a black box at the lower right. Line breaks are joined with a space. Parenthesised letters and spacing are as
printed (for example `( D )OCK`).

| # | Row | Col | Name as printed | Bulb |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | GRID: Life Support | #555 |
| 2 | 1 | 2 | GRID: Manual Burn | #555 |
| 3 | 1 | 3 | GRID: CO2 (the 2 is a subscript) | #555 |
| 4 | 1 | 4 | GRID: Master Alarm | #555 |
| 5 | 1 | 5 | GRID: Rocket 2-Ball | #555 |
| 6 | 1 | 6 | GRID: Docking | #555 |
| 7 | 1 | 7 | GRID: Moon's Gravity | #555 |
| 8 | 1 | 8 | GRID: Orbiter | #555 |
| 9 | 2 | 1 | SHOOT AGAIN | #44 |
| 10 | 2 | 2 | SPECIAL (Right Outlane) | #44 |
| 11 | 2 | 3 | LITE ORBIT (Rt Return) | #44 |
| 12 | 2 | 4 | LITE ORBIT (Lt Return) | #44 |
| 13 | 2 | 5 | SPECIAL (Left Outlane) | #44 |
| 14 | 2 | 6 | NOT USED (shaded) | (blank) |
| 15 | 2 | 7 | GRID: Lite Extra Ball | #555 |
| 16 | 2 | 8 | GRID: Under Volt | #555 |
| 17 | 3 | 1 | ORBIT PROGRESS #8 | #555 |
| 18 | 3 | 2 | ORBIT PROGRESS #7 | #555 |
| 19 | 3 | 3 | ORBIT PROGRESS #6 | #44 |
| 20 | 3 | 4 | ORBIT PROGRESS #5 | #44 |
| 21 | 3 | 5 | ORBIT PROGRESS #4 | #44 |
| 22 | 3 | 6 | ORBIT PROGRESS #3 | #44 |
| 23 | 3 | 7 | ORBIT PROGRESS #2 | #44 |
| 24 | 3 | 8 | ORBIT PROGRESS #1 | #44 |
| 25 | 4 | 1 | VIDEO | #44 |
| 26 | 4 | 2 | EXTRA BALL | #44 |
| 27 | 4 | 3 | Right Eject Flame | #44 |
| 28 | 4 | 4 | START MISSION (LEM) | #44 |
| 29 | 4 | 5 | ORBIT PROGRESS #12 | #44 |
| 30 | 4 | 6 | ORBIT PROGRESS #11 | #44 |
| 31 | 4 | 7 | ORBIT PROGRESS #10 | #44 |
| 32 | 4 | 8 | ORBIT PROGRESS #9 | #44 |
| 33 | 5 | 1 | MOON 4-Bank (Left) | #555 |
| 34 | 5 | 2 | MOON 4-Bank (Mid-Lt) | #555 |
| 35 | 5 | 3 | MOON 4-Bank (Mid-Rt) | #555 |
| 36 | 5 | 4 | MOON 4-Bank (Right) | #555 |
| 37 | 5 | 5 | ( D )OCK | #44 |
| 38 | 5 | 6 | D( O )CK | #555 |
| 39 | 5 | 7 | DO( C )K | #555 |
| 40 | 5 | 8 | DOC( K ) | #555 |
| 41 | 6 | 1 | Left ORBIT | #44 |
| 42 | 6 | 2 | FOOD | #555 |
| 43 | 6 | 3 | Right Orbit Flame | #44 |
| 44 | 6 | 4 | Right Ramp Flame | #555 |
| 45 | 6 | 5 | Rocket Flame | #555 |
| 46 | 6 | 6 | Spinner Flame | #555 |
| 47 | 6 | 7 | Left Orbit Flame | #44 |
| 48 | 6 | 8 | BATTERY | #555 |
| 49 | 7 | 1 | Moon Hurry-Up (Ramp) | #555 |
| 50 | 7 | 2 | 1-( 3 ) Top Lane Right | #44 |
| 51 | 7 | 3 | ( 1 )-3 Top Lane Left | #44 |
| 52 | 7 | 4 | A13 Spinner Lane | #44 |
| 53 | 7 | 5 | Right ORBIT | #555 |
| 54 | 7 | 6 | Right Turbo Bumper | #555 |
| 55 | 7 | 7 | Bottom Turbo Bumper | #555 |
| 56 | 7 | 8 | Left Turbo Bumper | #555 |
| 57 | 8 | 1 | START BUTTON | #44 |
| 58 | 8 | 2 | NOT USED (shaded) | (blank) |
| 59 | 8 | 3 | NOT USED (shaded) | (blank) |
| 60 | 8 | 4 | WATER | #555 |
| 61 | 8 | 5 | Up-Down Post | #44 |
| 62 | 8 | 6 | MYSTERY | #555 |
| 63 | 8 | 7 | 13 BALL BLASTOFF | #44 |
| 64 | 8 | 8 | BLASTOFF LETTER (Ramp) | #555 |
| 65 | 9 | 1 | ( B )LASTOFF | #44 |
| 66 | 9 | 2 | B( L )ASTOFF | #44 |
| 67 | 9 | 3 | BL( A )STOFF | #44 |
| 68 | 9 | 4 | BLA( S )TOFF | #44 |
| 69 | 9 | 5 | BLAS( T )OFF | #44 |
| 70 | 9 | 6 | BLAST( O )FF | #44 |
| 71 | 9 | 7 | BLASTO( F )F | #44 |
| 72 | 9 | 8 | BLASTOF( F ) | #44 |
| 73-80 | 10 | 1-8 | NOT USED (shaded), numbers 73 to 80 | (blank) |

Rows 58 and 59 are two adjacent shaded cells; the first "NOT USED" label straddles the boundary between them.

## Typical Lamp text and test descriptions (PDF 36)

"Controlled lamps are configured in and 8 x 8 Matrix of Columns (Lamp Drives) and Rows (Lamp Returns) with up to 64
lamps possible. The Lamp Test Menu consists of four parts: Single Lamp Test, Test All Lamps, Row Lamp Test and Column
Lamp Test." ("in and 8 x 8" as printed.) The grid prints ten rows (80 positions); rows 9 and 10 exceed the "up to 64"
text.

## Lamp Matrix Location (PDF 37, printed page 27)

Text: "The lamp locations correspond with the Lamp Number in the Lamp Maxtrix Grid on the previous page." (spelling as
printed.)

Legend Note: white box = "Lamps located above playfield."; black box = "Lamps located below playfield."

"The following Lamps are not used:" 14, 58, 59, 73, 74, 75, 76, 77, 78, 79, 80.

White boxes (above playfield) on the drawing: 28, 49, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72. Numbers 65-72 are drawn
in a row above the top edge of the playfield (the BLASTOFF letters), 63 at the top left corner, 28 on the right side,
49 and 64 beside each other at the upper right by the ramp entrance.

Black boxes (below playfield): every other lamp drawn, i.e. 1-13, 15-27, 29-48, 50-57, 60-62. Lamps 52 and 61 are drawn
as black circles. Lamp 57 is drawn outside the bottom edge of the playfield, at the lower left.

Bulb notes:

- "The following Bulb is used on the Lamp Boards, Turbo Bumpers, & Ramp Entrance Sign." `#555 Bulb (Wedge)`,
  `165-5002-00`.
- "The following Bulb is used in the remainder of the matrix:" `#44 Bulb (Bayonet)`, `165-5000-44`.

## Notes

- The table's per-lamp bulb types do not all agree with the note that #555 is used only on "Lamp Boards, Turbo Bumpers,
  & Ramp Entrance Sign": many GRID, MOON 4-Bank, FOOD, BATTERY, flame, ORBIT, WATER and MYSTERY lamps print `#555 Bulb`
  in the grid. Both are quoted as printed.
