# Star Wars Trilogy — Lamp Matrix Grid

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054, 125 scanned pages, no text layer): "LAMP MATRIX GRID" on PDF page 31
(printed page 26), from a 300 dpi render, with the bulb legend of PDF page 32 (printed page 27). The ROM's own Single Lamp
Test names all 80 positions with the same wires and lights the public lamp of the same number (runtime evidence).

| Column (18v) | Driver | Wire | Connector |
| --- | --- | --- | --- |
| 1 | U17 | YEL-BRN | J13-P9 |
| 2 | U16 | YEL-RED | J13-P8 |
| 3 | U15 | YEL-ORG | J13-P7 |
| 4 | U14 | YEL-BLK | J13-P6 |
| 5 | U13 | YEL-GRN | J13-P5 |
| 6 | U12 | YEL-BLU | J13-P4 |
| 7 | U11 | YEL-VIO | J13-P3 |
| 8 | U10 | YEL-GRY | J13-P1 |

| Row (GND) | Transistor | Wire | Connector |
| --- | --- | --- | --- |
| 1 | Q33 | RED-BRN | J12-P1 |
| 2 | Q34 | RED-BLK | J12-P2 |
| 3 | Q35 | RED-ORG | J12-P3 |
| 4 | Q36 | RED-YEL | J12-P4 |
| 5 | Q37 | RED-GRN | J12-P5 |
| 6 | Q38 | RED-BLU | J12-P6 |
| 7 | Q39 | RED-VIO | J12-P8 |
| 8 | Q40 | RED-GRY | J12-P9 |
| 9 | Q41 | RED-WHT | J12-P10 |
| 10 | Q42 | RED | J12-P11 |

Lamp number = (row - 1) x 8 + column.

