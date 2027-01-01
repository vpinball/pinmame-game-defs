# Spy Hunter in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1787-1809. Both sets share GEN_BY35, the display layout `dispBy7`, `FLIP_SW(FLIP_L)`, 8 auxiliary lamp columns and the sound board SNDBRD_BY45. Their sound ROMs are the same: spy_u3.532 (95ffc1b8) and spy_u4.532 (a43887d0).

| set | clone of | U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- | --- |
| spyhuntr |  | spy-2732.u2 (9e930f2d) | 720-5332.u6 (c2e92f80) | 1984 Bally, "Spy Hunter" |
| spyhunta | spyhuntr | spy-2732.u2 (9e930f2d) | 7536fn.u6 (5c892af6) | 2004 Bally / Oliver, "Spy Hunter (Free Play)" |

`dispBy7` has four areas of seven digits from segments 1, 9, 17 and 25 and two of two digits from 35 and 38.

`FLIP_SW` without `FLIP_SWNO` names no matrix address for a flipper button. So PinMAME does not copy the right button (82) to the lane change contact 12.

`src/wpc/nuova.c`, lines 326-347, has two more clones of `spyhuntr`, the sets of Bell Games' conversion kit Saturn 2, with the display layout `dispNB` and their own sound ROM sat2_snd.764 (6bf15541):

| set | U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- |
| saturn2 | spy-2732.u2 (9e930f2d) | saturn2.u6 (ca72a96b) | 1985 Bell Games, "Saturn 2" |
| saturnfp | saturn2_freeplay.u2 (422f190e) | saturn2_freeplay.u6 (cae795c1) | 2021 Bell Games / Quench, "Saturn 2 (Free Play)" |
