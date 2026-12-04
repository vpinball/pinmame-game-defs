# Bally Elektra (1981) - drawing W-1192-33 c, WIRING DIAGRAM PLAYFIELD ELEKTRA

- Source file: `Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`
- Page: PDF page 44 (rendered at 300 dpi grayscale, 5100x3300 px)
- Drawing number: W-1192-33 c (title block "PART NO"); Bally game number printed "#1248"
- Method: visual reading of 300 dpi render tiles (crops of roughly 800-1100 px, upscaled 1.3x-6x). The Windows OCR was not used as a reading.
- Regions not read: the small-print copyright/proprietary notice in the title block header (illegible in the scan) and the left-hand tolerance/notes column of the title block (illegible, speckled). Everything else on the sheet was read.
- Conventions: `[?]` marks an uncertain reading with a one-line reason. "Printed #" means the glyph that looks like "#" or a slanted "≠" in the small matrix and lamp-list type; Note 3 of the NOTES block says "✱ INDICATES AID TEST POINT", and the glyph in the lamp lists (before the numbers 1-6) is a bold slanted asterisk/hash; it is written here as `*` in the lamp lists and as `#` in the matrix labels (the matrix labels use the small slashed-hash glyph; whether it is the same symbol as the Note 3 asterisk cannot be told from the scan [?]).
- Wire codes are the two-digit numeric colour codes as printed. A wire code in a rectangular box on the drawing is written `[nn]`.

---

## 1. Switch matrix (left side)

### 1a. Return rows (left edge, top to bottom)

Each return label (I0..I7) is printed at the far left, then a curved line to the wire code, a line to the connector pin, then the horizontal row line.

| Return | Wire code | Connector pin |
|---|---|---|
| I0 | 54 | A4J2-8 |
| I1 | 63 | A4J2-9 |
| I2 | 57 | A4J2-10 |
| I3 | 78 | A4J2-11 |
| I4 | 60 | A4J2-12 |
| I5 | 56 | A4J2-13 |
| I6 | 65 | A4J2-14 |
| I7 | 52 | A4J2-15 |

### 1b. Strobes (bottom left, top to bottom)

Printed as `<wire> -- <pin> -- ST n`.

| Strobe | Wire code | Connector pin |
|---|---|---|
| ST 0 | 51 | A4J2-1 |
| ST 1 | 70 | A4J2-2 |
| ST 2 | 93 | A4J2-3 |
| ST 3 | 53 | A4J2-4 |
| ST 4 | 31 | A4J2-5 |
| ST 5 | 72 | A4J4-8 |

Note: ST 5 is on A4J4-8 (printed "A4J4-8"), not A4J2.

### 1c. Column tracing (strobe line to drawn column)

There are six drawn columns left to right (C1..C6). Each column is a vertical line at the right of that column's diodes. At the bottom each vertical turns with a rounded corner (stair-stepping outward) into its strobe line. Traced by following the lines in the render:

| Drawn column | Position (L to R) | Strobe it connects to |
|---|---|---|
| C1 | leftmost (cells with switch at left, nearest the row labels) | ST 0 |
| C2 | second | ST 1 |
| C3 | third | ST 2 |
| C4 | fourth | ST 3 |
| C5 | fifth (the column with capacitors across the top-left cells) | ST 4 |
| C6 | rightmost (each switch sits directly on the end of the row line, no vertical drop from the row; the rightmost vertical, also continues upward past I0, see section 3) | ST 5 |

Tracing confidence: C1->ST0 and C2->ST1 are plain (the curves enter the ST 0 / ST 1 lines directly); C3->ST2, C4->ST3, C5->ST4, C6->ST5 each end in a rounded corner onto the matching horizontal strobe line, one after the other, with no crossings.

### 1d. Cell structure as drawn

