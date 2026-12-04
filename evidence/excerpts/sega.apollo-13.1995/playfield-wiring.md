# Apollo 13 — Playfield Switch Wiring Diagram and Playfield Lamp Wiring Diagram

Read from `Apollo_13_Manual.pdf` (IPDB 3592): PDF page 101 (printed page 91, Section 5 Chapter 2 of 4, "Playfield
Wiring", "Playfield Switch Wiring Diagram") and PDF page 102 (printed page 92, "Playfield Lamp Wiring Diagram"). Both
diagrams are printed rotated 90 degrees. Read from 200 and 300 dpi renders; the OCR text was used only to find the pages.
Neither page carries notes about the 8-ball lock membrane, optos, moon, rocket, 7-segment display or magnet: they are
pure 8 by 8 (switch) and 10 by 8 (lamp) matrix drawings.

## Playfield Switch Wiring Diagram (PDF 101)

Connector `CPU CN5` (switch drives, transistors `2N3904`): pin and wire as printed, left to right on the drawing.

| CN5 pin | Wire | Label | Transistor |
| --- | --- | --- | --- |
| 1 | GRN/BRN | SWITCH DRIVE 1 | Q1 |
| 3 | GRN/RED | SWITCH DRIVE 2 | Q2 |
| 4 | GRN/ORG | SWITCH DRIVE 3 | Q3 |
| 5 | GRN/YEL | SWITCH DRIVE 4 | Q4 |
| 6 | GRN/BLK | SWITCH DRIVE 5 | Q5 |
| 7 | GRN/BLU | SWITCH DRIVE 6 | Q6 |
| 8 | GRN/VIO | SWITCH DRIVE 7 | Q7 |
| 9 | GRN/GRY | SWITCH DRIVE 8 | Q8 |

No CN5 pin 2 is printed.

Connector `CPU CN7` (switch returns, comparators `LM339AN`): pin and wire as printed, left to right on the drawing.

| CN7 pin | Wire | Label | IC |
| --- | --- | --- | --- |
| 9 | WHT/BRN | SW RETURN 1 | U400 |
| 8 | WHT/RED | SW RETURN 2 | U400 |
| 7 | WHT/ORG | SW RETURN 3 | U400 |
| 6 | WHT/YEL | SW RETURN 4 | U400 |
| 5 | WHT/GRN | SW RETURN 5 | U401 |
| 3 | WHT/BLU | SW RETURN 6 | U401 |
| 2 | WHT/VIO | SW RETURN 7 | U401 |
| 1 | WHT/GRY | SW RETURN 8 | U401 |

No CN7 pin 4 is printed.

Matrix: each drive wire serves one horizontal row of eight switches drawn on the page (bottom row = drive 1,
GRN/BRN; each row above it is the next drive, to the top row SW57-SW64 on drive 8, GRN/GRY). Each switch is drawn with a
diode in series, returning on a vertical line to one of the CN7 return wires. The leftmost switch of each row (SW57, SW49,
SW41, SW33, SW25, SW17, SW9, and the bottom row's first switch) returns on WHT/BRN (CN7-9, "SW RETURN 1"); the rightmost
switch (SW64, SW56, ...) returns on WHT/GRY (CN7-1, "SW RETURN 8").

The switch symbols are labelled `SW9`..`SW16`, `SW17`..`SW24`, `SW25`..`SW32`, `SW33`..`SW40`, `SW41`..`SW48`,
`SW49`..`SW56`, `SW57`..`SW64`. The bottom row of eight symbols is labelled, from left to right: `SW9` [?], `SW20`, `SW31`,
`SW42`, `SW53`, `SW64` (reads `SW64`; the 4 may also be a 6), `SW75`, `SW86` [?] (the last label could also be read
`SW56`); the pattern is as printed and is not the numbering 1 to 8 that the Switch Matrix Grid gives that row. All
switches are drawn as single-pole normally open symbols with a blocking diode.

## Playfield Lamp Wiring Diagram (PDF 102)

Connector `I/O BD J13` (lamp drives, drivers `VN02N`): pin and wire as printed, left to right on the drawing.

| J13 pin | Wire | Label | IC |
| --- | --- | --- | --- |
| 9 | YEL/BRN | LAMP DRIVE 1 | U10 |
| 8 | YEL/RED | LAMP DRIVE 2 | U11 |
| 7 | YEL/ORG | LAMP DRIVE 3 | U12 |
| 6 | YEL/BLK | LAMP DRIVE 4 | U13 |
| 5 | YEL/GRN | LAMP DRIVE 5 | U14 |
| 4 | YEL/BLU | LAMP DRIVE 6 | U15 |
| 3 | YEL/VIO | LAMP DRIVE 7 | U16 |
| 1 | YEL/GRY | LAMP DRIVE 8 | U17 |

No J13 pin 2 is printed.

Connector `I/O BD J12` (lamp returns, `STP19N06L`):

| J12 pin | Wire | Label | Transistor |
| --- | --- | --- | --- |
| 1 | RED/BRN | LAMP RETURN 1 | Q33 |
| 2 | RED/BLK | LAMP RETURN 2 | Q34 |
| 3 | RED/ORG | LAMP RETURN 3 | Q35 |
| 4 | RED/YEL | LAMP RETURN 4 | Q36 |
| 5 | RED/GRN | LAMP RETURN 5 | Q37 |
| 6 | RED/BLU | LAMP RETURN 6 | Q38 |
| 8 | RED/VIO | LAMP RETURN 7 | Q39 |
| 9 | RED/GRY | LAMP RETURN 8 | Q40 |
| 10 | RED/WHT | LAMP RETURN 9 | Q41 |
| 11 | RED | LAMP RETURN 10 | Q42 |

No J12 pin 7 is printed.

Matrix: lamps are labelled `LB1` to `LB80`; the drawing is rotated on the page. Each lamp drive serves ten lamps, one
from each group of eight: LAMP DRIVE 1 (`YEL/BRN`) runs to `LB1`, `LB9`, ..., `LB73`, drive 2 to `LB2`, `LB10`, ...,
`LB74`, and so on to drive 8 (`YEL/GRY`), which runs to `LB8`, `LB16`, ..., `LB80`. Each lamp return serves eight
consecutive lamps: LAMP RETURN 1 (`RED/BRN`) runs to `LB1`..`LB8`, return 2 to `LB9`..`LB16`, and so on to return 10
(`RED`), which runs to `LB73`..`LB80`. Every lamp is drawn with a series diode.

## Notes

- Row numbering disagreement (switches): the Switch Matrix Grid (printed page 20) gives Row 1 as `WHT-GRY` `CN7-1` and
  Row 8 as `WHT-BRN` `CN7-9`; this wiring diagram labels `WHT/BRN` `CN7-9` as "SW RETURN 1" and `WHT/GRY` `CN7-1` as "SW
  RETURN 8". The pin and wire pairings (CN7-1 WHT-GRY, CN7-2 WHT-VIO, CN7-3 WHT-BLU, CN7-5 WHT-GRN, CN7-6 WHT-YEL, CN7-7
  WHT-ORG, CN7-8 WHT-RED, CN7-9 WHT-BRN) agree between the two pages.
- Lamp drive connector numbering disagreement: the Lamp Matrix Grid (printed page 26) gives Column 1 YEL-BRN as `J13-1`
  and Column 8 YEL-GRY as `J13-9`; this diagram prints YEL/BRN at `J13` pin 9 and YEL/GRY at pin 1 (the grid and this
  diagram agree on the missing pin 2 and on the colours). The lamp return pairing on J12 agrees with the grid.
- The bottom row of switch labels on PDF 101 does not follow the SW1 to SW8 numbering (see above).
