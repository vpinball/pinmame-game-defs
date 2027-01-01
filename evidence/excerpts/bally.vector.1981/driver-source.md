# Vector in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1409-1470. All sets share GEN_BY35, the display layout `vectorDisp`, the lower left and right flipper inputs, 8 auxiliary lamp columns, the sound board SNDBRD_BY61 and the flags 0x80 (BY35GD_SWVECTOR). Their sound ROMs are the same: 858-01_2.532 (bd2edef9), 858-02_3.532 (c592fb35), 858-03_4.532 (8661d312), 858-06_5.532 (3050edf6).

| set | clone of | U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- | --- |
| vector |  | 858-11_2.732 (323e286b) | 720-53_6.732 (c2e92f80) | 1982 Bally |
| vectora | vector | 858-11_2.732 (323e286b) | 7536fn.u6 (5c892af6) | 2004 Bally / Oliver, free play |
| vector4 | vector | vectoru2.732 (1b1740d5) | vectoru6.732 (42d7f176) | 2004 Bally / Oliver, modified rules rev. 4 |
| vectorb | vector | vec2uN.U2 (6b2cbd42) | vec2uN.U6 (fe504d05) | 2004 Bally / Oliver, modified rules rev. 5 |
| vectorc | vector | one 32 KB ROM, vewo.256 (7b07b152) |  | 2008 Bally / Oliver, modified rules rev. 10 |

`vectorDisp` is `dispBy7` and two more areas: `{4,17,42,3,CORE_SEG7}` and `{4,24,45,3,CORE_SEG7}`, three digits from segment 42 and three from segment 45. These are the halves of the playfield display.

With BY35GD_SWVECTOR `src/wpc/by35.c` reads the switches 41 to 48 as a sixth strobe of the matrix, taken from PB4 of the second PIA, and strobes the playfield display with a line of its own. PB4 is also the line of the continuous output 17, which has no load on the solenoid driver of this game.