- Cells C1-C5: from the row line a vertical drops (dot at the row junction), then a horizontal runs right through an open-contact switch symbol (two small circles with a slanted blade) then a diode, then a dot onto the column vertical.
- Cells C6: the switch sits on the row line itself (no drop), then a diode, then the C6 vertical.
- A capacitor, where drawn, is a vertical element hanging from the row line down to the node between the switch and diode (it is across the switch).
- Diode symbol: a bar and a triangle; the bar is on the switch side and the triangle apex points toward the bar, in every cell as drawn (polarity read at low zoom for the matrix, treat as [?]; the same shape reading is solid at high zoom for the A3J1-8 solenoid diode, see section 3).
- Contact symbol: every switch in the matrix is drawn as an open contact (two open circles, blade lifted). No normally-closed symbol is drawn anywhere in the matrix.
- Every one of the 48 positions (8 rows x 6 columns) has a switch symbol and a diode drawn. There is no position with "no switch drawn".

### 1e. Matrix cells (printed order: by return row, then strobe column left to right)

Labels are the literal text under the switch symbol, line breaks shown with ` / `. A line spelled with printed spaces inside a token (such as "R O" or "E.O S") is kept as printed.

| Return | Strobe col | Label (literal) | Diode | Capacitor across | Contact |
|---|---|---|---|---|---|
| I0 | C1 / ST0 | OUTHOLE | drawn | none | normally open |
| I0 | C2 / ST1 | (switch drawn, no label) | drawn | none | normally open |
| I0 | C3 / ST2 | LOWER LEVEL / FLIPPERS / E.O S | drawn | none | normally open |
| I0 | C4 / ST3 | RIGHT SPINNER & / LOWER LEVEL / RIGHT R O  BUTTON | drawn | none | normally open |
| I0 | C5 / ST4 | LEFT SIDE / #1 TARGET / (BOTTOM) | drawn | capacitor drawn | normally open |
| I0 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I1 | C1 / ST0 | LEFT AND RIGHT / OF OUTHOLE | drawn | none | normally open |
| I1 | C2 / ST1 | (switch drawn, no label) | drawn | none | normally open |
| I1 | C3 / ST2 | 1ST INLINE / DROP / TARGET | drawn | none | normally open |
| I1 | C4 / ST3 | LEFT SPINNER & / LOWER LEVEL / LEFT R O  BUTTON | drawn | none | normally open |
| I1 | C5 / ST4 | LEFT SIDE / #2 TARGET | drawn | capacitor drawn | normally open |
| I1 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I2 | C1 / ST0 | RIGHT / SAUCER | drawn | none | normally open |
| I2 | C2 / ST1 | (switch drawn, no label) | drawn | none | normally open |
| I2 | C3 / ST2 | 2ND INLINE / DROP / TARGET | drawn | none | normally open |
| I2 | C4 / ST3 | TOP RIGHT / 3 R.O. / BUTTONS | drawn | capacitor drawn | normally open |
| I2 | C5 / ST4 | LEFT SIDE / #3 TARGET | drawn | capacitor drawn | normally open |
| I2 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I3 | C1 / ST0 | TOP / SAUCER | drawn | none | normally open |
| I3 | C2 / ST1 | SHOOTER / LANE / ROLLOVER | drawn | capacitor drawn | normally open |
| I3 | C3 / ST2 | INLINE / BACK / TARGET | drawn | capacitor drawn | normally open |
| I3 | C4 / ST3 | TOP LEFT / 3 R.O. / BUTTONS | drawn | capacitor drawn | normally open |
| I3 | C5 / ST4 | LEFT SIDE / #4 TARGET | drawn | capacitor drawn | normally open |
| I3 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I4 | C1 / ST0 | (switch drawn, no label) | drawn | none | normally open |
| I4 | C2 / ST1 | RIGHT / OUTLANE | drawn | none | normally open |
| I4 | C3 / ST2 | #1 TOP TARGET & / LOWER LEVEL / #1 TARGET | drawn | capacitor drawn | normally open |
| I4 | C4 / ST3 | MIDDLE #1 TARGET & / LOWER LEVEL / #4 TARGET | drawn (faded) | capacitor drawn (faded print) [?] faded, switch and capacitor partly broken in the scan | normally open (faded) |
| I4 | C5 / ST4 | LEFT SIDE / #5 TARGET | drawn | capacitor drawn | normally open |
| I4 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I5 | C1 / ST0 | (switch drawn, no label) | drawn | none | normally open |
| I5 | C2 / ST1 | LEFT / OUTLANE | drawn | none | normally open |
| I5 | C3 / ST2 | #2 TOP TARGET & / LOWER LEVEL / #2 TARGET | drawn | capacitor drawn | normally open |
| I5 | C4 / ST3 | MIDDLE #2 TARGET & / LOWER LEVEL / #5 TARGET | drawn (faded) | capacitor drawn (faded print) [?] faded, only the dashed remains of the capacitor stem are clear | normally open (faded) |
| I5 | C5 / ST4 | TOP / SHOOTER LANE / R.O. BUTTON (2) | drawn | capacitor drawn (light print) | normally open (light print) |
| I5 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I6 | C1 / ST0 | 2X BONUS / (LOWER LEVEL) | drawn | none | normally open |
| I6 | C2 / ST1 | TILT | drawn | none | normally open |
| I6 | C3 / ST2 | #3 TOP TARGET & / LOWER LEVEL / #3 TARGET | drawn | capacitor drawn | normally open |
| I6 | C4 / ST3 | MIDDLE #3 TARGET & / LOWER LEVEL / #6 TARGET | drawn (faded) | capacitor drawn (faded print) [?] faded, switch and diode broken in the scan | normally open (faded) |
| I6 | C5 / ST4 | RIGHT / SLINGSHOT | drawn | none | normally open |
| I6 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |
| I7 | C1 / ST0 | SAUCER / (LOWER LEVEL) | drawn | none | normally open |
| I7 | C2 / ST1 | (switch drawn, no label) | drawn | none | normally open |
| I7 | C3 / ST2 | SPECIAL / ROLLOVER / BUTTON | drawn (faded) | capacitor drawn | normally open |
| I7 | C4 / ST3 | 10 POINT / REBOUND (2) | drawn (faded) | none | normally open (faded, blade and circles broken) |
| I7 | C5 / ST4 | LEFT / SLINGSHOT | drawn | none | normally open |
| I7 | C6 / ST5 | (switch drawn, no label) | drawn | none | normally open |

