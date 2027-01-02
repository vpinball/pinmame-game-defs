# Popeye Saves the Earth: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/sims/wpc/prelim/pop.c`, `src/wpc/core.c`, `src/wpc/wpc.c`. Read from the exact pinned source. This is emulator evidence, not a wiring table.

- `GEN_WPCDCS`, dot matrix display 128 x 32, `FLIP_SW(FLIP_L | FLIP_U) | FLIP_SOL(FLIP_L | FLIP_U)`: four flippers, buttons and coils on the Fliptronic board.
- Inversion mask by column: 3 rows 1-7, 4 rows 6-8, 5 rows 1-7, 8 rows 1-3. These are the 20 light barriers of the switch matrix.
- Simulator names: start 13, tilt 14, slam tilt 21, coin door 22, launch button 23.
- There is no custom solenoid, switch or lamp column, and no mechanism handler: nothing turns the wheel or moves the codes 46 to 48.
- `core_updateSw` takes the end-of-stroke contacts 111, 113, 115 and 117 from the flipper coils 45 to 48 and 33 to 36. A host writes the buttons 112, 114, 116 and 118.

| Driver | Game ROM | Year, maker | SHA-1 |
| --- | --- | --- | --- |
| `pop_lx5` (root) | LX-5 | 1994, Bally | f02518546de93256b00bc1f5b92452a10f9e56dd |
| `pop_dx5` | DX-5, LED Ghost Fix | 1994, Bally | ddff92f4840649a17ed570885becd197378d08ac |
| `pop_lx4` | LX-4 | 1994, Bally | 95cc574b1e3e27ff4dff3277da8241f1a89c85a8 |
| `pop_la4` | LA-4 | 1994, Bally | e0219060cf09a757edf19875a224801b3179664c |
| `pop_pa3` | PA-3, Prototype | 1993, Bally | e5b05fcf8aac98993940a2cda2552ff93ee3a518 |
| `pop_pa4` | PA-4, Prototype, LED Ghost Fix | 1993, Bally | 584ff8876114277d868a305f313bd13f1e90a129 |

All six share the game data. The prototypes have another first sound ROM, `popsndp0.u2`.
