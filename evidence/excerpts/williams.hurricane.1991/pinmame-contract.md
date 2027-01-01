# Hurricane: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/sims/wpc/full/hurr.c`, `src/wpc/core.c`, `src/wpc/wpc.c`. Read from the
exact pinned source. This is emulator evidence, not a wiring table.

```c
static core_tGameData hurrGameData = {
  GEN_WPCFLIPTRON, wpc_dispDMD,
  { FLIP_SWNO(12,11), 0,0,0,0,0,0,0, NULL, hurr_handleMech, NULL, NULL, &hurr_lampPos },
  &hurrSimData,
  { {0}, /* sNO */
    { 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00 },
    { swStart, swTilt, swSlamTilt, swCoinDoor, 0}, } };
```

- The inversion mask has one bit, column 3 row 1: switch 31, the light barrier. Public 0 is the clear beam, whose matrix
  contact is closed; public 1 is a ball in it. 33 to 35 are not inverted: public 1 is a target that is down.
- There are no custom solenoids, switches or lamp columns.
- `FLIP_SWNO(12,11)` has no `FLIP_SOL`. `core_updateSw` therefore copies public 114 into switch 12 and 112 into 11 and makes
  solenoids 45 to 48 itself. wpc.c line 609 passes TRUE for a Fliptronic game, so it does so whether the game is on or not.
- The driver table calls the hardware Fliptronic. The machine has none: its flipper buttons switch the coils through a
  relay on the driver board, and 11 and 12 read the same buttons.
- `hurr_handleMech`: with mechanism bit 0x01, solenoid 2 clears 33, 34 and 35.
- The switch names start 13, tilt 14, slam tilt 21, coin door 22.

| Driver | Game ROM | Year, maker | SHA-1 |
| --- | --- | --- | --- |
| `hurr_l2` (root) | `hurcnl_2.rom` | 1991, Williams | 0088155a2582524d8720d71cd3ff82e8733ef434 |
| `hurr_d2` | `hurcnd_2.rom`, LED Ghost Fix | 1991, Williams | 06b698e48f62dbbfa6e40876dc7d9dfa1bac5990 |
| `hurr_d2bs` | `hurcnl_2_bs_ng.rom`, LED Ghost Fix + Ball Saver MOD | 2026, Williams / whaslbeck | 8cc329c28949500821d936f0683086c217e2b88c |

All three share `hurrGameData` and the sound ROMs `u18.pp`, `u15.pp` and `u14.pp`. The source says of the third: a homebrew patch of
L-2 that adds `an operator-settable ball saver as the last entry under A.2 Feature Adjustments (OFF, or 1-45 SEC., default OFF)
and the LED no-ghost fix that D-2 also carries`. The save window opens when the ball first reaches the playfield, and a
starting multiball closes it.

The simulator's ball states agree with the manual on the paths: shooter lane to 62 (or to 61 when the ball is weak), 61 to 62 to
the left inlane, 63 to 64 to the right inlane, 31 through both wheels to the left inlane, 56 by solenoid 4 to 57, and 57 by
solenoid 5 to the jet bumpers.
