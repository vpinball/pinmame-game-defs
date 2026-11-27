# Stern Shrek (2008) — mini-playfield lamp (LED) PCB 520-5264-00 / 511-5046-00 (manual transcription)

Status: **transcribed from the rendered factory pages; not independently reviewed.** Literal transcription of the printed schematic and parts pages; the net readings in the "Nets read by eye" table are followed by eye from the schematic lines and are marked as such. No source-authority, polarity or spatial decision, and no emulator or other source consulted.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Shrek Pinball Service Game Manual*, Stern Pinball, Inc., February 2008, v1.0+ (downloaded 2026-11-27 from `https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf`) |
| PDF SHA-256 | `7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a` |
| Locator | PDF page **164** (printed Section 5, Chapter 4, Page 140, "Mini-Playfield Lamp PCB (520-5264-00) Schematic") and PDF page **165** (printed Page 141, "Mini-Playfield Lamp PCB (511-5046-00) Component Layout & Parts"); mounting references on PDF pages **115** (printed Section 4, Chapter 2, Page 91: "Mini-Playfield Lamp PCB, see Page 143.") and **160** (not relevant to this board) |
| Method | Visual transcription of 300 dpi renders of the cited pages; schematic nets followed by eye on 1.6x enlargements of each LED row. |

## Schematic page (PDF page 164)

- Title: "Mini-Playfield Lamp PCB (520-5264-00) Schematic". Connector "J1" (printed "MTA12-100"), 12 positions.
- "J1 Input: [1] B7 Data [2] B6 Data [3] B5 Data [4] B4 Data [5] B3 Data [6] B2 Data [7] B1 Data [8] B0 Data [9] Key No Connection [10] Clock [11] +5V [12] Ground".
- Boxed table printed on the page: "J1 Input: / Wire Color:" — "1 B7 Data / 1 ORG-GRY", "2 B6 Data / 2 ORG-VIO", "3 B5 Data / 3 ORG-BLU", "4 B4 Data / 4 ORG-GRN", "5 B3 Data / 5 ORG-YEL", "6 B2 Data / 6 ORG-BLK", "7 B1 Data / 7 ORG-RED", "8 B0 Data / 8 ORG-BRN", "9 Key N/C / 9 Key N/C", "10 Clock / 10 ORG-WHT", "11 +5V / 11 RED", "12 Ground / 12 BLACK".
- Data inputs: each of J1 pins 1-8 passes through a 1K series resistor: R37 on J1-1, R36 on J1-2, R35 on J1-3, R34 on J1-4, R33 on J1-5, R32 on J1-6, R31 on J1-7, R30 on J1-8 (labels "J1-1" ... "J1-8"), going to the D inputs of IC1 "74AC574D" (J1-1 to pin 9, 8D, down to J1-8 to pin 2, 1D). Clock, followed by eye: the J1-10 line runs to "R38 1K"; the far side of R38 feeds the CLK pins (pin 11) of IC2, IC3 and IC4 and, through "R3 1K", the CLK pin of IC1, and the J1-10 side of R38 also branches to "R28 10K" (see the transistor network).
- Decoupling: "C6" (printed "+" and "47"), "C1 .1", "C2 .1", "C3 .1", "C4 .1", "C5 .1" between VCC (J1-11) and GND.
- Four octal latches "IC1", "IC2", "IC3", "IC4" (each "74AC574D", pins 2-9 = 1D-8D, pins 12-19 = 8Q-1Q). Followed by eye: 1Q-7Q (pins 19-13) of IC1 are drawn to 1D-7D (pins 2-8) of IC2, IC2's 1Q-7Q to IC3's 1D-7D and IC3's 1Q-7Q to IC4's 1D-7D. The eighth bit does not continue down the chain: IC1's 8Q (pin 12) is drawn to "R26 10K"; the 8D inputs (pin 9) of IC2 and IC3 are each drawn to that latch's grounded OC line; IC4's 8D and the 8Q pins of IC2, IC3 and IC4 have no wire drawn.
- Output enables: the OC pins (pin 1) of IC1, IC2 and IC3 are drawn to GND. IC4's OC (pin 1) is drawn to the node of "R27 1K" (to VCC) and the collector of T2.
- IC4's Q outputs go to the inputs of "IC5 ULN2003AD" (1Q to I1, 2Q to I2, 3Q to I3, 4Q to I4, 5Q to I5, 6Q to I6, 7Q to I7 as drawn; 8Q (pin 12) has no wire drawn). IC5 pins 8 (GND) to ground and "CD+" (pin 9) not connected. Two output lines of IC5 are used: IC5 pin 16 (O1) and pin 15 (O2), each wired to one LED cathode bus (see below).
- Transistor network at the lower right ("T1 MMBT3904", "T2 MMBT3904", "R26 10K", "R28 10K", "R29 10K", "R27 1K", "VCC", "GND"), followed by eye: R26 runs from IC1's 8Q to T1's base; one of T1's other leads goes to GND and the other to the node where R28 (from J1-10), "R29 10K" (to GND) and T2's base meet; T2's emitter goes to GND and its collector to the R27 / IC4 OC node above. The emitter arrows are too small in the render to tell T1's emitter from its collector.
- Group captions printed under the LED rows: "Yellow LEDs LY E65B" (under the G E M N row), "Amber LEDs LA E65B" (under the C H R I S row), "White LEDs LW 67C" (under the R E T E row), "White LED LW 67C" (under P), "Amber LEDs LA E65B" (under the B R I A row), "Yellow LEDs LY E65B" (under the L O I S row).

