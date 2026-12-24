# Literal transcription - Power Wiring Diagram: general illumination

`reviewed: true`; transcribed by the curator from a 300 dpi render and visually checked against it on 2026-12-24
`source: Instruction Manual PDF page 32, "POWER WIRING"`

Image: `power-wiring.webp` beside this file (relay K1, 3J8/3P8 and the illumination branches; crop box and resolution in the
source record's `image_derivation`). Full-sheet render:
`external:pinmame-manuals/by-machine/williams.sorcerer.1985/rendered-300/p-32.png` (pdftoppm -r 300 -gray, 5100 x 3300),
SHA-256 `5285f5ff68e4fcbd23df666833873283d529dc6bffc0c9b580f0c90b9ae171ec`.

- Transformer 7T1 has one 6.3 V A.C. winding, leads `17 YEL` and `19 YEL`, to `3P9`-2 and `3P9`-1. The sheet draws no other
  6.3 V supply.
- From `3J9`-1 the line passes one contact, drawn closed and linked by a broken line to the coil of `K1 SPECIAL RELAY`
  (across `3J7`-1 and `3J7`-3), and then feeds `3J8` pins 4, 2, 3 and 1 together. `3J9`-2 goes straight to `3J8` pins 7, 9, 6
  and 8.

| 3P8 pin | Wire | Fuse | To |
| --- | --- | --- | --- |
| 7 | WHT-VIO | 5A SB | 8J8-4, `PLAYFIELD ILLUM.` |
| 9 | WHT-YEL | 5A SB | 8J8-5 and 8J8-6, `PLAYFIELD ILLUM.`; 7P1-2, `COIN DOOR` |
| 6 | WHT-BRN | 5A SB | 9P1-4, `INSERT DOOR` |
| 8 | WHT-GRN | 5A SB | 9P1-2, `INSERT DOOR` |
| 4 | YEL | none | 8J8-2 and 8J8-3, `PLAYFIELD ILLUM.`; 7P1-1, `COIN DOOR` |
| 2 | VIO | none | 8J8-1, `PLAYFIELD ILLUM.` |
| 3 | GRN | none | 9P1-3, `INSERT DOOR` |
| 1 | BRN | none | 9P1-1, `INSERT DOOR` |
| 5 | none | none | `KEY` |

Energizing K1 therefore opens the common leg of every illumination branch, and everything on the 6.3 V winding goes dark
together.

The sheet marks `3P7`-1 and `3P7`-2 `N.C.`, as for a board used without the relay. The game's own solenoid table (`3P7-1`,
relay 5580-09555-00) and the Backbox Wiring page (`SOL 11` at 3J7-1) say that Sorcerer uses it, and they are followed. The
sheet names no lamp at the rear of the cabinet.
