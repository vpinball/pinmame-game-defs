# Stern Wheel of Fortune (2007) — switch matrix and dedicated switches (manual transcription)

Status: **transcribed from the rendered factory page; checked again cell by cell against the rendered page.** This is a literal transcription. It makes no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Wheel Of Fortune Service Game Manual*, Stern Pinball, Inc., 2007 (downloaded 2027-01-01 from `https://www.ipdb.org/files/5254/Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf`) |
| Original PDF | `Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf` (204 pages) |
| PDF SHA-256 | `539b9b2bef7110cf6df4ca99f5466cda27bb4570eec794158ccf55e84528ce56` |
| Locator | PDF page **6**, printed label "DR. 4" (footer "Find-It-In-Front: Dr. Pinball"), headings "SWITCH MATRIX GRID [ #1 – #64 ] {Switch Locations : next page}" and "Dedicated Switches [ #D-1 – #D-32 ] {Dedicated Switch Locations : next page}"; the table is printed rotated 90 degrees on the sheet. Location drawing: PDF page **7**, printed label "DR. 5" |
| Method | Visual transcription of 250-450 dpi renders of PDF pages 6 and 7 (rotated upright and cropped into sections), cross-checked against the PDF text layer of page 6. |
| Blank-cell convention | `— (printed blank)` means the printed cell was visibly empty; it is never completed from a neighbouring row. |

Printed text is reproduced literally, with line breaks flattened to spaces (a printed hyphenated split such as `CONTEST-` / `ANT` is written `CONTEST-ANT`). The qualifiers `(4-BALL)`, `(VUK OPTO)`, `(STACK OPTO)` are printed in grey italic, `TROUGH JAM` in italic. Location words under part numbers are printed in light grey italic (`below playfield`, `above playfield`) or black italic (`2 per Asm.`, `In Cabinet`, `Coin Door`, `Cabinet Side`, `Flipper Asm.`, `Below P/F`, `Optional Kit`). `NOT USED` cells are shaded grey and show no visible part number or location word. No switch-matrix cell on page 6 is shaded or marked as an opto; the only opto indications there are the words `(VUK OPTO)`, `(STACK OPTO)` and `TRANS. / REC.` on switches 21 and 22. The opto legend is on page 7.

No `« D.O.T.S. »` mark is visible in any switch cell of the render. The PDF text layer carries invisible `« D.O.T.S. »` strings and invisible `180-0000-00` numbers and location words under `NOT USED` cells; these are not transcribed as printed content. The only visible D.O.T.S. text is the yellow-on-black bar under the grid: "« FOR MORE ABOUT DIODE ON TERMINAL STRIPS « D.O.T.S. », SEE SECTION 5, CHAPTER 2, PAGE 96. »"

Printed wire-colour legend ("Wire Color Abbreviations used:"): BLK Black, BLU Blue, BRN Brown, GRY Gray, GRN Green, LGN Light Grn., ORG Orange, PNK Pink, RED Red, TAN Tan, VIO Violet, WHT White, YEL Yellow.

## Matrix drive rows (CPU/Sound Board)

| Drive row | Switches | Printed drive transistor | Wire | Connector pin |
| --- | --- | --- | --- | --- |
| 01 | 1–16 | Q1 | GRN-BRN | J1-P1 |
| 02 | 17–32 | Q2 | GRN-RED | J1-P3 |
| 03 | 33–48 | Q3 | GRN-ORG | J1-P4 |
| 04 | 49–64 | Q4 | GRN-YEL | J1-P5 |

## Matrix return columns (CPU/Sound Board)

| Column | Printed IC | Wire | Connector pin |
| --- | --- | --- | --- |
| 01 | IC-U22A | WHT-BRN | J6-P9 |
| 02 | IC-U22B | WHT-RED | J6-P8 |
| 03 | IC-U22C | WHT-ORG | J6-P7 |
| 04 | IC-U22D | WHT-YEL | J6-P6 |
| 05 | IC-U16A | WHT-GRN | J6-P5 |
| 06 | IC-U16B | WHT-BLU | J6-P3 |
| 07 | IC-U16C | WHT-VIO | J6-P2 |
| 08 | IC-U16D | WHT-GRY | J6-P1 |
| 09 | IC-U36A | TAN-BLK | J12-P9 |
| 10 | IC-U36B | TAN-RED | J12-P8 |
| 11 | IC-U36C | TAN-ORG | J12-P7 |
| 12 | IC-U36D | TAN-YEL | J12-P6 |
| 13 | IC-U40A | TAN-GRN | J12-P4 |
| 14 | IC-U40B | TAN-BLU | J12-P3 |
| 15 | IC-U40C | TAN-VIO | J12-P2 |
| 16 | IC-U40D | TAN-WHT | J12-P1 |

