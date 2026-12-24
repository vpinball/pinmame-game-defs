# Bally Fathom - cabinet wiring and power supply plugs

Transcribed from `Bally_1981_Fathom_Schematics.pdf`: PDF page 10 (`WIRING DIAGRAM CABINET`, W-1186-13, `1233`) and PDF page 1 (`POWER SUPPLY SCHEMATIC`, W-1233). Wire numbers are in brackets.

## Cabinet

| Part | From | To |
| --- | --- | --- |
| COIN LOCK OUT | A2J2-4 (40), +43 VDC | A3J2-8 (36) |
| KNOCKER | A2J2-4 (40) | A3J2-5 (85) |
| CREDIT RESET, diode CR4 | A4J3-2 (13), ST0 | A4J3-14 (25), I5 |
| COIN NO. 3 | A4J3-3 (14), ST1, no diode | A4J3-9 (15), I0 |
| COIN NO. 1 | A4J3-3 (14), ST1 | A4J3-10 (65), I1 |
| COIN NO. 2 | A4J3-3 (14), ST1 | A4J3-11 (20), I2 |
| SLAM, two contacts with their own diodes, one on the door (CR12) and one in the cabinet (CR11) | A4J3-3 (14), ST1 | A4J3-16 (30), I7 |
| TILT PLUMB BOB and TILT ROLL CAGE, in parallel on wire 58 with a .05 capacitor C1, diode CR10 | A4J3-3 (14), ST1 | A4J3-15 (27), I6 |
| two more return lines, to no part | A4J3-12 (21), I3 | A4J3-13 (23), I4 |
| RIGHT FLIPPER BUTTON, second contact | A4J2-1 (51), ST0 | A4J2-14 (65), I6 |
| TEST SW. | A4J3-1 (10) | A3J2-7 (31) |
| LEFT FLIPPER SWITCH | A3J2-2 (20) | A2J2-2 (70) |
| RIGHT FLIPPER SWITCH | A3J2-1 (10) | A2J2-2 (70) |
| GEN. ILL. BUS (5.9 VAC), three lamps | A2J2-6 (38) | A2J2-3 (41) |

## Power module A2

| Plug and pin | Wire | Function |
| --- | --- | --- |
| J1-1, playfield | 70 | G.I. BUSS |
| J1-3 | 50 | G.I. RETURN |
| J1-4 | 10 | G.I. BUSS |
| J1-5 | 20 | SW. ILL. BUSS |
| J1-6 | 40 | G.I. RETURN |
| J1-7 | 60 | +43 BUSS |
| J1-9 | 80 | to the solenoid expander, J1-3 GND |
| J3-11, back box | 20 | SW. ILL. BUSS |
| J4-1, back box | 50 | G.I. RETURN |
| J4-4 | 40 | G.I. RETURN |
| J4-8 | 10 | G.I. BUSS |
| J4-9 | 70 | G.I. BUSS |
