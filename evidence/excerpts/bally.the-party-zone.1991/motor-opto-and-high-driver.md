# The Party Zone (Bally 1991) — Motor Opto & High Driver Schematics (Manual pp. 3-4, 3-5 / PDF pp. 112-113)

Source: `Bally_1991_Party_Zone_Manual.pdf`, PDF pages 112 (`3-4`, `Motor Opto Switch Assy. A-14766`) and 113 (`3-5`, `High Driver Assy. A-14768`).
Accompanied by crops `motor-opto-schematic.webp` and `high-driver-schematic.webp`. Transcribed visually from the rendered scans.

## Motor Opto Switch Assy. A-14766 (p. 3-4 / PDF p. 112)

Three slotted opto-interrupters (`OPTO 1`, `OPTO 2`, `OPTO 3`, part `5490-12451-00`) mounted on board `A-14766` beneath Captain B. Zarr's head, sharing switch-matrix column 5 (`Green-Black`, `J206-5`) through diode `D1` and returning on rows 1-3 (`White-Brown`, `White-Red`, `White-Orange`):

| Board Pin | Signal | Wire Color | Destination |
| --- | --- | --- | --- |
| 1 | GND | Black (Ground) | Power Driver Board J118-3 |
| 2 | +12VDC | Gray-Yellow +12V | Power Driver Board J118-2 |
| 3 | KEY | Key | — |
| 4 | COL (via D1) | Green-Black | CPU Board J206-5 (Col 5) |
| 5 | R3 (OPTO 3) | White-Orange | CPU Board J208-3 (Row 3 -> Sw 53) |
| 6 | R2 (OPTO 2) | White-Red | CPU Board J208-2 (Row 2 -> Sw 52) |
| 7 | R1 (OPTO 1) | White-Brown | CPU Board J208-1 (Row 1 -> Sw 51) |

## High Driver Assy. A-14768 (p. 3-5 / PDF p. 113)

H-bridge DC motor driver (`U1` LM339, `Q1`/`Q3`/`Q5` TIP102, `Q2`/`Q4` TIP107, `D1`-`D5` 1N4004, `L1`/`L2` inductors, `C1` 0.1uF, `LED 1`) driving the 12V DC Captain B. Zarr head rotation motor (`14-7968`):

| J1 Pin | Signal | Wire Color | Source (Power Driver Board) |
| --- | --- | --- | --- |
| J1-1 | ENABLE (Head On/Off) | Blue/Violet | J126-7 (Solenoid 23, Q34) |
| J1-2 | DRIVER UP/DWN (Head Direction) | Blue/Gray | J126-8 (Solenoid 24, Q32) |
| J1-3 | KEY | Key | — |
| J1-4 | GND | Black (Ground) | J118-3 |
| J1-5 | +12VDC | Gray/Yellow +12V | J118-2 |

Output connector `J2` to 12V Motor (`14-7968`):
- `J2-1`: `+ MOTOR` (Black)
- `J2-2`: `KEY`
- `J2-3`: `NC`
- `J2-4`: `- MOTOR` (Red)
