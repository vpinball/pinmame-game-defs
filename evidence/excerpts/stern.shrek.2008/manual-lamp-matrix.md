# Stern Shrek (2008) — lamp matrix (manual transcription)

Status: **transcribed from the rendered factory page; not independently reviewed.** Literal transcription; no source-authority or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Shrek Pinball Service Game Manual*, Stern Pinball, Inc., February 2008, v1.0+ (downloaded 2026-11-27 from `https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf`) |
| Original PDF | `Shrek_Manual.pdf` (209 pages) |
| PDF SHA-256 | `7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a` |
| Locator | PDF page **8**, printed label "DR. 6" ("Find-It-In-Front: Dr. Pinball"), heading "LAMP MATRIX GRID [#1 – #80] {Lamp Locations on the next page}"; page is printed rotated 90 degrees on the sheet. Full-size repeat on PDF page **23** (below the switch grids, same heading). Location drawing: PDF page **9**, printed label "DR. 7", heading "LAMP LOCATIONS {Lamp Matrix Grid [#1 – #80] on the previous page}" |
| Method | Visual transcription of 300 dpi renders of PDF pages 8, 9 and 23 (rotated upright and cropped into sections), cross-checked against the PDF text layer of pages 8 and 23 where one exists. The text layer of page 9 is font-garbage and was not used. |
| Blank-cell convention | `— (printed blank)` means the printed cell was visibly empty. |

Page 23 versus page 8: the word and number content of the lamp grid is identical on the two pages (every name, bulb legend, part number, wire, pin, IC and transistor); the page 23 copy was compared through the PDF text layer and by eye at reduced resolution, and no difference was found.

The printed wire-colour legend of page 8 is BLK Black, BLU Blue, BRN Brown, GRY Gray, GRN Green, ORG Orange, RED Red, VIO Violet, WHT White, YEL Yellow.

## Lamp matrix columns (18VDC drive, I/O Power Driver board)

Printed block label at the top left: `I / O Power Driver Board`. Each column header prints the column number, the IC, a yellow `18VDC` bar, the wire and the connector pin.

| Column | Printed IC | Voltage | Wire | Connector pin |
| --- | --- | --- | --- | --- |
| 01 | IC-U17 | 18VDC | YEL-BRN | J13-P9 |
| 02 | IC-U16 | 18VDC | YEL-RED | J13-P8 |
| 03 | IC-U15 | 18VDC | YEL-ORG | J13-P7 |
| 04 | IC-U14 | 18VDC | YEL-BLK | J13-P6 |
| 05 | IC-U13 | 18VDC | YEL-GRN | J13-P5 |
| 06 | IC-U12 | 18VDC | YEL-BLU | J13-P4 |
| 07 | IC-U11 | 18VDC | YEL-VIO | J13-P3 |
| 08 | IC-U10 | 18VDC | YEL-GRY | J13-P1 |

## Lamp matrix rows (ground return, I/O Power Driver board)

Each row header prints the row number, the transistor, a yellow `GROUND` bar, the wire and the connector pin.

| Row | Printed transistor | Wire | Connector pin | Lamps |
| --- | --- | --- | --- | --- |
| 01 | Q33 | RED-BRN | J12-P1 | 1–8 |
| 02 | Q34 | RED-BLK | J12-P2 | 9–16 |
| 03 | Q35 | RED-ORG | J12-P3 | 17–24 |
| 04 | Q36 | RED-YEL | J12-P4 | 25–32 |
| 05 | Q37 | RED-GRN | J12-P5 | 33–40 |
| 06 | Q38 | RED-BLU | J12-P6 | 41–48 |
| 07 | Q39 | RED-VIO | J12-P8 | 49–56 |
| 08 | Q40 | RED-GRY | J12-P9 | 57–64 |
| 09 | Q41 | RED-WHT | J12-P10 | 65–72 |
| 10 | Q42 | RED | J12-P11 | 73–80 |

## Lamp grid, lamps 1–80

Lamp number = 8 × (row − 1) + column. "Bulb" is the faint grey bulb legend printed at the top left of each cell and "P/N" the faint grey part number printed at the bottom of each cell. Only cells 1–3 and 61 print a legible dark (bold) bulb legend or part number: 1, 2 and 3 print the part number in black, 61 prints `LED WB WHT` in black and `112-5024-08` in black; every other faint legend or part number is printed light grey. The PDF text layer also holds invisible `#44 Clear`, `LED WB WHT`, `112-5024-08`, `OPTIONAL` and `« D.O.T.S. »` strings in several cells (for example under 59 and 60); they are not visible in the render and are not transcribed as printed content. Visible `« D.O.T.S. »` marks (yellow on black) appear on lamps 61 and 70 only.

