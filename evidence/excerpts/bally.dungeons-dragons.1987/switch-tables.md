# Dungeons & Dragons - switch identification table and switch wiring

Operating manual 0H06-00300-0100, PDF page 16 (printed 1-10), SWITCH ASSEMBLY IDENTIFICATION TABLE. Preliminary manual PDF page 44 (printed 2-3), PLAYFIELD DIAGRAM M051-00H06-A005 sheet 2 of 3, REV A, 10/5/87.

Each row below joins the table's SELF TEST # with the matrix cell at the same place: number = strobe x 8 + return + 1. The capacitor column says which contacts sheet 2 draws with a parallel capacitor.

| Self test # | Sequence (page 1-10) | Name on sheet 2 | Strobe | Return | Capacitor |
|---:|---|---|---|---|---|
| 1 | DUST 1 LEFT (TARGET) | DUST 1 (LEFT) | ST-0 | I0 | yes |
| 2 | DUST 2 (TARGET) | DUST 2 | ST-0 | I1 | yes |
| 3 | DUST 3 (TARGET) | DUST 3 | ST-0 | I2 | yes |
| 4 | DUST 4 RIGHT (TARGET) | DUST 4 (RIGHT) | ST-0 | I3 | yes |
| 5 | CABINET LEFT | *LEFT CABINET | ST-0 | I4 | no |
| 6 | CREDIT (CABINET) | *CREDIT | ST-0 | I5 | no |
| 7 | CABINET RIGHT | *RIGHT CABINET | ST-0 | I6 | no |
| 8 | OUTHOLE | OUTHOLE | ST-0 | I7 | no |
| 9 | COINS RIGHT (DOOR) | *COINS RIGHT | ST-1 | I0 | no |
| 10 | COINS LEFT (DOOR) | *COINS LEFT | ST-1 | I1 | no |
| 11 | COINS MIDDLE (DOOR) | *COINS MIDDLE | ST-1 | I2 | no |
| 12 | LEFT RETURN LANE | RETURN LEFT | ST-1 | I3 | yes |
| 13 | RIGHT RETURN LANE | RETURN RIGHT | ST-1 | I4 | yes |
| 14 | SLAM (DOOR) | *SLAM | ST-1 | I5 | no |
| 15 | TILT (CABINET) | *TILT | ST-1 | I6 | no |
| 16 | REBOUND | REBOUND | ST-1 | I7 | no |
| 17 | TOP BUMPER | TOP BUMPER | ST-2 | I0 | no |
| 18 | LEFT BUMPER | LEFT BUMPER | ST-2 | I1 | no |
| 19 | RIGHT BUMPER | RIGHT BUMPER | ST-2 | I2 | no |
| 20 | BOTTOM BUMPER | BOTTOM BUMPER | ST-2 | I3 | no |
| 21 | LEFT SLINGSHOT (X2) | LEFT SLINGSHOT | ST-2 | I4 | no |
| 22 | RIGHT SLINGSHOT (X2) | RIGHT SLINGSHOT | ST-2 | I5 | no |
| 23 | DRAGON LAIR LEFT | DRAGON LAIR (LEFT) | ST-2 | I6 | no |
| 24 | DRAGON LAIR RIGHT | DRAGON LAIR (RIGHT) | ST-2 | I7 | no |
| 25 | SHIELD 1 LEFT (TARGET) | SHIELD 1 (LEFT) | ST-3 | I0 | yes |
| 26 | SHIELD 2 MIDDLE (TARGET) | SHIELD 2 (MIDDLE) | ST-3 | I1 | yes |
| 27 | SHIELD 3 RIGHT (TARGET) | SHIELD 3 (RIGHT) | ST-3 | I2 | yes |
| 28 | SWORD 1 LEFT (TARGET) | SWORD 1 (LEFT) | ST-3 | I3 | yes |
| 29 | SWORD 2 MIDDLE (TARGET) | SWORD 2 (MIDDLE) | ST-3 | I4 | yes |
| 30 | SWORD 3 RIGHT (TARGET) | SWORD 3 (RIGHT) | ST-3 | I5 | yes |
| 31 | TELEPORT LEFT EMPTY | LEFT HIDE A BALL UP | ST-3 | I6 | no |
| 32 | TELEPORT LEFT LOADED | LEFT HIDE A BALL LOADED | ST-3 | I7 | no |
| 33 | DROP TARGET BOTTOM | DROP TARGET BOTTOM | ST-4 | I0 | no |
| 34 | DROP TARGET MIDDLE | DROP TARGET MIDDLE | ST-4 | I1 | no |
| 35 | DROP TARGET TOP | DROP TARGET TOP | ST-4 | I2 | no |
| 36 | SKILL 1 BOTTOM | SKILL SW BOTTOM | ST-4 | I3 | yes |
| 37 | SKILL 2 MIDDLE | SKILL SW MIDDLE | ST-4 | I4 | yes |
| 38 | SKILL 3 TOP | SKILL SW TOP | ST-4 | I5 | yes |
| 39 | TELEPORT RIGHT EMPTY | RIGHT HIDE A BALL UP | ST-4 | I6 | no |
| 40 | TELEPORT RIGHT LOADED | RIGHT HIDE A BALL LOADED | ST-4 | I7 | no |
| 41 | LEFT RETURN LANE | LEFT BOTTOM GATE | ST-5 | I0 | no |
| 42 | LEVEL SWITCH | LEVEL SWITCH | ST-5 | I1 | no |
| 43 | MILLION SWITCH | MILLION SWITCH | ST-5 | I2 | yes |
| 44 | RESTORE WEAPONS | RESTORE WEAPONS | ST-5 | I3 | no |
| 45 | NOT USED | (contact and diode drawn, no name) | ST-5 | I4 | no |
| 46 | OUTHOLE 1 LEFT | TROUGH 1 (LEFT) | ST-5 | I5 | no |
| 47 | OUTHOLE 2 MIDDLE | TROUGH 2 (MIDDLE) | ST-5 | I6 | no |
| 48 | OUTHOLE 3 RIGHT | TROUGH 3 (RIGHT) | ST-5 | I7 | no |

