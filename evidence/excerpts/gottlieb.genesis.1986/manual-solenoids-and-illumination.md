---
source: genesis-5786643-01.jpg, an owner's photograph of a double page of the factory manual
locator: Printed pages 41 and 42, section X, "PLAYBOARD SOLENOIDS AND ILLUMINATION", drawing E-24969, 8 August 1986, Premier Technology
method: Visual transcription from the photograph, its dark fold checked on the close-up genesis-5786643-02
---

# Genesis (game #705): playboard solenoids and illumination E-24969

## Controlled solenoids, relays and flash lamps (page 41)

| Output | A3 pin | Wire | Load | Part | Supply and fuse |
| --- | --- | --- | --- | --- | --- |
| Solenoid 1 | A3J4-7 | 266 | Vari-target release | 17564 | 222, no fuse drawn |
| Solenoid 2 | A3J4-13 | 200 | Top right kicker | 5194 | 188, F13 2 A slo-blo |
| Solenoid 4 | A3J6-2 | 644 | Lamp driver Q1 2N5879 (base pulled up by R5), wire 088: LEFT RAMP, two #67 in parallel | LA-5 | 888, R3 4 ohm 7 W |
| Solenoid 5 | A3J4-6 | 211 | Top left hole | 5194 | 188, F13 2 A slo-blo |
| Solenoid 6 | A3J4-12 | 233 | 3 pos. bank reset (A9P2/J2 pins 5 and 6) | 18102 | 488, F14 1 A slo-blo |
| Solenoid 7 | A3J6-1 | 633 | Lamp driver Q2 2N5879 (base pulled up by R6), wire 077: RIGHT RAMP, two #67 in parallel | LA-5 | 055, R4 4 ohm 7 W |
| Solenoid 9 | A3J4-8 | 244 | Outhole | 5195 | 488, F14 1 A slo-blo |
| L0 | A3J3-A-bar | 277 | Game over relay (Q) | 16890 | 222 |
| L1 | A3J3-B-bar | 288 | Tilt relay (T) | 16890 | 222 |
| L12 | A3J3-25 | 133 | Motor relay (A) | 16890 | 222 |
| L13 | A3J3-24 | 122 | Aux. lamp relay (B), playboard and lightbox | 16890 | 222 |
| L14 | A3J3-22 | 100 | Lamp driver Q3 2N5879 (base pulled up by R7), wire 055: ball release | 16570 | 288, F15 1 A slo-blo |

No solenoid 3 and no solenoid 8 is drawn on this drawing. +24 V DC is wire 222 from A12P1-3. Every coil has a diode, type 1N4004. In the ground list on page 42 A3J6-4 reads GROUND (SOLENOIDS 3, 4 AND 7), the driver board's group; A3J4-9 solenoids 1 and 9, -10 solenoid 2, -11 solenoid 6, -14 solenoid 5, -5 L36-L39.

Motor: 2-1/2 RPM, 27 V AC from A12P1-5 (277) through a normally open contact A (266), return A12P1-6 (288), varistor VR1 35 V across it. From the coil of relay A a second normally open contact A (777) and the ZERO POSITION MOTOR SWITCH, drawn open, lead to ground (A12J4-8): once L12 has pulled the relay in, the two hold it until the motor switch opens at the zero position.

Playboard illumination: 6.3 V AC from A12P1-2 (066) through a contact T drawn closed (788), return A12P1-1 (000). Three bulbs and a dotted line stand for the string; no count is printed.

Auxiliary lamps, all #67. They belong to two auxiliary lamp driver boards, 1A11 and 2A11, and have no output of the control board of their own.

| Lamps | Connector | Wires | Place | Common |
| --- | --- | --- | --- | --- |
| AL1-AL5, two bulbs each | 1A11J2 pins 1/6, 2/7, 3/8, 4/9, 5/10 | 700, 711, 722, 733, 744 | playboard | 755, contact B, 766, R1 4 ohm 7 W |
| AL11-AL15, two bulbs each | 2A11J2 pins 1/6, 4/9, 2/7, 5/10, 3/8 to A9P3/J3 pins 1-5 | 811, 822, 833, 844, 855 | LAMPS MOUNTED IN LIGHTBOX | 866 (pin 6), contact B, 877, R2 4 ohm 7 W |

