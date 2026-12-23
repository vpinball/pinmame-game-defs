# Fire! — Program ROM Name Tables (`fire_u27.l3` and `fire_u27.l2`)

Source: `fire_l3.zip` (SHA-256 `7f65358177d704a968e60fa56d9de3e8553075c6e9192bb3d4b816992933e591`) member
`fire_u27.l3` (32,768 bytes, CRC32 `4ebf4888`, SHA-1 `45dc0231404ed70be2ab5d599a673aac6271550e`, SHA-256
`43f80245a0a113e5e51c10daa648d5bb698f0f79502fccf7cce2de686d3fc28d`), compared with `fire_l2.zip` (SHA-256
`0bc5bb22aed094a08c06134fe8d555d1a01bffb2c012b44da3210f2c9d560761`) member `fire_u27.l2` (SHA-256
`6f148328efceab6b2dd6c56c850b0cf02c174109e27ef9b6c34cc0d515af5b51`).

Comparison between L-2 and L-3: `fire_u27` differs in 9 bytes (`0x0785`, `0x0790-0x0793`, `0x092c`,
`0x3466`, `0x3493`, `0x3d60`), none of which fall inside the lamp, switch, or solenoid name tables; all
three name tables are byte-identical in L-2 and L-3. `fire_u26` differs in 3,130 bytes (game logic
revisions); sound ROMs `fire_u21.l2`, `fire_u22.l2`, and `fire_u4.l1` are byte-identical across both sets.

## Lamp Name Table (`fire_u27.l3` pointer table `0x09bd-0x0a3c`, 14-byte entries)

| Lamp | ROM Text | Lamp | ROM Text | Lamp | ROM Text | Lamp | ROM Text |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `NOT USED` | 17 | `UL BANK TOP` | 33 | `LEFT SPECIAL` | 49 | `UR BANK BUILDIN` |
| 2 | `NOT USED` | 18 | `UL BANK MIDDLE` | 34 | `RIGHT SPECIAL` | 50 | `UR BANK BUILDIN` |
| 3 | `NOT USED` | 19 | `UL BANK BOTTOM` | 35 | `UL BANK BUILDIN` | 51 | `UL CORN BUILDIN` |
| 4 | `FIRE X X2` | 20 | `UR BANK TOP` | 36 | `UL BANK BUILDIN` | 52 | `UL CORN BUILDIN` |
| 5 | `FIRE X X3` | 21 | `UR BANK MIDDLE` | 37 | `LEFT 7000` | 53 | `UC CORN BUILDIN` |
| 6 | `FIRE X X5` | 22 | `UR BANK BOTTOM` | 38 | `LEFT TRAP` | 54 | `UC CORN BUILDIN` |
| 7 | `FIRE X X7` | 23 | `L 16X2 WINDOWS` | 39 | `RIGHT 7000` | 55 | `UR CORN BUILDIN` |
| 8 | `FIRE X X10` | 24 | `R 16X2 WINDOWS` | 40 | `RIGHT TRAP` | 56 | `UR CORN BUILDIN` |
| 9 | `RESCUE SHOT` | 25 | `FIGHT AGAIN` | 41 | `WEST SIDE` | 57 | `LEFT LOCKUP` |
| 10 | `C 16X2 WINDOWS` | 26 | `FIRE PLUG` | 42 | `EAST SIDE` | 58 | `LEFT LOCKUP` |
| 11 | `LL BANK TOP` | 27 | `LEFT HORSE` | 43 | `NOT USED` | 59 | `RIGHT LOCKUP` |
| 12 | `LL BANK MIDDLE` | 28 | `RIGHT HORSE` | 44 | `BONUS 2X` | 60 | `NOT USED` |
| 13 | `LL BANK BOTTOM` | 29 | `LEFT BRK DR` | 45 | `BONUS 3X` | 61 | `LEFT RETURN` |
| 14 | `LR BANK TOP` | 30 | `RIGHT BRK DR` | 46 | `BONUS 4X` | 62 | `RIGHT RETURN` |
| 15 | `LR BANK MIDDLE` | 31 | `LEFT EX BALL` | 47 | `BONUS 5X` | 63 | `LEFT RESCUE` |
| 16 | `LR BANK BOTTOM` | 32 | `RIGHT EX BALL` | 48 | `BONUS 10X` | 64 | `RIGHT RESCUE` |

## Switch Name Table (`fire_u27.l3` `0x0c6d-0x0fec`, 64 x 14-byte entries)

