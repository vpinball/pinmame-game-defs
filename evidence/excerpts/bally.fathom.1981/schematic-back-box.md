# Bally Fathom - back box wiring

Transcribed from `Bally_1981_Fathom_Schematics.pdf`, PDF page 12, `WIRING DIAGRAM BACK BOX`, W-1187-30, `FATHOM 1233`. The three lamp driver plugs repeat the wires, pins and functions of the playfield sheet and are given in `playfield-wiring.md`; only what this sheet adds or prints differently is here.

## Switched lamps in the back box

Switched illumination bus: wire 20, A2J3-11, 5.4 VDC.

| Lamp | Pin | Wire |
| --- | --- | --- |
| SHOOT AGAIN | A5J2-21 | 47 |
| BALL IN PLAY | A5J2-22 | 62 |
| MATCH | A5J2-8 | 70 |
| HIGH SCORE TO DATE | A5J2-23 | 97 |
| GAME OVER | A5J2-11 | 95 |
| TILT | A5J2-10 | 35 |
| TO AUX. EXP. J1-2 | A5J2-2 | 20 |
| IN SEQUENCE | A5J2-6 | 85, printed twice; the playfield sheet prints 10 |

## General illumination

`GEN ILL. LAMPS ( )`, 5.9 VAC, the count between the brackets blank: A2J4-8 (10) and A2J4-9 (70), back on A2J4-1 (50) and A2J4-4 (40).

## Solenoid driver A3, plug J2

The sheet prints `3 TOP DROP TARGET RESET` / `1ST GREEN INLINE` on pin 9 and `6 DROP TARGET RESET` / `2ND GREEN INLINE` on pin 4, like the solenoid driver sheet. The playfield sheet prints the two the other way round; see `playfield-wiring.md`.
