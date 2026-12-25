# Class of 1812 (Premier Technology, Game #730): factory pages photographed by owners

No complete instruction manual has been found. Owners posted photographs of single pages on Pinside; the files are retained in
`review-artifacts/gottlieb.class-of-1812.1991/pinside-photographs-2026-12-25/files/`. Everything legible on them is transcribed here.
A wire number names the three stripes of the wire: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white
(COLOR CODE table on page 45).

## Pages 44 and 45: SWITCH MATRIX SCHEMATIC DIAGRAM

Title block: Premier Technology, drawing 28050, USED ON #730, DRAWN RLM, DATE 06-05-91. Files `pinside_forum_3857857_4d9c2acb969f.jpg`
(SHA-256 `e664df77c051348d5307954d1c47402c5fd7790b581c4cdae370ef1933a33dd1`), `pinside_forum_3857857_53942a116fe7.jpg` and
`pinside_forum_3857857_e1b1d8faf6b0.jpg`, which overlap. Topic https://pinside.com/pinball/forum/topic/stuck-switch-on-class-of-1812.

Strobes, "TO A3 DRIVER BOARD", connector A3J3, and returns, "TO A1 CONTROL BOARD", connector A1J5:

| Strobe | A3J3 pin | Wire | | Return | A1J5 pin | Wire |
|---|---:|---|---|---|---:|---|
| 0 | 9 | 400 | | 0 | 8 | 600 |
| 1 | 10 | 411 | | 1 | 7 | 611 |
| 2 | 11 | 422 | | 2 | 6 | 622 |
| 3 | 12 | 433 | | 3 | 5 | 633 |
| 4 | 13 | 444 | | 4 | 4 | 644 |
| 5 | 14 | 455 | | 5 | 3 | 655 |
| 6 | 6 | 466 | | 6 | 2 | 666 |
| 7 | 5 | 477 | | 7 | 1 | 677 |
| 8 | 4 | 700 | | SLAM SWITCH | 9 | 544, to A9J1 pin 5 (TO CABINET) |
| 9 | 3 | 711 | | TEST SWITCH | 11 | 777, to A9J1 pin 17 (TO CABINET) |
| A | 2 | 722 | | TILT SWITCH | 10 | 744, to A9J1 pin 8 (TO CABINET) |
| B | 1 | 733 | | | | |

Between TILT SWITCH and wire 9 a contact TILT SW is drawn; wire 9 goes to A9J1 pin 14 (TO CABINET), to 1A15J1 pin 1 (SENSOR BOARD) and to
1A25J1 pin 3 (OPTO BOARD).

Switches. The wire is the one printed in the box beside the switch, between its diode and the contact. Every contact is drawn open.

| SW | Printed name | Wire | | SW | Printed name | Wire |
|---:|---|---|---|---:|---|---|
| 0 | #1 COIN CHUTE (LEFT) | 500, return 600 | | 32 | RIGHT #2 SPOT TARGET (*) | 366 |
| 1 | #2 COIN CHUTE (RIGHT) | 511, return 611 | | 33 | LEFT OUTSIDE ROLLOVER | 222 |
| 2 | #3 COIN CHUTE (CENTER) | 522, return 622 | | 34 | RIGHT OUTSIDE ROLLOVER | 266 |
| 3 | CREDIT BUTTON | 533, return 633 | | 35 | #2 TOP ROLLOVER | 722 |
| 4 | LEFT BLACK CABINET BUTTON | 555, return 644 | | 36 | LEFT #3 D.T. | 133 |
| 5 | RIGHT BLACK CABINET BUTTON | 577, return 655 | | 37 | RIGHT #3 D.T. | 333 |
| 6 | LEFT FLIPPER, on SENSOR BOARD (A15) | 400, return 666 | | 40 | LEFT #3 SPOT TARGET (*) | 177 |
| 7 | RIGHT FLIPPER, on SENSOR BOARD (A15) | return 677 | | 41 | CENTER #3 SPOT TARGET (*) | 066 |
| 10 | LEFT POP BUMPER | 011 | | 42 | RIGHT #3 SPOT TARGET (*) | 377 |
| 11 | RIGHT POP BUMPER | 022 | | 43 | SHOOTER LANE ROLLOVER | 566 |
| 12 | BOTTOM POP BUMPER | 033 | | 44 | TROUGH | 766 |
| 13 | LEFT KICKING RUBBER (2) | 211 | | 45 | #3 TOP ROLLOVER | 744 |
| 14 | RIGHT KICKING RUBBER (2) | 277 | | 46 | LEFT #4 D.T. | 144 |
| 15 | SPINNER | 700 | | 47 | RIGHT #4 D.T. | 344 |
| 16 | LEFT #1 D.T. | 111 | | 50 | RIGHT RAMP, on OPTO BD (1A25), connector 1A25J1 pins 2 and 5 | none |
| 17 | RIGHT #1 D.T. | 311 | | 51 | LEFT RAMP | 077 |
| 20 | LEFT #1 SPOT TARGET (*) | 155 | | 52 | UPKICKER | 100 |
| 21 | CENTER #1 SPOT TARGET (*) | 044 | | 53 | BALL SHOOTER | 300 |
| 22 | RIGHT #1 SPOT TARGET (*) | 355 | | 54 | OUTHOLE | 777 |
| 23 | LEFT RETURN ROLLOVER | 200 | | 55 | BALL SHOOTER ROLLOVER | 755 |
| 24 | RIGHT RETURN ROLLOVER | 255 | | 56, 57 | SPARE | blank |
| 25 | #1 TOP ROLLOVER | 711 | | 60-B7 | no name | blank |
| 26 | LEFT #2 D.T. | 122 | | | | |
| 27 | RIGHT #2 D.T. | 322 | | | | |
| 30 | LEFT #2 SPOT TARGET (*) | 166 | | | | |
| 31 | CENTER #2 SPOT TARGET (*) | 055 | | | | |

