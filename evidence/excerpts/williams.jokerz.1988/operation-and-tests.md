# Literal transcription - Game Operation, adjustments and test procedures

`reviewed: true`; transcribed by the curator from a 220 dpi render and checked against it on 2027-01-01
`source: Williams_1988_Jokerz_Schematics.pdf (the complete manual), PDF pages 11, 22-24 and 32-38 (printed JOKERZ 7, 18-20 and 28-34)`

These pages are prose; the statements that the definition and the recreation note use are given in short form, literal words in quotation marks.

## Game Operation (PDF 11)

- The playfield tilt switch, or the third closure (adjustable) of the plumb bob tilt, loses the ball in play; the slam tilt ends the game.
- The attract displays show "DOUBLE YER SCORE", "AND SO MUCH MORE" and "WITH JOKERZ".

## Adjustments (PDF 22-24)

| Ad | What it sets |
| --- | --- |
| 31 | half-price buy-in: 10 seconds to continue |
| 32 | contest game: Jackpot fixed at 4 Million; Draw Poker's extra balls and specials at half percentage |
| 33 | Million timer, 4-99 seconds: after all targets of all three drop banks have been dropped, the "1 Million" shot is collected by completing any one bank in the time |
| 34 | 2X score timer: the Double Score lamp during Multi-Ball doubles the playfield scores |
| 35 | DBL. YER SCORE: at the start of the last ball each player may double the current score once; the time falls by 5 seconds per million, to no less than 10 |
| 36 | cards memory (Ace to 10, which affect Special) |
| 37 | bell memory (Court Jester's Bells, which affect Special) |
| 38 | extra-ball memory of the four return and out lane lamps |
| 40 | suit memory (Hearts, Spades, Clubs, Diamonds, which affect the JACKPOT) |
| 41 | drop-target memory |
| 42 | Multi-Ball difficulty: easy keeps locked balls from game to game; medium clears them at the end of the game; hard lowers the ramp at the end of each ball |
| 43 | Jackpot difficulty: easy keeps the ramp up during Multi-Ball; medium keeps it up for the first Jackpot and lowers it with a suit award; hard always lowers it when a suit is awarded |
| 44 | Jackpot advance per card, 1,000-99,000 |
| 45 | lights Extra Ball at 2X-7X |
| 46 | lights Special at 1-5 bells |
| 47, 48 | share of extra balls and specials among the Draw Poker awards |
| 53-58 | adjustments of the German ROM |

## Test/Diagnostic Procedures (PDF 32-38)

- The order of the tests: Music, Display (01), Sound (02), All Lamps (03), Single Lamps (04), Coil Test (05), Switch Levels (06), Switch Edges (07), Wheel Test
  (08), C-Side Test (09). ADVANCE with AUTO-UP goes to the next test; MANUAL-DOWN holds and steps back.
- Wheel Test: the player 2 display shows the last known wheel position. On the player 4 display "H" at the left means that the home switch is open or the opto
  interrupted, and the number at the right is the stepper's step count, 1-200, or up to 256 when the home switch fails. The wheel stops on the next
  counterclockwise position. "08 Err" appears when the home position is not detected.
- C-Side Test: the game alternates between the A side and the C side of the A/C relay; the display shows "SELECTED A-SIDE" or "SELECTED C-SIDE" and, while switch 2
  is closed, "C-SIDE" on player 4; otherwise "Err".
- Installation presets: Ad 24 pricing, Ad 67 burn-in, Ad 70 factory install.
