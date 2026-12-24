# Eight Ball Deluxe - playfield wiring, sheet W-1192-28c

Transcribed from `Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf`, PDF page 42 (sheet dated 1-23-81, #1220). Numbers in the wire columns are the sheet's colour codes.

## Switch matrix

"(C)" marks a contact with a .05 MFD capacitor drawn across it, "(no name)" a contact drawn without a printed function. Each contact has a series diode (1N4148).

| Return | Wire | Pin | ST0 A4J2-1 wire 51 | ST1 A4J2-2 wire 70 | ST2 A4J2-3 wire 93 | ST3 A4J2-4 wire 53 | ST4 A4J2-5 wire 31 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I0 | 54 | A4J2-8 | 2X IN LINE DROP TARGET | (no name) | 1,9 DROP TARGET | "D" TARGET (C) | SINGLE DROP TARGET |
| I1 | 63 | A4J2-9 | 3X IN LINE DROP TARGET | (no name) | 2,10 DROP TARGET | "E" FIRST TARGET (C) | SAUCER |
| I2 | 57 | A4J2-10 | 4X IN LINE DROP TARGET | (no name) | 3,11 DROP TARGET | "L" TARGET (C) | ROLLOVER BUTTON (C) |
| I3 | 78 | A4J2-11 | 5X IN LINE DROP TARGET | "A" ROLLOVER LANE | 4,12 DROP TARGET | "U" TARGET (C) | RIGHT SLINGSHOT |
| I4 | 60 | A4J2-12 | IN LINE BACK TARGET (C) | "B" ROLLOVER LANE | 5,13 DROP TARGET | "X" TARGET (C) | LEFT SLINGSHOT |
| I5 | 56 | A4J2-13 | (no name) | "C" ROLLOVER LANE | 6,14 DROP TARGET | "E" 2ND TARGET (C) | LEFT THUMPER BUMPER (C) |
| I6 | 65 | A4J2-14 | TILT | "D" ROLLOVER LANE | 7,15 DROP TARGET | RIGHT OUTLANE | RIGHT THUMPER BUMPER (C) |
| I7 | 52 | A4J2-15 | OUTHOLE | (no name) | 30 POINT REBOUND (2) | LEFT OUTLANE | BOTTOM THUMPER BUMPER (C) |

## Coils

+43 VDC enters on wire 60 at A2J1-7. The three flippers hang on it directly; everything else is behind a 1A S.B. fuse on wire 30.

| Wire | Pin | Coil | Supply |
| --- | --- | --- | --- |
| 70 | A3J1-9 | RIGHT FLIPPER | 60 |
| 40 | A3J1-8 | LEFT FLIPPER | 60 |
| 85 (boxed) | A3J1-8 through an N.O. contact labelled LEFT FLIPPER | UPPER LEFT FLIPPER | 60 |
| 95 | A3J1-5 | SINGLE DROP TARGET RESET | 30 |
| 85 | A3J5-10 | 7 DROP TARGET RESET | 91 (boxed), from the SOLENOID EXPANDR RELAY |
| 85 | A3J5-10 | SAUCER | 67 (boxed), from the SOLENOID EXPANDR RELAY |
| 78 | A3J5-11 | 2,10 DROP TARGET | 91 |
| 78 | A3J5-11 | 4 DROP TARGET RESET | 67 |
| 80 | A3J5-12 | 1,9 DROP TARGET | 91 |
| 80 | A3J5-12 | OUTHOLE KICKER | 67 |
| 71 | A3J5-9 | 3,11 DROP TARGET | 30 |
| 74 | A3J5-15 | 4,12 DROP TARGET | 30 |
| 67 | A3J5-13 | 5,13 DROP TARGET | 30 |
| 83 | A3J5-14 | 6,14 DROP TARGET | 30 |
| 18 | A3J5-8 | 7,15 DROP TARGET | 30 |
| 71 | A3J2-10 | LEFT THUMPER BUMPER | 30 |
| 91 | A3J2-11 | LEFT SLINGSHOT | 30 |
| 81 | A3J2-12 | RIGHT SLINGSHOT | 30 |
| 78 | A3J2-9 | RIGHT THUMPER BUMPER | 30 |
| 74 | A3J2-4 | BOTTOM THUMPER BUMPER | 30 |

Each flipper coil has two windings with an N.C. contact across one of them. The expander relay's contact is drawn touching the line to 67; the expander's own sheet draws the rest contact on J1-7, the 91 bus, and the self test agrees with that sheet.

SOLENOID EXPANDER A15, J1: 1 SW. ILL. BUSS (wire 20, boxed); 2 SCR ANODE LAMP DRIVER (20); 3 GND (80); 4 N/U; 5 67 SOL. BUSS (67); 6 KEY; 7 91 SOL. BUSS (91); 8 N/U; 9 43VDC SOL. BUSS (30); 10 N/U. A lamp "SOLENOID EXPANDER LITE" is drawn between the wire at pin 2 and the feature lamp bus.

## Lamps

All lamps share the FEATURE LAMP BUS, wire 20, A2J1-5, 5.4 VDC. In the sheet's order:

| Wire | Pin | Lamp |
| --- | --- | --- |
| 58 | A5J1-18 | 1 RACK |
| 60 | A5J1-19 | 5 RACK |
| 57 | A5J1-17 | 9 RACK |
| 12 | A5J1-23 | 13 RACK |
| 67 | A5J1-14 | 1 TARGET |
| 13 | A5J1-15 | 5 TARGET |
| 15 | A5J1-16 | 9 TARGET |
| 78 | A5J1-28 | 13 TARGET |
| 50 | A5J1-24 | "A" LANE |
| 75 | A5J1-25 | "A" LANE ARROW |
| 91 | A5J1-26 | N/U |
| 53 | A5J1-27 | 2X BONUS |
| 41 | A5J1-1 | 2 RACK |
| 43 | A5J1-9 | 6 RACK |
| 51 | A5J1-8 | 10 RACK |
| 45 | A5J1-3 | 14 RACK |
| 52 | A5J1-2 | 2 TARGET |
| 23 | A5J1-10 | 6 TARGET |
| 34 | A5J1-7 | 10 TARGET |
| 25 | A5J1-6 | 14 TARGET |
| 48 | A5J1-5 | "B" LANE |
| 65 | A5J1-11 | "B" LANE ARROW |
| 35 | A5J1-4 | N/U |
| 61 | A5J1-12 | 3X BONUS |
| 30 | A5J1-13 | 15 TARGET |
| 43 | A5J3-26 | 3 RACK |
| 36 | A5J3-25 | 7 RACK |
| 67 | A5J3-19 | 11 RACK |
| 13 | A5J3-17 | 15 RACK |
| 25 | A5J3-16 | 3 TARGET |
| 98 | A5J3-23 | 7 TARGET |
| 40 | A5J3-27 | 11 TARGET |
| 64 | A5J3-21 | "C" LANE |
| 78 | A5J3-20 | RIGHT OUTLANE |
| 23 | A5J3-22 | SAME PLAYER SHOOT AGAIN |
| 72 | A5J3-24 | 4X BONUS |
| 10 | A5J3-1 | 4 RACK |
| 21 | A5J3-12 | 8 RACK |
| 53 | A5J3-15 | 12 RACK |
| 20 | A5J3-11 | TO AUXILIARY EXPANDR J1-3 |
| 15 | A5J3-9 | 4 TARGET |
| 35 | A5J3-13 | CREDIT INDICATOR |
| 14 | A5J3-4 | 12 TARGET |
| 95 | A5J3-2 | N/U |
| 91 | A5J3-10 | "D" LANE |
| 56 | A5J3-18 | LEFT OUTLANE |
| 81 | A5J3-3 | 8 SAUCER |
| 84 | A5J3-14 | 4X BONUS |
| 20 | A5J2-2 | 50X DELUXE |
| 60 | A5J2-1 | SPECIAL DELUXE |
| 45 | A9J2-6 | LEFT THUMPER BUMPER |
| 43 | A9J2-17 | "E" 2ND |
| 54 | A9J2-9 | "X" |
| 72 | A9J3-18 | "U" |
| 70 | A9J3-11 | "L" |
| 57 | A9J2-18 | "E" FIRST |
| 80 | A9J2-10 | "D" |
| 53 | A9J3-9 | 60K SAUCER |
| 52 | A9J2-15 | 40K SAUCER |
| 51 | A9J2-8 | 20K SAUCER |
| 21 | A9J3-12 | SPECIAL IN LINE |
| 20 | A9J3-3 | 50K IN LINE |
| 14 | A9J3-15 | EXTRA BALL LEFT LANE |
| 13 | A9J3-8 | 50K LEFT LANE |
| 56 | A9J3-16 | SPECIAL SAUCER |
| 18 | A9J2-11 | SPECIAL LEFT LANE |
| 15 | A9J2-4 | 70K LEFT LANE |
| 12 | A9J2-14 | 30K LEFT LANE |
| 10 | A9J2-7 | 10K LEFT LANE |
| 40 | A9J2-13 | RIGHT THUMPER BUMPER |
| 82 | A9J3-7 | BOTTOM THUMPER BUMPER |
| 60 | A9J2-5 | 56K BONUS |
| 62 | A9J2-12 | 112K BONUS |
| 95 | A9J3-4 | SPECIAL BONUS |
| 25 | A9J3-10 | #1 LEFT & RIGHT LANE STROBE (BOTTOM) |
| 83 | A9J3-17 | #2 LEFT & RIGHT LANE STROBE |
| 27 | A9J3-14 | #3 LEFT & RIGHT LANE STROBE |
| 96 | A9J3-13 | #4 LEFT & RIGHT LANE STROBE (TOP) |

The strobe rows, like every other row, draw one lamp symbol each.

## General illumination

GEN. ILLUM. (23), 5.9 VAC: wires 10 and 70 at A2J1-4 and A2J1-1, return 40 and 50 at A2J1-6 and A2J1-3.

## Notes

N/U - NOT USED ON PLAYFIELD. COIL DIODES ARE 1N4004. SWITCH DIODES ARE 1N4148. ALL CAPACITORS ARE .05 MFD. GERMANY ONLY - CAPACITOR .01 MFD. @ 500V.
