# Maverick controller routing

Pinned authority: PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`. Factual extracts of the named symbols at that revision.

- `degames.c` 1338-1398: the block headed "Maverick - CPU Rev 3b /DMD  Type 3 2x512K Rom - 64K CPU Rom", with the comment `// Prototype game featured a widebody playfield and a "normal" 128x32 display`. `INITGAMES11(mav, GEN_DEDMD64, de_192x64DMD, FLIP6364, SNDBRD_DE2S, SNDBRD_DEDMD64, S11_PRINTERLINE)`; `#define input_ports_mav input_ports_des11`; `CORE_GAMEDEF(mav,402,"Maverick, The Movie (4.04, Display 4.02)",1994,"Sega",de_mDEDMD64S2A,0)`.
- Clones of `mav_402`, all on `init_mav` and the sound ROMs `mavu7.dat`, `mavu17.dat`, `mavu21.dat`:

| Driver | Description | Maker | CPU ROM | Display ROMs |
| --- | --- | --- | --- | --- |
| mav_402 | Maverick, The Movie (4.04, Display 4.02) | Sega | mavcpua.404 CRC(9f06bd8d) | mavdisp0.402, mavdisp3.402 |
| mav_401 | Maverick, The Movie (4.04, Display 4.01) | Sega | mavcpua.404 CRC(9f06bd8d) | mavdsar0.401, mavdsar3.401 |
| mav_404g | Maverick, The Movie (4.04 German, Display 4.00) | Sega | mav_C5_404.bin CRC(F5A07F88) | mav_rom0.bin, mav_rom3.bin |
| mav_400 | Maverick, The Movie (4.00) | Sega | mavgc5.400 CRC(e2d0a88b) | mavdisp0.400, mavdisp3.400 |
| mav_200 | Maverick, The Movie (2.00) | Sega | mavcpua.200 CRC(0d9e9bc3) | mavdisp0.200, mavdisp3.200 |
| mav_100 | Maverick, The Movie (1.00) | Data East | mavcpu.100 CRC(13fdc959) | mavdsp0.100, mavdsp3.100 |

- `degames.c` 77-80 `INITGAMES11`: no custom solenoid count, no `getSol`, no simulator data, and `{10}` as the mux solenoid. Line 82 builds the `des11` input ports from `DE_COMPORTS`; line 89 `#define FLIP6364    FLIP_SWNO(63,64)`.
- `s11.h`: `DE_COMPORTS` declares a toggling Green input (`COREPORT_BITTOG`); `S11_GAMEONSOL` 23, `DE_SWADVANCE` -7, `DE_SWUPDN` -6. `DE_COMPORTS` declares no Country input.
- `gen.h`: `GEN_DEDMD64 U64(0x0000000008000)`, DE 192x64.
- `s11.c` 1259-1265, PWM branch "DataEast/Sega 3b", matched by `strncasecmp(gn, "mav_", 4)`: output 11 is typed `CORE_MODOUT_BULB_44_6_3V_AC_REV` (G.I.) and the eight outputs 25-32 `CORE_MODOUT_BULB_89_32V_DC_S11`, "8 muxed flasher outputs (K1 relay is solenoid #10)".
- `s11.c` `pia2a_r` returns `core_getDip(0)<<7` under the comment "Jumper W7"; `pia2b_w` publishes PIA2:B as solenoids 37-44 for `S11_PRINTERLINE` and names CN3 pins 9, 8, 7 for bits 0-2 and pin 1 for bit 7, eliding bits 3-6.
- `core.c` `core_updateSw` copies the flipper column's 82 to 64 and 84 to 63 on every update and fabricates the paired states 45/46 (right) and 47/48 (left) while the game-on output is up; the FLIP6364 upper-flipper contacts 85-88, 81 and 83 have no source or reader here.
- `core_getSol`: 24, 33-36 and 49-64 have no producer for this driver.
- `de.vbs` (the retained script library): `swLLFlip = 84`, `swLRFlip = 82`, `keyDown`/`vpmKeyUp` write them from the flipper keys; the Green key toggles -6 and the Black key pulses -7.

## CPU schematic (manual PDF page 82, printed 78)