| LP. # | Literal printed name | Bulb legend | P/N | Marking |
| ---: | --- | --- | --- | --- |
| 1 | START BUTTON | #555 Clear | 165-5002-00 | — |
| 2 | TOURNAMENT START BUTTON | #CM86 Clear | 165-5103-00 | — |
| 3 | SHREK | #555 Clear | 165-5002-00 | — |
| 4 | FIONA | #44 Clear | 165-5000-44-HF | — |
| 5 | PUSS IN BOOTS | #44 Clear | 165-5000-44-HF | — |
| 6 | GINGY | #44 Clear | 165-5000-44-HF | — |
| 7 | PRINCE CHARMING | #44 Clear | 165-5000-44-HF | — |
| 8 | DONKEY | #44 Clear | 165-5000-44-HF | — |
| 9 | ( P ) INBALL | #555 Clear | 165-5002-00 | — |
| 10 | P ( I ) NBALL | #44 Clear | 165-5000-44-HF | — |
| 11 | PI ( N ) BALL | #44 Clear | 165-5000-44-HF | — |
| 12 | PIN ( B ) ALL | #44 Clear | 165-5000-44-HF | — |
| 13 | PINB ( A ) LL | #44 Clear | 165-5000-44-HF | — |
| 14 | PINBAL ( L ) L | #44 Clear | 165-5000-44-HF | — |
| 15 | PINBAL ( L ) | #44 Clear | 165-5000-44-HF | — |
| 16 | LEFT OUTLANE [EXTRA BALL] | #44 Clear | 165-5000-44-HF | — |
| 17 | LEFT RETURN [2X GINGY] | #555 Clear | 165-5002-00 | — |
| 18 | TELL A LIE [LEFT INNER] | #44 Clear | 165-5000-44-HF | — |
| 19 | BRIDGE TO FIONA | #44 Clear | 165-5000-44-HF | — |
| 20 | DINNER THEATRE | #44 Clear | 165-5000-44-HF | — |
| 21 | WRESTLING MATCH | #44 Clear | 165-5000-44-HF | — |
| 22 | COOKIE CRUMBLES | #44 Clear | 165-5000-44-HF | — |
| 23 | OGRES ARE ONIONS | #44 Clear | 165-5000-44-HF | — |
| 24 | ( 1 ) [BY RT. SLING] | #44 Clear | 165-5000-44-HF | — |
| 25 | ( 2 ) [BY RT. SLING] | #555 Clear | 165-5002-00 | — |
| 26 | ( 3 ) [BY RT. SLING] | #44 Clear | 165-5000-44-HF | — |
| 27 | RT RETURN [2X FIONA] | #44 Clear | 165-5000-44-HF | — |
| 28 | RT. OUTLANE [SPECIAL] | #44 Clear | 165-5000-44-HF | — |
| 29 | SWAMP [SCOOP] | #44 Clear | 165-5000-44-HF | — |
| 30 | PINBALL [SCOOP] | #44 Clear | 165-5000-44-HF | — |
| 31 | MULTIBALL [SCOOP] | #44 Clear | 165-5000-44-HF | — |
| 32 | FIONA JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 33 | FAIRY GOD-MOTHER [STD-UP] | #555 Clear | 165-5002-00 | — |
| 34 | RT. NEWTON JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 35 | BABY 1 (TOP) [4-BNK DRP/TRG] | #44 Clear | 165-5000-44-HF | — |
| 36 | BABY 2 [4-BNK DRP/TRG] | #44 Clear | 165-5000-44-HF | — |
| 37 | BABY 3 [4-BNK DRP/TRG] | #44 Clear | 165-5000-44-HF | — |
| 38 | BABY 4 (BOT) [4-BNK DRP/TRG] | #44 Clear | 165-5000-44-HF | — |
| 39 | LEFT ORBIT PUSS (IN BOOTS) | #44 Clear | 165-5000-44-HF | — |
| 40 | LEFT ORBIT JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 41 | PINOCCHIO LIES [1-BNK DRP/TRG] | #555 Clear | 165-5002-00 | — |
| 42 | SKILL SHOT | #44 Clear | 165-5000-44-HF | — |
| 43 | 200K [TO LEFT RAMP] | #44 Clear | 165-5000-44-HF | — |
| 44 | 300K [TO LEFT RAMP] | #44 Clear | 165-5000-44-HF | — |
| 45 | 400K [TO LEFT RAMP] | #44 Clear | 165-5000-44-HF | — |
| 46 | 500K [TO LEFT RAMP] | #44 Clear | 165-5000-44-HF | — |
| 47 | REPAY YOUR DEBT [TO L RAMP] | #44 Clear | 165-5000-44-HF | — |
| 48 | RALLY THE VIL-LIANS [MIRROR] | #44 Clear | 165-5000-44-HF | — |
| 49 | 3 LITTLE PIGS [MIRROR] | #555 Clear | 165-5002-00 | — |
| 50 | UN-HAPPY HOUR [MIRROR] | #44 Clear | 165-5000-44-HF | — |
| 51 | ONCE UPON A TIME [MIRROR] | #44 Clear | 165-5000-44-HF | — |
| 52 | DRAGON MULTI-BALL [MIRROR] | #44 Clear | 165-5000-44-HF | — |
| 53 | EXTRA BALL [LEFT NEWTON] | #44 Clear | 165-5000-44-HF | — |
| 54 | LEFT NEWTON JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 55 | PUSS IN BOOTS JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 56 | 3 BANK TOP [ 'X' STAND-UP] | #44 Clear | 165-5000-44-HF | — |
| 57 | 3 BANK MID [ 'X' STAND-UP] | #555 Clear | 165-5002-00 | — |
| 58 | 3 BANK BOT [ 'X' STAND-UP] | #44 Clear | 165-5000-44-HF | — |
| 59 | NOT USED | — (printed blank) | — (printed blank) | — |
| 60 | NOT USED | — (printed blank) | — (printed blank) | — |
| 61 | BOTTOM & TOP BUMPERS | LED WB WHT | 112-5024-08 | « D.O.T.S. » |
| 62 | MERLIN [MYSTERY] | #44 Clear | 165-5000-44-HF | — |
| 63 | DONKEY [STAND-UP X2] | #44 Clear | 165-5000-44-HF | — |
| 64 | SHOOT AGAIN | #44 Clear | 165-5000-44-HF | — |
| 65 | RIGHT ORBIT GINGY | #555 Clear | 165-5002-00 | — |
| 66 | RIGHT ORBIT JACKPOT | #44 Clear | 165-5000-44-HF | — |
| 67 | SPINNER [GINGY] | #44 Clear | 165-5000-44-HF | — |
| 68 | MINI-PLAYFIELD SHOOT AGAIN | #44 Clear | 165-5000-44-HF | — |
| 69 | BALL SAVER POST | — (printed blank) | 165-5000-44-HF (faint) | — |
| 70 | DONKEY SPOT LIGHT | — (printed blank) | 165-5000-44-HF (faint, partly under the mark) | « D.O.T.S. » |
| 71 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 72 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 73 | NOT USED | — (printed blank) | 165-5002-00 (faint, printed below a shaded cell) | — |
| 74 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 75 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 76 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 77 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 78 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 79 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |
| 80 | NOT USED | — (printed blank) | 165-5000-44-HF (faint, printed below a shaded cell) | — |

