# Star Trek in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 490-525. The four sets share GEN_BY35, the lower left and right flipper inputs, input_ports_by35, no auxiliary lamp columns, the sound board SNDBRD_BY50 and its PROM 729-18_3.123 (7b6b7d45).

| set | clone of | display layout | U1 / U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- | --- | --- |
| startrek | | dispBy6 | 745-11_1.716 (a077efca), 745-12_2.716 (f683210a) | 720-30_6.716 (4be8aab0) | 1979 Bally, Star Trek |
| startreb | startrek | dispBy7 | star2732.u2 (34dd99c3) | 3032d7.bin (c0fc5342) | 2004 Bally / Oliver, Star Trek (7-digit conversion rev. 20) |
| startrec | startrek | dispBy6 | star2732.u2 (34dd99c3) | strekc.u6 (0ee0d6ac) | 2008 Bally / Oliver, Star Trek (Free Play rev. 3) |
| startred | startrek | dispBy6 | star2732.u2 (34dd99c3) | strekd.u6 (03344105) | 2008 Bally / Oliver, Star Trek (/10 Scoring Free Play) |

`src/wpc/sndbrd.h` defines SNDBRD_BY50 as SNDBRD_BY32. The interface of that board in `src/wpc/by35snd.c`, line 89, has no handler for the sound diagnostic button, so the public switch -5 does nothing here. That agrees with the [sound module](sound-module.md), which has no button.
