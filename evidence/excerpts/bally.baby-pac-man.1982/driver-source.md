# Baby Pac-Man in the pinned driver source

Source: PinMAME at 46e1a01a0f73dc5ce163d98db1ae435883ecc450.

## Sets, `src/wpc/byvidgames.c` lines 1-63

`INITGAMEVP(babypac,byVP_dispBabyPac,FLIP_SWNO(0,1),SNDBRD_BY45BP,0)` serves all three sets; the generation field of the game data is 0. Machine driver `byVP1`, screen `ROT90`, no flags beyond those of the video orientation.

| set | clone of | U2 | U6 | U9 | U10 | U11 | U12 | U29 | year, maker, description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| babypac |  | 891-08 (7f7242d1) | 891-15 (6136d636) | 891-13 (7fa570f3) | 891-11 | 891-05 | 891-06 | 891-12 | 1982 Bally, "Baby Pac-Man (Video/Pinball Combo)" |
| babypaca | babypac | the same | the same | 891-16 (781e90e9) | the same | the same | the same | the same | 1983 Bally, "Baby Pac-Man (Video/Pinball Combo, Updated U9)" |
| babypacn | babypac | pacmann.u2 (734710cb) | the same | babyvidn.u9 (e937eb02) | the same | the same | the same | the same | 2006 Bally / Oliver, "Baby Pac-Man (Video/Pinball Combo, Home Rom)" |

The comment above babypaca: "Vidiot U9 ROM Update 891-16 per Service-Bulletin dated July 11 1983".

## Inputs, `src/wpc/byvidpin.h` and `src/wpc/byvidpin.c`

| address | name in the driver | read by |
| --- | --- | --- |
| -7 | BYVP_SWSELFTEST | PIA0 CA1 of the main CPU |
| -6 | BYVP_SWCPUDIAG | NMI of the main CPU |
| -5 | BYVP_SWSOUNDDIAG | sound board diagnostic |
| -4 | BYVP_SWVIDEODIAG | NMI of the video CPU |
| -3 | BYVP_SWJOYRIGHT | PIA2 PB4 of the video CPU |
| -2 | BYVP_SWJOYLEFT | PIA2 PB5 |
| -1 | BYVP_SWJOYDOWN | PIA2 PB6 |
| 0 | BYVP_SWJOYUP | PIA2 PB7 |

`pia2b_r` returns `swMatrix[0] & 0xf0` while PA7 is set. While PA6 is set it returns bit 0 of matrix column 6, address 41, with the comment "Power Button for Granny".

`pia0b_r` reads the option banks with PA5, PA6, PA7 and CB2, and otherwise the matrix columns of PA0-PA4 and of PIA1 PB7, the sixth strobe.

`BYVP_babypac_PORT` names the option switches. Its defaults are on for S7, S8 and S27 and off for the rest. It calls 1-5 "Rt. Coin Chute" and 9-13 "Lt. Coin Chute"; the manual prints them the other way round, and a run shows that the manual is right ([options](options.md)).

## Outputs, `src/wpc/byvidpin.c`

- `byVP_lampStrobe(board, lampadr)`: two decoders, one per data bit PA6 and PA7, and `board` is the phase of the zero crossing. `public lamp = phase * 32 + decoder * 16 + selector + 1`; selector 15 is ignored.
- `pia1b_w`, momentary outputs while CB2 is low: `(1<<(data & 0x07)) & 0x7f`, public 1 to 7.
- `pia1b_w`, continuous outputs: `(~core_revnyb(data>>4) & 0x0f)<<6`. PB6, PB5 and PB4 become public 8, 9 and 10, active low. PB7, the sixth switch strobe, falls on public 7.
- `byVP_vblank`: `core_updateSw(coreGlobals.solenoids & 0x00000080)`, so the flippers work while public 8 is on.

`core_updateSw` in `src/wpc/core.c` copies the right button 82 to the address that `FLIP_SWNO` names, here 1, on every update, and raises 45 and 46 for the right button and 47 and 48 for the left one while the flippers are enabled.

## Display

`byVP_dispBabyPac` is `{0,0,192,256,CORE_VIDEO|CORE_VIDEO_ROT90,byVP_update}`: one video area, turned by 90 degrees.
