# Power Play self-test identification tables

Source: manual PDF page 22 (printed 17), headed "GAME #1120-E POWER PLAY". Both tables are transcribed whole. The numbers 12 to 15 and 31 are absent from the switch table. The public columns are not printed. A switch's public address is its self-test number, which the ROM's switch test shows; the public coil numbers were read from the ROM's solenoid test.

## SOLENOID IDENTIFICATION TABLE

| Self Test # | SOLENOID IDENTIFICATION | public (derived) |
| --- | --- | --- |
| 01 | OUTHOLE KICKER | 7 |
| 02 | KNOCKER | 6 |
| 03 | TOPHOLE SAUCER | 8 |
| 04 | POST DOWN | 1 |
| 05 | CHIME 10 | 2 |
| 06 | CHIME 100 | 3 |
| 07 | CHIME 1000 | 4 |
| 08 | CHIME, EXTRA | 5 |
| 09 | LEFT THUMPER BUMPER | 9 |
| 10 | RIGHT THUMPER BUMPER | 10 |
| 11 | BOTTOM THUMPER BUMPER | 11 |
| 12 | LEFT DROP TARGET | 13 |
| 13 | RIGHT DROP TARGET | 15 |
| 14 | LEFT SLINGSHOT | 12 |
| 15 | RIGHT SLINGSHOT | 14 |
| 16 | POST UP | 17 |
| 17 | COIN LOCKOUT DOOR | 18 |
| 18 | K1 RELAY (FLIPPER ENABLE) | 19 |

## SWITCH ASSEMBLY SELF-TEST DISPLAY NUMBERS

| Self Test # | SWITCH DESCRIPTION |
| --- | --- |
| 01 | L & R FLIPPER FEEDER LANES |
| 02 | 50 POINT REBOUND |
| 03 | 10 PT. DROP TAR. REB. (2) |
| 04 | RT. R.O. BUTTON LANE (BOT) |
| 05 | LFT. R.O. BUTTON LANE (BOT) |
| 06 | CREDIT BUTTON |
| 07 | TILT (3) |
| 08 | OUTHOLE |
| 09 | COIN III (RIGHT) |
| 10 | COIN I (LEFT) |
| 11 | COIN II (MIDDLE, IF USED) |
| 16 | SLAM (2) |
| 17 | RT. DROP TAR. D (BOTTOM) |
| 18 | RT. DROP TAR. C |
| 19 | RT. DROP TAR. B |
| 20 | RT. DROP TAR. A (TOP) |
| 21 | LEFT DROP TAR. D (BOTTOM) |
| 22 | LEFT DROP TAR. C |
| 23 | LEFT DROP TAR. B |
| 24 | LEFT DROP TAR. A (TOP) |
| 25 | DOWN POST R.O. BUTTON (2) |
| 26 | CENTER ROLLOVER BUTTON |
| 27 | RIGHT OUTLANE |
| 28 | LEFT OUTLANE |
| 29 | RIGHT R.O. BUTTON LANE (TOP) |
| 30 | LEFT R.O. BUTTON LANE (TOP) |
| 32 | TOP HOLE SAUCER |
| 33 | TOP R.O. BUTTON & CENTER TAR. |
| 34 | RIGHT R.O. BUTTON LANE (CENTER) |
| 35 | LEFT R.O. BUTTON LANE (CENTER) |
| 36 | RIGHT SLINGSHOT |
| 37 | LEFT SLINGSHOT |
| 38 | BOTTOM THUMPER BUMPER |
| 39 | RIGHT THUMPER BUMPER |
| 40 | LEFT THUMPER BUMPER |

## Location drawing, PDF page 23 (printed 18)

The drawing prints 32 at the top rollover button and at the center target, and 33 at the top saucer. That exchanges the two numbers of the table above. The matrix sheet agrees with the table ([switch matrix](switch-matrix.md)), and in the ROM's runs 32 fires the saucer's coil and 33 raises the post. The German manual prints the exchanged numbers in its table too.

Its notes place the switches 07 and 16 in the cabinet, 06, 09, 10, 11 and 16 on the door, the solenoids 05 to 08 in the cabinet, 17 on the door, and 02 and 18 in the back box.
