# PinMAME declaration and driver

Source: `src/wpc/gts80games.c`, `gts80.c`, `gts80s.c` and `core.c` at revision 46e1a01a0f73dc5ce163d98db1ae435883ecc450.

```c
INIT_S80(spidermn, dispNumeric1, SNDBRD_GTS80S)
INIT_S80D7(spiderm7, dispNumeric3, SNDBRD_GTS80S)
CORE_CLONEDEFNV(spidermn,gts80s,"Amazing Spider-Man, The",1980,"Gottlieb",gl_mGTS80S,0)
CORE_CLONEDEFNV(spiderm7,spidermn,"Amazing Spider-Man, The (7-digit conversion)",2008,"Oliver",gl_mGTS80S,0)
```

| Driver | Game PROMs | System ROMs | Sound |
| --- | --- | --- | --- |
| spidermn | 653-1.cpu CRC 674ddc58, 653-2.cpu ff1ddfd7 | u2_80.bin 4f0bc7b1, u3_80.bin 1e69f9d0 | 653.snd f5650c46, 6530sy80.bin c8ba951d |
| spiderm7 | the same | u2g807dc.bin f8a687b3, u3g807dc.bin 6e31242e | the same |

`dispNumeric1` is four scores of six digits at segment starts 2, 9, 22 and 29, `dispNumeric3` four of seven digits at the same starts. Both have the credits at 40 and 41 and the ball or match number at 42 and 43.
Both macros set GEN_GTS80, no flipper flag and no switch inversion.

- Switches: `riot6532_0a_r` hands the ROM the matrix as it stands. Strobe is the tens digit and return the units digit of a number.
- Solenoids 1 to 9 come from RIOT U6 port A. Lines 90 to 98 of `gts80.c` add 10 (lamp 0 on and lamp 1 off) and 11 (lamp 1).
- Flippers: `core_updateSw` raises 45 and 46 from the button 112 and 47 and 48 from 114 while solenoid 10 is on.
- Lamps 0 to 47 are the twelve latches. 48 to 51 are the inverse of 44 to 47 (`lampMatrix[6] = data ^ 0x0f`). In physical output mode 52 to 60 repeat the solenoids 1 to 9. 61 to 63 are never written.
- General illumination 0 is a reversed #44 bulb on lamp 1's latch, in physical output mode only.
- Option switches: 1 to 32 on the CPU board; 33 to 40 a bank that only the sound and speech board reads; 41 and 42 the two switches of the sound board, read by `gts80s_init` as "Sound/Tones" and "Attract Mode Tunes".
- The sound board's test button is switch -4 and the slam input -1, where 1 means open, that is slammed.