Every contact is drawn normally open, with one diode in series.

## Matrix lines on sheet 2

| Line | Connection | Wire |
|---|---|---|
| ST-0 | CJ4-15 | 51 |
| ST-1 | CJ4-14 | 52 |
| ST-2 | CJ4-13 | 53 |
| ST-3 | CJ4-12 | 54 |
| ST-4 | CJ4-11 | 56 |
| ST-5 | CJ4-1 | 511 |
| I0 | CJ4-10 | 10 |
| I1 | CJ4-9 | 20 |
| I2 | CJ4-8 | 30 |
| I3 | CJ4-7 | 40 |
| I4 | CJ4-6 | 50 |
| I5 | CJ4-4 | 60 |
| I6 | CJ4-3 | 70 |
| I7 | CJ4-2 | 80 |

Sheet 2 notes: "NOTE 1. ALL SWITCH DIODES ARE 1N4148", "NOTE 2. * INDICATES NOT USED ON PLAYFIELD. DRAWING ONLY TO SHOW RESPECTIVE CABINET SWITCH POSITION IN SWITCH MATRIX.", "NOTE 3. ALL CAPACITORS ARE .05MF,25V".

OPTIC BALL SENSOR BD. on the same sheet: A084-91895-B000 4 POS EMITTER PCB (1 GND BLK to J5 pin 3, 2 key, 3 N/U, 4 5V RED to J5 pin 1) and A084-91894-B000 4POS. DETECTOR PCB (1 STROBE WHT-VIO to J4 pin 1, 2 N/U, 3 TROUGH 1 (LEFT) BRN to J4 pin 4, 4 key, 5 TROUGH 2 (MIDDLE) ORN to J4 pin 3, 6 TROUGH 3 (RIGHT) BLK to J4 pin 2).

Page 1-10 notes: "*NOTE: SEQUENCE NUMBERS SHOWN HERE ARE USED AS AN AID IN LOCATING FACULTY SOLENOID OR SWITCH ON FIGURE IIa." and "*NOTE: BALL EJECT VECTOR SHOWN FOR EACH TELEPORT DROP TARGET ASSEMBLY. BALL WILL EXIT AS INDICATED ON FIGURE IIa."

## Cabinet

Preliminary manual PDF page 42 (printed 2-1), CABINET DIAGRAM M051-00H06-A003, REV A.

| Switch | Drive line, connection, wire | Return line, connection, wire |
|---|---|---|
| SLAM SW. | ST1 CJ3-14 14 | I5 CJ3-5 30 |
| MIDDLE COIN (EUROPE ONLY) | ST1 CJ3-14 14 | I2 CJ3-8 20 |
| LEFT COIN | ST1 CJ3-14 14 | I1 CJ3-9 65 |
| RIGHT COIN | ST1 CJ3-14 14 | I0 CJ3-10 15 |
| CREDIT | ST0 CJ3-15 13 | I5 CJ3-5 30 |
| LOWER LEFT BUTTON BALL SAVER | ST0 CJ3-15 13 | I4 CJ3-6 97 |
| LOWER RIGHT BUTTON BALL SAVER | ST0 CJ3-15 13 | I6 CJ3-4 27 |
| TILT PLUMB BOB | ST1 CJ3-14 14 | I6 CJ3-4 27 |
| TEST SW | CJ3-1 10 | TEST SW RETURN PJ2-5 70 |
| FLIPPER UPPER LEFT BUTTON | CJ7-7 20 | PJ2-5 70 |
| FLIPPER UPPER RIGHT BUTTON | CJ7-8 10 | PJ2-5 70 |

The flipper buttons carry a .01UF 500V capacitor each. KEY BOARD (coin-door keypad), four by four on the same lines:

| Return | ST 0 CJ3-15 13 | ST 1 CJ3-14 14 | ST 2 CJ3-13 74 | ST 3 CJ3-12 35 |
|---|---|---|---|---|
| I0 CJ3-10 15 | ENTER | 3 | 6 | 9 |
| I1 CJ3-9 65 | 0 | 2 | 5 | 8 |
| I2 CJ3-8 20 | KBD/CLR | 1 | 4 | 7 |
| I3 CJ3-7 21 | GAME | A | B | C |
