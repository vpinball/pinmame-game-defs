# Stern Shrek (2008) — switch matrix and dedicated switches (manual transcription)

Status: **transcribed from the rendered factory page; not independently reviewed.** This is a literal transcription. It makes no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Shrek Pinball Service Game Manual*, Stern Pinball, Inc., February 2008, v1.0+ (downloaded 2026-11-27 from `https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf`) |
| Original PDF | `Shrek_Manual.pdf` (209 pages) |
| PDF SHA-256 | `7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a` |
| Locator | PDF page **6**, printed label "DR. 4" (the "Find-It-In-Front: Dr. Pinball" section), headings "SWITCH MATRIX GRID [#1 – #64] {Switch Locations on the next page}" and "Dedicated Switches (D-1 – D-32) {Dedicated Switch Locations on the next page}"; page is printed rotated 90 degrees on the sheet. Full-size repeat: PDF page **23**, same headings, printed vertical side text "FULL SIZE MATRIXES: FIND-IT-IN-FRONT (DR. 4 & DR. 6)" (compared below) |
| Location drawing | PDF page **7**, printed label "DR. 5", heading "SWITCH LOCATIONS {Switch Matrix Grid [#1 – #64] on the previous page}"; legend: white box = Switches above Playfield, black box = Switches below Playfield, green box = OPTO Switch Pairs above |
| Wiring diagrams | PDF pages **130** and **131**, printed "Section 5, Chapter 3", pages 106 and 107, headings "Cabinet Wiring Diagram" and "Coin Door Wiring Diagram": the dedicated-switch connector blocks only, transcribed from 220 dpi renders |
| Method | Visual transcription of 300 dpi renders of PDF pages 6, 7 and 23 (rotated upright and cropped into sections), cross-checked against the PDF text layer of pages 6 and 23 where one exists. The text layer of page 7 is font-garbage and was not used. |
| Blank-cell convention | `— (printed blank)` means the printed cell was visibly empty; it is never completed from a neighbouring row. |

Printed text is reproduced literally, including line breaks flattened to spaces (a printed hyphenated split such as `GODMO-` / `THER` is written `GODMO-THER`) and bracketed qualifiers such as `[STAND-UP]`. Under each switch name the grid prints the part number in bold and a location word in italics. The location words printed are `below playfield`, `above playfield`, `a / b playfield` (printed in light grey), `2 per Asm.`, `Front Molding`, `In Cabinet`, `below mini-pf`, `mini-playfield`, `Below P/F`, `Cabinet Side`, `Flipper Asm.`, `Coin Door`, `Optional Kit`. Cells whose name reads `NOT USED` are shaded grey in the printed grid and show no visible part number. The printed wire-colour legend is BLK Black, BLU Blue, BRN Brown, GRY Gray, GRN Green, LGN Light Grn., ORG Orange, PNK Pink, RED Red, TAN Tan, VIO Violet, WHT White, YEL Yellow.

Printed `« D.O.T.S. »` marks (white on a black or yellow-on-black label) are visible in the render on only two matrix cells: 13 and 64. The PDF text layer of pages 6 and 23 additionally carries invisible `« D.O.T.S. »` strings, invisible `180-0000-00` / `511-0000-00` part numbers and invisible location words under the `NOT USED` cells; those are not visible in the render and are not transcribed as printed content.

## Matrix drive rows (CPU/Sound board)

Printed row header: each drive row is a black block reading the row number, the transistor, the word `DRIVE` with a triangle, the wire and the connector pin.

| Drive row | Switches | Printed drive transistor | Wire | Connector pin |
| --- | --- | --- | --- | --- |
| 01 | 1–16 | Q1 | GRN-BRN | J1-P1 |
| 02 | 17–32 | Q2 | GRN-RED | J1-P3 |
| 03 | 33–48 | Q3 | GRN-ORG | J1-P4 |
| 04 | 49–64 | Q4 | GRN-YEL | J1-P5 |

## Matrix return columns (CPU/Sound board)

Printed column header: column number, IC, the word `RETURN` with a triangle, wire, connector pin; the block is labelled `CPU/ Sound Board`.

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