Capacitor count in the matrix: 17 cells (I0C5, I1C5, I2C4, I2C5, I3C2, I3C3, I3C4, I3C5, I4C3, I4C4, I4C5, I5C3, I5C4, I5C5, I6C3, I6C4, I7C3).

Printed glyph note: the numeral sign in "#1 TARGET" etc. is printed as a small slashed hash which can look like "=" or "≠"; read as "#" throughout.

---

## 2. General illumination block (bottom left) and NOTES

### 2a. G.I. block

Above the block, at the top of the boxes:

- `10 ---- A2J1-4 ---- 5 9 VAC.` (printed "5 9 VAC.", with a dot on the rail)
- `70 ---- A2J1-1` (directly under the first line)

The two lines feed a rail that turns down on the right. Two dashed boxes, each containing a triac-like symbol (two opposed triangle symbols with gate lines), are labelled with an arrow `MOUNTED ON POWER MODULE` (the arrow points to the lower dashed box; the text sits between the two boxes on the left).

Top dashed box (TOP PANEL):

- Inputs: `40 - A2J1-6` and `50 - A2J1-3` (both with double-chevron connector marks).
- Outputs: three double-chevron outputs on the right; the upper two are joined by a dot and run to the lamp symbol labelled `GEN. ILLUM.`; the third goes to an arrow `1A17J1-4` with label `TOP PANEL`.
- The `GEN. ILLUM.` lamp (circle) hangs from the 5 9 VAC rail on the right.

Lower dashed box (LOWER PANEL):

- Inputs: `40 - A2J1- 6` and `50 - A2J1 3` (the hyphen before the 3 is not printed in this copy).
- Outputs: the same three outputs; the upper two join to the lower `GEN. ILLUM.` lamp; the third goes to an arrow `2A17J1-4` with label `LOWER PANEL`.
- A leader line from `MOUNTED ON POWER MODULE` points at the lower box.

The left vertical bracket joins the 70 line, both input pairs, and continues down to the left-pointing arrow at the page's left edge (the arrow is printed beside `PLAYFIELD A6` at the bottom of the matrix region; the words `PLAYFIELD A6` are printed to the right of that arrow, in large type).

### 2b. NOTES block (verbatim)

