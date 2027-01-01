# Solenoids and flashers

`Capcom_1996_Airborne_Operators_Manual_no_schematics.pdf` (03/28/96), PDF page 84, printed page 80, "LOCATION OF SOLENOIDS, AND FLASHERS". The whole table, read from the page's own 816x1088
image at three times its size.

| REF | DESCRIPTION | PART NUMBER |
| --- | --- | --- |
| 1 | OUTHOLE | CL00109 |
| 2 | TROUGH | CL00109 |
| 3 | KNOCKER | CL00109 |
| 4 | LEFT SLING | CL00109 |
| 5 | RIGHT SLING | CL00109 |
| 6 | NEAR LOCK KICKER | CL00109 |
| 7 | NEAR LOCK DOOR | CL00109 |
| 8 | NEAR SAUCER | CL00109 |
| 9 | LEFT FLIPPER | CL00111 |
| 10 | RIGHT FLIPPER | CL00111 |
| 11 | DROP SHOW | CL00109 |
| 12 | NEAR RIGHT SAUCER | CL00109 |
| 13 | CENTER BUMPER | CL00109 |
| 14 | LEFT BUMPER | CL00109 |
| 15 | RIGHT BUMPER | CL00109 |
| 16 | DROP AIR | CL00109 |
| 17 | TOWER DIVERTER | CL00109 |
| 18 | NOT USED | ---------- |
| 19 | LEFT RAMP | CL00109 |
| 20 | LEFT RAMP FLASHER (PLAYFIELD) | LP00101 |
| 20 | BACKBOX FLASHER 1 | LP00103 |
| 21 | DROP SHOW FLASH (PLAYFIELD) | LP00101 |
| 21 | NOT USED | ---------- |
| 22 | RIGHT, LEFT, STUNT FLASH (PLAYFIELD) | LP00101 |
| 22 | TOWER FLASHER | LP00101 |
| 22 | BACKBOX FLASHER 3 | LP00103 |
| 23 | RIGHT STAND FLASH (PLAYFIELD) | LP00101 |
| 23 | BACKBOX FLASHER 4 | LP00103 |
| 24 | RIGHT RAMP FLASH (PLAYFIELD) | LP00101 |
| 24 | BACKBOX 5 AND 6 | LP00103 |
| 25 | RIGHT DROP FLASH (PLAYFIELD) | LP00101 |
| 25 | BACKBOX FLASHER 7 | LP00103 |
| 26 | RIGHT REAR FLASH (PLAYFIELD) | LP00101 |
| 26 | BACKBOX FLASHER 8 | LP00103 |
| 27 | LEFT BACK FLASH | LP00101 |
| 28 | LEFT STAND FLASH (PLAYFIELD) | LP00101 |
| 28 | BACKBOX FLASHER 9 AND 10 | LP00103 |
| 29 | BACK KICKER | CL00109 |
| 30 | CENTER LOCK | CL00109 |
| 31 | RIGHT DIVERTER | CL00109 |
| 32 | RIGHT LOCK | CL00109 |

`solenoid-locations.webp` is the page's drawing P4E03 with its numbered discs: on the playfield 1, 2, 4-17, 19-26, two 27s and
28-32, around it, in the backbox, 2, 3, 4, 7, 10, 12, 20, 23, 25, 28 and 35. The drawing prints its numbers without leaders.

- The table names S12 `NEAR RIGHT SAUCER`; the ROM has `NEAR RIGHT SAVE`, and the coil works the gate of the right outlane, where disc 12 stands.
- It lists one bulb for S27 (`LEFT BACK FLASH`); the drawing prints two discs 27 at the back panel, and the back panel's own parts list has two lamps (`assemblies.md`).
- It gives S22 a second playfield bulb, `TOWER FLASHER`; see `assemblies.md`.