## Switch matrix grid, switches 1–64

Switch number = 16 × (drive row − 1) + return column.

| SW. # | Literal printed name | Printed part number | Printed location / remarks |
| --- | --- | --- | --- |
| 1 | CENTER DRAIN (L.) EFT | 500-6227-04 | below playfield |
| 2 | CENTER DRAIN (R.) IGHT | 500-6227-03 | below playfield |
| 3 | NOT USED | — (printed blank) | grey shaded cell |
| 4 | NOT USED | — (printed blank) | grey shaded cell |
| 5 | NOT USED | — (printed blank) | grey shaded cell |
| 6 | LEFT RAMP MADE | 180-5087-00 | above playfield |
| 7 | M ( U ) LTI-BALL | 515-7568-04 | below playfield |
| 8 | ( M) ULTI-BALL | 515-7568-04 | below playfield |
| 9 | MULTI- ( B ) ALL | 515-7568-04 | below playfield |
| 10 | MULTI- B ( A ) LL | 515-7568-04 | below playfield |
| 11 | MULTI- BA ( L ) L | 515-7568-04 | below playfield |
| 12 | MULTI- BAL ( L ) | 515-7568-04 | below playfield |
| 13 | MU ( L ) TI-BALL | 515-7581-04 | below playfield |
| 14 | MULT ( I )-BALL | 515-7581-04 | below playfield |
| 15 | TOURNA-MENT START | 180-5174-00 | CABINET (white on black label); In Cabinet |
| 16 | START BUTTON | 180-5174-00 | CABINET (white on black label); In Cabinet |
| 17 | NOT USED | — (printed blank) | grey shaded cell |
| 18 | (4-BALL) TROUGH #4 (L) | 180-5119-02 | below playfield |
| 19 | (4-BALL) TROUGH #3 | 180-5119-02 | below playfield |
| 20 | (4-BALL) TROUGH #2 | 180-5119-02 | below playfield |
| 21 | (VUK OPTO) TROUGH #1 (R) | TRANS. / REC. TX 515-0173-00 RX 515-0174-00 | — (printed blank) |
| 22 | (STACK OPTO) TROUGH JAM | TRANS. / REC. TX 515-0173-00 RX 515-0174-00 | — (printed blank) |
| 23 | SHOOTER LANE | 180-5157-00 | below playfield |
| 24 | LEFT OUTLANE (TOP) | 500-6227-04 | below playfield |
| 25 | LEFT RETURN (LANE) | 500-6227-03 | below playfield |
| 26 | LEFT SLING-SHOT | 180-5054-00 | 2 per Asm. |
| 27 | RIGHT SLING-SHOT | 180-5054-00 | 2 per Asm. |
| 28 | RIGHT RETURN (LANE) | 500-6227-04 | below playfield |
| 29 | RIGHT OUTLANE (TOP) | 500-6227-03 | below playfield |
| 30 | LEFT BUMPER | 180-5015-04 | below playfield |
| 31 | RIGHT BUMPER | 180-5015-04 | below playfield |
| 32 | BOTTOM BUMPER | 180-5015-04 | below playfield |
| 33 | MINI-RAMP (LOCK) | 500-6227-03 | below playfield |
| 34 | NOT USED | — (printed blank) | grey shaded cell |
| 35 | NOT USED | — (printed blank) | grey shaded cell |
| 36 | RED CONTEST-ANT | 515-7568-02 | below playfield |
| 37 | YELLOW CONTEST-ANT | 515-7568-06 | below playfield |
| 38 | BLUE CONTEST-ANT | 515-7568-05 | below playfield |
| 39 | DROP TARGET FRONT | 520-5255-00 | below playfield |
| 40 | DROP TARGET MIDDLE | 520-5255-00 | below playfield |
| 41 | DROP TARGET BACK | 520-5255-00 | below playfield |
| 42 | L. (EFT) OUTLANE (BOTTOM) | 500-6227-04 | below playfield |
| 43 | R. (IGHT) OUTLANE (BOTTOM) | 500-6227-04 | below playfield |
| 44 | NOT USED | — (printed blank) | grey shaded cell |
| 45 | WILD CARD LANE | 500-6227-04 | below playfield |
| 46 | NOT USED | — (printed blank) | grey shaded cell |
| 47 | WHEEL HOME | 520-5283-00 | above playfield |
| 48 | NOT USED | — (printed blank) | grey shaded cell |
| 49 | NOT USED | — (printed blank) | grey shaded cell |
| 50 | SKILL SHOT MADE | 180-5087-00 | above playfield |
| 51 | RIGHT RAMP MADE | 500-6775-01 | above playfield |
| 52 | LEFT RAMP ENTER | 180-5087-00 | above playfield |
| 53 | CENTER RAMP MADE | 500-6775-01 | above playfield |
| 54 | NOT USED | — (printed blank) | grey shaded cell |
| 55 | NOT USED | — (printed blank) | grey shaded cell |
| 56 | NOT USED | — (printed blank) | grey shaded cell |
| 57 | LEFT ORBIT (TOP) | 500-6227-03 | below playfield |
| 58 | LEFT ORBIT (BOTTOM) | 500-6227-03 | below playfield |
| 59 | RIGHT ORBIT (TOP) | 500-6227-03 | below playfield |
| 60 | RIGHT ORBIT (BOTTOM) | 500-6227-04 | below playfield |
| 61 | MUL ( T ) I-BALL | 515-7581-04 | below playfield |
| 62 | NOT USED | — (printed blank) | grey shaded cell |
| 63 | NOT USED | — (printed blank) | grey shaded cell |
| 64 | NOT USED | — (printed blank) | grey shaded cell |