```
NOTES

1. INDICATES NOT USED
2. N/U = NOT USED ON PLAYFIELD
3. ✱ INDICATES AID TEST POINT
4. COIL DIODES ARE IN4004 (E-587-6) SWITCH DIODES ARE IN4148 (E-587-14)
   ALL CAPACITORS ARE .05 MFD. (E-586-80)
5. GERMANY ONLY - CAPACITOR .01 MFD. @ 500 V. (E-586-65)
```

Notes on the reading: the symbol in note 1 is not visible in the scan ("1. INDICATES NOT USED" starts with the number only; any symbol that should precede INDICATES is not printed in this copy). The symbol in note 3 is printed as a slanted asterisk (here ✱). "IN4004" and "IN4148" are printed with a capital letter I in this copy (read as printed, not "1N").

---

## 3. Solenoid section (top centre)

### 3a. Supply and expander-relay area (top)

- A heavy rule along the top of the section.
- Left of the section, the long vertical from the I0/ST5 column (C6) rises above the I0 row to a horizontal line at the top that goes left to a zig-zag resistor symbol, then a small empty rectangle, then a filled arrow pointing left. This is labelled by the text `SOLENOID EXPANDER RELAY` printed immediately to the right of the vertical, above I0. (Arrow pointing off-diagram at the left; no further label on the arrow.)
- A second vertical at the right of that text, with a dot at its top, drops all the way down the section to the lower-flipper level (see 3e).
- To the right of this second vertical, an unlabelled switch symbol drawn with a slanted blade (shown open) with two dots: its upper terminal is on the top horizontal line, its lower terminal is on a line that drops down to the junction on the `60 ---- A2J1-7` line.
- `60 ---- A2J1-7` is printed on the horizontal line at the left of the flipper block; it connects at a dot to the short drop from the slanted contact, and the line continues right through the whole section, ends up at the `1A S.B.` fuse (symbol: sinuous fuse with two dots, label `1A S.B.`), after which `30` is printed, and the line goes down the right edge of the section.
- The top horizontal line carries the text `+43 VDC` and `60` (printed `+43 VDC   60`) between the first two flipper coils, and a box `[67]` sits on this top line (between the second and third flipper coils, at the top). The top line drops at dots to the top of each flipper coil block (to the "top" node of each flipper coil assembly) and turns down at the right to the TOP RIGHT FLIPPER coil.
- No connector or pin number is printed on the `[67]` box or on the `+43 VDC` text; `[67]` is a boxed wire code.

### 3b. The four upper flipper circuits (top row, left to right)

Each flipper circuit is drawn identically in outline: a coil with two windings in series (the upper winding drawn larger), a diode drawn across each winding (triangle with a bar), a contact between the coil top and the junction between the two windings (open-circle terminals with blade and a small triangle), and a capacitor in parallel with that contact. An arrow from `SEE NOTE 5` (printed at the right end of the horizontal line that carries the arrows) points at each capacitor. The "SEE NOTE 5" line is the horizontal line at the level of the coil tops that runs left to right across all four circuits. In every circuit the top of the coil is on the `+43 VDC` top line via a vertical drop with a dot.

| Printed coil label | Position | Contact label printed | Bottom of coil connects to |
|---|---|---|---|
| LEFT FLIPPER | first | `N.C.` printed beside the contact | node shared with the diode to `40 ---- A3J1-8` and with the left terminal of the `N.O.` contact labelled `LEFT FLIPPER` |
| TOP LEFT FLIPPER | second | no label printed beside the contact | the right terminal of the `N.O.` `LEFT FLIPPER` contact, through box `[85]` |
| RIGHT FLIPPER | third | `N.C.` printed beside the contact | node shared with the `E-587-22 3A DIODE (4)` leading to `70 ---- A3J1-9` and with the left terminal of the `N.O.` contact labelled `RIGHT FLIPPER` |
| TOP RIGHT FLIPPER | fourth | no label printed beside the contact | the right terminal of the `N.O.` `RIGHT FLIPPER` contact, through box `[83]` |

Details of the lower connections:

