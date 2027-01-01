# Road Kings: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/s11games.c` lines 232-268, `src/wpc/s11.c`,
`src/wpc/s11.h`, `src/wpc/core.c`. Read from the exact pinned source. This is emulator evidence, not a wiring table.

```c
INITGAMEFULL(rdkng, GEN_S11X, s11_dispS11,12, FLIP_SWNO(47,48),
             S11_BCDDIAG,S11_RKMUX,0,0, 43,44,24,25,26,27)
```

So the select relay is solenoid 12 (`sxx.muxSol`), and the special solenoids 17-22 follow switches 43, 44, 24, 25, 26 and 27
while the game-on output 23 is set. There is no inverted-switch mask, no extra lamp column and no custom solenoid.

`updsol` (s11.c lines 555-580) has a branch of its own for this game. While bit 12 is set:

```c
if (core_gameData->hw.gameSpecific1 & S11_RKMUX) /* special case WMS Road Kings */
  coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0x00ff8fef)      |
                              ((coreGlobals.pulsedSolState & 0x00000010)<<20) |
                              ((coreGlobals.pulsedSolState & 0x00007000)<<13);
```

Bit 4 (solenoid 5) moves to bit 24 (solenoid 25), and bits 12-14 (13, 14, 15) move to bits 25-27 (26, 27, 28). Every other
solenoid stays where it is. Other System 11 games move 1-8 to 25-32 instead.

| Driver | U26 | U27 |
| --- | --- | --- |
| `rdkng_l4` (root) | `road_u26.l4`, SHA-1 cf46e8c5e417999150403d6d40adf8c36b1c0347 | `road_u27.l4`, SHA-1 6438505bb335f670e0892126764819a48eec9b88 |
| `rdkng_l3` | `road_u26.l3`, SHA-1 c1791724761cdd1d863e12b02655c5fed8936162 | `road_u27.l3`, SHA-1 18524d22a75b0569bb480d847cef8047ee51f91e |
| `rdkng_l2` | `road_u26.l1`, SHA-1 d6c3b6dab328f23cc4506e4f56cd0beeb06fb3cb | `road_u27.l2`, SHA-1 c52aca20639f519a940951ef04c2bd179a596b30 |
| `rdkng_l1` | `road_u26.l1`, SHA-1 d6c3b6dab328f23cc4506e4f56cd0beeb06fb3cb | `road_u27.l1`, SHA-1 0cf06f8e16d738f0bc0111e2e12351a26e2f02c6 |

All four share `rdkngGameData`, the sound ROMs `road_u21.l1`, `road_u22.l1` and `road_u4.l1`, and the machine `s11_mS11XS`.

The brightness model (s11.c lines 1087-1092) types solenoid 5, 7-8 and 14-15 as #89 bulbs at 25 V and 11 as a reversed G.I.
output. The manual names #63 lamps for the flashers.

`s11_dispS11` gives eight display rows: players 1-4 of seven characters at segment 1, 9, 21 and 29, and four single digits at
0, 8, 20 and 28.
