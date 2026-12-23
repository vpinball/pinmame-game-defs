# Devil's Dare: PinMAME declaration

Source: `src/wpc/gts80games.c`, `gts80.c`, `gts80s.c` and `gts80s.h` at revision 46e1a01a0f73dc5ce163d98db1ae435883ecc450.

```c
{6, 1, 50, 6, CORE_SEG9}    /* dispDevilsdare, after DISP_SEG_IMPORT(dispNumeric3) */
{6, 17, 44, 6, CORE_SEG9}
```

`dispNumeric3` gives four seven-digit scores at segment starts 2, 9, 22 and 29 and single digits at 40, 41, 42 and 43. The controller therefore lists display 0 to 3 as the scores, 4 to 7 as the status digits, 8 as the six digits from 50 and 9 as the six digits from 44. The source gives the last two no name.

| driver | parent | init | control ROM | sound ROMs | sound board |
| --- | --- | --- | --- | --- | --- |
| dvlsdre | gts80a | INIT_S80A | 670-1.cpu, CRC 6318bce2 | 670-s1.snd 506bc22a, 670-s2.snd f662ee4b | SNDBRD_GTS80SS_VOTRAX |
| dvlsdrea | dvlsdre | INIT_S80A | 670-2.cpu, CRC 4304eefd | same as dvlsdre | SNDBRD_GTS80SS_VOTRAX |
| dvlsdre2 | dvlsdre | INIT_S80A | 670-a.cpu, CRC 353b2e18, comment "670-F2" | 670-a-s.snd f141d535, 6530sy80.bin c8ba951d | SNDBRD_GTS80S |

All three use `input_ports_gts80`, the year 1982 and the same display layout. `INIT_S80A` sets no switch inversion, no extra lamp column and hardware generation GEN_GTS80A, 0x200000000.

- `gts80.c` publishes solenoids 1 to 9 from the driver latch, 10 as lamp 0 and not lamp 1, and 11 as lamp 1. The flipper buttons 112 and 114 produce 45/46 and 47/48 while the game is on.
- Lamps 0 to 47 are the latches, 48 to 51 the complements of 44 to 47. In physical output mode 52 to 60 repeat solenoids 1 to 9 and G.I. 0 is the reverse of lamp 1.
- `gts80ss_init` reads DIP bank 4 (public 33 to 40) and names S6 "speech enabled" and S7 "connected, usage unknown"; it leaves S2 and S8 unread. `gts80s_init` reads bank 5 (41, 42): "Sound/Tones" and "Attract Mode Tunes".
