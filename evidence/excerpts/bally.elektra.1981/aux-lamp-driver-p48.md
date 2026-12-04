# Elektra schematic sheet, PDF page 48

- Source page: PDF page 48 (rendered at 300 dpi, 5100x3300)
- Drawing as printed in title block: Bally Manufacturing Corp., 2640 Belmont Avenue, Chicago, Illinois, "# 1248"; NAME: "AUXILIARY LAMP DRIVER A9"; MATERIAL CODE: "ELEKTRA" (handwritten-style lettering); PART NO.: "W-1207-12" followed by a letter "c" (printed). The same PART NO. "W-1207-12 c" is repeated in a box at the top right corner of the frame. (This is the drawing that sheet 45 refers to with "TO W-1207-12".)
- Method: visual reading of 300 dpi render tiles
- Regions not read: none skipped. Component values and connector tables were each read from zoomed crops.
- The sheet title is the A9 auxiliary lamp driver schematic. The "ELEKTRA FEATURE DISPLAY 6A1" J1 connector block is a separate block at the lower left of the same sheet (see below). Reference designators are to be prefixed with "A9" (printed note 5).

## Title block details
DR. BY "T.J.B" [?] DATE 9-8-81; CK. BY handwritten initials [?] DATE 9-8-81; AP'D BY "J D" DATE 9-28-81; AP'D BY (second) handwritten initials [?] DATE "9/28/81" [?]; FINISH blank; HARDENING blank; PRINT CONTROL, DIE SIZE, C.C., FT PER M, LBS PER M blank; ASSEM NO USED blank; SCALE blank; change block (NO/LET/CHANGE/DATE/BY) empty. Same proprietary notice as sheets 43/45/46.

## NOTES (printed, bottom centre)
NOTES:
1. ALL RESISTORS ARE 1/4 W. ±5%.
2. VOLTAGES SHOWN ARE FOR GAME UP CONDITIONS.
3. *INDICATES "AID" TEST POINT
4. SCR'S ARE MCR-106-1, (E-585 29).
5. PREFIX ALL REFERENCE DESIGNATIONS WITH "A9"

## Harness exit labels
- Below the A9 J2/J3 lists: "TO PANEL W-1192-32" (arrow) and "TO INSERT" (arrow).
- Below the 6A1 J1 block: "TO W-1187-32" (arrow, pointing down). Below the A9 J1 (upper left) block: "TO W-1187-32" (arrow, pointing down).

## Left blocks

### A9 J1 (15 pins), upper left; header "A9 J1 TO"
Wire code left of the pin | pin | TO.

| pin | wire | TO |
|-----|------|----|
| 1 | 13 | A5J4-15 |
| 2 | 32 | A5J4-14 |
| 3 | 90 | A4J1-8 |
| 4 | 45 | A5J4-16 |
| 5 | (blank) | (blank) |
| 6 | (blank) | KEY |
| 7 | 23 | A5J4-6 |
| 8 | 63 | A5J4-7 |
| 9 | 71 | A5J4-5 |
| 10 | 74 | A5J4-4 |
| 11 | 84 | A5J4-3 |
| 12 | (blank) | (blank) |
| 13 | (blank) | (blank) |
| 14 | (blank) | (blank) |
| 15 | 58 | A5J4-11 |

Below this block: arrow "TO W-1187-32".

### "ELEKTRA FEATURE DISPLAY 6A1" J1 (20 pins), lower left; header "J1 TO"
Printed label above this block: "ELEKTRA FEATURE DISPLAY" and below it "6A1".

| pin | wire | TO |
|-----|------|----|
| 1 | 10 | A3J3-8 |
| 2 | (blank) | N/U |
| 3 | (blank) | N/U |
| 4 | 80 | A4J1-1 |
| 5 | 20 | A4J1-2 |
| 6 | 30 | A4J1-3 |
| 7 | 40 | A4J1-4 |
| 8 | 50 | A4J1-5 |
| 9 | 58 | A4J1-6 |
| 10 | 70 | A4J1-10 |
| 11 | (blank) | N/U |
| 12 | (blank) | N/U |
| 13 | 60 | A4J3-20 |
| 14 | (blank) | KEY |
| 15 | 31 | A4J4-8 |
| 16 | 54 | A4J1-28 |
| 17 | 38 | A4J1-27 |
| 18 | 25 | A4J1-26 |
| 19 | 51 | A4J1-25 |
| 20 | 45 | A3J3-17 |

Below this block: arrow "TO W-1187-32".
No text anywhere on this sheet states where the feature display is physically mounted; only the label "ELEKTRA FEATURE DISPLAY 6A1" and the "CLOUD & ELEKTRA RUN UP LITES" drawing (below) appear.