Notes on the drawing: "1. ALL SWITCH DIODES ARE TYPE 1N4148. 2. ALL RESISTORS ARE 220 OHMS 5% 1/4 WATT. 3. (*) DENOTES .1UFD 50V CAPACITOR ACROSS
THE SWITCH."

Every name agrees with the ROM's Switch Matrix Test at the same number, in other words: the ROM's TOP POP BUMPER (11) is RIGHT POP BUMPER here, its
TOP KICKER (53) and TOP KICKER RO (55) are BALL SHOOTER and BALL SHOOTER ROLLOVER, and its white cabinet buttons (4, 5) are black.

## Page 47: LAMP MATRIX SCHEMATIC DIAGRAM, left part

File `pinside_forum_8557825_5a7ae698a32a.jpg` (SHA-256 `3dfac6486281edabd7ff4dc058c7d039de3dbd2046e54cf0ed40d31684a447c5`). The photograph ends after
return 2. Returns 3 to 7, with lamps 24 and 87, are not on it.

Strobes, A3J3, have the pins and wires of the switch matrix. Returns, A3J4: 0 pin 1 wire 800, 1 pin 2 wire 811, 2 pin 3 wire 822, 3 pin 4, 4 pin 6,
5 pin 7, 6 pin 8, 7 pin 9 (wires off the photograph).

| Strobe | Return 0 | Return 1 | Return 2 | Dashed board outline |
|---|---|---|---|---|
| 0 | L0 "SHOOT AGAIN" | L1 NOT USED | L2 TEETH | L0 alone, connector A |
| 1 | L10 BATOMETER "5000" | L11 BATOMETER "10,000" | L12 BATOMETER "20,000" | the row, connector D, with R1 120 OHM 5W; two LEDs in series for each lamp |
| 2 | L20 "2X" | L21 "3X" | L22 "4X" | the row, connector A |
| 3 | L30 LEFT RAMP #1 | L31 LEFT RAMP #2 | L32 LEFT RAMP #3 | none |
| 4 | L40 "C" | L41 "O" | L42 "F" | the row, connector A |
| 5 | L50 "GRAVE" | L51 RIGHT SPOT TARGET #1 | L52 RIGHT SPOT TARGET #2 | none |
| 6 | L60 "DOOR PRIZE" | L61 LEFT SPOT TARGET #1 | L62 LEFT SPOT TARGET #2 | none |
| 7 | L70 ZOM B'S "BONUS #1" | L71 ZOM B'S "BONUS #2" | L72 ZOM B'S "BONUS #3" | none |
| 8 | L80 WILLIE WOOF TOMBSTONE | L81 BELLY LaGHOST TOMBSTONE | L82 VAMP de TRAMP TOMBSTONE | rows 8 to B, connector B |
| 9 | L90 BUBBLE #7 | L91 BUBBLE #8 | L92 BUBBLE #9 | |
| A | LA0 BUBBLE #1 | LA1 BUBBLE #2 | LA2 BUBBLE #3 | |
| B | LB0 BUBBLE #15 | LB1 BUBBLE #16 | LB2 BUBBLE #20 | |

