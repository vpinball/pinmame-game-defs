# Lethal Weapon 3 (Data East 1992) - Coil drivers and the Left/Right relay

Transcribed by hand from a 400 dpi render of printed page 28 and 29 (PDF 32 and 33). The contributor-supplied manual has no text layer at all (93 pages, 0 characters), so nothing here came from `pdftotext`.

## Drives 1-8, switched between a left and a right set by the relay (Special Coil Wiring Diagram, PDF 33)

Each row is one block of the diagram. The CPU Board's CN-11 pin runs over the drive wire to PPB Board J1, where a diode feeds the left branch (J2) and a diode with a resistor the right branch (J9). The left coil's other lead is `BRN` from PPB J6-3, `+ 32VL`. The right lamps' other lead is `ORN` from PPB J6-4/5, `+32VR`. Lamps are drawn `NO. 89`.

| Drive | Transistor | CN-11 pin, wire, J1 pin | Left: J2 pin, wire | Left device, coil type | Right: J9 pin, wire | Right lamps |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Q46 | 1, GRY-BRN, 1 | 9, VIO-BRN | OUTHOLE 23-840 | 5, BLK-BRN | (2) PLFD (2) INSERT; (4) NO. 89 |
| 2 | Q45 | 3, GRY-RED, 2 | 8, VIO-RED | TROUGH EJECT 23-840 | 6, BLK-RED | (3) BACK PANEL (1) PLFD; (4) NO. 89 |
| 3 | Q44 | 4, GRY-ORN, 3 | 7, WHT-ORN; the line ends open | NO COIL THIS LOCATION (printed beside a `YEL-VIO` stub from PPB J7-8/9, `+ 50VR`) | 7, BLK-ORN | (3) PLFD (1) INSERT; (4) NO. 89 |
| 4 | Q43 | 5, GRY-YEL, 4 | 6, VIO-YEL | LEFT EJECT 23-840 | 8, BLK-YEL | (3) PLFD; (3) NO. 89 |
| 5 | Q42 | 6, GRY-GRN, 5 | 5, VIO-GRN | RIGHT EJECT 23-840 | 9, BLK-GRN | (2) PLFD (2) INSERT; (4) NO. 89 |
| 6 | Q41 | 7, GRY-BLU, 6 | 4, VIO-BLU | LEFT 3 BANK 23-800 | 10, BLK-BLU | (3) PLFD; (3) NO. 89 |
| 7 | Q40 | 8, GRY-VIO, 7 | 2, VIO-BLK | RIGHT 3 BANK 23-800 | 11, BLK-VIO | (2) PLFD (2) INSERT; (4) NO. 89 |
| 8 | Q39 | 9, GRY-BLK, 8 | 1, WHT-GRY, to PPB Q5 TIP 36C (pins 1 and 2), then VIO-GRY | 50V KNOCKER 23-800; other lead YEL-VIO from PPB J7-8/9, `+ 50VL` | 12, BLK-GRY | (3) PLFD (1) INSERT; (4) NO. 89 |

## Drives 9-16, direct on CN-12 (same diagram)

| Drive | Transistor | CN-12 pin, wire | Path and device |
| --- | --- | --- | --- |
| 9 | Q30 | 1, BRN-BLK | PPB J1-9, R9, J9-13, BRN-BLK; (4) IWSC BUILDING, (4) NO. 89; other lead ORG |
| 10 | Q29 | 2, BLK-RED | PPB J6-8, L/R COIL RELAY, J6-7; RED-WHT to P.S. CN3-5, + 32V |
| 11 | Q28 | 4, BRN-ORN | P.S. CN7-1/3; K-1, GENERAL ILLUM. RELAY |
| 12 | Q27 | 5, BRN-YEL | PPB Q4 (pins 3 and 4), BRN-YEL; BALL LAUNCH 23-800; VIO-YEL to PPB pin 3, + 50V |
| 13 | Q26 | 6, BRN-GRN | the line ends open; NO COIL AT THIS LOCATION |
| 14 | Q25 | 7, BRN-BLU | MARS LIGHT; GRY; FUSE 1 AMP S.B.; BLU; PSCN 4, pins 6/7 |
| 15 | Q24 | 8, WHT-VIO | PPB J8-9, Q2, J8-10, BRN-VIO; VUK 23-800; VIO-YEL to PPB pin 3, + 50V |
| 16 | Q23 | 9, BRN-GRY | PPB J1-15, R-14, J9-3, BRN-GRY; (4) PLFD lamps; other lead ORG |

The ORG lead of drives 9 and 16 is one line to PPB J6-4/5, + 32V, and P.S. CN3-5.

## Drives 17-22, the CPU Controlled Auxiliary Solenoids

| Drive | Description | Control | Power | Transistor | Coil type |
| --- | --- | --- | --- | --- | --- |
| 17 | Left Turbo Bumper | BLU-BRN CPU CN19-7 | RED PS CN3-6 | Q11 | 23-800 |
| 18 | Center Turbo Bumper | BLU-RED CPU CN19-4 | RED PS CN3-6 | Q9 | 23-800 |
| 19 | Right Turbo Bumper | BLU-ORN CPU CN19-3 | RED PS CN3-6 | Q8 | 23-800 |
| 20 | Left Slingshot | BLU-YEL CPU CN19-6 | RED PS CN3-6 | Q10 | 23-800 |
| 21 | Right Slingshot | BLU-GRN CPU CN19-8 | RED PS CN3-6 | Q12 | 23-800 |
| 22 | Kickback | BLU-BLK CPU CN19-9 | RED PS CN3-6 | Q13 | 23-800 |

## Flipper Solenoids (printed as its own unnumbered table)

| Flipper | Assembly | Control | Flipper PCB | Power | Coil type |
| --- | --- | --- | --- | --- | --- |
| Left | 090-5030-00 | ORN-GRY CPU CN19-2 | BLU-GRY CN1-9 | GRY-YEL CN2-1,2 | 23-1100 |
| Right | 090-5030-00 | ORN-VIO CPU CN19-1 | BLU-VIO CN1-1 | BLK-WHT CN1-1 | 23-1100 |

There is no upper flipper of either hand on this table.

## Coil and flash location drawing

The committed crop `coil-flash-location.webp` holds the complete printed-page-28 playfield drawing. Its numbered callouts cover coils 15-22. The left-series callouts are `1L`, `2L`, `3L`, `4L`, `5L`, `6L` and `7L`; there is no `8L`, and none for the ball launch coil, drive 12. `6L` stands on the center three-bank and `7L` on the right three-bank. `3L` stands in the lower-right shooter housing, where the launch coil sits. The right-series callouts run from `1R` to `8R`, one callout for each lamp or lamp pair; `6R` is printed three times. The drawing marks features, not winding centers or single sockets.

## Reconciliation, which is NOT part of the printed transcription

- **Drive 3, left.** The diagram draws no coil on it, and the ROM's Cycling Coils test names it `COIL: NOT USED`. The drawing's `3L` stands on the launch coil, whose own number 12 the drawing lacks. It is therefore a wrong number for the launch coil, not a second device.
- **Drives 13 and 14.** Drive 13's line ends open. The MARS LIGHT hangs on drive 14's BRN-BLU line alone. The ROM names 13 `COIL: NOT USED` and 14 `LIGHT: MARS`, and the retained script binds `SolCallback(14) = "SolRotateBeacons"`. An earlier version of this file said that both drives touch the light's node; the diagram does not show that.
- **Drive 16.** The diagram prints `(4) PLFD`. The ROM prints `1-INSERT 3-PLFD`, and three sockets are found on the playfield (`owner-photographs.md`).