### "CLOUD & ELEKTRA RUN UP LITES" drawing (lower left, boxed)
Caption: "TOP (LOOKING AT BACKSIDE OF INSERT)" above a rectangle; caption below the rectangle: "CLOUD & ELEKTRA RUN UP LITES". The rectangle contains lamp symbols (circles with letters/digits) joined by lines, each line labelled with a two-digit number (wire code):
- D ... D : two circles marked "D" joined by an arc passing below the centre; number "91" printed above the arc [?] (reads "9I"/"91").
- C ... C : two circles marked "C" joined by a straight line; number "30".
- B ... B : two circles marked "B" joined by a line that curves around an empty circle (a plain circle, no letter, between the Bs); number "48" printed below the left part; a small stroke at the left B circle.
- A ... A : two circles marked "A" joined by a straight line; number "50".
- 4 ... 4 : two circles marked "4" joined by a diagonal line; number "60" (lower left of the drawing).
- 1 ... 1 : two circles marked "1" joined by a diagonal line; number "96" (lower right).
- 3 ... 3 : two circles marked "3" joined by a line; number "62" (bottom left).
- 2 ... 2 : two circles marked "2" joined by a line; number "95" (bottom right).
Arrangement: D, C, B, A at the top centre (D outermost); 4 at upper left and 1 at upper right below the A row; 3 at the bottom left and 2 at the bottom right.

## Centre: lamp driver logic (J1 control connector, U1-U5)
Control connector J1 (printed inputs), pin | label:
| pin | label |
|-----|-------|
| 11 | (printed "11" in a heavy/blotchy print "!!" [?]; connects to +5 with C1 .01 and test point TP1) |
| 3 | LAMP STROBE |
| 2 | AD0 |
| 1 | AD1 |
| 4 | AD2 |
| 8 | PD0 |
| 7 | PD1 |
| 6 | KEY |
| 5 | N/U |
| 12 | N/U |
| 9 | PD2 |
| 10 | PD3 |
| 13 | GND |
| 14 | GND |
| 15 | GND |

Printed order top to bottom on the sheet: (11), 3 LAMP STROBE, 2 AD0, 1 AD1, 4 AD2, 8 PD0, 7 PD1, 6 KEY, 5 N/U, 12 N/U, 9 PD2, 10 PD3, 13 GND, 14 GND, 15 GND. (Subscript digits in the names are written as in "ADo", "AD1" with lowercase o / 1 or I; read as AD0, AD1, AD2 and PD0..PD3.) "TP1" is drawn at the +5 line; "TP2" near the GND lines at the bottom.

Components (as printed):
- C1 ".01" from +5 to ground.
- R1-R4 "20K (X8)": series resistors on J1 pins 3, 2, 1, 4 respectively (R1 on LAMP STROBE, R2 AD0, R3 AD1, R4 AD2), each with an asterisk (test point) at the connector side.
- R5 "2.2M" to ground on the LAMP STROBE side (after R1).
- U1 "(E-620-134) MC14175B": CLK pin 9 (LAMP STROBE), D0 pin 4 (AD0), D1 pin 5 (AD1), D2 pin 12 (AD2), D3 pin 13 tied to ground; outputs Q0 pin 2, Q1 pin 7, Q2 pin 10; VDD pin 16 +5; R-bar pin 1 tied to +5; VSS pin 8.
- U2, U3, U4, U5 "(E-620-108) MC14028B (X4)": inputs A pin 10 / B pin 13 / C pin 12 (each printed with an asterisk, the A/B/C lines from U1 Q0/Q1/Q2 bussed to all four), D-bar pin 11 (asterisk). VDD pin 16 +5, VSS pin 8 ground. Outputs 0..6 on pins 3, 14, 2, 15, 1, 6, 7 each through a resistor to an SCR; output 7 on pin 4 goes to "N/U" on each chip.
- R6, R7, R8, R9 (each preceded by an asterisk): PD0 (J1 pin 8) via R6 to U2 D-bar pin 11; PD1 (pin 7) via R7 to U3 D-bar; PD2 (pin 9) via R8 to U4 D-bar; PD3 (pin 10) via R9 to U5 D-bar. The PD0 trace to U2 jogs up from the PD0 row; the other three run straight across.
- R10-R37 "2K (X28)": one per output. U2: R10-R16; U3: R17-R23; U4: R24-R30; U5: R31-R37 (in output order 0..6).
- Q1-Q28 "(E-585-29) MCR-106 (X28)": SCRs, one per output, order Q1-Q7 (U2), Q8-Q14 (U3), Q15-Q21 (U4), Q22-Q28 (U5). Anodes tie to the J2/J3 output pins; cathodes tie to a common ground line.

## Output connectors

### J2 (18 pins) with SCR numbers, in printed order (top to bottom); header "J2"
Q number is the SCR whose symbol sits on that row.