## Dedicated switches D-1 to D-32

Printed ground blocks: D-1 to D-16 "GROUND (BLK) J2-P1/11 & J3-P10"; D-17 to D-24 "GROUND (BLK) J13-P10". Both blocks are headed "CPU/SND Board". The IC label of the third block is printed `IC-41` (no "U").

| SW. # | Printed IC | Wire | Connector pin | Literal printed name | Printed part number | Printed location / remarks |
| --- | --- | --- | --- | --- | --- | --- |
| D-1 | IC-U2 | PNK-BRN | J2-P2 | LEFT COIN SLOT | 180-5204-00 | Coin Door |
| D-2 | IC-U2 | PNK-RED | J2-P3 | CENTER COIN SLOT | 180-5204-00 | Coin Door |
| D-3 | IC-U2 | PNK-ORG | J2-P4 | RIGHT COIN SLOT | 180-5204-00 | Coin Door |
| D-4 | IC-U2 | PNK-YEL | J2-P6 | FOURTH COIN SLOT | 180-5204-00 | Coin Door |
| D-5 | IC-U2 | PNK-GRN | J2-P7 | FIFTH COIN SLOT | — (printed blank) | IF USED (label) |
| D-6 | IC-U2 | PNK-BLU | J2-P8 | NOT USED | — (printed blank) | grey shaded cell |
| D-7 | IC-U2 | PNK-VIO | J2-P9 | NOT USED | — (printed blank) | grey shaded cell |
| D-8 | IC-U2 | PNK-GRY | J2-P10 | NOT USED | — (printed blank) | grey shaded cell |
| D-9 | IC-U4 | GRY-BRN | J3-P1 | L. (EFT) FLIPPER BUTTON | 180-5160-01 | Cabinet Side |
| D-10 | IC-U4 | GRY-RED | J3-P2 | LEFT FLIPPER E.O.S. | 180-5149-00 | Flipper Asm. |
| D-11 | IC-U4 | GRY-ORG | J3-P4 | R. (IGHT) FLIPPER BUTTON | 180-5160-01 | Cabinet Side |
| D-12 | IC-U4 | GRY-YEL | J3-P5 | RIGHT FLIPPER E.O.S. | 180-5149-00 | Flipper Asm. |
| D-13 | IC-U4 | GRY-GRN | J3-P6 | NOT USED | — (printed blank) | grey shaded cell |
| D-14 | IC-U4 | GRY-BLU | J3-P7 | NOT USED | — (printed blank) | grey shaded cell |
| D-15 | IC-U4 | GRY-VIO | J3-P8 | NOT USED | — (printed blank) | grey shaded cell |
| D-16 | IC-U4 | GRY-BLK | J3-P9 | NOT USED | — (printed blank) | grey shaded cell |
| D-17 | IC-41 | LGN-BRN | J13-P1 | TILT PENDULUM (PLUMB BOB) | — (printed blank) | See Sec. 4, Chp. 1, Pg. 45 for cab. parts |
| D-18 | IC-41 | LGN-RED | J13-P3 | SLAM TILT | 502-5032-00 | OPTIONAL (label); Optional Kit |
| D-19 | IC-41 | LGN-ORG | J13-P4 | TICKET NOTCH | 180-5119-02 | IF USED (label); Below P/F |
| D-20 | IC-41 | LGN-YEL | J13-P5 | NOT USED | — (printed blank) | grey shaded cell |
| D-21 | IC-41 | LGN-BLK | J13-P6 | BACK (GREEN BUTTON) | 180-5192-04 | Coin Door |
| D-22 | IC-41 | LGN-BLU | J13-P7 | MINUS (< / – RED BUTTON) | 180-5192-02 | Coin Door |
| D-23 | IC-41 | LGN-VIO | J13-P8 | PLUS (+ / > RED BUTTON) | 180-5192-02 | Coin Door |
| D-24 | IC-41 | LGN-GRY | J13-P9 | SELECT (BLACK BUTTON) | 180-5192-00 | Coin Door |
| D-25 | — (printed blank) | — (printed blank) | — (printed blank) | DIP (1)2345678 | — (printed blank) | SW. POS. #1 ON |
| D-26 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 1(2)345678 | — (printed blank) | SW. POS. #2 ON |
| D-27 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 12(3)45678 | — (printed blank) | SW. POS. #3 ON |
| D-28 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 123(4)5678 | — (printed blank) | SW. POS. #4 ON |
| D-29 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 1234(5)678 | — (printed blank) | SW. POS. #5 ON |
| D-30 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 12345(6)78 | — (printed blank) | SW. POS. #6 ON |
| D-31 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 123456(7)8 | — (printed blank) | SW. POS. #7 ON |
| D-32 | — (printed blank) | — (printed blank) | — (printed blank) | DIP 1234567(8) | — (printed blank) | SW. POS. #8 ON |

