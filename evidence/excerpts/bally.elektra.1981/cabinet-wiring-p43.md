# Elektra schematic sheet, PDF page 43

- Source page: PDF page 43 (rendered at 300 dpi, 5100x3300)
- Drawing as printed in title block: Bally Manufacturing Corp., 2640 Belmont Avenue, Chicago, Illinois, "#1248"; NAME: "WIRING DIAGRAM-CABINET"; MATERIAL CODE: "ELEKTRA"; PART NO.: "W-1186-16" followed by a lowercase letter "c" (printed). The same PART NO. "W-1186-16 c" is repeated in a box at the top right corner of the frame. SCALE, FINISH and HARDENING boxes are crossed with a drawn "N/A"-like squiggle (handwritten, meaning unclear).
- Method: visual reading of 300 dpi render tiles
- Regions not read: none skipped. Wire routing between the left device columns and the right-hand bundle (the long vertical trunk with a branch per row) is not traced beyond the printed connector-pin labels. The "PI" label near the bottom left (a harness arrow, text "PI" [?], possibly "P1") was seen but not characterised.
- Convention on this sheet: each row ends at a boxed number (the wire code, e.g. [40]) followed by a connector-pin label. Boxed wire codes are written below in brackets. "*" (printed as an asterisk/star) marks an "AID TEST POINT" (note 3).

## Notes (printed, bottom left)
"NOTES: (CAUTION)
1. USE BALLY PART NO. E-713 FOR 115-120 VAC.
2. USE BALLY PART NO. E-713-1 FOR 220-240 VAC.
3. * INDICATES AID TEST POINT."
Also printed beside the door-plug table: "A7 CABINET ASS'Y. WIRING" and "NOTE: DIODES ARE IN4004, (E-587-6)" [?] (the "(E-587-6)" part number reading is slightly small).

## Title block details
DR BY "A.V." DATE 9-8-81; CK BY handwritten initials [?] DATE "9-8-8" [?] (cut/smudged); AP'D BY "J.D" DATE "9-28-8" [?] (last digit smudged); AP'D BY (second) handwritten initials [?] DATE "9/28" [?]. Tolerances: "FRACTIONS ± .008" [?], "DECIMALS ± .003" [?], "ANGLES ±" illegible [?]; "REMOVE ALL BURRS"; "DO NOT SCALE DRAWING". Change block (NO./LET./CHANGE/DATE/BY): no entries. Same proprietary notice as sheets 45 and 46.

## Cabinet switch and coil rows (left half), in drawn order top to bottom

### Coin lockout coil (top left)
- Device: "COIN LOCK OUT" coil "L1" with diode "CR1" across it.
- Top line: "+43 VDC" [40], "TO A2J2-4".
- Bottom line: [36], "A3J2-8".

### Switch matrix block (coin door / cabinet)
Strobe lines at the top of the switch bank: "ST1 *" [14] "A4J3-3" feeds the tops of SLAM (through diode CR12), COIN NO. 2, COIN NO. 1, COIN NO. 3. "ST0 *" [13] "A4J3-2" feeds CREDIT RESET through diode CR4.
Switches drawn left to right: SLAM, COIN NO. 2, COIN NO. 1, COIN NO. 3, CREDIT RESET.

Return lines (printed top to bottom):

| return label | boxed wire | connector-pin | what the drawing connects to it |
|---|---|---|---|
| I5 * | [25] | A4J3-14 | CREDIT RESET switch (via ST0 / CR4) |
| I0 * | [15] | A4J3-9 | COIN NO. 3 switch (via ST1) |
| I1 * | [65] | A4J3-10 | COIN NO. 1 switch (via ST1) |
| I2 * | [20] | A4J3-11 | COIN NO. 2 switch (via ST1) |
| I7 * | [30] | A4J3-16 | SLAM switch (via ST1 / CR12; the drawn line from the slam switch runs down the far left and across to this row) |
| I3 * | [21] | A4J3-12 | (nothing drawn on the left of this row; blank line) |
| I6 * | [27] | A4J3-15 | (nothing drawn on the left in this block; the I6 line appears again in the middle block under TILT) |
| I4 * | [23] | A4J3-13 | (nothing drawn on the left in this block; the I4 line appears in the middle block with LEFT FLIPPER BUTTON SWITCH) |