Switch number = 16 × (drive row − 1) + return column. Columns: printed switch name, printed part number, printed location word / marking. Printed qualifiers in parentheses at the top of a name cell (`(4-BALL)`, `(VUK OPTO)`, `(STACK OPTO)`) are printed in grey italic; `TROUGH JAM` is printed in italic.

| SW. # | Literal printed name | Printed part number | Printed location / marking |
| ---: | --- | --- | --- |
| 1 | BALL SAVER UP | 180-5010-04 | below playfield |
| 2 | BALL SAVER DOWN | 180-5010-04 | below playfield |
| 3 | LEFT ORBIT STAND-UP | 515-5162-08 | below playfield |
| 4 | RIGHT 2-BANK BOTTOM | 515-5162-08 | below playfield |
| 5 | RIGHT 2-BANK TOP | 515-5162-08 | below playfield |
| 6 | LEFT NEWTON ROLLOVER | 500-6227-01 | below playfield |
| 7 | RIGHT NEWTON ROLLOVER | 500-6227-02 | below playfield |
| 8 | GODMO-THER [S-UP] TARGET | 515-5967-04 | below playfield |
| 9 | 1-BANK DROP TARGET | 520-5252-01 | below playfield |
| 10 | FIONA [STAND-UP] TARGET | 515-5162-08 | below playfield |
| 11 | NOT USED | — (printed blank) | — (printed blank) |
| 12 | NOT USED | — (printed blank) | — (printed blank) |
| 13 | SWAMP EJECT | 180-5183-00 | « D.O.T.S. » mark; a / b playfield (light grey) |
| 14 | NOT USED | — (printed blank) | — (printed blank) |
| 15 | TOURNA-MENT START | 180-5119-03 | CABINET (black label); Front Molding |
| 16 | START BUTTON | 180-5174-00 | CABINET (black label); In Cabinet |
| 17 | NOT USED | — (printed blank) | — (printed blank) |
| 18 | (4-BALL) TROUGH #4 (L) | 180-5119-02 | below playfield |
| 19 | (4-BALL) TROUGH #3 | 180-5119-02 | below playfield |
| 20 | (4-BALL) TROUGH #2 | 180-5119-02 | below playfield |
| 21 | (VUK OPTO) TROUGH #1 (R) | TRANS. / REC. (grey) TX 515-0173-00, RX 515-0174-00 | below playfield |
| 22 | (STACK OPTO) TROUGH JAM | TRANS. / REC. (grey) TX 515-0173-00, RX 515-0174-00 | below playfield |
| 23 | SHOOTER LANE | 180-5157-00 | below playfield |
| 24 | LEFT OUTLANE | 500-6227-02 | below playfield |
| 25 | LEFT RETURN [LANE] | 500-6227-02 | below playfield |
| 26 | LEFT SLING | 180-5054-00 | 2 per Asm. |
| 27 | RIGHT SLING | 180-5054-00 | 2 per Asm. |
| 28 | RIGHT RETURN [LANE] | 500-6227-01 | below playfield |
| 29 | RIGHT OUTLANE | 500-6227--01 (printed with a double hyphen) | below playfield |
| 30 | TOP BUMPER | 180-5015-04 | below playfield |
| 31 | RIGHT BUMPER | 180-5015-04 | below playfield |
| 32 | BOTTOM BUMPER | 180-5015-04 | below playfield |
| 33 | LEFT RAMP MADE | 180-5087-00 | a / b playfield (light grey) |
| 34 | NOT USED | — (printed blank) | — (printed blank) |
| 35 | CASTLE GUARD | 180-5119-02 | above playfield |
| 36 | NOT USED | — (printed blank) | — (printed blank) |
| 37 | NOT USED | — (printed blank) | — (printed blank) |
| 38 | NOT USED | — (printed blank) | — (printed blank) |
| 39 | RIGHT ORBIT SPINNER | 180-5010-04 | above playfield |
| 40 | PINOCCHIO RETURN [INNER LT.] | 500-6227-02 | below playfield |
| 41 | 3 BANK [STAND-UP] BOTTOM | 515-5162-08 | below playfield |
| 42 | 3 BANK [STAND-UP] MIDDLE | 515-5162-08 | below playfield |
| 43 | 3 BANK [STAND-UP] TOP | 515-5162-08 | below playfield |
| 44 | BABY 4 (BOT) [4- BANK] (printed with a space after the hyphen) | 520-5252-04 | below playfield |
| 45 | BABY 3 [4-BANK] | 520-5252-04 | below playfield |
| 46 | BABY 2 [4-BANK] | 520-5252-04 | below playfield |
| 47 | BABY 1 (TOP) [4-BANK] | 520-5252-04 | below playfield |
| 48 | SNEAK RAMP | 180-5183-00 | below playfield |
| 49 | MAGIC MIRROR ( CAN ) | 180-5189-00 | a / b playfield (light grey) |
| 50 | MINI MAN TARGET [STAND-UP] | 511-5081-00 on PDF page 6; **500-7098-00 on PDF page 23** | below mini-pf |
| 51 | MINI SHREK TARGET [STAND-UP] | 511-5081-00 on PDF page 6; **500-7098-00 on PDF page 23** | below mini-pf |
| 52 | MINI RIGHT ORBIT | 500-6775-00 | mini-playfield |
| 53 | MINI LEFT ORBIT | 500-6775-00 | mini-playfield |
| 54 | MINI RAMP | 500-6775-00 | mini-playfield |
| 55 | MINI TROUGH | 500-6775-01 | mini-playfield |
| 56 | NOT USED | — (printed blank) | — (printed blank) |
| 57 | RIGHT ORBIT | 500-6227-02 | below playfield |
| 58 | NOT USED | — (printed blank) | — (printed blank) |
| 59 | NOT USED | — (printed blank) | — (printed blank) |
| 60 | NOT USED | — (printed blank) | — (printed blank) |
| 61 | NOT USED | — (printed blank) | — (printed blank) |
| 62 | NOT USED | — (printed blank) | — (printed blank) |
| 63 | NOT USED | — (printed blank) | — (printed blank) |
| 64 | MERLIN EJECT | 180-5209-00 | « D.O.T.S. » mark; below playfield |

