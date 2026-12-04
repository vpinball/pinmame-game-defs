# Elektra coil drivers and flipper relays: A3 solenoid driver (PDF page 49, W-1183-37c) and A15 solenoid expander (PDF page 52, W-1251 b)

- Source: `Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF pages 49 and 52.
- Method: page 49 was rendered at 150 dpi (2550 x 1650) and at 300 dpi, and its flipper-enable circuit and the driver collector lines were read from 300 dpi crops; page 52 was rendered at 150 dpi (2550 x 1650) and read whole. Every line below was checked against the render.
- Region: on page 49, the decoder-to-driver rows, the connector pins and labels of J1, J2, J3 (pins 4 and 7) and J5, the four continuous drivers and the flipper-enable relay circuit; resistor and capacitor values of the driver rows, the regulators and the notes are not transcribed. Page 52 is transcribed whole except the title-block boilerplate.

## Page 49: "SOLENOID DRIVER VOLTAGE REGULATOR SCHEMATIC", "ELEKTRA", part no. "W-1183-37c", game "# 1248"

Section label: "REG & SOLENOID DRIVE ASSEMBLY A3". Connector code: "C → ROUTE TO CABINET CONN", "B → ROUTE TO BACK BOX CONN", "P → ROUTE TO PLAYFIELD CONN".

### Momentary drivers

J4 (B) pins 6, 5, 4, 3 and 7 carry "PB0", "PB1", "PB2", "PB3" and "CB2" ("MOMENTARY SOLENOID", "SOLENOID BANK SELECT", "LOW WHEN SELECTED") to "U2 74L154 BINARY TO ONE OF SIXTEEN DECODER" ("E 620-39"). Each decoder output runs through a resistor and a U1, U3 or U4 stage to one driver transistor; output 15 is printed "1111-15 ... OPEN".

| Decoder output | Resistor | Driver |
|---|---|---|
| 0 | R57 | Q2 |
| 1 | R58 | Q1 |
| 2 | R59 | Q5 |
| 3 | R60 | Q6 |
| 4 | R61 | Q7 |
| 5 | R62 | Q3 |
| 6 | R63 | Q4 |
| 7 | R64 | Q8 |
| 8 | R65 | Q13 |
| 9 | R66 | Q14 |
| 10 | R67 | Q9 |
| 11 | R68 | Q10 |
| 12 | R69 | Q12 |
| 13 | R70 | Q11 |
| 14 | R71 | Q16 |

Printed connector pins and labels, top to bottom:

- J2 (C): "9 N/U", "4 N/U", "10 N/U", "11 N/U", "5 KNOCKER", "6 N/U", "12 N/U".
- J3 (B): "7", "4" (no labels).
- J1 (P): "5 OUTHOLE KICKER", "2 N/U", "3 N/U".
- J5: "10 LEFT SLINGSHOT", "12 RIGHT SLINGSHOT", "11 TOP SAUCER", "9 RIGHT SAUCER", "15 IN LINE DROP TARGET RESET", "13 SAUCER (LOWER LEVEL)", "14" (no label), "8" (no label).

Collector lines traced on the 300 dpi crops: Q3 to J2-5 KNOCKER (a junction also takes it to J3-4); Q1 to J2-9 and J1-2; Q4 to J1-5 OUTHOLE KICKER; Q14 to J5-11 TOP SAUCER; Q11 to J5-14. The J5 lines of Q8, Q13, Q9, Q10 and Q12 enter the block in the order of their driver rows (J5-10, J5-12, J5-9, J5-15, J5-13); their full routes cross other lines and were not followed end to end.

### Continuous drivers

- J4 pin 8 "PB6 CONT. 1" ("FLIPPER DISABLE"): Q15, the flipper-enable relay below.
- J4 pin 11 "PB4" "CONT. 2": Q17 SE9302 to J5 (P) pin 7 "GATE".
- J4 pin 10 "PB7" "CONT 3": Q18 SE9302 to J2 (C) pin 15 "N/U".
- J4 pin 9 "PB5" "CONT. 4" ("COIN LOCK OUT"): Q19 SE9302 to J2 (C) pin 8 "COIN LOCKOUT".

### Flipper enable

- J4 (B) pin 8: "FLIPPER DISABLE", "PB6 CONT. 1". The line runs through R37 3.9K and R38 120Ω to U4 (pins 2, 3), then CR15 IN4004 to the base of "Q15 SE9302" (R39 330Ω, C11 .002).
- Q15's collector drives relay "K1" pin 8, labelled "FLIPPER ENABLE RLY", with "CR20 IN4004" across the coil. The other coil end, pin 7, is on the line labelled "43 VDC", which runs to J3 (B) pin 5, "TO A2J3-8, A8J1-9".
- K1 contacts (drawn linked to the coil by a dashed line): "LEFT FLIPPER SW." between terminals 4 and 6, and "RIGHT FLIPPER SW." between terminals 3 and 5.
- Terminal 6 goes to J2 (C) pin 2, "TO LEFT FLIPPER BUTTON"; terminal 4 to J1 (P) pin 8, "TO LEFT FLIPPER COIL".
- Terminal 5 goes to J2 (C) pin 1, "TO RIGHT FLIPPER BUTTON"; terminal 3 to J1 (P) pin 9, "TO RIGHT FLIPPER COIL".

## Page 52: "SOLENOID EXPANDER (SCHEMATIC)", part no. "W-1251 b", assembly no. "AS-2518-66", game "# 1220"

The board outline is labelled "P2948-452 (M645-585)"; connector "J1" on its right edge.

- K1 relay coil with "CR1" across it. Coil top on the line to J1-9 "+43VDC"; coil bottom (node "6") to pin 6 of "U1 MOC 3011" (triac side); U1 pin 4 to J1-3 "GND".
- U1 LED side: pin 1 through "R1 330Ω" to J1-1 "SWITCHED ILL BUSS"; pin 2 to J1-2 "LAMP DRIVER SCR".
- K1 changeover contacts to J1-7, J1-4 and J1-5; J1-4 is tied to the +43VDC line through a dashed "JUMPER".
- J1-6 "KEY".
- Outside the board: a "#44" lamp is drawn between the SWITCHED ILL BUSS line and the LAMP DRIVER SCR line, and an SCR symbol takes the LAMP DRIVER SCR line to ground.

The sheet's title block names game #1220, so the board drawing is generic to the assembly; which Elektra lamp output drives J1-2 comes from the Elektra sheets (A9J3-7, wire 82).