Notes: 1. All diodes are type 1N4004. 2. Lamps L4 thru L11 and L32 thru L43 are driven by MPS-A13's; except for "AL" lamps, all other lamps are driven by MPS-45's. 3. Unless otherwise specified, ground wire color is 9, 18 gauge. 4. [XXX] indicates wire color. 5. Unless otherwise specified, all lamps are type #44.

## Lamps (page 42)

The lamps return to +6 V DC, wire 255 from A12P1-4.

| Output | A3 pin | Wire | Printed name |
| --- | --- | --- | --- |
| L2 | from bottom cabinet, A9P1-6 | 877 | Extra ball |
| L3 | A3J3-C-bar | 588 | Shoot again |
| L4 | A3J2-2 to A9P1-5 | 500 | Sound 16 (no lamp) |
| L5, L6, L7, L8 | A3J2-3, -5, -4, -10 | 511, 522, 533, 544 | #1, #2, #3, #4 vari-target |
| L9, L10, L11 | A3J2-9, -7, -8 | 555, 577, 566 | #1, #2, #3 drop target |
| L15 | A3J3-23, A9P6/J6-1 | 111 | "ARMS" completed |
| L16 | A3J3-13, A9P6/J6-2 | 144 | "LEGS" completed |
| L17 | A3J3-14, A9P6/J6-3 | 155 | "BRAIN" completed |
| L18 | A3J3-16, A9P6/J6-4 | 177 | "BODY" completed |
| L19 | A3J3-15 | 166 | "Spot letter" (vari-target) |
| L20 | A3J3-21 | 333 | "Arms letter" |
| L21 | A3J3-20 | 322 | "Legs letter" |
| L22 | A3J3-18 | 300 | "Brain letter" (left) |
| L23 | A3J3-19 | 311 | "Brain letter" (right) |
| L24 | A3J3-9 | 344 | "Life force" |
| L25, L26, L27 | A3J3-10, -12, -11 | 355, 377, 366 | #1, #2, #3 top rollover |
| L28, L29, L30, L31 | A3J3-Y, -X, -V, -W; A9P4/J4-4, -3, -1, -2 | 533, 522, 500, 511 | "A", "R", "M", "S" |
| L32, L33, L34, L35, L36 | A3J3-5, -6, -K, -7, A3J4-1; A9P4/J4-5 to -9 | 544, 555, 566, 577, 700 | "B", "R", "A", "I", "N" |
| L37, L38, L39, L40 | A3J4-2, -4, -3, A3J3-4; A9P4/J4-10, -11, -12, A9P5/J5-4 | 711, 722, 733, 777 | "B", "O", "D", "Y" |
| L41, L42, L43, L44 | A3J3-3, -T, -2, -D; A9P5/J5-2, -3, -1, -5 | 755, 766, 744, 800 | "L", "E", "G", "S" |
| L45 | A3J3-F | 822 | Left kicking target "Special" |
| L46 | A3J3-P | 866 | Right kicking target "Special" |
| L47 | A3J3-M | 844 | Left kicking target "10,000" and right outside rollover "50,000", two lamps |
| L48, L49, L50 | A3J3-E, -H, -R | blank | (NOT USED) |
| L51 | A3J3-N | 855 | Right kicking target "10,000" and left outside rollover "50,000", two lamps |

L28 to L44 stand in a dashed box: LAMPS MOUNTED ON GLASS STOP.

## Non-controlled solenoids (page 42)

Switched +24 V DC, wire 388, comes from 222 through a normally open contact of relay Q.

| Coil | Part | Switched by |
| --- | --- | --- |
| Left and right kicking rubber | 1496 each | two switches in parallel at each rubber |
| Left and right kicking target | 1496 each | one switch each |
| Left and right flipper | 20095 each | wires 033 and 044 from the cabinet (A9P1-1 and -2); a normally closed ON FLIPPER SW. across the hold part |
| Pop bumpers: top left (1A8J1), bottom left (2A8J1), top right (3A8J1), bottom right (4A8J1) | 1496 each | a pop bumper driver board each, from the switch wires 077, 011, 022, 033; fuses F12, F11, F10, F9, 2 A slo-blo each |
