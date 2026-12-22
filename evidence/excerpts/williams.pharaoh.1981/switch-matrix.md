# Pharaoh — Switch Chart, Switch Matrix and Switch Wiring

## Figure 3 Switch Chart (`16P-504-103`, PDF page 10) and Figure 5 Switch Matrix (PDF pages 10-11)

Column headers: Col 1 `GRN-BRN` `2J2-9`, Col 2 `GRN-RED` `2J2-8`, Col 3 `GRN-ORN` `2J2-7`, Col 4 `GRN-YEL` `2J2-6`, Col 5 `GRN-BLK` `2J2-5`, Col 6 `GRN-BLU` `2J2-3`, Col 7 `GRN-VIO` `2J2-2`, Col 8 `GRN-GRY` `2J2-1`.
Row headers: Row 1 `WHT-BRN` `2J3-9`, Row 2 `WHT-RED` `2J3-8`, Row 3 `WHT-ORN` `2J3-7`, Row 4 `WHT-YEL` `2J3-6`, Row 5 `WHT-GRN` `2J3-5`, Row 6 `WHT-BLU` `2J3-4`, Row 7 `WHT-VIO` `2J3-3`, Row 8 `WHT-GRY` `2J3-1`.

All 64 matrix positions:
- 01 Plumb Bob Tilt
- 02 Ball Roll Tilt
- 03 Credit Button
- 04 Right Coin Switch
- 05 Center Coin Switch
- 06 Left Coin Switch
- 07 Slam Tilt
- 08 High Score Reset
- 09 Left Magnet Button
- 10 Right Magnet Button
- 11 Not Used
- 12 Not Used
- 13 Left Inside Rollover (10,000)
- 14 Right Inside Rollover (.10,000) [printed `.10,000` in booklet; `10,000` on sheet 26]
- 15 Left ? Lane Rollover (5,000/Mystery)
- 16 Right ? Lane Rollover (5,000/Mystery)
- 17 Upper Left 3-Bank Bottom Target (3,000)
- 18 Upper Left 3-Bank Center Target (3,000)
- 19 Upper Left 3-Bank Top Target (3,000)
- 20 Upper Kicker (10/110)
- 21 Upper Center 3-Bank Left Target (3,000) [Figure 5 cell 21 misprints `Upper Center 3-Bank Center Target`; Figure 3 and sheet 26 print `Left Target`]
- 22 Upper Center 3-Bank Center Target (3,000)
- 23 Upper Center 3-Bank Right Target (3,000)
- 24 Left Kicker (10)
- 25 Lower Center 3-Bank Bottom Target (3,000)
- 26 Lower Center 3-Bank, Center (3,000)
- 27 Lower Center 3-Bank, Top (3,000)
- 28 Upper Bull's-Eye Target (5,000/15,000)
- 29 Lower Right 3-Bank, Top Target (3,000)
- 30 Lower Right 3-Bank, Center Target (3,000)
- 31 Lower Right 3-Bank, Bottom Target (3,000)
- 32 Lower Bull's-Eye Target (5,000/15,000)
- 33 Slaves Tomb Shooter (20,000)
- 34 Upper Eject Hole (7,000)
- 35 Lower Eject Hole (7,000)
- 36 Outhole
- 37 Not Used
- 38 Ball Ramp Left Switch
- 39 Ball Ramp Right Switch
- 40 Ballshooter Trough
- 41 Captive Ball (5,000/5,000 per lit letter)
- 42 Playfield Tilt
- 43 Hidden Tomb Shooter (20,000)
- 44 Right Kicker (10)
- 45-64 Not Used

## Playfield Switch Wiring Diagram (`16P-504-101`, PDF pages 41-42 / printed 26)
- TYPICAL inset draws an open contact in series with a diode between COLUMN and ROW.
- Columns 7 and 8 (`8P1-6`, `8P1-7`) are printed `NC` on `8J1`.
- Location grid (01-64):
  - `01-10`: CABINET
  - `11-12`, `37`, `45-64`: NOT USED
  - `13-16`, `24-27`, `29-32`, `35-36`, `38-40`, `42-43`: LOWER
  - `17-23`, `28`, `33-34`, `41`: UPPER
  - `44`: grid cell prints `NOT USED`, contradicting its own switch list on the same page (`44 Right Kicker (10)`), Figure 3, Figure 5, `s7games.c` (`ss19 = 44`), and the gameplay run (`44 -> 19`).
