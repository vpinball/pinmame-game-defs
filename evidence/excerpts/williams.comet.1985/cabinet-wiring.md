# Drawing excerpt — System 9 Cabinet Wiring Diagram

`reviewed: true`; read by the curator from the rendered crop and the whole sheet on 2026-12-23
`source: Instruction Manual PDF page 27, printed folio 21, "SYSTEM 9 CABINET WIRING DIAGRAM", cable H-8527`

Image: `cabinet-wiring.webp` beside this file (crop and resolution in the source record's `image_derivation`).

| CPU jack and pin | Signal label | Wire | Cabinet end |
| --- | --- | --- | --- |
| 1J12-7 | SOL.14 (Q59) | ⟦none⟧ | `NC` |
| 1J12-8 | SOL.15 (Q60) | BRN-VIO | 7J1-17 to `BELL` coil `7L15`, diode `7D15`, with a self-interrupting contact and a `.1MF 500V` capacitor |
| 1J12-9 | SOL.16 (Q61) | BRN-GRY | 7J1-18 to 7J2-4 and coin lockout `7L16`, diode `7D10` |
| 1J19-2 / 1J19-1 | FLIPPER GND | ORG-GRY / ORG-VIO | 7J1-9 and 7J1-7 to the flipper buttons |
| 1J14-1 | MEM. PROT. | BLK-RED | 7J1-34 to `7SW76 MEMORY PROTECT INTERLOCK` |
| 1J14-3 | ADVANCE | GRN | 7J2-14 to `7SW75 ADVANCE` |
| 1J14-4 | AUTO./MAN. | BLU | 7J2-15 to `7SW74` `AUTO-UP` / `MANUAL-DOWN` |

Flipper buttons: `7SW72 RIGHT FLIPPER` between 7J1-7 and 7J1-8 (BLU-VIO to playfield 8P3-34) and `7SW73 LEFT FLIPPER`
between 7J1-9 and 7J1-10 (BLU-GRY to 8P3-32), each with a `.1 MF` capacitor. A third, unlabelled contact goes to
7J1-30 (BLK-BLU, 8P3-31), the flipper line the solenoid table prints `Not Used`.

Cabinet switches on column 1J8-1 (GRN-BRN), each with a diode 7D1-7D8: `7SW1 PLUMB BOB TILT`, `7SW2 BALL ROLL TILT`,
`7SW3 CREDIT BUTTON`, `7SW4 RIGHT COIN CHUTE`, `7SW5 CENTER COIN CHUTE`, `7SW6 LEFT COIN CHUTE`, `7SW7 SLAM TILT`,
`7SW8 HIGH SCORE RESET`. Three coin-door `GENERAL ILLUMINATION` lamps hang on power-supply 3J8-4 / 3J8-9.

Uncertainty: this is the platform's sheet, not one drawn for this game. It draws a bell on SOL.15 where the game's own
solenoid table and parts list both print a knocker, part SA-4-23-850-DC; the game's own tables are followed.