- `40 ---- A3J1-8` then a diode (bar on the connector side, triangle apex toward the bar), then a node on the vertical under the LEFT FLIPPER coil. From that node a horizontal runs right through a contact labelled `N.O.` with text `LEFT FLIPPER` beneath it, then through a box `[85]`, then up to the bottom of the TOP LEFT FLIPPER coil.
- `70 ---- A3J1-9` runs right to a diode (bar on the connector side, triangle apex toward the bar), with the text `E-587-22` / `3A DIODE` / `(4)` printed beneath the diode (printed "E··587-22", i.e. "E-587-22"), then to a node under the RIGHT FLIPPER coil. From that node a horizontal runs right through a contact labelled `N.O.` with text `RIGHT FLIPPER` beneath, then through box `[83]`, then up to the bottom of the TOP RIGHT FLIPPER coil.
- The diode on the `40` line has no part number printed; the "(4)" next to E-587-22 indicates four of that diode (the text is printed under the A3J1-9 diode only, read as covering the four flipper-feed diodes; the drawing does not say which four [?] only the A3J1-9 diode is annotated).
- The contacts labelled `N.O.` are drawn with filled terminal dots and a lifted blade (open) in the solenoid section; the `N.C.` contacts are drawn with open-circle terminals and a blade with a small triangle.

### 3c. Outhole kicker and other coils fed from the 30 line

All of these coils are drawn as a coil with a diode across it (triangle with bar). The top ends of the coils go to a bus on the 30 vertical (the vertical at the right edge of the solenoid section, fed from the `1A S.B.` fuse, wire `30`). The coil bottoms go to the wire shown.