### LEDs, letters, series resistors and buses as drawn

| LED | Letter printed under it | Caption group printed beneath its row | Series resistor on its anode line (value) | Resistor's other end, tapped on the bus between | Cathode bus line (see below) |
| --- | --- | --- | --- | --- | --- |
| LED21 | G | Yellow LEDs LY E65B | R4 (62) | IC1 outputs and IC2 D inputs (pin 5 column) | bus A |
| LED22 | E | Yellow LEDs LY E65B | R5 (62) | same, pin 4 column | bus A |
| LED23 | M | Yellow LEDs LY E65B | R6 (62) | same, pin 3 column | bus A |
| LED24 | N | Yellow LEDs LY E65B (caption group) | R1 (62) | same, pin 2 column | bus A |
| LED44 | C | Amber LEDs LA E65B | R2 (62) | same, pin 6 column | bus B |
| LED45 | H | Amber LEDs LA E65B | R4 (62) | same, pin 5 column | bus B |
| LED46 | R | Amber LEDs LA E65B | R5 (62) | same, pin 4 column | bus B |
| LED47 | I | Amber LEDs LA E65B | R6 (62) | same, pin 3 column | bus B |
| LED48 | S | Amber LEDs LA E65B | R1 (62) | same, pin 2 column | bus B |
| LED13 | R | White LEDs LW 67C | R10 (3.3) | IC2 outputs and IC3 D inputs (pin 5 column) | bus A |
| LED14 | E | White LEDs LW 67C | R11 (3.3) | same, pin 4 column | bus A |
| LED15 | T | White LEDs LW 67C | R12 (3.3) | same, pin 3 column | bus A |
| LED16 | E | White LEDs LW 67C | R13 (3.3) | same, pin 2 column | bus A |
| LED39 | P | White LED LW 67C | R12 (3.3) (same resistor line as LED15) | same, pin 3 column | bus B |
| LED5 | B | Amber LEDs LA E65B | R17 (62) | IC3 outputs and IC4 D inputs (pin 5 column) | bus A |
| LED6 | R | Amber LEDs LA E65B | R18 (62) | same, pin 4 column | bus A |
| LED7 | I | Amber LEDs LA E65B | R19 (62) | same, pin 3 column | bus A |
| LED8 | A | Amber LEDs LA E65B | R20 (62) | same, pin 2 column | bus A |
| LED29 | L | Yellow LEDs LY E65B | R17 (62) (same resistor line as LED5) | same, pin 5 column | bus B |
| LED30 | O | Yellow LEDs LY E65B | R18 (62) | same, pin 4 column | bus B |
| LED31 | I | Yellow LEDs LY E65B | R19 (62) | same, pin 3 column | bus B |
| LED32 | S | Yellow LEDs LY E65B | R20 (62) | same, pin 2 column | bus B |

How the table was read: every LED's anode is a vertical line rising to a horizontal line; on each horizontal line one resistor sits near the right and its right end joins a vertical bus line of the 8-line bus between two latches. Where two LEDs sit on one horizontal line (LED21/LED45 on R4, LED22/LED46 on R5, LED23/LED47 on R6, LED24/LED48 on R1, LED15/LED39 on R12, LED5/LED29 on R17, LED6/LED30 on R18, LED7/LED31 on R19, LED8/LED32 on R20), they share the resistor. The "pin N column" is the IC D-input pin that the bus line lines up with (counting 9 = 8D at the left to 2 = 1D at the right); the page prints no net label for these lines. In the 3.3-ohm and the upper 62-ohm group the horizontal lines sit in the order R2, R4, R5, R6, R1 (upper) and R10, R11, R12, R13 (middle), R17, R18, R19, R20 (lower) from top to bottom. LED44 is the only LED on R2; LED13, LED14 and LED16 are alone on R10, R11 and R13.

Cathode buses as drawn: the cathodes of LED21-24 (G E M N), LED13-16 (R E T E) and LED5-8 (B R I A) are joined by one vertical line (bus A) that runs down to IC5 pin 16 (O1). The cathodes of LED44-48 (C H R I S), LED39 (P) and LED29-32 (L O I S) are joined by a second vertical line (bus B) that runs down to IC5 pin 15 (O2).