Lamps 69 and 70 print no bulb legend at the top left of their cells in the render (the same holds for 59, 60 and 71–80); the other non-shaded cells all do. Printed qualifiers keep their literal bracket spelling, including the space after the opening bracket in `[ 'X' STAND-UP]`, the split `FAIRY GOD-` / `MOTHER [STD-UP]` (33), `RALLY THE VIL-` / `LIANS [MIRROR]` (48) and `DRAGON MULTI-` / `BALL [MIRROR]` (52). In the names of lamps 9–15 the letter inside the parentheses (`( P )`, `( I )`, `( N )`, `( B )`, `( A )`, `( L )`, `( L )`) is printed in bold.

## Lamp location drawing (PDF page 9, printed DR. 7)

Printed legend: white box = "Lamps above Playfield."; black box = "Lamps below Playfield." Blue notes on the sheet: "THERE ARE NO CONTROLLED LAMPS LOCATED ON THE BACK PANEL." and "MINI-PLAYFIELD" (the inset drawing label), and "THE "LETTERS OF EACH NAME" LAMPS ARE NOT CONTROLLED LAMPS IN THE LAMP MATRIX. SEE SECTION 5, PAGES 142-143 FOR LEDs ON THE LED PCB." Menu strip text: "GO TO DIAGNOSTICS MENU", "GO TO LAMP MENU", "SINGLE LAMP TEST", "LAMP MENU: ONE, ALL, ROW, COLUMN & ORDERED".

Printed part notes: "Lamp Part Notes: #555 Wedge Base (W.B.) Bulb Clear = 165-5002-00. #44 Bayonet Bulb (Heavy Filament) Clear = 165-5000-44-HF." and "See Section 4, Chapter 1, Parts Identification & Location, Pages 62-64 for more details on bulbs and corresponding sockets. Some Lamp Diodes may be located under the playfield, in the Cabinet". The note "DOTS: Diode On Terminal Strip, see Sec. 5, Chp. 2, Playfield Wiring." is printed under the legend.

Boxed "Typical Lamp Schematic & Wiring": `Column: 18V YEL-XXX`, `Row: Ground RED-XXX`, `COMMON`, `CATHODE banded side`, `1N4004 DIODE`, and "-XXX = Varying Wire Color. See Matrix Grid for color."

Numbered boxes on the drawing: boxes 61, 68 and 70 are drawn white (lamps above the playfield); every other numbered box that was read is black. Lamp 68 is the only box drawn on the "MINI-PLAYFIELD" inset. No box for lamps 1 or 2 (the cabinet start buttons) or for the NOT USED addresses 59, 60 and 71–80 was found on the drawing. (Callout positions are not transcribed.)

## Bulb types used for control lamps (PDF page 40, printed Section 3, Chapter 2, Page 16)

The "Bulb Types used for Control Lamps" picture prints: `#555 Bulb (Wedge)` Clear `165-5002-00`; `#555 LED (Wedge)` White `112-5024-08`; `#44 LED (Bayonet)` White `112-5023-08`; `#44 Bulb (Bayonet)` Clear with the part number printed cut off at its left edge as `65-5004-00-HF` (the PDF text layer reads `165-5004-00-HF`). The lamp grid and the DR. 7 part note above print `165-5000-44-HF` for the `#44` Clear bulb.
