# Pinned PinMAME source — the Comet driver contract

`reviewed: true`; copied by the curator from the pinned checkout on 2026-12-23
`source: https://github.com/vpinball/pinmame at 46e1a01a0f73dc5ce163d98db1ae435883ecc450`

The `s11` files are marked BSD-3-Clause; `driver.c`, `core.c` and `core.h` are unmarked and stay under the old MAME license.

Lines are quoted verbatim with their line numbers.

## src/wpc/driver.c

```c
2719: DRIVER(comet,l4)        //S9-540:   06/85 W Comet (L-4)
2720: DRIVER(comet,l5)        //          06/85 W Comet (L-5)
```

## src/wpc/s11games.c

```c
38: #define INITGAMEFULL(name, gen, disp, mux, flip, db, gs1, gs2, sc, ss17,ss18,ss19,ss20,ss21,ss22) \
39: static core_tGameData name##GameData = { \
40:   gen, disp, {flip,0,0,0,0,db,gs1,gs2}, NULL, {{0}}, {mux,{ss17,ss18,ss19,ss20,ss21,ss22}}}; \
41: static void init_##name(void) { core_gameData = &name##GameData; hc55516_set_sample_clock(0, sc); }
...
119: INITGAMEFULL(comet, GEN_S9, s11_dispS9, 0, FLIP_SWNO(0,30),
120:              S11_BCDDIAG|S11_BCDDISP,0,0,18181, 47,48,40,41,42,0)
121: S9_ROMSTARTx4(comet,l4,"cpu_u20.128", CRC(36193600) SHA1(efdc44ef26c2def8f860a0296e27b2c3dac55ec8))
122: S9S_SOUNDROM41111(     "cpu_u49.128", CRC(f1db0cbe) SHA1(59b7f36fb2003b90b288abeff56df62ce50f10c6),
123:                        "spch_u4.732", CRC(d0215c49) SHA1(4f0925a826199b6e8baa5e7fbff5cde9e31d505b),
124:                        "spch_u5.732", CRC(89f7ede5) SHA1(bbfbd991c9e005c2fa36d8458803b121f4933618),
125:                        "spch_u6.732", CRC(6ba2aba6) SHA1(783b4e9b38db8677d91f86cb4805f0fa1ae8f856),
126:                        "spch_u7.732", CRC(36545b22) SHA1(f4a026f3fa58dce81b439d76120a6769f4632955))
127: S9_ROMEND
128: #define input_ports_comet input_ports_s11
129: CORE_CLONEDEF(comet,l4,l5,"Comet (L-4)", 1985, "Williams", s9_mS9S,0)
130:
131: S9_ROMSTARTx4(comet,l5,"cpu_u20.l5",  CRC(d153d9ab) SHA1(0b97591b8ba35207b1427900486d69078ae122bc))
132: S9S_SOUNDROM41111(     "cpu_u49.128", CRC(f1db0cbe) SHA1(59b7f36fb2003b90b288abeff56df62ce50f10c6),
133:                        "spch_u4.732", CRC(d0215c49) SHA1(4f0925a826199b6e8baa5e7fbff5cde9e31d505b),
134:                        "spch_u5.732", CRC(89f7ede5) SHA1(bbfbd991c9e005c2fa36d8458803b121f4933618),
135:                        "spch_u6.732", CRC(6ba2aba6) SHA1(783b4e9b38db8677d91f86cb4805f0fa1ae8f856),
136:                        "spch_u7.732", CRC(36545b22) SHA1(f4a026f3fa58dce81b439d76120a6769f4632955))
137: S9_ROMEND
138: CORE_GAMEDEF(comet, l5, "Comet (L-5)", 1985, "Williams", s9_mS9S,0)
```

Read against the macro: generation `GEN_S9`; display layout `s11_dispS9`; `mux` (`sxx.muxSol`) 0, so no A/C relay and no
C-side copies at 25-32; `FLIP_SWNO(0,30)`, a right-button copy into matrix switch 30 and no left-button copy, with no
`FLIP_SOL`; `custSol` 0; `S11_BCDDIAG|S11_BCDDISP`; `gameSpecific1` and `gameSpecific2` 0 (no `S11_MUXSW2`,
`S11_SNDOVERLAY` or `S11_PRINTERLINE`); special-solenoid switches `sxx.ssSw = {47, 48, 40, 41, 42, 0}` for public
17-22. Both drivers share this game data, the U49 sound ROM and the four speech ROMs; only the U20 game ROM differs.

## src/wpc/s11.c

```c
56: core_tLCDLayout s11_dispS9[] = {
57:   {4, 0, 1,7, CORE_SEG87}, {4,16, 9,7, CORE_SEG87},
58:   {0, 0,21,7, CORE_SEG87}, {0,16,29,7, CORE_SEG87},
59:   DISP_SEG_CREDIT(0,8,CORE_SEG7S),DISP_SEG_BALLS(20,28,CORE_SEG7S),{0}
60: };
...
372: static READ_HANDLER (pia2a_r) { return core_getDip(0)<<7; }
...
907:   if (strncasecmp(gn, "comet_", 6) == 0) { // Comet
908:      core_set_pwm_output_type(CORE_MODOUT_SOL0 +  3 - 1, 2, CORE_MODOUT_BULB_89_25V_DC_S11);
909:      core_set_pwm_output_type(CORE_MODOUT_SOL0 +  7 - 1, 3, CORE_MODOUT_BULB_89_25V_DC_S11);
910:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 11 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Playfield GI output
911:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 13 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Backbox GI output
912:   }
```

The PWM block treats 11 and 13 as reversed 6.3 V AC illumination (output on means lights off) and calls 13 the backbox
circuit. Its flash-bulb typing is offset against the manual: it types 3 and 4 and 7-9, while the game's flash lamps are
on 4, 5 and 7-10 and 3 is the Funhouse eject coil. This affects only PinMAME's modelled brightness, not the public
solenoid states.

Special solenoids can also be written by the ROM through the PIA control lines:

```c
s11.c
537: static void setSSSol(int data, int solNo) {
539:   static const int ssSolNo[2][6] = {{5,4,1,2,0,3},{3,4,5,1,0,2}};
540:   int bit = CORE_SOLBIT(CORE_FIRSTSSSOL + ssSolNo[locals.deGame][solNo]);
618: static WRITE_HANDLER(pia1ca2_w) { setSSSol(data, 0); }
721:  /* out : A/B,CA/B2       */ pia1a_w, pia1b_w, pia1ca2_w, pia1cb2_w,
```

For a Williams game `pia1ca2_w` therefore reaches CORE_FIRSTSSSOL + 5, public 22, whatever its `ssSw` slot holds.

## src/wpc/s11.h and src/wpc/core.h

```c
s11.h
89: #define S11_GAMEONSOL 23
96: #define S11_SWADVANCE     -7
97: #define S11_SWUPDN        -6
98: #define S11_SWCPUDIAG     -5
99: #define S11_SWSOUNDDIAG   -4
core.h
300: #define CORE_FIRSTCUSTSOL  51
301: #define CORE_FIRSTLFLIPSOL 45
302: #define CORE_FIRSTSIMSOL   49
305: #define CORE_SSFLIPENSOL  23
```

The S9 display layout publishes, in LibPinMAME index order, the lower-row 7-digit displays at segment starts 1 and 9
(indices 0 and 1), the upper-row displays at 21 and 29 (2 and 3), the credit digits at 0 and 8 (4 and 5) and the
ball-in-play/match digits at 20 and 28 (6 and 7). The runtime evidence shows player 1's score on index 2.