Notes on the printed grid:

- The grid prints no halftone "opto" marking. The words `(VUK OPTO)`, `(STACK OPTO)` and `TRANS. / REC.` with TX/RX part numbers appear on 21 and 22 only.
- `D.O.T.S.` expands, per the printed note on PDF page 9 (DR. 7), to "Diode On Terminal Strip" ("DOTS: Diode On Terminal Strip, see Sec. 5, Chp. 2, Playfield Wiring.").
- **Difference between PDF pages 6 and 23:** the part number printed on switches 50 and 51 is `511-5081-00` on page 6 and `500-7098-00` on page 23. Every other printed word, number, wire, pin, location word and mark of the switch matrix and the dedicated-switch table was compared and is identical (names, part numbers, location words, IC/wire/pin headers, D.O.T.S. marks, the greyed `NOT USED` label of D-15, `IF USED`, `OPTIONAL`). The page 23 sheet additionally carries the full-size lamp matrix grid (see `manual-lamp-matrix.md`).

## Dedicated switches, D-1 to D-24 and the DIP switch D-25 to D-32

Printed ground labels on the left of the three dedicated-switch blocks: D-1 to D-8 `GROUND (BLK) J2-P1/11 & J3-P10`, D-9 to D-16 share that same printed ground block, D-17 to D-24 `GROUND (BLK) J13-P10`. The printed column heading names the source IC and the block is labelled `CPU/SND Board`: D-1 to D-8 `IC-U2`, D-9 to D-16 `IC-U4`, D-17 to D-24 `IC-41`. A bracket line without text is drawn under the part-number cells of D-10 to D-12 on both pages.

