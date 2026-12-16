# NASCAR — Switch Matrix Grid and Dedicated Switches

Transcribed from `Nascar_Manual.pdf`, PDF page 6, the front-matter drawing printed `DR. 4`
("SWITCH MATRIX GRID, DEDICATED SWITCHES & LOCATIONS"), upper half: the 8 x 8 switch matrix grid and the
dedicated-switch column to its right. Every cell was read directly from a 150 dpi render of the born-digital page
(and cross-checked against the Inside Back Cover reprint on PDF page 229 and the Playfield Switch Wiring Diagram on
PDF page 137 / printed page 110). The location drawing in the lower half of the page is transcribed separately in
`switch-locations.md`.

Each matrix cell prints, on its top line, the switch number in a small box, then the mounting class (`Above P/F`,
`Below P/F`, `Above/Below`, `Backpanel`, `Cabinet Side`, `Coin Door` or `In Cabinet`); then the switch name over
two or three lines; and on its bottom line, after the row's `Sw. Part Number:` header, the part number. Names are
written here on one line, joined by single spaces. Cells carrying a vertical `DOTS` badge (`Diode On Terminal Strip`)
or `KIT` badge are noted in parentheses. The legend below the drawing reads: white box `= Switches above Playfield.`,
black box `= Switches below Playfield.`, grey box `= Switches not on Playfield.` The `NOT USED` cells are printed as
black blocks with a grey number box.

## Drive columns (header row)

| Column | Transistor | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | Q1 | GRN-BRN | CN5-P1 |
| 2 | Q2 | GRN-RED | CN5-P3 |
| 3 | Q3 | GRN-ORG | CN5-P4 |
| 4 | Q4 | GRN-YEL | CN5-P5 |
| 5 | Q5 | GRN-BLK | CN5-P6 |
| 6 | Q6 | GRN-BLU | CN5-P7 |
| 7 | Q7 | GRN-VIO | CN5-P8 |
| 8 | Q8 | GRN-GRY | CN5-P9 |

## Return rows (header column)

| Row | Receiver | Return wire | Connector |
| --- | --- | --- | --- |
| 1 | U400 | WHT-BRN | CN7-P9 |
| 2 | U400 | WHT-RED | CN7-P8 |
| 3 | U400 | WHT-ORG | CN7-P7 |
| 4 | U400 | WHT-YEL | CN7-P6 |
| 5 | U401 | WHT-GRN | CN7-P5 |
| 6 | U401 | WHT-BLU | CN7-P3 |
| 7 | U401 | WHT-VIO | CN7-P2 |
| 8 | U401 | WHT-GRY | CN7-P1 |

## Matrix cells

Switch number = (column - 1) x 8 + row.