D-25 to D-32 are a separate block headed "CPU/SOUND BD. SW1 DIP SWITCH (located between Connectors J3/J13)"; no IC, wire or connector is printed for them.

## PDF page 7 (printed "DR. 5"): heading, legend and labels

Headings: "SWITCH LOCATIONS" / "{Switch Matrix Grid : previous page}". Menu graphics across the top: "GO TO DIAGNOSTICS MENU", "GO TO SWITCH MENU", "SWITCH TEST"; caption "SWITCH MENU: SWITCH, ACTIVE, SINGLE & SERVICE".

Legend:

- white box "= Switches above Playfield."
- black box "= Switches below Playfield."
- green box "= OPTO Switches (Pairs / "U")."

Side notes: "Switch Part Notes: ¥ Yen Coin Switch is 180-5091-00. Part Numbers which start with 515- or 500- include the bracket, target, and/or housing." and "Sw. D-17 Part Note: The Switch is comprised of a Hanger Bracket (535-5319-00) and Contact Wire (535-7563-01) located in the Cabinet." Below the wiring diagrams: "For more about Diode on Terminal Strips (DOTS), see Section 5, Chapter 2, Page 96."

Labels drawn on the playfield drawing, by box style:

- White boxes (above playfield): 6, 50, 52.
- Green-filled boxes (opto): 47; 51 (drawn twice); 53 (drawn twice).
- Black boxes with a green outline: a stacked pair reading `22` over `21` (drawn twice).
- Black boxes: 1, 2, 7, 8, 9, 10, 11, 12, 13, 14, 18, 19, 20, 23, 24, 25, 26 (drawn twice), 27 (drawn twice), 28, 29, 30, 31, 32, 33, 36, 37, 38, 39, 40, 41, 42, 43, 45, 57, 58, 59, 60, 61, D-9, D-10, D-11, D-12 (D-10 and D-12 have a white outline).

No label is drawn for 15 or 16, or for any dedicated switch other than D-9 to D-12.

The wiring diagrams on page 7 ("Typical Switch Wiring & Schematic") print "Column: Switch Drive Wire J1 GRN-XXX" and "Row: Switch Return Wire J6 or J12 WHT-XXX or TAN-XXX", which is the opposite use of "row" and "column" from the page 6 grid, where the J1 drive lines run as rows. "Dedicated Switch Schematic": "PNK-XXX, GRY-XXX or LGN-XXX Dedicated Switch Input Wire J2, J3 or J13", "N.O. Normally Open Switch Terminal", "COM. Common Switch Terminal", "BLACK Ground Wire J2-P1/11, J3-P10 or J13-P10".

## Uncertain readings

None.
