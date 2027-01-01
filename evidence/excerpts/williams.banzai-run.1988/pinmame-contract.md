# Banzai Run: pinned emulator contract

Source: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/s11games.c` lines 532-586, `src/wpc/s11.c`,
`src/wpc/core.c`. Read from the exact pinned source. This is emulator evidence, not a wiring table.

```c
INITGAME(bnzai, GEN_S11B,s11_dispS11b1,12, FLIP_SWNO(25,34),0,0)
CORE_GAMEDEF(bnzai, l3, "Banzai Run (L-3)", 1988, "Williams", s11_mS11BS,0)
CORE_CLONEDEF(bnzai,t3,l3,"Banzai Run (L-3 Target sound fix)", 2011, "Williams / Francis", s11_mS11BS,0) // yellow, green, red, and blue target sounds have been changed
CORE_CLONEDEF(bnzai,g3,l3,"Banzai Run (G-3 German)", 1988, "Williams", s11_mS11BS,0) // actually reports as G-3, not LG-3
CORE_CLONEDEF(bnzai,l1,l3,"Banzai Run (L-1)", 1988, "Williams", s11_mS11BS,0)
CORE_CLONEDEF(bnzai,pa,l3,"Banzai Run (P-A Prototype)", 1988, "Williams", s11_mS11BS,0)
```

The select relay is solenoid 12 (`sxx.muxSol`). `INITGAME` names no switch for the special solenoids, so PinMAME fires none of 17-22
from a switch; the ROM drives them. There is no inverted-switch mask, no extra lamp column and no custom solenoid. PinMAME does not know
that lamp column 3 serves two sets of lamps.

`updsol` (s11.c lines 555-580), while bit 12 is set:

```c
coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0x00ffff00) |
                             (coreGlobals.pulsedSolState << 24);
```

Solenoids 1-8 move to 25-32.

| Driver | U26 | U27 |
| --- | --- | --- |
| `bnzai_l3` (root) | `banz_u26.l3`, SHA-1 32c03178cc9d9514f76e084e56f6cf6f82754331 | `banz_u27.l3`, SHA-1 84929aaad8a8e4a312a230b73f206d3b43a04dc3 |
| `bnzai_t3` | `banz_u26.l3t`, SHA-1 f8477b93b9bd5d86ff938c4651dc56d6041884bf | as the root |
| `bnzai_g3` | `banz_u26.l3g`, SHA-1 0bcd5dfd872656d0261a819e3dbd222754585ec0 | as the root |
| `bnzai_l1` | `u26-l1.rom`, SHA-1 6de78345e5839a4ae9ff97273b6edb2635e0e8b4 | `u27-l1.rom`, SHA-1 a7b42c2cd8c1e3810a319c755e52273454d5ca41 |
| `bnzai_pa` | `u26-pa.rom`, SHA-1 0332b51ecfc548f72eaca402d83a5ad6dd223272 | `u27-pa.rom`, SHA-1 b2291e9e65f8392f2f05f116dc47fcaf37500e60 |

All five share `bnzaiGameData` and the sound ROMs, except that `bnzai_pa` has its own U4 (`u4-p7.rom`).

The brightness model (s11.c lines 950-955) types 10, 11 and 22 as reversed #44 lamps, 22 with the comment "Upper Lamp GI output", and 25-32 as #89 bulbs
at 25 V.

`s11_dispS11b1` gives four display rows of seven characters at segment 1, 9, 21 and 29. The first two are alphanumeric.
