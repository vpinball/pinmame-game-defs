# Bally Fathom - solenoid expander A15

Transcribed from `Bally_1981_Fathom_Schematics.pdf`, PDF page 9, `SOLENOID EXPANDER`, W-1251b, `FATHOM 1233`.

The coil of relay K1 sits between J1-9 (+43 VDC) and an opto coupler MOC 3011 (U1) that switches it to J1-3 (GND). The input of the opto coupler hangs through R1, 330 ohms, on J1-1 (`SWITCHED ILL BUSS`) and J1-2 (`LAMP DRIVER SCR`). Outside the board a #44 lamp is drawn from the switched illumination bus to the SCR, across the same two pins.

| J1 pin | Function |
| --- | --- |
| 1 | `SWITCHED ILL BUSS` |
| 2 | `LAMP DRIVER SCR` |
| 3 | `GND` |
| 4 | moving contact of K1, jumpered to pin 9 |
| 5 | contact closed while K1 is energized |
| 6 | `KEY` |
| 7 | contact closed while K1 is at rest |
| 9 | `+43 VDC` |

Pin 7 goes out on wire 91 and pin 5 on wire 75; see `playfield-wiring.md` for the coils on each.
