# Literal transcription - Insert Board Wiring Diagram: connector 9P1

`reviewed: true`; transcribed by the curator from a 300 dpi render and visually checked against it on 2026-12-24
`source: Instruction Manual PDF page 31, "Insert Board Wiring Diagram"`

Image: `insert-panel-wiring.webp` beside this file (the whole 9P1 block; crop box and resolution in the source record's
`image_derivation`). Full-sheet render:
`external:pinmame-manuals/by-machine/williams.sorcerer.1985/rendered-300/p-31.png` (pdftoppm -r 300 -gray, 3300 x 5100),
SHA-256 `9c1736487b5e97f473aa774ab2500459d9cbfbb3dbc7aded6aac8242f334f612`. The displays and their connectors on the same
sheet are not transcribed here.

| 9P1 pin | Label | Wire | To |
| --- | --- | --- | --- |
| 1 | 6.3VAC | BRN | lamps to pin 2, `GENERAL ILLUMINATION` |
| 2 | 6.3VAC | WHT-BRN | lamps to pin 1 |
| 3 | 6.3VAC | GRN | lamps to pin 4, `GENERAL ILLUMINATION` |
| 4 | 6.3VAC | WHT-GRN | lamps to pin 3 |
| 5 | COL. 1 | YEL-BRN | lamps 1-6 |
| 6 | COL. 7 | YEL-VIO | lamp 56 |
| 7 | COL. 8 | YEL-GRY | lamps 57-64 |
| 8 | ROW 1 | RED-BRN | 1 `GAME OVER`, 57 |
| 9 | ROW 2 | RED-BLK | 2 `MATCH`, 58 |
| 10 | ROW 3 | RED-ORG | 3 `TILT`, 59 |
| 11 | ROW 4 | RED-YEL | 4 `HIGHEST SCORE`, 60 |
| 12 | ROW 5 | RED-GRN | 5 `SHOOT AGAIN`, 61 |
| 13 | ROW 6 | RED-BLU | 6 `BALL IN PLAY`, 62 |
| 14 | ROW 7 | RED-VIO | 63 |
| 15 | ROW 8 | RED-GRY | 64, 56 |
| 16 | none | GRY-GRN | through `5 Ω 10W` to the flash lamps |
| 17-22 | none | none | drawn as stubs |
| 23 | none | RED | `34VDC`, the flash lamps |
| 24 | none | BLK | through `330 Ω 7W` to the flash lamps |

`NOTE: LAMPS 56-64 ARE EFFECTS BEHIND THE BACKGLASS`

The flash lamps between pin 23 and the two resistors are drawn as two branches in parallel, each two lamps in series: four
lamps. GRY-GRN is solenoid 5's wire in the solenoid table (Q39). The drawing repeats, lamp for lamp and resistor for
resistor, the unnamed inset `* FLASH LAMP CONNECTIONS` on PDF page 17 (excerpt `flash-lamp-connections`), and prints no bulb
number.

## Drawn and fitted

The page draws four lamps on solenoid 5, and machines have two. The photograph of the insert panel (excerpt
`lamp-circuits`) shows openings for one pair, and the owners' posts (excerpt `playfield-photographs`) name one pair on this
output and four pairs in the game. On solenoids 6, 7 and 8 photographs also show one pair each where the inset draws two.
The record follows the machines and keeps the drawing here.