| SW. | Literal printed name | Wire | Connector pin | Printed part number | Printed location / marking |
| --- | --- | --- | --- | --- | --- |
| D-1 | LEFT COIN SLOT | PNK-BRN | J2-P2 | 180-5204-00 | Coin Door |
| D-2 | CENTER COIN SLOT/DBA | PNK-RED | J2-P3 | 180-5204-00 | Coin Door |
| D-3 | RIGHT COIN SLOT | PNK-ORG | J2-P4 | 180-5204-00 | Coin Door |
| D-4 | 4TH COIN SLOT | PNK-YEL | J2-P6 | 180-5204-00 | Coin Door |
| D-5 | 5TH COIN SLOT | PNK-GRN | J2-P7 | — (printed blank) | IF USED (white on black label) |
| D-6 | NOT USED | PNK-BLU | J2-P8 | — (printed blank) | — (printed blank) |
| D-7 | NOT USED | PNK-VIO | J2-P9 | — (printed blank) | — (printed blank) |
| D-8 | NOT USED | PNK-GRY | J2-P10 | — (printed blank) | — (printed blank) |
| D-9 | LEFT FLIPPER BUTTON | GRY-BRN | J3-P1 | 180-5164-01 | Cabinet Side |
| D-10 | LEFT FLIPPER E.O.S. | GRY-RED | J3-P2 | 180-5149-00 | Flipper Asm. |
| D-11 | RIGHT FLIPPER BUTTON | GRY-ORG | J3-P4 | 180-5160-01 | Cabinet Side |
| D-12 | RIGHT FLIPPER E.O.S. | GRY-YEL | J3-P5 | 180-5149-00 | Flipper Asm. |
| D-13 | UPR. LT. FLIPPER BUTTON | GRY-GRN | J3-P6 | 180-5164-01 | Cabinet Side |
| D-14 | NOT USED | GRY-BLU | J3-P7 | — (printed blank) | — (printed blank) |
| D-15 | UPR. RT. FLIPPER BUTTON (name cell shaded grey like a NOT USED cell) | GRY-VIO | J3-P8 | 180-5164-01 (printed in light grey) | `NOT USED` label (cyan text on a yellow highlight); Cabinet Side (light grey) |
| D-16 | NOT USED | GRY-BLK | J3-P9 | — (printed blank) | — (printed blank) |
| D-17 | TILT PENDULUM (PLUMB BOB) | LGN-BRN | J13-P1 | See Sec. 4, Chp. 1, Pg. 63 for cab. parts | — (printed blank) |
| D-18 | SLAM TILT | LGN-RED | J13-P3 | 502-5032-00 | OPTIONAL (label); Optional Kit |
| D-19 | TICKET NOTCH | LGN-ORG | J13-P4 | 180-5119-02 | IF USED (label); Below P/F |
| D-20 | NOT USED | LGN-YEL | J13-P5 | — (printed blank) | — (printed blank) |
| D-21 | BACK (GREEN BUTTON) | LGN-BLK | J13-P6 | 180-5192-04 | Coin Door |
| D-22 | MINUS (< / – RED BUTTON) | LGN-BLU | J13-P7 | 180-5192-02 | Coin Door |
| D-23 | PLUS (+ / > RED BUTTON) | LGN-VIO | J13-P8 | 180-5192-02 | Coin Door |
| D-24 | SELECT (BLACK BUTTON) | LGN-GRY | J13-P9 | 180-5192-00 | Coin Door |
| D-25 … D-32 | DIP SWITCH POSITION #1 … #8, "ON / OFF" | — | — | — | printed under the heading "CPU/SOUND BD. SW1 DIP SWITCH (located between Connectors J3/J13)"; the D-25 to D-32 number tags are printed on orange |

In D-21 to D-24 the parenthesised words (`(GREEN BUTTON)`, `(< / – RED BUTTON)`, `(+ / > RED BUTTON)`, `(BLACK BUTTON)`) are printed in italics, as is `(PLUMB BOB)` on D-17.

## Dedicated-switch connectors on the cabinet and coin-door wiring (PDF pages 130-131)