| # | Col | Row | Name | Bulb | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | NOT USED |  | shaded |
| 2 | 2 | 1 | NOT USED |  | shaded |
| 3 | 3 | 1 | GRID: SUPER JACKPOT | #555 Bulb |  |
| 4 | 4 | 1 | GRID: HURRY-UP | #555 Bulb |  |
| 5 | 5 | 1 | GRID: FALCON JACKPOT | #44 Bulb |  |
| 6 | 6 | 1 | GRID: COMPLETE HEROIC | #555 Bulb |  |
| 7 | 7 | 1 | GRID: THAW HAN SOLO | #555 Bulb |  |
| 8 | 8 | 1 | GRID: LAND SPEEDER | #555 Bulb |  |
| 9 | 1 | 2 | SHOOT AGAIN | #555 Bulb |  |
| 10 | 2 | 2 | LAUNCH BUTTON | #555 Bulb |  |
| 11 | 3 | 2 | LEFT ORBIT ARROW | #555 Bulb |  |
| 12 | 4 | 2 | RIGHT ORBIT ARROW | #555 Bulb |  |
| 13 | 5 | 2 | TOP VUK ARROW | #555 Bulb |  |
| 14 | 6 | 2 | NOT USED |  | shaded |
| 15 | 7 | 2 | NOT USED |  | shaded |
| 16 | 8 | 2 | NOT USED |  | shaded |
| 17 | 1 | 3 | DROP #1 TIE #4 (LEFT) | #555 Bulb |  |
| 18 | 2 | 3 | DROP #1 TIE #3 | #555 Bulb |  |
| 19 | 3 | 3 | DROP #1 TIE #2 | #555 Bulb |  |
| 20 | 4 | 3 | DROP #1 TIE #1 (RIGHT) | #44 Bulb |  |
| 21 | 5 | 3 | DROP #2 TIE #4 (LEFT) | #555 Bulb |  |
| 22 | 6 | 3 | DROP #2 TIE #3 | #555 Bulb |  |
| 23 | 7 | 3 | DROP #2 TIE #2 | #555 Bulb |  |
| 24 | 8 | 3 | DROP #2 TIE #1 (RIGHT) | #44 Bulb |  |
| 25 | 1 | 4 | CANTINA HURRY-UP | #555 Bulb |  |
| 26 | 2 | 4 | EXTRA BALL HURRY-UP | #555 Bulb |  |
| 27 | 3 | 4 | SPECIAL HURRY-UP | #555 Bulb |  |
| 28 | 4 | 4 | BOUNTY HUNTER | #555 Bulb |  |
| 29 | 5 | 4 | PROBE DROIDS | #555 Bulb |  |
| 30 | 6 | 4 | 3-BANK (BOTTOM) | #555 Bulb |  |
| 31 | 7 | 4 | 3-BANK (MID) | #555 Bulb |  |
| 32 | 8 | 4 | 3-BANK (TOP) | #555 Bulb |  |
| 33 | 1 | 5 | (F)ORCE | #555 Bulb |  |
| 34 | 2 | 5 | F(O)RCE | #555 Bulb |  |
| 35 | 3 | 5 | FO(R)CE | #555 Bulb |  |
| 36 | 4 | 5 | FOR(C)E | #555 Bulb |  |
| 37 | 5 | 5 | FORC(E) | #555 Bulb |  |
| 38 | 6 | 5 | SPECIAL | #44 Bulb |  |
| 39 | 7 | 5 | EXTRA BALL | #555 Bulb |  |
| 40 | 8 | 5 | JACKPOT (MINI-LOOP) | #555 Bulb |  |
| 41 | 1 | 6 | DROP #3 TIE #4 (LEFT) | #555 Bulb |  |
| 42 | 2 | 6 | DROP #3 TIE #3 | #555 Bulb |  |
| 43 | 3 | 6 | DROP #3 TIE #2 | #555 Bulb |  |
| 44 | 4 | 6 | DROP #3 TIE #1 (RIGHT) | #44 Bulb |  |
| 45 | 5 | 6 | DROP #4 TIE #4 (LEFT) | #555 Bulb |  |
| 46 | 6 | 6 | DROP #4 TIE #3 | #555 Bulb |  |
| 47 | 7 | 6 | DROP #4 TIE #2 | #555 Bulb |  |
| 48 | 8 | 6 | DROP #4 TIE #1 (RIGHT) | #44 Bulb |  |
| 49 | 1 | 7 | HAN SOLO LEFT #1 (TOP) | RED LED |  |
| 50 | 2 | 7 | HAN SOLO LEFT #2 | RED LED |  |
| 51 | 3 | 7 | HAN SOLO LEFT #3 | RED LED |  |
| 52 | 4 | 7 | HAN SOLO LEFT #4 (BOT) | RED LED |  |
| 53 | 5 | 7 | HAN SOLO RT. #1 (TOP) | RED LED |  |
| 54 | 6 | 7 | HAN SOLO RIGHT #2 | RED LED |  |
| 55 | 7 | 7 | HAN SOLO RIGHT #3 | RED LED |  |
| 56 | 8 | 7 | HAN SOLO RT. #4 (BOT) | RED LED |  |
| 57 | 1 | 8 | TOP TURBO BUMPER | #555 Bulb |  |
| 58 | 2 | 8 | LEFT TURBO BUMPER | #555 Bulb |  |
| 59 | 3 | 8 | RIGHT TURBO BUMPER | #555 Bulb |  |
| 60 | 4 | 8 | BOTTOM TURBO BUMPER | #555 Bulb |  |
| 61 | 5 | 8 | RETURN OF THE JEDI | #555 Bulb |  |
| 62 | 6 | 8 | SUPER JACKPOT | #555 Bulb |  |
| 63 | 7 | 8 | RAMP DIVERTER LEFT | GRN LED |  |
| 64 | 8 | 8 | RAMP DIVERTER RIGHT | GRN LED |  |
| 65 | 1 | 9 | FALCO(N) | #555 Bulb |  |
| 66 | 2 | 9 | FALC(O)N | #555 Bulb |  |
| 67 | 3 | 9 | FAL(C)ON | #555 Bulb |  |
| 68 | 4 | 9 | FA(L)CON | #555 Bulb |  |
| 69 | 5 | 9 | F(A)LCON | #555 Bulb |  |
| 70 | 6 | 9 | (F)ALCON | #555 Bulb |  |
| 71 | 7 | 9 | LOAD X-WING (RAMP) | #44 Bulb |  |
| 72 | 8 | 9 | LOAD X-WING (VUK) | #44 Bulb |  |
| 73 | 1 | 10 | LEFT OUTLANE | #555 Bulb |  |
| 74 | 2 | 10 | LEFT RETURN LANE | #555 Bulb |  |
| 75 | 3 | 10 | RIGHT RETURN LANE | #555 Bulb |  |
| 76 | 4 | 10 | RIGHT OUTLANE | #555 Bulb |  |
| 77 | 5 | 10 | LEFT ORBIT ARROW | #555 Bulb |  |
| 78 | 6 | 10 | RIGHT ORBIT ARROW | #555 Bulb |  |
| 79 | 7 | 10 | JACKPOT (RAMP) | #555 Bulb |  |
| 80 | 8 | 10 | RAMP ARROW | #555 Bulb |  |

Bulb legend: "#555 Bulb (Wedge) 165-5002-00", "#44 Bulb (Bayonet) 165-5000-44", "{This game only Lamps #49-#56 are Small RED
LEDs, SPI Part Nº: 165-5102-00 and Lamps #63-#64 are Large GREEN LEDs, SPI Part Nº 165-5101-00.}"

The Playfield Lamp Wiring Diagram (PDF page 96, printed page 93) repeats the wires, pins and drivers of the columns and
rows, and prints the drive IC as VN02N and the return transistor as STP19N06L.

## LED boards (PDF page 97, printed page 94)

- "Cannon LED Board, 2 Ea. 520-5158-00": left board lamp column 7, #63 YEL/VIO, right board lamp column 8, #64 YEL/GRY, both
  lamp row 8 RED/GRY. 1N4001 diode, 47 ohm and 120 ohm resistors. The schematic labels the LED MT7233A-UR and the parts list
  "Lg. Round Green LED, (SSL-LX100133GD)" 165-5101-00. "Located on the Magna-Diverter Assy., 500-6176-05-56, part of the
  Gun-Barrel Sub-Assy., 515-6683-00-56."
- "Han Solo PC LED Board, 2 Ea. 520-5157-00": left connector #49 YEL/BRN, #50 YEL/RED, #51 YEL/ORG, #52 YEL/BLK; right
  connector #56 YEL/GRY, #55 YEL/VIO, #54 YEL/BLU, #53 YEL/GRN; lamp row 7 RED/VIO on pin 2 of both. Four "Sm. Red LED,
  SSB-LX02SRC" 165-5102-00 on each board, each package drawn as two diodes in series. "Located on the Han Solo Assy."