## Component layout and parts page (PDF page 165)

- Title: "Mini-Playfield Lamp PCB (511-5046-00) Component Layout & Parts". Board silkscreen "520-5264-00 Rev B". The layout repeats the wire-colour table above and shows the letters beside the LEDs: B LED5, R LED6, I LED7, A LED8 (amber) and N LED24 (amber) along one diagonal; L LED29, O LED30, I LED31, S LED32 (yellow) with LED29 (L) at the upper left of the group; P LED39, E LED16, T LED15, E LED14, R LED13 (white) in a horizontal row left to right; M LED23, E LED22, G LED21 (yellow); C LED44, H LED45, R LED46, I LED47, S LED48 (amber). Legend on the page: "LA E65B Amber", "LY E65B Yellow", "LW 67C White". Connector pin labels at the board edge: "+ GND ... D0 D1 D2 D3 D4 D5 D6 D7 CLK".
- Layout geometry as drawn (positions on the page, page upright): the five white LEDs form a horizontal row across the middle of the board, LED39, LED16, LED15, LED14, LED13 from left to right; LED23, LED22, LED21 form a shorter row below it, left to right; LED29-LED32 form a diagonal above the white row, running down to the right from LED29; LED5, LED6, LED7, LED8 and LED24 form a diagonal along the top edge, running down to the right from LED5 at the upper left; LED44-LED48 form a diagonal along the bottom edge, rising to the right from LED44 at the lower left. The letters printed beside the LEDs are the ones listed above.

| Item | Qty | Part number | Ref. designators | Description (value, device) |
| --- | ---: | --- | --- | --- |
| A–B | 1 | 511-5046-00 | — (printed blank) | Mini-Playfield LED Lamp PCB Assembly (Items A PCB + Items B Spacers) |
| A | 1 | 520-5264-00 | — (printed blank) | Mini-Playfield LED Lamp PCB (includes Items A-1 – A-12) |
| A-1 | 11 | — (printed blank) | R3, R27, R30, R31, R32, R33, R34, R35, R36, R37, R38 | 1K Ω Resistor SMT, R-US_R1206W |
| A-2 | 4 | — (printed blank) | R10, R11, R12, R13 | 3.3 Ω Resistor SMT, R-US_R1206W |
| A-3 | 3 | — (printed blank) | R26, R28, R29 | 10K Ω Resistor SMT, R-US_R1206W |
| A-4 | 9 | — (printed blank) | R1, R2, R4, R5, R6, R17, R18, R19, R20 | 62 Ω Resistor SMT, R-US_R1206W |
| A-5 | 4 | — (printed blank) | IC1, IC2, IC3, IC4 | 74ACT574D SMD |
| A-6 | 10 | — (printed blank) | LED5, LED6, LED7, LED8, LED24, LED44, LED45, LED46, LED47, LED48 | LED Amber Omron LA E65B, LEDP-LCC-4 |
| A-7 | 5 | — (printed blank) | LED13, LED14, LED15, LED16, LED39 | LED White Omron LW 67C, LEDP-LCC-4 |
| A-8 | 7 | — (printed blank) | LED21, LED22, LED23, LED29, LED30, LED31, LED32 | LED Yellow Omron LY E65B, LEDP-LCC-4 |
| A-9 | 2 | — (printed blank) | T1, T2 | MMBT3904 Transistor, NPN SOT23 BEC |
| A-10 | 1 | — (printed blank) | IC5 | ULN2003AD Transistor |
| A-11 | 1 | — (printed blank) | C6 | 22uF Capacitor, CPOL-USE2.5-6 |
| A-12 | 5 | — (printed blank) | C1, C2, C3, C4, C5 | .1uF Capacitor, C-USC0603 |
| A-13 | 1 | — (printed blank) | J1 | 1-640457-2 Right Angle Header |
| B | 5 | 254-5007-02 | — (printed blank) | Spacer, Slf. Rtn. 1/4" White |

Printed note under the table: "Items A+ B secured to playfield by #6 X 3/4" SHWH AB (Zinc) (Qty. 1/per) (234-5003-00 )". The part-number column is printed blank for items A-1 to A-13 as printed on the page ("(includes Items A-1 – A-12)" is printed for item A although items up to A-13 follow).

## Printed values that differ between the two pages

- IC type: schematic "74AC574D" against parts list item A-5 "74ACT574D SMD".
- C6: schematic "47" (with a "+" polarity mark) against parts list item A-11 "22uF Capacitor, CPOL-USE2.5-6".
- LED24 (N): the schematic's caption "Yellow LEDs LY E65B" sits under the G E M N row, while the parts list item A-6 and the layout label LED24 as "Amber".
- Item A heading prints "(includes Items A-1 – A-12)" while an item A-13 (J1) is also listed.