PDF page 130 (printed "Section 5, Chapter 3 / Page 106", heading "Cabinet Wiring Diagram") and PDF page 131 (printed "Page 107", heading "Coin Door Wiring Diagram") draw the CPU/Sound board's dedicated-switch connectors as pin blocks with a printed source label and wire colour on each pin. Only these blocks and the switches drawn on them are transcribed here; the audio, coil-interlock, power, G.I., tournament/start-button and coin-mechanism-interface sections of the two pages are not. The lines between pins and switches cross on both pages and are not traced: which pin reaches which switch is the dedicated-switch table's, above.

PDF page 130, connector `J3▼`, vertical labels `DEDICATED SWITCHES` and `Dedicated Switch IC Source Number : LVC245A`:

| Pin | Printed source label | Wire |
| --- | --- | --- |
| 10 | Ground | BLACK (drawn to a ground symbol) |
| 9 | IC-U4 (light grey) | GRY-BLK (light grey) |
| 8 | IC-U4 | GRY-VIO |
| 7 | IC-U4 (light grey) | GRY-BLU (light grey) |
| 6 | IC-U4 | GRY-GRN |
| 5 | IC-U4 (light grey) | GRY-YEL (light grey) |
| 4 | IC-U4 | GRY-ORG |
| — | `[ 3 KEY ]` printed between pins 4 and 2 | — |
| 2 | IC-U4 (light grey) | GRY-RED (light grey) |
| 1 | IC-U4 | GRY-BRN |

Switches drawn on J3, top to bottom: `SW. D-15` "UPR. RIGHT FLIPPER BUTTON" (N.O.); `SW. D-11` "RIGHT FLIPPER BUTTON" (N.O.), with "Upper Right Double-Stack Dedicated Switch(es) (location : cabinet inside right, below flipper button)"; in light grey `SW. D-16` "UPPER RIGHT FLIPPER E.O.S.", `SW. D-12` "RIGHT FLIPPER E.O.S.", `SW. D-14` "UPPER LEFT FLIPPER E.O.S." and `SW. D-10` "LEFT FLIPPER E.O.S." (each N.C.); `SW. D-13` "UPPER LEFT FLIPPER BUTTON" (N.O.); `SW. D-9` "LEFT FLIPPER BUTTON" (N.O.), with "Upper Left Double-Stack Dedicated Switch(es) (location : cabinet inside left, below flipper button)". Each N.O. button is drawn with a capacitor symbol across its contact. The other side of all eight contacts joins one line, labelled `BLACK` at the top, which ends in a ground symbol labelled `GND (Black)`.

PDF page 130, connector `J13▼`, vertical labels `DEDICATED SWITCHES` and `LVC245A`, with dashed separators between the pins:

| Pin | Printed source label | Wire | Switch drawn |
| --- | --- | --- | --- |
| 10 | Ground | BLACK (drawn to a ground symbol) | — |
| 4 | IC-U41 | LT. GRN-ORG (light grey, dashed) | `SW. D-19` "TICKET NOTCH (IF USED)", N.O., dashed, its other side to `GND (Black)` |
| 1 | IC-U41 | LT. GRN-BRN | `SW. D-17` "TILT PENDULUM (PLUMB BOB)", N.O., its other side to `GND (Black)` |

PDF page 131, connector `J2▼`, vertical labels `DEDICATED SWITCHES` and `D.S. IC Source Nr. : LVC245A`, with a dashed separator between pins 11 and 7; pins 8-10 are not drawn:

| Pin | Printed source label | Wire |
| --- | --- | --- |
| 11 | Ground | BLACK (drawn to a ground symbol) |
| 7 | IC-U2 | PNK-GRN |
| 6 | IC-U2 | PNK-YEL |
| — | `[ 5 KEY ]` printed between pins 6 and 4 | — |
| 4 | IC-U2 | PNK-ORG |
| 3 | IC-U2 | PNK-RED |
| 2 | IC-U2 | PNK-BRN |
| 1 | Ground | BLACK (drawn to a ground symbol) |

PDF page 131, connector `J13▼`, vertical labels `DEDICATED SWITCHES` and `D.S. IC Source Nr. : LVC245A`, with a dashed separator between pins 6 and 1:

