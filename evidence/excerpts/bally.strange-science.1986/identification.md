# Strange Science solenoid and switch identification

Source: operating manual PDF page 16, printed 1-10, Figure II a and its two tables.

## Solenoid identification table

| self test # | solenoid identification |
| --- | --- |
| 1 | NOT USED |
| 2 | THUMPER BUMPER MIDDLE |
| 3 | THUMPER BUMPER LEFT |
| 4 | THUMPER BUMPER RIGHT |
| 5 | LEFT SLINGSHOT |
| 6 | RIGHT SLINGSHOT |
| 7 | LEFT BALL SAVE |
| 8 | NOT USED |
| 9 | RIGHT SAUCER |
| 10 | OPEN ATOM SMASHER (LOWER-BALL STOP) |
| 11 | CLOSE ATOM SMASHER (RAISE-BALL STOP) |
| 12 | OUT KICKER |
| 13 | RESERVED FOR GERMAN USE |
| 14 | OUTHOLE |
| 15 | KNOCKER |
| 16 | NOT USED |
| 17 | NEON |
| 18 | BACKBOX LIGHT |
| 19 | FLIPPER (BACKBOX) |

The ROM's solenoid test fires the public address of the same number, except 17 (neon) at public 18 and 18 (backbox light) at public 20. See [coils](coils.md).

## Switch assembly identification table

| self test # | description | shown by the ROM |
| --- | --- | --- |
| 1 | RIGHT OUTLANE | RIGHT OUTLANE |
| 2 | LEFT OUTLANE | LEFT OUTLANE |
| 3 | EXIT ANTI-GRAVITY | EXIT ANTI GR |
| 4 | ENTER ANTI-GRAVITY | ENTER ANTI GR |
| 5 | BUTTON LEFT | LEFT BUTTON |
| 6 | CREDIT | CREDIT BUTTON |
| 7 | BUTTON RIGHT | RIGHT BUTTON |
| 8 | OUTHOLE | OUTHOLE |
| 9 | COINS RIGHT | RIGHT COINS |
| 10 | COINS LEFT | LEFT COINS |
| 11 | COINS MIDDLE | MIDDLE COINS |
| 12 | LEFT BUBBLE LANE | LEFT BUBBLE |
| 13 | RIGHT BUBBLE LANE | RIGHT BUBBLE |
| 14 | SLAM | SLAM |
| 15 | TILT | TILT |
| 16 | NOT USED | NOT USED |
| 17 | SCIENCE TARGET TOP | SCIENCE TGT TOP |
| 18 | SCIENCE TARGET MIDDLE | SCIENCE TGT MDL |
| 19 | SCIENCE TARGET BOTTOM | SCIENCE TGT BTM |
| 20 | STRANGE TARGET TOP | STRANGE TGT TOP |
| 21 | STRANGE TARGET MIDDLE | STRANGE TGT MDL |
| 22 | STRANGE TARGET BOTTOM | STRANGE TGT BTM |
| 23 | NOT USED | NOT USED |
| 24 | NOT USED | NOT USED |
| 25 | RETURN LANES | RETURN LANES |
| 26 | THUMPER BUMPER MIDDLE | MIDDLE BUMPER |
| 27 | THUMPER BUMPER LEFT | LEFT BUMPER |
| 28 | THUMPER BUMPER RIGHT | RIGHT BUMPER |
| 29 | SLINGSHOT LEFT | LEFT 5LING |
| 30 | SLINGSHOT RIGHT | RIGHT SLING |
| 31 | NOT USED | NOT USED |
| 32 | SAUCER RIGHT | RIGHT SAUCER |
| 33 | OUT BALL LEFT-5 | OUT BAL LEFT 5 |
| 34 | OUT BALL 4 | OUT BALL 4 |
| 35 | OUT BALL 3 | OUT BALL 3 |
| 36 | OUT BALL 2 | OUT BALL 2 |
| 37 | OUT BALL RIGHT-1 | OUT BAL RIGHT 1 |
| 38 | (LOWER) LAB 'L' | LOWER LAB L |
| 39 | (LOWER) LAB 'A' | LOWER LAB A |
| 40 | (LOWER) LAB 'B' | LOWER LAB B |
| 41 | BRAIN ROLLOVER LEFT | BRAIN LEFT |
| 42 | BRAIN ROLLOVER RIGHT | BRAIN RIGHT |
| 43 | UNLOAD BALL LANE | UNLOAD BALL |
| 44 | LOAD BALL LANE | LOAD BALL |
| 45 | REBOUND | RE BOUNDER |
| 46 | (UPPER) LAB 'L' | UPPER LAB L |
| 47 | (UPPER) LAB 'A' | UPPER LAB A |
| 48 | (UPPER) LAB 'B' | UPPER LAB B |

"*NOTE: SEQUENCE NUMBERS SHOWN HERE ARE USED AS AN AID IN LOCATING FAULTY SOLENOID OR SWITCH USING DRAWING SHOWN. VECTOR SHOWING FOR EJECT SAUCER BALL. SHOULD EXIT AS SHOWN." The arrow goes from the saucer to the rear end of the left slingshot.

## Figure II a

Circles are switches, squares are solenoids. The numbers stand beside their parts. Squares on the playfield: 2, 3 and 4 in the bumpers, 5 and 6 at the slingshots, 7 at the kicker post of the left outlane, 9 in the saucer, 10 and 11 beside the front lane of the atom smasher, 14 at the right end of the trough, 15 at the front left corner. Squares in the margins: 16 to 19 at the rear, 1, 8 and 16 at the front as not used.

The figure has no square 12. Its 14 stands where the out kicker 12 throws the balls into the shooter lane. The outhole coil 14 is at the other side: the parts manual's photographs and the ROM runs show it. Circle 8, the outhole switch, stands at the middle of the front.
