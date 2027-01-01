# Gilligan's Island: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/sims/wpc/full/gi.c`, `src/wpc/core.c`, `src/wpc/wpc.c`. Read from the exact pinned
source. This is emulator evidence, not a wiring table.

```c
static core_tGameData giGameData = {
  GEN_WPCDMD, wpc_dispDMD,
  { FLIP_SWNO(12,11), 0,0,0,0,0,0,0, NULL, gi_handleMech, NULL, gi_drawMech, &gi_lampPos },
  &giSimData,
  { {0}, { 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x60, 0x00, 0x00, 0x00, 0x70 },
    { swStart, swTilt, swSlamTilt, swCoinDoor, 0} } };
```

- The inversion mask has two bits in the matrix, column 7 rows 6 and 7: 76, the island's lock switch, and 77, its opto. The 0x70 stands in the
  custom column, which the game does not use.
- There are no custom solenoids, switches or lamp columns.
- `FLIP_SWNO(12,11)` has no `FLIP_SOL`. `core_updateSw` copies public 114 into switch 12 and 112 into 11. On this generation it makes the
  solenoids 45 to 48 from the buttons only while the game-on state 31 is on.
- `gi_handleMech`, bit 0x01, the ramp: solenoid 24 sets 62 to 1, ramp down. Solenoid 23 sets it to 0, ramp up.
- `gi_handleMech`, bit 0x02, the island: while 9 is on and 2 is off a counter of 250 steps advances. Every 50 steps a stop begins, 13 steps wide, and
  there 77 and 76 are both 0; between the stops both are 1. The stops come in the order 5, 1, 2, 3, 4.
- The simulator's own island lets 76 follow 77. On the machine the two are separate: 76 tells whether the pin is pulled down.
- The simulator numbers the exits 2 right front, 3 right rear, 4 left rear and 5 left front; 1 is the middle left.
- The switch names start 13, tilt 14, slam tilt 21, coin door 22.

| Driver | Game ROM | Year, maker | SHA-1 |
| --- | --- | --- | --- |
| `gi_l9` (root) | `gilli_l9.rom` | 1992, Bally | 29c4f4ac2aed5b36e1d22490d656b1c4acba7f4c |
| `gi_d9` | `gilli_d9.rom`, LED Ghost Fix | 1992, Bally | 01cb56052c1ccf7334c884a44eb9ae91ca71942a |
| `gi_l8` | `Gilligans_L8_U6.bin` | 1992, Bally | d41447a35b710297786d35aefe235ebd8b354b29 |
| `gi_l3` | `gi_l3.u6` | 1991, Bally | c2a9f02217071768ec1ef9169d2922c0e1585bee |
| `gi_d3` | `gi_d3.u6`, LED Ghost Fix | 1991, Bally | 92b34b252d23dfe7022e9e66fc6091183a262149 |
| `gi_l4` | `gi_l4.u6` | 1991, Bally | 6e0dd293b869ea986ac9cb65b020463a86d955d4 |
| `gi_d4` | `gi_d4.u6`, LED Ghost Fix | 1991, Bally | 1a1fc8d4ddb0c0aebe9688a6bc750c90c7b22cad |
| `gi_l6` | `gi_l6.u6` | 1991, Bally | fade23019600d84492d5a0fc6f4f5be52ec319be |
| `gi_d6` | `gi_d6.u6`, LED Ghost Fix | 1991, Bally | 4450605331f8891d9415893f869e9b2f40938abe |

All nine share `giGameData` and the sound ROMs `gi_u18.l2`, `gi_u15.l2` and `gi_u14.l2`.