| Pin | Printed source label | Wire |
| --- | --- | --- |
| 10 | Ground | BLACK (drawn to a ground symbol) |
| 9 | IC-U41 | LT. GRN-GRY |
| 8 | IC-U41 | LT. GRN-VIO |
| 7 | IC-U41 | LT. GRN-BLU |
| 6 | IC-U41 | LT. GRN-BLK |
| 1 | IC-U41 | LT. GRN-BRN |

The J2 and J13 wires run through a "12-PIN MOLEX BLOCK CONN." to the coin door. Switches drawn there: `SW. D-5` "5TH COIN SLOT" and `SW. D-4` "4TH COIN SLOT" (light grey), `SW. D-3` "RIGHT COIN SLOT" and `SW. D-1` "LEFT COIN SLOT" on PNK-GRN, PNK-YEL, PNK-ORG and PNK-BRN, their other side joined to a `BLACK` ground symbol, under "(location : Coin Door) COIN SLOT SWITCHES & G.I.s"; `SW. D-2` "TO CENTER COIN SLOT / DOLLAR BILL ACCEPTOR or VALIDATOR (OPTIONAL)" through a "9-PIN MOLEX BLOCK CONN." on PNK-RED; under "(location : Coin Door) 4-BUTTONS FOR SERVICE MENU", `SW. D-24` "SELECT BUTTON ( BLACK )", `SW. D-23` "+ / > BUTTON ( RED )", `SW. D-22` "< / – BUTTON ( RED )" and `SW. D-21` "BACK BUTTON ( GREEN )" on LT. GRN-GRY, LT. GRN-VIO, LT. GRN-BLU and LT. GRN-BLK, their other side joined to a `BLACK` ground symbol; and in light grey `SW. D-18` "SLAM TILT (OPTIONAL)", drawn as an open contact without an N.O. or N.C. label, on LT. GRN-RED and BLACK through a two-pin connector.

So the coin-door switches D-1 to D-5 return to J2's ground pins 1 and 11, and the flipper buttons and E.O.S. switches D-9 to D-16 to J3 pin 10. The dedicated-switch table's single ground block, `J2-P1/11 & J3-P10` for D-1 to D-16, names both connectors' grounds together.

## Location drawing and typical wiring (PDF page 7, printed DR. 5)

Printed on the page:

- Legend: white box = "Switches above Playfield."; black box = "Switches below Playfield."; green box = "OPTO Switch Pairs above." (callout positions are not transcribed here).
- Blue notes: "THERE ARE NO SWITCHES LOCATED ON THE BACK PANEL." and "MINI-PLAYFIELD" (the label of the inset drawing).
- Menu strip text: "GO TO DIAGNOSTICS MENU", "GO TO SWITCH MENU", "SWITCH TEST", "SWITCH MENU: SWITCH, ACTIVE, SINGLE & SERVICE".
- Part notes at the bottom right: "Switch Part Notes: ¥ Yen Coin Switch is 180-5091-00. Part Numbers which start with 515- or 500- include the bracket, target, and/or housing." and "Sw. D-17 Part Note: The Switch is comprised of a Hanger Bracket (535-5319-00) and Contact Wire (535-7563-01) located in the Cabinet."
- Boxed "Typical Switch Wiring & Schematic": a matrix switch is drawn with `COMMON`, `N.O.` and `N.C.` lugs; text `Column: Switch Drive Wire GRN-XXX` to `N.O. Normally Open Switch Terminal`, `Blocking Diode (1N4004)` at `COM. Common Switch Terminal`, and `Row: Switch Return Wire WHT-XXX` to `N.C. Normally Closed Switch Terminal`; the drawn lugs read `N.O.` with `GRN-XXX` and `N.C.` with `WHT-XXX or TAN-XXX`, `CATHODE banded side`, `1N4004 DIODE`, and "-XXX = Varying Wire Color. See Matrix Grid for color." The diode's polarity drawing is not transcribed here.
- Boxed "Dedicated Switch Schematic": `Dedicated Switch Inputs GRY-XXX` to `N.O. Normally Open Switch Terminal`, `COM. Common Switch Terminal` to `Ground BLACK`.