| Sw. | Column / row | Mounting | Name as printed | Sw. Part Number |
| --- | --- | --- | --- | --- |
| 1 | 1 / 1 | Cabinet Side | LT BUTTON (UK ONLY) | 180-5160-00 |
| 2 | 1 / 2 | Coin Door | 4TH COIN SLOT | 180-5204-00 |
| 3 | 1 / 3 | Coin Door | 6TH COIN SLOT | Future Use |
| 4 | 1 / 4 | Coin Door | RIGHT COIN SLOT | 180-5204-00 |
| 5 | 1 / 5 | Coin Door | CENTER COIN SLOT / DBA | 180-5204-00 |
| 6 | 1 / 6 | Coin Door | LEFT COIN SLOT | 180-5204-00 |
| 7 | 1 / 7 | Coin Door | 5TH COIN SLOT | Future Use |
| 8 | 1 / 8 | Cabinet Side | RT BUTTON (UK ONLY) | 180-5160-01 |
| 9 | 2 / 1 | (no class printed) | NOT USED | (blank) |
| 10 | 2 / 2 | (no class printed) | NOT USED | (blank) |
| 11 | 2 / 3 | Below P/F | 4-BALL TROUGH #1 (LEFT) | 180-5119-02 |
| 12 | 2 / 4 | Below P/F | 4-BALL TROUGH #2 | 180-5119-02 |
| 13 | 2 / 5 | Below P/F | 4-BALL TROUGH #3 | 180-5119-02 |
| 14 | 2 / 6 | Below P/F | 4-BALL TROUGH VUK OPTO | See Sw. 14 Note |
| 15 | 2 / 7 | Below P/F | 4-BALL STACKING OPTO | See Sw. 15 Note |
| 16 | 2 / 8 | Above P/F | SHOOTER LANE | 180-5200-00 |
| 17 | 3 / 1 | Below P/F | TOP DROP TARGET (DOTS) | 180-5158-00 |
| 18 | 3 / 2 | Below P/F | MIDDLE DROP TARGET (DOTS) | 180-5158-00 |
| 19 | 3 / 3 | Below P/F | BOTTOM DROP TARGET (DOTS) | 180-5158-00 |
| 20 | 3 / 4 | Above P/F | WINDMILL MOTOR OPTO | See Sw. 20 Note |
| 21 | 3 / 5 | Backpanel | LEFT RAMP MAKE OPTO | See Sw. 21 Note |
| 22 | 3 / 6 | (no class printed) | NOT USED | (blank) |
| 23 | 3 / 7 | Above P/F | TRUCK RAMP KICKER | 180-5057-00 |
| 24 | 3 / 8 | Above P/F | RIGHT RAMP (TO) DIVERTER | 180-5010-04 |
| 25 | 4 / 1 | Below P/F | RIGHT ORBIT | 500-6227-02 |
| 26 | 4 / 2 | Below P/F | LEFT ORBIT | 500-6227-02 |
| 27 | 4 / 3 | Below P/F | PIT LOCK MIDDLE | 180-5179-00 |
| 28 | 4 / 4 | Below P/F | PIT LOCK TOP | 180-5178-00 |
| 29 | 4 / 5 | Below P/F | MIDWAY EJECT (DOTS) | 180-5116-01 |
| 30 | 4 / 6 | Below P/F | TRACK EXIT POPPER (DOTS) | 180-5116-01 |
| 31 | 4 / 7 | (no class printed) | NOT USED | (blank) |
| 32 | 4 / 8 | Above/Below | PIT LOCK BOTTOM (OPTO) | See Sw. 32 Note |
| 33 | 5 / 1 | Above P/F | LEFT SPINNER | 180-5010-04 |
| 34 | 5 / 2 | Above P/F | LOWER ACCELERATOR RIGHT (OPTO) | See Sw. 34 Note |
| 35 | 5 / 3 | Above P/F | LOWER ACCELERATOR MID. (OPTO) | See Sw. 35 Note |
| 36 | 5 / 4 | Below P/F | TEST CAR STANDUP X2 | 515-5162-06 |
| 37 | 5 / 5 | Above/Below | LOWER ACCELERATOR LEFT (OPTO) | See Sw. 37 Note |
| 38 | 5 / 6 | Below P/F | CAPTIVE BALL STANDUP | 500-5232-06 |
| 39 | 5 / 7 | Below P/F | CAR MECH DOWN | 180-5201-00 |
| 40 | 5 / 8 | Below P/F | TEST CAR | 180-5010-04 |
| 41 | 6 / 1 | (no class printed) | NOT USED | (blank) |
| 42 | 6 / 2 | Above P/F | RIGHT SPINNER | 180-5010-04 |
| 43 | 6 / 3 | Below P/F | RIGHT STANDUP | 500-5857-06 |
| 44 | 6 / 4 | Below P/F | CENTER STANDUP | 500-5857-06 |
| 45 | 6 / 5 | Below P/F | LEFT STANDUP | 500-5857-06 |
| 46 | 6 / 6 | (no class printed) | NOT USED | (blank) |
| 47 | 6 / 7 | Above P/F | UPPER ACCELERATOR TOP (OPTO) | See Sw. 47 Note |
| 48 | 6 / 8 | Above/Below | UPPER ACCELERATOR BOT. (OPTO) | See Sw. 48 Note |
| 49 | 7 / 1 | Below P/F | LEFT BUMPER | 180-5015-04 |
| 50 | 7 / 2 | Below P/F | RIGHT BUMPER | 180-5015-04 |
| 51 | 7 / 3 | Below P/F | BOTTOM BUMPER | 180-5015-04 |
| 52 | 7 / 4 | Below P/F | GARAGE VUK (DOTS) | 180-5116-01 |
| 53 | 7 / 5 | In Cabinet | SLAM TILT (OPT) (KIT) | 180- |
| 54 | 7 / 6 | In Cabinet | START BUTTON | 180-5174-00 |
| 55 | 7 / 7 | In Cabinet | TOURNAMENT START (KIT) | 180-5174-00 |
| 56 | 7 / 8 | In Cabinet | PLUMB BOB TILT | See Sw. 56 Note |
| 57 | 8 / 1 | Below P/F | LEFT OUTLANE | 500-6227-01 |
| 58 | 8 / 2 | Below P/F | LEFT RETURN LANE | 500-6227-02 |
| 59 | 8 / 3 | Below P/F | LEFT SLINGSHOT | 180-5054-00 (x2) |
| 60 | 8 / 4 | Below P/F | RIGHT OUTLANE | 500-6227-02 |
| 61 | 8 / 5 | Below P/F | RIGHT RETURN LANE | 500-6227-01 |
| 62 | 8 / 6 | Below P/F | RIGHT SLINGSHOT | 180-5054-00 (x2) |
| 63 | 8 / 7 | (no class printed) | NOT USED | (blank) |
| 64 | 8 / 8 | (no class printed) | NOT USED | (blank) |

