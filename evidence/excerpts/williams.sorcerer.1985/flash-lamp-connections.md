# Literal transcription - flash-lamp and typical solenoid connections

`reviewed: true`; transcribed by the curator from a 300 dpi render and visually checked against it on 2026-12-24
`source: Instruction Manual PDF page 17, drawing "SYSTEM 9 PLAYFIELD-SOLENOID & SPECIAL-SWITCH WIRING DIAGRAM" (no printed folio)`

Image: `flash-lamp-connections.webp` beside this file, the two insets (crop box and resolution in the source record's
`image_derivation`). Full-sheet render: `external:pinmame-manuals/by-machine/williams.sorcerer.1985/rendered-300/p-17.png`
(pdftoppm -r 300 -gray, 5100 x 3300), SHA-256 `1a0471f7f4dffd4fc95e8da275c35331ea853260ce3dbeaf1818d227a66e5b0e`.

## Insets at the right edge

- **"TYPICAL SOLENOID CONNECTIONS"**: a coil with a diode across it, between `SOL. B+` (wire `RED`) and `SOL. DRIVE`.
- **"* FLASH LAMP CONNECTIONS"**: from `SOL. B+`, two branches in parallel, each two lamps in series. The branches join
  and go through `5 Ω 10W` to `SOL. DRIVE`, and through `330 Ω 7W` to ground.

The flash-lamp inset names no output, and the asterisk before its title marks nothing else on the sheet. The sheet draws
every load 8L1 to 8L22 as the same empty box, so it does not say which outputs drive lamps or how many.
PDF page 31 draws the same four-lamp circuit on solenoid 5's wire (excerpt `insert-panel-wiring`).

## Drive lines of solenoids 1-8

`DRIVE TRANSISTOR` | CPU connector 1J11 | wire and signal | 8P3 / 8J3 pin | load

| Transistor | 1J11 pin | Wire | Signal | 8P3 pin | Load |
| --- | --- | --- | --- | --- | --- |
| Q47 | 1 | GRY-BRN | SOL.1 | 1 | 8L1 |
| Q48 | 3 | GRY-RED | SOL.2 | 2 | 8L2 |
| Q49 | 4 | GRY-ORG | SOL.3 | 3 | 8L3 |
| Q50 | 5 | GRY-YEL | SOL.4 | 4 | 8L4 |
| Q39 | 6 | GRY-GRN | SOL.5 | 5 | 8L5 |
| Q40 | 7 | GRY-BLU | SOL.6 | 6 | 8L6 |
| Q41 | 8 | GRY-VIO | SOL.7 | 7 | 8L7 |
| Q42 | 9 | GRY-BLK | SOL.8 | 8 | 8L8 |

Pin 2 of 1J11 is not drawn. The remaining lines of the sheet (9-22, the special switches and the flippers) repeat the
solenoid table and are not transcribed here.
