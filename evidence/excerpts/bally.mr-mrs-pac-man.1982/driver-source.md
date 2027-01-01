# Mr. & Mrs. Pac-Man in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1594-1635. All sets share GEN_BY35, the display layout `m_mpacDisp`, `FLIP_SWNO(33,37)`, 8 auxiliary lamp columns, the sound board SNDBRD_BY61 and the flags 0x80 (BY35GD_SWVECTOR). Their sound ROMs are the same: 872-01_4.532 (d21ce16d) and 872-03_5.532 (8fcdf853).

| set | clone of | U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- | --- |
| m_mpac |  | 872-04_2.732 (5e542882) | 720-53_6.732 (c2e92f80) | 1982 Bally, "Mr. & Mrs. Pac-Man Pinball" |
| m_mpaca | m_mpac | 872-04_2.732 (5e542882) | 7536fn.u6 (5c892af6) | 2004 Bally / Oliver, "Mr. & Mrs. Pac-Man Pinball (Free Play)" |
| m_mpacb | m_mpac | U2 (a697971a) | 720-53_6.732 (c2e92f80) | ???? Bally, "Mr. & Mrs. Pac-Man Pinball (alternate version)" |

The comment above m_mpacb: "plays a "startup" sound, no idea what else was changed?! the U6 dump was also equal to the known one".

`m_mpacDisp` is `dispBy7` and three more areas of two digits: `{4,16,42,2,CORE_SEG7}`, `{4,21,44,2,CORE_SEG7}` and `{4,26,46,2,CORE_SEG7}`. They are the three pairs of the playfield display, from segments 42, 44 and 46.

With BY35GD_SWVECTOR `src/wpc/by35.c` reads the switches 41 to 48 as a sixth strobe of the matrix, taken from PB4 of the second PIA, and strobes the playfield display with a line of its own. PB4 is also the line of the continuous output 17, the gate.
