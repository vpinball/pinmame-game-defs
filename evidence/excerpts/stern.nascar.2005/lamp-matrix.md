# NASCAR — Lamp Matrix Grid

Transcribed from `Nascar_Manual.pdf`, PDF page 7, the front-matter drawing printed `DR. 5`
("LAMP MATRIX GRID & LOCATIONS*"), upper half: the 8 x 10 controlled-lamp matrix grid. Every cell was read directly
from a 150 dpi render of the born-digital page (and cross-checked against the Inside Back Cover reprint on PDF page
229 and the Playfield Lamp Wiring Diagram on PDF page 137 / printed page 110). The location drawing in the lower half
of the page is transcribed separately in `lamp-locations.md`.

Each cell prints the lamp number in a small box on the top left, the bulb type across the top line, and the lamp name
below it. Names are written here on one line, joined by single spaces. Cells carrying a vertical `DOTS` badge
(`Diode On Terminal Strip`) are noted in parentheses. Cells 3, 10, 19, 51, 59 and 75 are shaded red and carry a
trailing `*` with the foot note: `Lamps 3, 10, 19, 51, 59 & 75 differ on "G-P" Playfield (all other lamps are the
same)`. Cell 79 is shaded grey (`OPTIONAL`).

## Drive columns (header row, 18v)

| Column | Driver IC | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | U17 | YEL-BRN | J13-P9 |
| 2 | U16 | YEL-RED | J13-P8 |
| 3 | U15 | YEL-ORG | J13-P7 |
| 4 | U14 | YEL-BLK | J13-P6 |
| 5 | U13 | YEL-GRN | J13-P5 |
| 6 | U12 | YEL-BLU | J13-P4 |
| 7 | U11 | YEL-VIO | J13-P3 |
| 8 | U10 | YEL-GRY | J13-P1 |

## Return rows (header column, Ground)

| Row | Transistor | Return wire | Connector |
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

## Matrix cells

Lamp number = (row - 1) x 8 + column.