Notes: "1. ALL LAMP DIODES ARE TYPE 1N4004. 2. ALL LAMPS ARE TYPE #44. 3. ALL LED'S ARE TYPE MV5752 (RED)"; a fourth note is cut off.

## Cabinet wiring, detail

File `pinside_forum_7758295_ad0a7d613fd0.jpg` (SHA-256 `4d08aa0fdf771dda6df581d21c2e63a40b62f5d382f8f7f63a87349fed15a418`), a crop without page number.

- A9P2: pin 6 wire 555 SOL.29; pin 5 wire 9 GND to A18J2; pin 10 wire 688 +5VDC; pin 9 wire 500 SOL.24; pin 7 wire 522 SOL.26.
- KNOCKER ASSEMBLY, coil A-5195 with diode 1N4004, connector A10J2/P2D2: pin 1 wire 288 (+48VDC), pin 2 wire 555 (SOL.29).
- 5" BELL ASSEMBLY, coil A-5195 with diode 1N4004, connector A10J5/P5D3: pin 1 wire 288, pin 2 wire 500 (SOL.24).
- COIN METER ENABLE, wire 522 (SOL.26), TO COIN METER, with diode 1N4004 D1.

The factory numbers the drivers from 0, as the ROM's coil test does: SOL.29 is public 30 (KNOCKER) and SOL.26 public 27 (COIN MET/TIX COIL).
SOL.24 is public 25, which the ROM names HEART 67 (2); this detail shows the wire going to a 5" bell's connector too.

## Page 22: COIL CHART

File `pinside_forum_7353819_d78c22e6275b.jpg`. It lists coil types, not their places: A-19300, A-5195, A-16570, A-17876, A-26450, A-26451 and A-27926
GENERAL PURPOSE; A-26926 3-BANK RESET; A-25959, A-26646, A-27642 FLIPPER (NEW UNIT); A-27643 FLIPPER (OLD UNIT); relay coils A-26452 DROP TAR. TRIP and
A-16890 GENERAL PURPOSE.

## Addendum, form PT 7/25/91, number 28428

File `pinside_forum_3969501_c773c889fda6.jpg`: "ADDENDUM ATTACH TO AND A PART OF CLASS OF 1812 (GAME #730) INSTRUCTION MANUAL. GAME AS SHIPPED VARIES FROM THE
INSTRUCTION MANUAL AS PRINTED."

- "CHANGED PAGE 5 ADD (SEE ADJUSTMENTS), TO MULTIBALL PARAGRAPH."
- "CHANGED PAGE 13 STEP 42 IS "MULTIBALL" WITH THE LEFT AND RIGHT BUTTONS IN A "CHANGE" FUNCTION AND RATED AT EASY, MEDIUM OR HARD."
- "CHANGED PAGE 14 STEP 42 IS NOW "MULTIBALL" AND THE SETTINGS LEFT TO RIGHT SHOULD BE EASY, EASY, EASY, MEDIUM, HARD."
- "CHANGED PAGE 15 STEP 42) MULTIBALL. EASY = HITTING A TOP ROLLOVER WHEN ALL (3) ARE UNLIT LIGHTS TOP LOCK. MEDIUM = HITTING A TOP ROLLOVER WHEN ALL (3) ARE
  UNLIT LIGHTS TOP LOCK IF MULTIBALL HAS NOT BEEN ACHIEVED. HARD = TOP (3) ROLLOVERS HAVE NO EFFECT ON LIGHTING TOP LOCK."

## Supplemental addendum, form PT 8-1-91, number 28467

File `pinside_forum_3969501_a7811c976406.jpg` (SHA-256 `6ae822bb6e6e59e03dd3d3c3d8f365a2c4b38550f0773688baf4ee44c79d6407`).

- "CORRECTED PAGE 44 SWITCH MATRIX SCHEMATIC DIAGRAM 4A22J1-4 (WHITE WIRE) SHOULD BE ADDED TO THE JUNCTION OF 1A25J1-3." The added end is marked (LED BOARD) 4A22J1 pin 4.
- "CORRECTED PAGE 47 LAMP MATRIX SCHEMATIC DIAGRAM CONNECTORS D6, D4, AND D5 SHOULD BE D7, D5, AND D6 RESPECTIVELY."