| Sw | ROM Text | Sw | ROM Text | Sw | ROM Text | Sw | ROM Text |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `PLUMB TILT` | 17 | `UL BANK TOP` | 33 | `LEFT OUTLANE` | 49 | `LEFT TP LOCKUP` |
| 2 | `BALL TILT` | 18 | `UL BANK MIDDLE` | 34 | `RIGHT OUTLANE` | 50 | `LEFT BM LOCKUP` |
| 3 | `CREDIT BUTTON` | 19 | `UL BANK BOTTOM` | 35 | `LEFT RET LN` | 51 | `51 NOT USED` |
| 4 | `RIGHT COIN SW` | 20 | `UR BANK TOP` | 36 | `RIGHT RET LN` | 52 | `RIGHT T LOCKUP` |
| 5 | `CENTER COIN SW` | 21 | `UR BANK MIDDLE` | 37 | `LEFT ON RAMP` | 53 | `RIGHT B LOCKUP` |
| 6 | `LEFT COIN SW` | 22 | `UR BANK BOTTOM` | 38 | `RITE ON RAMP` | 54 | `TROU LF 3 BALLS` |
| 7 | `SLAM TILT` | 23 | `LEFT LN CHANGE` | 39 | `LEFT UN RAMP` | 55 | `TROU MD 2 BALLS` |
| 8 | `HISCORE RESET` | 24 | `RITE LN CHANGE` | 40 | `RITE UN RAMP` | 56 | `TROU RT 1 BALL` |
| 9 | `PLAYFLD TILT` | 25 | `SHOOTER LANE` | 41 | `LEFT RAMP DN` | 57 | `L LEFT SLING` |
| 10 | `OUTHOLE` | 26 | `FIRE PLUG` | 42 | `RIGHT RAMP DN` | 58 | `L RIGHT SLING` |
| 11 | `LL BANK TOP` | 27 | `LEFT HORSE` | 43 | `SHOOTER 20000` | 59 | `CENTER RAMP DN` |
| 12 | `LL BANK MIDDLE` | 28 | `RIGHT HORSE` | 44 | `SHOOTER 10000` | 60 | `CENTER WINDOW` |
| 13 | `LL BANK BOTTOM` | 29 | `29 NOT USED` | 45 | `SHOOTER 30000` | 61 | `U LEFT SLING` |
| 14 | `LR BANK TOP` | 30 | `30 NOT USED` | 46 | `SHOOTER 100000` | 62 | `U RIGHT SLING` |
| 15 | `LR BANK MIDDLE` | 31 | `LEFT SAVE T` | 47 | `SHOOTER 5000` | 63 | `CENTER RAMP UP` |
| 16 | `LR BANK BOTTOM` | 32 | `RIGHT SAVE T` | 48 | `SHOOTER 1000` | 64 | `64 NOT USED` |

## Solenoid Name Table (`fire_u27.l3` `0x1045-0x11e8`, 30 x 14-byte entries)

| Step | Public Sol | ROM Text | Step | Public Sol | ROM Text |
| --- | --- | --- | --- | --- | --- |
| 01A | 1 | `OUTHOLE` | 08C | 32 | `FIRE BELL` |
| 01C | 25 | `LF BRK DN FLSH` | 09 | 9 | `CN RAMP MOTOR` |
| 02A | 2 | `BALL RELEASE` | 10 | 10 | `GENERAL ILLUM` |
| 02C | 26 | `RT BRK DN FLSH` | 11 | 11 | `GENERAL INSERT` |
| 03A | 3 | `LEFT UP RAMP` | 12 | 12 | `A/C SELECT` |
| 03C | 27 | `CN RAMP FLASHER` | 13 | 13 | `FIRE MOTOR P` |
| 04A | 4 | `LEFT DN RAMP` | 14 | 14 | `INSERT FLASHER` |
| 04C | 28 | `FIRE FLASHER` | 15 | 15 | `LEFT LOCKUP` |
| 05A | 5 | `FIRE PLUG` | 16 | 16 | `16 WINDOWS` |
| 05C | 29 | `RIGHT DN RAMP` | 17 | 17 | `17 NOT USED` |
| 06A | 6 | `RIGHT LOCKUP` | 18 | 18 | `18 NOT USED` |
| 06C | 30 | `LL BANK FLASHER` | 19 | 19 | `UP LEFT SLING` |
| 07A | 7 | `RIGHT UP RAMP` | 20 | 20 | `UP RITE SLING` |
| 07C | 31 | `LR BANK FLASHER` | 21 | 21 | `DN LEFT SLING` |
| 08A | 8 | `KNOCKER` | 22 | 22 | `DN RITE SLING` |