| Lamp | Row / col | Bulb cell | Name as printed |
| --- | --- | --- | --- |
| 1 | 1 / 1 | #44 Clear Bulb | RACE POSITION 10 |
| 2 | 1 / 2 | #555 Clear Bulb | VICTORY LAP |
| 3 | 1 / 3 | #555 Clear Bulb | HAPPY HOUR* |
| 4 | 1 / 4 | #555 Clear Bulb | 100K |
| 5 | 1 / 5 | #555 Clear Bulb | STANDUP LEFT |
| 6 | 1 / 6 | #555 Clear Bulb | (R)ACE |
| 7 | 1 / 7 | #555 White LED | LEFT POP (DOTS) |
| 8 | 1 / 8 | #555 Clear Bulb | SPECIAL & MILLIONS |
| 9 | 2 / 1 | #555 Clear Bulb | RACE POSITION 9 |
| 10 | 2 / 2 | #555 Clear Bulb | ROAD COURSE* |
| 11 | 2 / 3 | #555 Clear Bulb | INFIELD PARTY |
| 12 | 2 / 4 | #555 Clear Bulb | 150K |
| 13 | 2 / 5 | #555 Clear Bulb | 100K |
| 14 | 2 / 6 | #555 Clear Bulb | R(A)CE |
| 15 | 2 / 7 | #555 White LED | RIGHT POP (DOTS) |
| 16 | 2 / 8 | #555 Clear Bulb | GARAGE |
| 17 | 3 / 1 | #44 Clear Bulb | RACE POSITION 8 |
| 18 | 3 / 2 | #555 Clear Bulb | 2X HAULER MILES |
| 19 | 3 / 3 | #555 Clear Bulb | SHORT TRACK* |
| 20 | 3 / 4 | #555 Clear Bulb | 200K |
| 21 | 3 / 5 | #555 Clear Bulb | 150K |
| 22 | 3 / 6 | #555 Clear Bulb | RA(C)E |
| 23 | 3 / 7 | #555 White LED | BOTTOM POP (DOTS) |
| 24 | 3 / 8 | #555 Clear Bulb | FUEL |
| 25 | 4 / 1 | #555 Clear Bulb | RACE POSITION 7 |
| 26 | 4 / 2 | #555 Clear Bulb | COLLECT R-A-C-E |
| 27 | 4 / 3 | #44 Clear Bulb | TEST CAR |
| 28 | 4 / 4 | #555 Clear Bulb | 250K |
| 29 | 4 / 5 | #555 Clear Bulb | 200K |
| 30 | 4 / 6 | #555 Clear Bulb | RAC(E) |
| 31 | 4 / 7 | #44 Clear Bulb | (C)HAMP #1 |
| 32 | 4 / 8 | #44 Yellow Bulb | PIT ROAD SIGN |
| 33 | 5 / 1 | #44 Clear Bulb | RACE POSITION 6 |
| 34 | 5 / 2 | #555 Clear Bulb | JACK POT |
| 35 | 5 / 3 | #555 Clear Bulb | HAULER RIDE |
| 36 | 5 / 4 | #555 Clear Bulb | HARD RACING |
| 37 | 5 / 5 | #555 Clear Bulb | 250K |
| 38 | 5 / 6 | #555 Clear Bulb | SPIN |
| 39 | 5 / 7 | #44 Clear Bulb | C(H)AMP #1 |
| 40 | 5 / 8 | #44 Clear Bulb | MOVE UP |
| 41 | 6 / 1 | #555 Clear Bulb | RACE POSITION 5 |
| 42 | 6 / 2 | #555 Clear Bulb | BONUS JACKPOT |
| 43 | 6 / 3 | #555 Clear Bulb | LIGHT EXTRA BALL |
| 44 | 6 / 4 | #555 Clear Bulb | COLLECT R-A-C-E |
| 45 | 6 / 5 | #555 Clear Bulb | SPEED SHOTS |
| 46 | 6 / 6 | #555 Clear Bulb | JACK POT |
| 47 | 6 / 7 | #44 Clear Bulb | CH(A)MP #1 |
| 48 | 6 / 8 | #555 Clear Bulb | CHAMP #1 |
| 49 | 7 / 1 | #44 Clear Bulb | RACE POSITION 4 |
| 50 | 7 / 2 | #555 Clear Bulb | MULTI BALL |
| 51 | 7 / 3 | #555 Clear Bulb | BUMP 'N RUN* |
| 52 | 7 / 4 | #555 Clear Bulb | JACK POT |
| 53 | 7 / 5 | #555 Clear Bulb | COLLECT R-A-C-E |
| 54 | 7 / 6 | #555 Clear Bulb | EXTRA BALL |
| 55 | 7 / 7 | #44 Clear Bulb | CHA(M)P #1 |
| 56 | 7 / 8 | #555 Clear Bulb | SCANNER |
| 57 | 8 / 1 | #555 Clear Bulb | RACE POSITION 3 |
| 58 | 8 / 2 | #555 Clear Bulb | LOCK |
| 59 | 8 / 3 | #555 Clear Bulb | RIGHT SIDES ONLY* |
| 60 | 8 / 4 | #44 Clear (X2) | SPINNERS X2 (@ MAX) |
| 61 | 8 / 5 | #555 Clear Bulb | JACK POT |
| 62 | 8 / 6 | #555 Clear Bulb | MODE BONUS |
| 63 | 8 / 7 | #44 Clear Bulb | CHAM(P)#1 |
| 64 | 8 / 8 | #555 Clear Bulb | JACK POT |
| 65 | 9 / 1 | #44 Clear Bulb | RACE POSITION 2 |
| 66 | 9 / 2 | #555 Clear Bulb | COLLECT R-A-C-E |
| 67 | 9 / 3 | #555 Clear Bulb | SUPER FAN |
| 68 | 9 / 4 | #555 Clear Bulb | 2 TO GO |
| 69 | 9 / 5 | #555 Clear Bulb | LEFT RAMP STANDUP (LEFT) |
| 70 | 9 / 6 | #555 Clear Bulb | COLLECT R-A-C-E |
| 71 | 9 / 7 | #44 Clear Bulb | CHAMP (#1) |
| 72 | 9 / 8 | #555 Clear Bulb | SHOOT AGAIN |
| 73 | 10 / 1 | #555 Clear Bulb | RACE POSITION 1 |
| 74 | 10 / 2 | #555 Clear Bulb | JACK POT |
| 75 | 10 / 3 | #555 Clear Bulb | GAS 'N GO* |
| 76 | 10 / 4 | #555 Clear Bulb | 1 TO GO |
| 77 | 10 / 5 | #555 Clear Bulb | LEFT RAMP STANDUP (RT) |
| 78 | 10 / 6 | #555 Clear Bulb | SUPER JACK POT |
| 79 | 10 / 7 | OPTIONAL | TOURNAMENT BUTTON |
| 80 | 10 / 8 | #555 Clear Bulb | START BUTTON |

Notes printed on DR. 5:

- Below grid: `Lamps 3, 10, 19, 51, 59 & 75 differ on "G-P" Playfield (all other lamps are the same)`
- Above Back Panel inset: `LAMPS ON BACK PANEL ARE G.I. ONLY. NO CONTROL LAMPS THIS GAME.`
- `Lamp Part Notes: #555 Wedge Base (W.B.) Bulb Clear = 165-5002-00. #44 Bayonet Bulb (Heavy Filament) Clear = 165-5000-44-HF. #555 LED Wedge Base White = 112-5024-08`
- `See Section 4, Chapter 1, Parts Identification & Location, Pages 78-80 for more details on bulbs and corresponding sockets.`
- `Some Lamp Diodes may be located under the playfield, in the Cabinet or Backbox on Terminal Strips and not on or with the Lamp Socket.`
- `DOTS: Diode On Terminal Strip, see Sec. 5, Chp. 2, Playfield Wiring.`
- On Playfield Lamp Wiring Diagram (PDF 137 / printed page 110), Lamp 24 is misprinted `Fule` (DR. 5 and Inside Back Cover print `FUEL`), and Lamp 75 is printed `Gas 'N' Go`.
