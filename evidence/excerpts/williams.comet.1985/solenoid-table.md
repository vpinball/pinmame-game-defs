# Literal transcription — System-9 Solenoid Table

`reviewed: true`; transcribed by the curator from a native 300 dpi render and visually checked against it on 2026-12-23
`source: Instruction Manual PDF page 19, printed folio 13; the same table is repeated on PDF page 2`

Retained render: `external:pinmame-manuals/by-machine/williams.comet.1985/rendered-native/p-19.png`.

| SOL. NO. | FUNCTION | SOLENOID TYPE | WIRE COLOR | CPU BOARD | PLAYFIELD/CABINET | DRIVER TRANS. | SOLENOID PART NO. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | Outhole | controlled | GRY-BRN | 1J11-1 | 8P3-1 | Q47 | SA-23-850-DC |
| 02 | Drop Target | controlled | GRY-RED | 1J11-3 | 8P3-2 | Q48 | SA-5-24-750-DC |
| 03 | "Funhouse" Eject Hole | controlled | GRY-ORN | 1J11-4 | 8P3-3 | Q49 | SG1-23-850-DC |
| 04 | "Corkscrew" Flashers | controlled | GRY-YEL | 1J11-5 | 8P3-4 | Q50 | #63 flashlamps |
| 05 | "Cycle Jump" Flashers | controlled | GRY-GRN | 1J11-6 | 8P3-5 | Q39 | #63 flashlamps |
| 06 | "Cycle Jump" Eject-Hole | controlled | GRY-BLU | 1J11-7 | 8P3-6 | Q40 | SG1-23-850-DC |
| 07 | Player-3 Flashers | controlled | GRY-VIO | 1J11-8 | 8P3-7 | Q41 | #63 flashlamps |
| 08 | Player-1 Flashers | controlled | GRY-BLK | 1J11-9 | 8P3-8 | Q42 | #63 flashlamps |
| 09 | Player-4 Flashers | controlled | BRN-BLK | 1JI2-1 | 8P3-9 | Q54 | #63 flashlamps |
| 10 | Player-2 Flashers | controlled | BRN-RED | 1J12-2 | 8P3-10 | Q55 | #63 flashlamps |
| 11 | General Illumination | controlled | BRN-ORN | 1J12-4 | 3P7-1 | Q56 | 5580-09555-00 |
| *12 | Not Used | controlled | BRN-YEL | 1J12-5 | 8P3-12 | Q57 | - |
| 13 | Insert Illumination | controlled | BRN-GRN | 1J12-6 | 8P3-13 | Q58 | - |
| 14 | Not Used | controlled | BRN-BLU | 1J12-7 | 8P3-14 | Q59 | - |
| 15 | Knocker | controlled | BRN-VIO | 1J12-8 | 7P1-17 | Q60 | SA-4-23-850-DC |
| 16 | Coin-Lockout Coil | controlled | BRN-GRY | 1J12-9 | 7P1-18,7P2-4 | Q61 | SM-35-4000-DC |
| *17 | Left Kicker | special #1 | BLU-BRN | 1J19-7 | 8P3-17 | Q75 | SG1-23-850-DC |
| *18 | Right Kicker | special #2 | BLU-RED | 1J19-4 | 8P3-18 | Q77 | SG1-23-850-DC |
| *19 | Upper Jet-Bumper | special #3 | BLU-ORN | 1J19-3 | 8P3-19 | Q79 | SG1-23-850-DC |
| *20 | Left Jet-Bumper | special #4 | BLU-YEL | 1J19-6 | 8P3-20 | Q81 | SG1-23-850-DC |
| *21 | Lower Jet-Bumper | special #5 | BLU-GRN | 1J19-8 | 8P3-21 | Q83 | SG1-23-850-DC |
| *22 | Not Used | special #6 | BLU-BLK | 1J19-9 | 8P3-22 | Q85 | - |
| — | Flipper (Not Used) | - | BLK-BLU | 1J19-2 | 7P1-30 | - | - |
| — | Right Flipper* | - | ORN-VIO | 1J19-1 | 7P1-7 | - | FL23/600-30/2600-50VDC |
| — | Left Flipper* | - | ORN-GRY | 1J19-2 | 7P1-9 | - | FL23/600-30/2600-50VDC |

Row 09's CPU connection is printed `1JI2-1` with a letter I; every neighbouring row reads `1J12`.

## Notes, as printed

1. "Special-switch connections for solenoids 17 through 21 are as follows:"

| Solenoid | Wire | CPU | Playfield |
| --- | --- | --- | --- |
| 17 | ORN-BRN | 1J18-5 | 8P3-24 |
| 18 | ORN-RED | 1J18-3 | 8P3-25 |
| 19 | ORN-BLK | 1J18-2 | 8P3-26 |
| 20 | ORN-YEL | 1J18-4 | 8P3-27 |
| 21 | ORN-GRN | 1J18-8 | 8P3-28 |

2. "FLIPPER COILS. This game requires 50-volt flipper coils. For proper operation, the replacement part listed MUST be
   used."
3. Flipper-button connections: Right ORN-VIO 1J19-1, 7P1-7; Left ORN-GRY 1J19-2, 7P1-9; Not Used BLK-BLU 1J19-2, 7P1-30.
4. "On German games, the solenoid-12 wiring is used for the token-dispenser solenoid."

Beside the special-solenoid logic drawing: "(These six solenoids aren't pulsed during the Solenoid Test. Instead, you
must check them manually: Press on their trigger switches or ground their switch-trigger lines.)"

Uncertainty: row 13 names a function (`Insert Illumination`) but prints `-` for its part, and the parts lists on PDF
pages 23 and 26 print it not used (see `location-parts-lists.md` and `playfield-wiring.md`).
