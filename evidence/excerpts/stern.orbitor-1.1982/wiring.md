# Orbitor 1 wiring

Source: `Stern_1982_Orbitor_1_Manual.pdf`, transcribed from 300 dpi renders.

## Lamp driver board (PDF 30 and 31)

Outputs of the four decoders, in the order of the codes 0000 to 1110:

| Decoder | Transistors |
| --- | --- |
| U1 | Q14, Q12, Q13, Q8, Q9, Q10, Q11, Q4, Q1, Q2, Q3, Q7, Q16, Q5, Q6 |
| U2 | Q29, Q27, Q28, Q35, Q34, Q22, Q26, Q25, Q24, Q17, Q23, Q21, Q15, Q18, Q19 |
| U3 | Q36, Q38, Q44, Q49, Q48, Q37, Q32, Q20, Q42, Q41, Q40, Q39, Q33, Q30, Q31 |
| U4 | Q57, Q50, Q51, Q54, Q55, Q60, Q59, Q58, Q56, Q46, Q52, Q53, Q47, Q43, Q45 |

PinMAME's lamp number is 16 times the decoder (0 to 3) plus the code plus 1. Connector lines of the six circuits the lamp table leaves out: Q10 to J1-15, Q35 to J1-3, Q22 to J1-10, Q49 to J3-17, Q48 to J3-16 and Q55 to J3-9. Q37 ends at J3-23 and Q54 at J3-11. Seven of the other outputs without a row also have a line to J2: Q7 to pin 13, Q23 to 8, Q21 to 12, Q40 to 9, Q39 to 4, Q52 to 5 and Q53 to 3. Four have only a line to J2: Q31 to pin 2, Q43 to 7, Q19 to 15 and Q5 to 16. The digit of Q23's pin is blurred; 8 is the only number from 1 to 16 that no other line of J2 has. The connector drawing prints J3-8 for Q46, where the table has J3-18.

## System wiring diagram (PDF 38 and 39, 12B-STD.-110-2)

A standard Stern drawing with the title block of Orbitor 1. Its list of the back-box insert's connector `A1J2`:

| FROM | A1J2 PIN | FROM | A1J2 PIN |
| --- | --- | --- | --- |
| A2J3-6 | 1 | A5J2-2 | 10 |
| A5J2-14 | 2 | A5J2-11 | 11 |
| A2J3-2 | 3 | (blank) | 12 |
| A2J3-11 | 4 | A5J2-10 | 13 |
| A5J2-23 | 5 | A5J2-7 | 14 |
| A5J2-15 | 6 | A5J2-6 | 15 |
| A5J2-22 | 7 | A5J2-20 | 16 |
| A5J2-8 | 8 | A5J2-16 | 17 |
| A5J2-1 | 9 | A2J3-10 | 18 |
| | | A2J3-1 | 19 |

Pins 20 to 23 are blank. The list is Stern's common harness and not Orbitor's: it sends J2-14 to the back box, which here feeds the playfield's EXTRA BALL insert, and it leaves out J2-21, which the machine's lamp table names. It also has J2-2, -7, -8, -15 and -16, which are empty on the [photographed plug](photographs.md). The lamp driver's J2 is drawn with 23 pins, J1 and J3 with 28.

Back-box general illumination, `5.9 VAC`: one group between A2J3-11 and A2J3-2, the other between `A2 -10` and `A3J3-1`. The connector list of the transformer board names A2J3-10 and -11 `GEN ILL BUS` and A2J3-1 and -2 `GEN ILL RET BACK BOX`. The same board feeds the playfield from J1-8 and J1-5 (`GEN ILL BUSS`) with returns J1-1 and J1-2, and the cabinet from J2-1 with return J2-5.

The displays are five units: `(PLAYER 1)` to `(PLAYER 4)` and `CREDIT DISPLAY` (5A1).

## Transformer (PDF 40)

A 7.3 VAC winding behind fuse F5, 20 AMP, supplies the general illumination.

## Playfield sheet (PDF 46 and 47)

Strobes: ST0 A4J2-1 (W-R), ST1 A4J2-2 (BRN-W), ST2 A4J2-3 (W-BLU), ST3 A4J2-4 (W-Y), ST4 A4J2-5 (Y-R). Returns: A4J2-8 (BRN), -9 (GREY), -10 (W-O), -11 (W-B), -12 (W-G), -13 (W-BRN), -14 (BRN-Y), -15 (O). Every contact has a diode and is drawn open.

| | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- |
| I0 | | FLIPPER TIME CHECK | LOWER ROTER | UPPER ROTER | OUTHOLE RIGHT |
| I1 | | S.U. "R" | BALL RDY LITE OFF | D.T. "R" | OUTHOLE LEFT |
| I2 | | S.U. "O" | L. BANK LEFT | D.T. "O" | BALL HOLDER |
| I3 | INCR. SPINNER VALUE | S.U. "T" | L. BANK MID. | D.Y. "T" | N/U |
| I4 | SPINNER | S.U. "I" | L. BANK RITE | D.T. "I" | TOP LEFT BUMPER |
| I5 | | S.U. "B" | R. BANK LEFT | D.T. "B" | TOP RITE BUMPER |
| I6 | | S.U. "R" | R. BANK MID. | D.T. "R" | BOTTOM LEFT BUMPER |
| I7 | L.&R. BOTTOM GATE | S.U. "O" | R. BANK RITE | D.T. "O" | BOTTOM LEFT BUMPER |

The sheet prints "BOTTOM LEFT BUMPER" for both 39 and 40. Table 8-2 and the location drawing call 40 the right one.

General illumination: `A2J1-8 (W) 6 VAC`, one lamp symbol `GEN. ILLUM`, `A2J1-1 (R) RETURN`.

Coils on this sheet, where its wire differs from Table 8-3: right drop bank A3J2-9 G-B, knocker A3J2-5 G-Y, left drop bank A3J2-10 G-R, outhole A3J2-11 O-G, target "O" A3J5-14 O-R, target "B" A3J5-9 R-B, target "T" A3J5-13 B-BLU. The connector pins agree in every case. Flippers: supply A2J1-6 BLU-W, left A3J1-8 -G-, right A3J1-9 -O-.

## Cabinet and front door sheet (PDF 44 and 45, 12B-432-121-1)

- A4J3-5 (-W-) through `S33 MEMORY CLEAR` to A3J2-7 (Y-R).
- A4J3-1 (R) through `TEST SWITCH` to A3J2-7 (Y-R).
- A4J4-13 (B-O) through `SLAM` to A3J2-7 (Y-R). The three contacts are drawn open.
- Coin chutes on A4J3-9 (BLU), -10 (BRN-W) and -11 (R-W); `CREDIT` A4J3-14 (BLU-W); `TILT` A4J3-15 (BLU-O), two contacts in parallel; strobe A4J3-2 (R-Y).
- `LEFT FLIPPER` button A3J2-2 (BLU), `RIGHT FLIPPER` button A3J2-1 (R), common A2J2-9 (O).
- `FRONT DOOR LITES` between A2J2-1 (Y-B) and A2J2-5 (G-R).
- `KNOCKER` between A2J2-2 (G) and A3J2-5, printed B-Y here.

## Flippers (PDF 22, Figure 8-4)

+43 VDC on BLU-W feeds each two-winding coil. A normally closed `E.O.S.` contact bridges the upper winding, with a 1N 4004 across each winding. The lower end runs through a contact of the relay on the S.D.U. board (J1-8 to J2-2 on the left, J1-9 to J2-1 on the right) and the cabinet button to ground. Printed: "Shown with game on, in play mode, when ball enters outhole relay opens".

## Motors and tube (PDF 15)

The `MOTOR RELAY` 8A-291 in the lower cabinet has its coil between the green wire of the knocker coil and RED/WHT, the wire of Q18. Its contacts switch the line voltage to connector J2, which feeds the two motors M on the `SUB-BASE BOARD (PLAYFIELD)` in parallel. The motors are 10B-6-1 for 120 V/60 Hz and 10B-6-2 for 240 V/50 Hz.

The same board carries `FL. LAMP` 8A-334 with its starter 8A-175. Its ballast 8A-177 and connector J3 take line voltage behind the power switch, with no relay between them.

## Rotor sensor board RS-100 (PDF 24 and 25, 34C-2119-S)

A slotted optical switch OPB815 watches the motor's shaft. Its pulses go to pin 1 of U1, an LM2907N frequency-to-voltage converter (an LM2917 before revision B). The converter's output at pin 3 goes to the comparator input at pin 10 directly and, through diode CR1, to the 1.0 MFD capacitor C5 at the other input, pin 4. C5 therefore holds the voltage of the highest recent speed. When the speed falls far enough below it, the output at pin 8 pulls the base of Q1 (2N4403) down through R6, and Q1 connects `STROBE SWITCH` (J1-5) with `SWITCH RETURN` (J1-4) through CR2. The board takes +12-16 VDC on J1-1 and ground on J1-3.