Sheet 2 of 4 of the generic CPU Board Logic Diagram draws PIA 11B PA7 (pin 9), the bit `pia2a_r` returns, pulled to +5 through 4.7K (RA14-9) with a jumper J8 drawn dashed to ground. The CPU Jumper Table on PDF page 2 lists "25. Maverick", CPU version 3, ROM position 5C, installed J5, removed J4, and below it "Bd. Combinations with ROM at Loc. 5C (Games 14-25, Ver3) Installed J1b, J3, J5, J5b, J6b, J7b & J8 Removed J1a, J2, J4, J5a, J6a & J7a". No sheet says what the firmware does with J8. The same sheet draws PIA 11B port B (PB0-PB7) on CN3 pins 9, 8, 7, 5, 4, 3, 2 and 1 through RA3; its CN3 pins 11 and 10 are CA2 and CB2 and pin 6 is the key. The segment names there belong to earlier games; PDF page 74 uses CN3 for the printer data lines.

## CPU Jumper Table (manual PDF page 2)

| Game No. | Game | CPU Ver. | ROM Position | Installed | Removed |
| --- | --- | --- | --- | --- | --- |
| 01 | Laser War | 1 | 5C | J4, J6a, J7a | J5, J6, J7b |
| [merged with row above] | [merged with row above] | 2 | 5B, 5C | J4, J5a, J6a | J5, J5b, J6b |
| 02 | Secret Service | 2 | 5B, 5C | J4 | J5 |
| 03 | Torpedo Alley | 2 | 5B, 5C | J4 | J5 |
| 04 | Time Machine | 2 | 5B, 5C | J4 | J5 |
| 05 | Playboy | 2 | 5B, 5C | J4 | J5 |
| 06 | ABC Monday Night Football | 2 | 5B, 5C | J4 | J5 |
| 07 | Robocop | 2 | 5B, 5C | J4 | J5 |
| 08 | Phantom of the Opera | 2 | 5B, 5C | J4 | J5 |
| 09 | Back to the Future | 3 | 5B, 5C | J4 | J5 |
| 10 | The Simpsons | 3 | 5B, 5C | J4 | J5 |
| 11 | Checkpoint | 3 | 5B, 5C | J4 | J5 |
| 12 | Teenage Mutant Ninja Turtles | 3 | 5B, 5C | J4 | J5 |
| 13 | Batman | 3 | 5B, 5C | J4 | J5 |
| 14 | Star Trek | 3 | 5C | J5 | J4 |
| 15 | Hook | 3 | 5C | J5 | J4 |
| 16 | Lethal Weapon 3 | 3 | 5C | J5 | J4 |
| 17 | Star Wars | 3 | 5C | J5 | J4 |
| 18 | Rocky & Bullwinkle & Friends | 3 | 5C | J5 | J4 |
| 19 | Jurassic Park | 3 | 5C | J5 | J4 |
| 20 | Last Action Hero | 3 | 5C | J5 | J4 |
| 21 | Tales from the Crypt | 3 | 5C | J5 | J4 |
| 22 | The Who's Tommy | 3 | 5C | J5 | J4 |
| 23 | WWF Royal Rumble | 3 | 5C | J5 | J4 |
| 24 | Guns N' Roses | 3 | 5C | J5 | J4 |
| 25 | Maverick | 3 | 5C | J5 | J4 |

- "Board Combinations with ROM at Location 5C (Game 1, Ver1) Installed J1b, J3, J4, J6a, J7a & J8 Removed J1a, J2, J5, J6 & J7b"
- "Bd. Combinations w/ ROM at Locations 5B, 5C (Game 1, Ver2) Installed J1b, J3, J4, J5a, J6a, J7b & J8 Removed J1a, J2, J5, J5b, J6b, & J7a"
- "Bd. Combinations w/ ROM at Loc. 5B, 5C (Games 2-13, Ver2/3) Installed J1b, J3, J4, J5b, J6b, J7b & J8 Removed J1a, J2, J5, J5a, J6a & J7a"
- "Bd. Combinations with ROM at Loc. 5C (Games 14-25, Ver3) Installed J1b, J3, J5, J5b, J6b, J7b & J8 Removed J1a, J2, J4, J5a, J6a & J7a"
- "* Version 1 has a 2K RAM which is a 24-pin IC in Position 5D; Version 2/3 have a 8K RAM which is a 28-PIN IC in Position 5D."
