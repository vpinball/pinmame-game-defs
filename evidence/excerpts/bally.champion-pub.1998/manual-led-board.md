# Factory 24-LED board and connector table

Literal schematic and connector transcription from PDF 157, printed 3-27, A-21991-1 (For Life Light Feature). The component diagram prints A-21991. The schematic contains 24 LEDs, twelve 330-ohm series resistors and twelve pairs. No public controller address is printed on this sheet.

| J1 pin | Series pair / purpose |
| --- | --- |
| 1 | COL (common) |
| 2 | KEY |
| 3 | L23 / L24 |
| 4 | L17 / L18 |
| 5 | L19 / L20 |
| 6 | L21 / L22 |
| 7 | L15 / L16 |
| 8 | L13 / L14 |
| 9 | L11 / L12 |
| 10 | L9 / L10 |
| 11 | L1 / L2 |
| 12 | L3 / L4 |
| 13 | L5 / L6 |
| 14 | L7 / L8 |

Every literal connector row follows. Asymmetry between the printed right and left mappings is retained, without a silent correction.

| J1 pin | Right wire | Right serial-board connection | Left wire | Left serial-board connection |
| --- | --- | --- | --- | --- |
| 1 | GRY | J3-10 | GRY | J5-10 |
| 2 | KEY |  | KEY |  |
| 3 | RED-YEL | J4-4 | RED-YEL | J6-4 |
| 4 | RED-BRN | J4-1 | RED-BRN | J6-1 |
| 5 | RED-BLK | J4-2 | RED-BLK | J6-2 |
| 6 | RED-ORG | J4-3 | RED-ORG | J6-3 |
| 7 | YEL-GRY | J3-8 | YEL-GRY | J5-9 |
| 8 | YEL-VIO | J3-7 | YEL-VIO | J5-8 |
| 9 | YEL-BLU | J3-6 | YEL-BLU | J5-6 |
| 10 | YEL-GRN | J3-5 | YEL-GRN | J5-5 |
| 11 | YEL-BRN | J3-1 | YEL-BRN | J5-1 |
| 12 | YEL-RED | J3-2 | YEL-RED | J5-2 |
| 13 | YEL-ORG | J3-3 | YEL-ORG | J5-3 |
| 14 | YEL-BLK | J3-4 | YEL-BLK | J5-4 |

Pins 4 and 6 of the schematic are joined to their pairs by crossing lines: pin 4 runs through R11 to L17/L18, pin 5 through R10 to L19/L20 and pin 6 through R9 to L21/L22. In connector order from the serial board (YEL-BRN, YEL-RED, YEL-ORG, YEL-BLK, YEL-GRN, YEL-BLU, YEL-VIO, YEL-GRY, RED-BRN, RED-BLK, RED-ORG, RED-YEL) the wires therefore reach the pairs L1/L2 to L23/L24 in ascending order.

Native schematic bands and the component strip retain drawing evidence for the pair construction and layout. The component drawing sets the two LEDs of a pair .56 of the distance between neighbouring bars apart, .0201 of the playfield's width, with L23/L24 at the end that carries connector J1 and L1/L2 at the other.