### General illumination, volume control, test switch
- "GEN. ILL. BUS (5.9 VAC)" bus with three lamps drawn below (three lamp/bulb symbols between the bus and a return line); bus line [38] "A2J2-6"; lamp return line [41] "A2J2-3".
- Remote volume control (potentiometer, labelled "REMOTE VOLUME CONTROL"): ends [80] "A8J2-2" and [70] "A8J2-1"; wiper line [50] "SPEAKER".
- "TEST SW." (pushbutton): one side to a line labelled "TEST SW. RETURN" [31] "A3J2-7"; other side [10] "A4J3-1".

## Middle column (centre of sheet)
- Speaker: "SPEAKER 8 Ω": [70] "A8J2-1" and [50] "REMOTE VOLUME CONTROL WIPER" (no connector pin printed on the second; the text is "REMOTE VOLUME CONTROL WIPER").
- "KNOCKER" coil with diode across it: [40] "A2J2-4" and [85] "A3J2-5".
- "ST1 *" [14] "A4J3-3" (strobe) feeds: SLAM switch via diode "CR11"; through diode "CR10" to the common node of the "TILT PLUMB BOB" and "TILT ROLL CAGE" switches (CR10 is drawn above the roll cage, and the plumb bob joins the node through the boxed [58] line), with capacitor "C1 .05" across the tilt pair. The plumb bob side line carries a boxed [58] label (the tilt lines have the box "58" printed above the plumb bob switch, no connector-pin printed beside it).
- Returns: "I6 *" [27] "A4J3-15" (tilt plumb bob / roll cage pair); "I7 *" [30] "A4J3-16" (slam via CR11); [20] "A3J2-2" (line leading to the LEFT FLIPPER SWITCH).
- Flipper block: [10] "A3J2-1" (to RIGHT FLIPPER SWITCH); "LEFT FLIPPER SWITCH" between [20] "A3J2-2" and [70] "A2J2-2"; "RIGHT FLIPPER SWITCH" between [10] "A3J2-1" and [70] "A2J2-2"; extra switch "LEFT FLIPPER BUTTON SWITCH" between "ST0 *" [13] "A4J3-2" and "I4 *" [23] "A4J3-13".

## DOOR PLUG table (bottom centre; caption "DOOR PLUG")
Columns (two side-by-side blocks): "TO" | "J1 PIN" | "TO" | "J1 PIN". 19 data rows: left block 9 rows, right block 10 rows.

Left block (9 rows):

| # | TO | J1 PIN |
|---|----|--------|
| 1 | A4J3-9 | 1 |
| 2 | A4J3-10 | 2 |
| 3 | A4J3-11 | 3 |
| 4 | A4J3-12 | 4 |
| 5 | A4J3-13 | 5 |
| 6 | A4J3-14 | 6 |
| 7 | A4J3-15 | 7 |
| 8 | A4J3-16 | 8 |
| 9 | A4J3-2 | 10 |

(pin 9 is not in the left block; it is the SPEAKER row in the right block. A small mark above the "3" of A4J3-2 [?] looks like a stray dot/digit.)

Right block (10 rows):

| # | TO | J1 PIN |
|---|----|--------|
| 1 | A4J3-3 | 11 |
| 2 | A2J2-4 | 15 |
| 3 | A3J2-8 | 16 |
| 4 | A2J2-6 | 17 |
| 5 | A2J2-3 | 18 |
| 6 | A4J3-1 | 19 |
| 7 | A3J2-7 | 20 |
| 8 | SPEAKER | 9 |
| 9 | A8J2-1 | 12 |
| 10 | A8J2-2 | 13 |

Pin 14 is not printed in either block. Row order within blocks is as printed (pin 9 SPEAKER appears after pin 20 in the right block).