| row | SCR | pin | literal description |
|-----|-----|-----|---------------------|
| 1 | Q1 | 7 | 5K ELEKTRA BONUS |
| 2 | Q2 | 4 | 25K ELEKTRA BONUS |
| 3 | Q3 | 8 | 45K ELEKTRA BONUS |
| 4 | Q4 | 10 | #1 LEFT TAR. ARROW (LOWER PANEL) |
| 5 | Q5 | 9 | #4 RIGHT TAR. ARROW (LOWER PANEL) |
| 6 | Q6 | 6 | RIGHT R.O. BUTTON ARROW (LOWER PANEL) |
| 7 | Q7 | 5 | "*4 CLOUD" [?] glyph before the 4 is an asterisk-like symbol (probably "#4 CLOUD") |
| 8 | (none) | 1 | N/U |
| 9 | (none) | 2 | N/U |
| 10 | (none) | 3 | KEY |
| 11 | Q8 | 14 | 10K ELEKTRA BONUS |
| 12 | Q9 | 11 | 30K ELEKTRA BONUS |
| 13 | Q10 | 15 | 50K ELEKTRA BONUS |
| 14 | Q11 | 18 | #2 LEFT TAR. ARROW (LOWER PANEL) |
| 15 | Q12 | 17 | #5 RIGHT TAR. ARROW (LOWER PANEL) |
| 16 | Q13 | 13 | LEFT R.O. BUTTON ARROW (LOWER PANEL) |
| 17 | Q14 | 12 | "#3 CLOUD" (glyph before 3 looks like # or *) [?] |
| 18 | (none) | 16 | N/U |

(The three description fonts differ: bonus lines in a wide font, arrow lines in a small condensed font. Wording as printed; "R.O." printed "R O" with no period on the RIGHT R.O. BUTTON line [?].)

### J3 (20 pins) with SCR numbers, in printed order; header "J3"

| row | SCR | pin | literal description |
|-----|-----|-----|---------------------|
| 1 | Q15 | 8 | 15K ELEKTRA BONUS |
| 2 | Q16 | 3 | 35K ELEKTRA BONUS |
| 3 | Q17 | 9 | 100K ELEKTRA BONUS |
| 4 | Q18 | 11 | #3 LEFT TARGET ARROW (LOWER PANEL) |
| 5 | Q19 | 10 | #6 RIGHT TARGET ARROW (LOWER PANEL) |
| 6 | Q20 | 7 | TO SOL. EXPANDER J1-9 |
| 7 | Q21 | 4 | #2 CLOUD |
| 8 | (none) | 1 | N/U |
| 9 | (none) | 2 | KEY |
| 10 | Q22 | 15 | 20K ELEKTRA BONUS |
| 11 | Q23 | 12 | 40K ELEKTRA BONUS |
| 12 | Q24 | 16 | 2X ELEKTRA BONUS |
| 13 | Q25 | 18 | N/U |
| 14 | Q26 | 17 | TILT |
| 15 | Q27 | 14 | TO AUX. DRIVER PIN 3 (LOWER PANEL) |
| 16 | Q28 | 13 | #1 CLOUD |
| 17 | (none) | 5 | GND |
| 18 | (none) | 6 | GND |
| 19 | (none) | 19 | GND |
| 20 | (none) | 20 | GND |

Note the SCR rows Q25 (pin 18, "N/U") and Q20 (pin 7, "TO SOL. EXPANDER J1-9"): the SCR symbols are drawn on those rows as on every other output row.

## A9 J2 and A9 J3 harness connectors (right side), wire code per pin
Printed headers "A9 J2" and "A9 J3". Each lists pin | wire; a line from each wire code runs to one of two vertical trunk lines ("TO PANEL W-1192-32" and "TO INSERT"): the trunk assignment is drawn by which of the two trunk lines each wire joins; pins whose trunk was visibly the outer (second) line: J2 pin 5 (60), J2 pin 12 (62), J3 pin 4 (95), J3 pin 13 (96), J3 pin 17 (38) [?] (my reading of the drawn kinks, not printed text).

A9 J2 (18 pins):

| pin | printed |
|-----|---------|
| 1 | N/U |
| 2 | N/U |
| 3 | KEY |
| 4 | 15 |
| 5 | 60 |
| 6 | 45 |
| 7 | 10 |
| 8 | 51 |
| 9 | 54 |
| 10 | 80 |
| 11 | 18 |
| 12 | 62 |
| 13 | 40 |
| 14 | 12 |
| 15 | 52 |
| 16 | N/U |
| 17 | 43 |
| 18 | 57 |

A9 J3 (20 pins):

| pin | printed |
|-----|---------|
| 1 | N/U |
| 2 | KEY |
| 3 | 20 |
| 4 | 95 |
| 5 | N/U |
| 6 | N/U |
| 7 | 82 |
| 8 | 13 |
| 9 | 53 |
| 10 | 25 |
| 11 | 70 |
| 12 | 21 |
| 13 | 96 |
| 14 | 27 |
| 15 | 14 |
| 16 | 56 |
| 17 | 38 |
| 18 | N/U |
| 19 | N/U |
| 20 | N/U |

Cross-check (my comparison, not printed): these A9 J2/J3 wire codes agree with the rows of sheet 45 for the same pins (for example A9J2-7 wire 10 5K ELEKTRA BONUS, A9J3-17 wire 38 TILT, A9J3-7 wire 82 TO SOL. EXPANDER J1-9), except A9J3-18: sheet 45 prints wire 72 there with the description N/U, while this table prints the pin N/U with no wire.