Upper group (top of the coil on the bus line near `95 ---- A3J1-5`'s level):

| Printed coil name | Wire code and pin feeding the coil bottom |
|---|---|
| OUTHOLE KICKER | the bottom goes down and left along a long horizontal to `95 ---- A3J1-5` (the line printed `95 ---- A3J1-5` runs to the right and joins this at the right edge) |
| GATE | `81 ---- A3J5-7` |
| TOP SAUCER | `78 ---- A3J5-11` |
| RIGHT SLINGSHOT | `80 ---- A3J5 12` (printed with a space, not a hyphen, before 12) |

Lower group (top of the coil on a bus at the right to the 30 vertical; bottoms to the left):

| Printed coil name | Wire code and pin feeding the coil bottom |
|---|---|
| RIGHT SAUCER | `71 ---- A3J5-9` |
| INLINE DROP TARGET RESET | `74 ---- A3J5-15` |
| SAUCER (LOWER PANEL) | `67 ---- A3J5-13` |
| LEFT SLINGSHOT | top of the coil goes up and left (long line) to `85 ---- A3J5-10`; the bottom goes down and right to the right vertical (30) |

Tracing confidence: the Right Saucer, Inline Drop Target Reset and Saucer (Lower Panel) bottoms were matched to 71, 74 and 67 by following each line's vertical position from the coil to the left; the Left Slingshot is the only coil whose top (not bottom) takes the numbered wire; the coil label sits to the left of its coil in every case. The Outhole Kicker bottom return to the 95 line was matched by line height and shape; the line printed `95 ---- A3J1-5` is the long line at the 95 level which at its right end joins the right vertical beside the outhole kicker [?] the right end junction of the 95 line could be on the 30 vertical or only adjacent to it.

Coil quantities and part numbers are not printed for these coils.

### 3d. The five-coil group near the bottom centre (no names printed)

Five coils in a row, each with a diode in series at the top and a diode across the coil. No coil has a printed name.

- Feeds: `71 ---- A3J2-10`, `78 ---- A3J1-2`, `74 ---- A3J1-3` (all three printed as shown).
- Coil 1 (leftmost) and coil 2: bottoms joined and go to `71 ---- A3J2-10`.
- Coil 3 and coil 4: bottoms joined and go to `78 ---- A3J1-2`.
- Coil 5 (rightmost): bottom goes to `74 ---- A3J1-3`.
- Tops: the series diodes of coils 1, 3, 4 and 5 are on a common line; coil 2's series diode goes up to a jumper line that runs right and drops onto the same common line at coil 4. No external connection of this common top line is drawn in the region (it does not connect to any other printed wire) [?] the top bus has no visible feed in this region.
- Beside the fifth coil, to its right: `SELF TEST PUSH BUTTON FOR LOWER FLIPPERS`, drawn as a slanted-blade switch (open) between two dots. Its upper terminal is on a horizontal to `82` (J1 pin 2 area) and its lower terminal on a horizontal to `80` (J1 pin 3 area) (wire codes printed beside black dots at the J1 table), see section 5.

### 3e. Lower-level flippers

A second pair of flipper circuits, below the coil block above, printed `LEFT FLIPPER (LOWER LEVEL)` and `RIGHT FLIPPER (LOWER LEVEL)` (each label spans two lines; the "(LOWER LEVEL)" is on its own line). Each has the same outline as the upper flippers: two windings in series, a diode across each winding, a contact (no `N.C.` label printed) between the coil top and the winding junction, and a capacitor across the contact. A `SEE NOTE 5` text and two arrows point at the two capacitors from a horizontal line above (one arrow per capacitor).

- Coil tops: both on a horizontal line from the second vertical (dot at the top of the section, the one just right of the `SOLENOID EXPANDER RELAY` text) which runs down and right across with a box `[81]` printed on it; the line drops at a dot onto the top of the left coil and at its right end onto the top of the right coil.
- LEFT FLIPPER (LOWER LEVEL) bottom: down to a diode (bar on the connector side, triangle apex toward the bar) then `40 ---- A3J1-8`. The wire printed is `40 ---- A3J1-8`, same as the upper left flipper.
- RIGHT FLIPPER (LOWER LEVEL) bottom: down to a diode (same orientation) then `70 ---- A3J1-9`.
- No `N.O.` flipper-button contact is drawn in the lower-level circuits.

---

## 4. G.I. flasher driver blocks (A17), bottom centre

Two connector blocks drawn side by side, each a tall narrow rectangle with pin numbers 1-6 inside and a wire-code stub on the left of each pin, with a description on the right. A round lamp symbol labelled `G.I. FLASHER LITE` (printed `G.I.` / `FLASHER` / `LITE`) is attached left of each block, its top joined at a dot to a wire stub and its bottom to the bottom rail.

### 4a. 2A17-J1 (left block), caption `GI FLASHER DRIVER (ON LOWER PANEL)`

| Pin | Wire code (left side) | Printed description (right side) |
|---|---|---|
| 1 | `N U` | (blank) |
| 2 | 20 | SW. ILL. BUSS A2J1-5 |
| 3 | 27 | LAMP DRIVER BRD. SCR. A9J3-14 [?] the "9" in "A9J3" could be a 5 (compare the other block's "A5J2-1"); read as 9 |
| 4 | 23 | TRIAC GATE (MTD. ON POWER MODULE) |
| 5 | `KEY` | (blank) |
| 6 | 80 | GND A2J1-9 |

The lamp `G.I. FLASHER LITE` for this block is joined at a dot to the 27 wire stub (pin 3).

### 4b. 1A17-J1 (right block), caption `GI FLASHER DRIVER (ON TOP PANEL)`

| Pin | Wire code (left side) | Printed description (right side) |
|---|---|---|
| 1 | `N U` | (blank) |
| 2 | 20 | SW. ILL. BUSS A2J1-5 |
| 3 | 60 | LAMP DRIVER BRD. SCR A5J2-1 (no period after SCR in this copy; the trailing "1" is a blurry glyph) |
| 4 | 21 | TRIAC GATE (MTD. ON POWER MODULE) |
| 5 | `KEY` | (blank) |
| 6 | 80 | GND A2J1-9 |

The lamp `G.I. FLASHER LITE` for this block is joined at a dot to the 60 wire stub (pin 3).

(The "A2J1-5" and "A2J1-9" strings print the digit 1 as a blurry bar in the scan; read as A2J1-5 and A2J1-9.)

---

## 5. J1 solenoid expander A15 (right of the 1A17 block)

Printed as a connector rectangle labelled `J1`, with a boxed `20` stub at pin 1, wire stubs on the left, pin numbers inside, descriptions on the right. Caption beneath: `SOLENOID EXPANDER A15` (the "N" in EXPANDER prints as a mark in the scan).

| Pin | Wire code (left stub) | Printed description |
|---|---|---|
| 1 | `[20]` (boxed) | SW. ILL BUSS |
| 2 | 82 (with a dot) | SCR ANODE LAMP DRIVER |
| 3 | 80 (with a dot) | GND |
| 4 | (stub, no code printed) | N U |
| 5 | 81 | 81 SOL. BUSS |
| 6 | (stub, no code printed) | KEY |
| 7 | 67 | 67 SOL. BUSS |
| 8 | (stub, no code printed) | N U |
| 9 | 60 | 43 VDC. SOL. BUSS |
| 10 | (stub, no code printed) | N U |

The `SELF TEST PUSH BUTTON FOR LOWER FLIPPERS` switch connects its two terminals to the 82 and 80 stubs at pins 2 and 3. A vertical from the 82 node runs down to a circle (lamp-like round symbol, no label) in the bundle left of J1.

---

## 6. Lamp section (right side)

All lamps are drawn as circles. In the A5J1 and A5J3 columns each row's lamp circle is on the row line, with the right end of the row line on a common vertical bus (dot per row). The text `5.4 VDC` is printed to the right of the A5J1 bus, at the level of the second row (5K BONUS).

### 6a. A5J1 list (top right, top to bottom, 25 rows)

Each row: `<wire> ---- <pin> <description>`.

| # | Wire code | Pin | Description (literal) |
|---|---|---|---|
| 1 | 58 | A5J1-18 | 1K BONUS |
| 2 | 60 | A5J1-19 | 5K BONUS |
| 3 | 57 | A5J1-17 | 9K BONUS |
| 4 | 12 | A5J1-23 | *1 TOP TARGET |
| 5 | 67 | A5J1-14 | *4 TOP TARGET ARROW |
| 6 | 13 | A5J1-15 | *1 BLUE TARGET (BOTTOM) |
| 7 | 15 | A5J1-16 | *1 MIDDLE LEFT TARGET |
| 8 | 78 | A5J1-28 | RIGHT SPINNER ARROW |
| 9 | 50 | A5J1-24 | A ELEKTRA (BACK BOX) |
| 10 | 75 | A5J1-25 | 2X BONUS |
| 11 | 91 | A5J1-26 | N/U |
| 12 | 53 | A5J1-27 | RIGHT OUTLANE SPECIAL |
| 13 | 41 | A5J1-1 | 2K BONUS |
| 14 | 43 | A5J1-9 | 6K BONUS |
| 15 | 51 | A5J1-8 | 10K BONUS |
| 16 | 45 | A5J1-3 | *2 TOP TARGET |
| 17 | 52 | A5J1-2 | *5 TOP TARGET ARROW |
| 18 | 23 | A5J1-10 | *2 BLUE TARGET |
| 19 | 34 | A5J1-7 | *2 MIDDLE CENTER TARGET |
| 20 | 25 | A5J1-6 | LEFT SPINNER ARROW |
| 21 | 48 | A5J1-5 | B ELEKTRA (BACK BOX) |
| 22 | 65 | A5J1-11 | 3X BONUS |
| 23 | 35 | A5J1-4 | N/U |
| 24 | 61 | A5J1-12 | LEFT OUTLANE SPECIAL |
| 25 | 30 | A5J1-13 | RIGHT SAUCER ARROW |

The asterisk-hash mark before the numbered target lamps (rows 4-7, 16-19) is the Note 3 AID test point mark; it is printed attached to the number as shown.

### 6b. A5J3 list (right, below a gap, top to bottom, 23 lamp rows + 1 bus row)

| # | Wire code | Pin | Description (literal) |
|---|---|---|---|
| 1 | 52 | A5J3-26 | 3K BONUS |
| 2 | 36 | A5J3-25 | 7K BONUS |
| 3 | 67 | A5J3-19 | 20K BONUS |
| 4 | 13 | A5J3-17 | *3 TOP TARGET |
| 5 | 25 | A5J3-16 | *6 TOP TARGET ARROW |
| 6 | 98 | A5J3-23 | *3 BLUE TARGET |
| 7 | 40 | A5J3-27 | *3 MIDDLE RIGHT TARGET |
| 8 | 30 | A5J3-21 | C ELEKTRA (BACK BOX) |
| 9 | 78 | A5J3-20 | 5X BONUS |
| 10 | 23 | A5J3-22 | SAME PLAYER SHOOT AGAIN |
| 11 | 72 | A5J3-24 | LEFT OUTLANE 10 UNITS |
| 12 | 10 | A5J3-1 | 4K BONUS |
| 13 | 21 | A5J3-12 | 8K BONUS |
| 14 | 53 | A5J3-15 | BONUS SPECIAL |
| 15 | 20 | A5J3-11 | 10 ELEKTRA UNITS |
| 16 | 15 | A5J3-9 | SPECIAL R.O. BUTTON |
| 17 | 35 | A5J3-13 | CREDIT INDICATOR |
| 18 | 14 | A5J3-4 | *5 BLUE TARGET |
| 19 | 95 | A5J3-2 | TOP SAUCER ARROW |
| 20 | 91 | A5J3-10 | D ELEKTRA (BACK BOX) |
| 21 | 56 | A5J3-18 | N/U |
| 22 | 81 | A5J3-3 | *4 BLUE TARGET |
| 23 | 84 | A5J3-14 | COLLECT BONUS GATE ARROW |
| bus row | 20 | A2J1-5 | FEATURE LAMP BUS (row line drawn straight to the bus, no lamp circle on this row) |

Reading notes: row 1's wire "52" and row 3's "67" are the same codes used elsewhere on the page (no conflict implied). Row 16 prints "SPECIAL R.O. BUTTON" with a speck under the A of SPECIAL. Row 10's description touches the lamp line ("SAME PLAYER SHOOT AGAIN-"), the final N is joined to the line.

The A5J3 bus runs down the right side and returns along the bottom as a long horizontal to the left, the same line that carries the A5J2 lamp bus.

### 6c. A5J2 list (bottom centre, top to bottom, 8 rows)

Each row line ends in a lamp circle on a common vertical bus on the right, with a horizontal from the top of that bus running right (to the `FEATURE LAMP BUS` line).

| # | Wire code | Pin | Description (literal) |
|---|---|---|---|
| 1 | 20 | A5J2-2 | N/U |
| 2 | 12 | A5J2-14 | *5 TOP R.O. BUTTON |
| 3 | 23 | A5J2-15 | *6 TOP R.O. BUTTON |
| 4 | 98 | A5J2-20 | *2 TOP R.O. BUTTON |
| 5 | 85 | A5J2-6 | *3 TOP R.O. BUTTON |
| 6 | 96 | A5J2-7 | *4 TOP R.O. BUTTON |
| 7 | 60 | A5J2-1 | TO AUX. DRIVER PIN 3 (PANEL) (the "(PANEL)" is in smaller type and the row line strikes through it) |
| 8 | 34 | A5J2-16 | *1 TOP R.O. BUTTON / (LEFT LANE) (second line `(LEFT LANE)` is indented under the description) |

Row 8's lamp circle has its line ending at the bus corner without a bus dot (the bus ends at this row).

The bundle of these eight wires turns at the bottom of its left vertical into a filled arrow pointing left, with the text `TO` over `1187-32` printed at the arrow (reads `TO 1187-32`).

---

## 7. Title block (bottom right)

| Field | Printed |
|---|---|
| Company | `Bally MANUFACTURING CORP.` with `2640 BELMONT AVENUE` / `CHICAGO ILLINOIS` |
| Game number | `#1248` |
| NAME (title) | WIRING DIAGRAM PLAYFIELD |
| MATERIAL | ELEKTRA |
| PART NO | W-1192-33 c (revision letter: lowercase `c`) |
| DR BY | M.T (handwritten), DATE 9-8-81 |
| CK BY | (signature or initials, not legible) DATE 9-8-81 |
| APD BY | J D (handwritten), DATE 9-28-81 (printed "9 28 81" in a box, looks like `92881`) |
| APD BY (second) | handwritten initials, DATE 9/28/81 [?] second approval date is hard to read, possibly 9-28-81 |
| PRINT CONTROL | (blank) |
| DIE SIZE - | C C |
| FT PER M - | (blank) |
| LBS PER M - | (blank) |
| ASSEM NO USED | (blank) |
| SCALE | (blank) |
| FINISH | (blank) |
| HARDENING | (blank) |
| CODE | (blank) |

The proprietary-rights paragraph above the title block is printed but illegible in this scan.