## Power section (right half)
- "POWER ON/OFF" two-pole switch (dashed link): upper pole [80] to "SERVICE OUTLET" and on to "INTERLOCK SAFETY S.W." (note under it: "NOT USED ON ALL GAMES"); lower pole [50]. Left of the switch: [30] and [20] wires. Service outlet is drawn as a neon-lamp style outlet symbol.
- Dashed box (connector/plug, unlabelled) with "BRN" and "BLU" wire labels, then "FL1" (line filter) with "120 VAC", "EARTH GND", "120 VAC RETURN" terminals on the right; "VR1 (SEE NOTE)" varistor across the 120 VAC lines; "GND BRAID" with [40] at the filter case.
- "A2 POWER MODULE (AS 3071-X)": "J1" pins 1-12, fuse "F1-3ASB", transformer "T1" (primary taps and five secondary windings drawn).
- "VOLTAGE JUMPER COMBINATIONS" (printed): 115 VAC: 2-8, 3-6, 7-10; 120 VAC: 2-8, 4-6, 7-11; 220 VAC: 4-8, 7-9; 240 VAC: 4-8, 7-11. "VOLTAGE JUMPERS SHOWN FOR 115 VAC" (arrow to the dashed jumpers beside J1 pins 2-3-6-7-8-10).
- "MOUNTED ON POWER MODULE CHASSIS": "FLASHER TRIAC E-585-67" drawn as a triac with terminals 1, 3, 5. Its three terminals are labelled "27 A9J3-14 LOWER PANEL" (terminal 3), "40" (terminal 1) and "50" (terminal 5) where the lower-panel harness joins (wire 27 to A9J3-14). Text: "SEE W-1233 FOR PIN FUNCTIONS".
- Second triac block "TOP PANEL": terminals 3, 1, 5 labelled "60" (3), "40" (1), "50" (5), to "A5J2-1".

### Power-module output connectors (all pin lists as printed; boxed wire left of the pin)
Labels printed: "CABINET J2", "PLAYFIELD J1", "BACKBOX J4", "BACKBOX J3".

CABINET J2 (6 pins):

| pin | boxed wire | label |
|-----|------------|-------|
| 1 | 40 | POWER LINE GND |
| 2 | 70 | FLIP SW RETURN |
| 3 | 41 | G.I. RETURN |
| 4 | 40 | +43 BUSS |
| 5 | (N/U, no wire) | (blank) |
| 6 | 38 | G.I. BUSS |

PLAYFIELD J1 (9 pins):

| pin | boxed wire | label |
|-----|------------|-------|
| 1 | 70 | G.I. BUSS |
| 2 | (N/U, no wire) | (blank) |
| 3 | 50 | G.I. RETURN |
| 4 | 10 | G.I. BUSS |
| 5 | 20 | SW. ILL. BUSS |
| 6 | 40 | G.I. RETURN |
| 7 | 60 | +43 BUSS |
| 8 | (N/U, no wire) | (blank) |
| 9 | 80 | (blank beside the pin; the label "G.I. FLASHER J1-6" is printed just below and right of pin 9) [?] |

BACKBOX J4 (9 pins):

| pin | boxed wire | label |
|-----|------------|-------|
| 1 | 50 | G.I. RETURN |
| 2 | 13 | A3J3-23 |
| 3 | 57 | A3J3-24 |
| 4 | 40 | G.I. RETURN |
| 5 | (N/U, no wire) | (blank) |
| 6 | 92 | A3J3-6 |
| 7 | (N/U, no wire) | (blank) |
| 8 | 10 | G.I. BUSS |
| 9 | 70 | G.I. BUSS |

BACKBOX J3 (12 pins):

| pin | boxed wire | label |
|-----|------------|-------|
| 1 | 56 | A3J3-10 |
| 2 | 18 | A5J4-2 |
| 3 | 51 | A5J4-1 |
| 4 | 58 | A5J4-11 |
| 5 | 52 | A3J3-21 |
| 6 | 82 | A3J3-22 |
| 7 | 50 | A3J3-3 |
| 8 | 30 | A3J3-5, A8J1-9 |
| 9 | 90 | A4J4-15 |
| 10 | 70 | A3J3-12, A8J1-10 |
| 11 | 20 | SW. ILL. BUSS |
| 12 | (N/U, no wire) | (blank) |

### Harness exits (bottom right)
Three arrows: "TO BACKBOX W-1187", "TO BACKBOX W-1187", "TO PLAYFIELD W-1192".
Left: a main bundle arrow labelled "PI" [?] entering from the left.

## What this sheet does not carry
No credit/coin counters, no display connector assignments (A1 credit display connections) and no self-test coin-door buttons other than "TEST SW." / "TEST SW. RETURN" appear on this sheet; the display connectors are on sheet 46 (W-1187-33). No "slam tilt" legend other than the SLAM switches above is printed here.