Notes on printed cells:

- Cell 1 prints `180-5160-00` and cell 8 prints `180-5160-01` (both shaded grey for Cabinet Side / UK ONLY).
- Cell 53 (`SLAM TILT (OPT)`) and cell 55 (`TOURNAMENT START`) carry a vertical `KIT` badge and grey shading; cell 53's part number is cut off after `180-`.
- Cells 20 and 21 carry mounting classes `Above P/F` and `Backpanel` in the grid, whereas on the Playfield Switch Parts page (printed page 66) and location drawing switch 20 is the back-panel motor opto and switch 21 is the left-ramp opto.

## Dedicated switches (right-hand column)

Column header: `GROUND`, `BLK`, `CN6-P1, -P11`. Row headers: `IC U206 INPUTS`.

| Row | Wire | Connector | Label | Mounting | Name as printed | Sw. Part Number |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN6-P2 | DS-1 | on Cabinet Side | #1 LEFT FLIPPER BUTTON | 180-5160-00 |
| 2 | GRY-RED | CN6-P3 | DS-2 | Below Playfield | #2 LEFT FLIPPER E.O.S (End-of-Stroke) | 180-5149-00 on Flipper |
| 3 | GRY-ORG | CN6-P4 | DS-3 | on Cabinet Side | #3 RIGHT FLIPPER BUTTON | 180-5160-01 |
| 4 | GRY-YEL | CN6-P6 | DS-4 | Below Playfield | #4 RIGHT FLIPPER E.O.S. (End-of-Stroke) | 180-5149-00 on Flipper |
| 5 | GRY-GRN | CN6-P7 | DS-5 | (no class printed) | NOT USED | (blank) |
| 6 | GRY-BLU | CN6-P8 | DS-6 | on Coin Door | #6 VOLUME (RED BUTTON) (In Test: LEFT) | 180-5192-02 |
| 7 | GRY-VIO | CN6-P9 | DS-7 | on Coin Door | #7 SERV. CRED. (GREEN BUTTON) (In Test: RIGHT) | 180-5192-04 |
| 8 | GRY-BLK | CN6-P10 | DS-8 | on Coin Door | #8 BEGIN TEST (BLACK BUTTON) (In Test: ENTER) | 180-5192-00 |

## Footnotes (bottom right of DR. 4)

- `Switch Part Notes: ¥ Yen Coin Switch is 180-5091-00. Part Numbers which start with 515- or 500- include the bracket, target, and/or housing.`
- `Switches 14, 15, 18, 23 & 24 Part Note: Transmitter & Receiver OPTO PC Boards are used as Switches: Transmitter: 515-0173-00 (Sw. 14 & 15); Receiver: 515-0174-00 (Sw. 14 & 15); Transceiver: 500-6775-00 (Qty. 2/per) (Sw. 20, 21, 32, 34, 35, 37, 47 & 48 see Pages 148-151 for more details)` (Note: the bold heading retains the boilerplate "14, 15, 18, 23 & 24", while the body names the exact ten NASCAR opto switches: 14, 15, 20, 21, 32, 34, 35, 37, 47 & 48.)
- `Sw. 56 Part Note: The Switch is comprised of a Hanger Bracket (535-5319-00) and Contact Wire (535-7563-01) located in the Cabinet.`
- `Some Switch Diodes may be located under the playfield, in the Cabinet or Backbox on Terminal Strips or Diode Boards and not on the assemblies.`
- `DOTS: Diode On Terminal Strip, see Sec. 5, Chp. 2, Playfield Wiring.`
