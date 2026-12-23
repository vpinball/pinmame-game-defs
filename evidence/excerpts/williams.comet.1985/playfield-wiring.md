# Literal transcription — System 9 playfield-solenoid and special-switch wiring

`reviewed: true`; transcribed by the curator from a native 300 dpi render and visually checked against it on 2026-12-23
`source: Instruction Manual PDF page 23, printed folio 17, "SYSTEM 9 PLAYFIELD-SOLENOID & SPECIAL-SWITCH WIRING DIAGRAM"`

Retained render: `external:pinmame-manuals/by-machine/williams.comet.1985/rendered-native/n-23.png`. The solenoid symbols are generic numbered boxes; the lists on the
sheet name them for this game.

## Solenoid list

| Symbol | Function |
| --- | --- |
| 8L1 | Outhole |
| 8L2 | Drop Target |
| 8L3 | Fun House Eject |
| 8L4 | Corkscrew Flashers |
| 8L5 | Cycle Jump Flashers |
| 8L6 | Cycle Jump Eject |
| 8L7 | Player 3 Flashers |
| 8L8 | Player 1 Flashers |
| 8L9 | Player 4 Flashers |
| 8L10 | Player 2 Flashers |
| 8L11 | General Illumination |
| 8L12 | Token Dispenser (Int'l Only) |
| 8L13 | Not used |
| 8L14 | Not used |
| 8L15 | Knocker |
| 8L16 | Coin Lockout |
| 8L17 | Left Kicker |
| 8L18 | Right Kicker |
| 8L19 | Upper Jet Bumper |
| 8L20 | Left Jet Bumper |
| 8L21 | Lower Jet Bumper |
| 8L22 | Not used |
| 8L23 | Left Flipper |
| 8L24 | Right Flipper |

## Special switches

`8SW65` Left Kicker, `8SW66` Right Kicker, `8SW67` Upper Jet Bumper, `8SW68` Left Jet Bumper, `8SW69` Lower Jet
Bumper, `8SW70` Not used. Each trigger line has a 100 ohm resistor and a 22 microfarad capacitor to ground. The two
kickers are drawn with two parallel contacts each, the jet bumpers with one.

## Flash-lamp connections

A flasher circuit is drawn as two flash lamps in series from `SOL. B+`, then a `5 ohm 10W` resistor to `SOL. DRIVE`,
with a `330 ohm 7W` resistor from the lamp node to ground.

## Flippers

| Coil | Button | Button wiring | Coil feed | B+ |
| --- | --- | --- | --- | --- |
| 8L24 Right Flipper | RIGHT FLIPPER BUTTON | 1J19-1 ORG-VIO to 7J1-7; 7J1-8 BLU-VIO | 8P3-34 | 8P2-24 GRY |
| 8L23 Left Flipper | LEFT FLIPPER BUTTON | 1J19-2 ORG-GRY to 7J1-9; 7J1-10 BLU-GRY | 8P3-32 | 8P2-23 BLU |

Both `1J19-1` and `1J19-2` are grounded through one relay contact on the CPU board, drawn in a dashed box (labelled
`Z1` here; the CPU schematic calls the relay `K1`). Each flipper coil has an `E.O.S.` contact with a `220uf 250V
(TYPICAL)` capacitor and a diode.
