# Riverboat Gambler: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/s11games.c` lines 1588-1613, `src/wpc/s11.c`, `src/wpc/core.c`. Read from the exact pinned source. This is emulator evidence, not a wiring table.

```c
static core_tLCDLayout dispRvrbt[] = {
  { 0,18,21, 7, CORE_SEG87H },
  { 0, 4,32, 4, CORE_SEG7H },
  { 2, 0, 0,16, CORE_SEG16 },
  { 4, 0,20,16, CORE_SEG8 },{0}
};
INITGAME(rvrbt,GEN_S11C,dispRvrbt,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)
CORE_GAMEDEF(rvrbt, l3, "Riverboat Gambler (L-3)", 1990, "Williams", s11_mS11CS,0)
CORE_CLONEDEF(rvrbt, p7, l3, "Riverboat Gambler (PA-7 Prototype)", 1990, "Williams", s11_mS11CS,0)
```

- **Displays.** Four rows. The `H` types (`CORE_SEGHIBIT`) draw the high byte of a segment word, the others the low one. So digits 21-27 and 32-35 serve two displays each: the low byte is a digit of the lower sixteen-digit display, the high byte
  one of the 7-digit jackpot display or the 4-digit chips display.
- **Select relay.** Solenoid 12 (`sxx.muxSol`). `updsol` moves 1-8 to 25-32 while 12 is energized. `S11_MUXSW2` makes PinMAME write switch 2 from the relay: closed while 12 is energized.
- **Flippers.** `FLIP_SWNO(58,57)`: left 58, right 57, copied from the flipper column on every update.
- **Special solenoids.** `INITGAME` names no switch for 17-22, so PinMAME fires none of them from a switch; the ROM drives them.
- **Sound diagnostic.** -4 reaches only `sndbrd_0_diag` (s11.c line 799), and `GEN_S11C` sets up sound board 1 alone (line 862), so nothing reads it.
- There is no inverted-switch mask and no custom solenoid. PinMAME does not model the wheel.
- **Brightness model** (s11.c 1080-1086): 9, 11, 16 and 25-32 are #89 bulbs at 25 V; 10 is a reversed #44 lamp, the general illumination of the playfield.

| Driver | U26 | U27 | Sound U4 |
| --- | --- | --- | --- |
| `rvrbt_l3` (root) | `gamb_u26.l3`, SHA-1 ea44bb7f8f2ec9e5989be63ba41f674b14d19b8a | `gamb_u27.l3`, SHA-1 1c2b442bc3daef212fe23ff03f5409c354e79989 | `gamb_u4.l2` |
| `rvrbt_p7` | `gamb_u26.pa7`, SHA-1 914d10755c2a1609d3945554fdd8006f7d294287 | `gamb_u27.pa7`, SHA-1 892ea48121165792d10d64dcfc188e4a100e6371 | `gamb_u4.l1`, "this one came separate from the pa7's, but its the best match we have" |

Both share `rvrbtGameData`, U19 and U20.
