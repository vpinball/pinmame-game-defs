# Literal transcription — Backbox boards and power wiring: general illumination and flipper supply

`reviewed: true`; transcribed by the curator from native 300 dpi renders and visually checked against them on 2026-12-23
`source: Instruction Manual PDF page 24 (printed folio 18, "Backbox PC Boards Wiring Diagrams"), PDF page 42 (printed folio 36, "Power Wiring Diagram"), PDF page 41 (insert board) and PDF page 28 (printed folio 22, jet bumper assembly)`

Retained renders: `external:pinmame-manuals/by-machine/williams.comet.1985/rendered-native/n-24.png`, `n-41.png` and `n-42.png`.

## Power supply D-8345-1914 (PDF page 24)

| Connector | Label | Pin | Wire | Signal |
| --- | --- | --- | --- | --- |
| 3J7 | SPECIAL RELAY | 3 | RED | +28V |
| 3J7 | SPECIAL RELAY | 2 | ⟦blank⟧ | KEY |
| 3J7 | SPECIAL RELAY | 1 | BRN-ORN | SOL 11 |
| 3J8 | GEN. ILLUM. OUT | 9 | WHT-YEL | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 8 | WHT-GRN | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 7 | WHT-VIO | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 6 | WHT-BRN | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 5 | ⟦blank⟧ | KEY |
| 3J8 | GEN. ILLUM. OUT | 4 | YEL | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 3 | GRN | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 2 | VIO | ⟦blank⟧ |
| 3J8 | GEN. ILLUM. OUT | 1 | BRN | ⟦blank⟧ |
| 3J9 | GEN. ILLUM. IN | 2 | YEL | 6.3VAC |
| 3J9 | GEN. ILLUM. IN | 1 | YEL | 6.3VAC |

A bracket under 3J7 also prints `NC`, and the power wiring sheet (PDF page 42) prints `N.C.` at `3P7-1` and `3P7-2`, the
generic-sheet marking for a board used without the relay. This page prints `SOL 11` at pin 1, the game's own solenoid
table wires solenoid 11 to `3P7-1`, and PDF page 8 asks for the power supply `equipped with a relay`. The solenoid table
is followed.

## Power wiring (PDF page 42)

`K1 SPECIAL RELAY`, coil across 3J7-1 and 3J7-3, is drawn with one contact in the 6.3 V AC feed from 3J9-1, drawn
closed with the coil at rest. It feeds pins 1-4 of 3J8 together; pins 6-9 return straight to 3J9-2. From 3J8, each
through a `5A SB` fuse:

| 3J8 pins | Wires | Load |
| --- | --- | --- |
| 4 / 9 and 2 / 7 | YEL / WHT-YEL and VIO / WHT-VIO | 8J8, `PLAYFIELD ILLUM.`; YEL / WHT-YEL also 7P1-1 / 7P1-2 `COIN DOOR` |
| 3 / 8 and 1 / 6 | GRN / WHT-GRN and BRN / WHT-BRN | 9P1-3 / 9P1-2 and 9P1-1 / 9P1-4, `INSERT BOARD GEN'L ILLUM` |

The insert board sheet (PDF page 41) pairs the same plug differently: `BRN` 9P1-1 with `WHT-BRN` 9P1-2, and `GRN` 9P1-3
with `WHT-GRN` 9P1-4. The two sheets exchange pins 2 and 4 of the return wires; both keep brown with white-brown and green
with white-green, so only the pin numbers disagree and neither reading is preferred.

So energizing K1 opens the contact and turns off the playfield, coin-door and insert-board illumination together.

The flipper power supply C-9939 (`+50V` on 15J3) feeds the playfield flippers through 8P2-23 and 8P2-24.

## Insert board (PDF page 41)

A generic System 9 sheet. Beside the lamp matrix and two 6.3 V AC illumination strings it draws flash-lamp groups of
two bulbs with a 5 ohm 10W and a 330 ohm 7W resistor board, the circuit of PDF page 23. It names no relay for solenoid
13 and no board position for solenoids 7-10.

The matrix part draws lamps 1-6 (`GAME OVER`, `MATCH`, `TILT`, `HIGHEST SCORE`, `SHOOT AGAIN`, `BALL IN PLAY`) on column 1
(9P1-5 YEL-BRN), 56 on column 7 (9P1-6 YEL-VIO) and 57-64, unnamed, on column 8 (9P1-7 YEL-GRY), with rows 1-8 on 9P1-8 to
9P1-15. Lamp 59 is drawn between 9P1-7 and 9P1-10 (row 3, RED-ORG). Comet has 56 and 60-64 on the playfield, so the sheet
does not show which of these lamps this game fits.

## Jet bumper assembly B-9414 (PDF page 28, printed folio 22)

| Item | Part no. | Description |
| --- | --- | --- |
| 1 | A-4754 | Bumper Ring Assembly |
| 2 | 03-6009-A5 | Bumper Base |
| 3 | 03-6035-5 | Bumper Wafer |
| 4 | 03-7443-5 | Bumper Body |
| 5 | 10-7 | Bumper Spring |
| 6 | 24-6416 | Bumper Socket |
| 7 | 24-6549 | #44 Bulb |

Each of the three jet bumpers therefore holds one bulb. No lamp-matrix cell names a bumper, so these bulbs are read as
part of the playfield illumination.

Uncertainty: apart from the bumper bulbs, no page of the retained manual counts or locates the playfield or insert-board
illumination bulbs, and none draws what solenoid 13
switches.
