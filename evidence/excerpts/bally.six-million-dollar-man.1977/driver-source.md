# Six Million Dollar Man in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 330-385. The four sets share GEN_BY35, the lower left and right flipper inputs, input_ports_by35, no auxiliary lamp columns, the sound board SNDBRD_BY32, its PROM 729-18_3.123 (7b6b7d45) and the display flag 0x81.

| set | clone of | display layout | U1 / U2 (CRC) | U6 (CRC) | year, maker, description |
| --- | --- | --- | --- | --- | --- |
| smman | | smmanDisp | 742-20_1.716 (33e55a75), 742-18_2.716 (5365d36c) | 720-30_6.716 (4be8aab0) | 1978 Bally, Six Million Dollar Man, The |
| smmanb | smman | smmanDisp7 | 6mi$2732.u2 (52a6bcd4) | 3032d7.bin (c0fc5342) | 2004 Bally / Oliver, Six Million Dollar Man, The (7-digit conversion rev. 20) |
| smmanc | smman | smmanDisp | 6mi$2732.u2 (52a6bcd4) | strekc.u6 (0ee0d6ac) | 2008 Bally / Oliver, Six Million Dollar Man, The (Free Play rev. 3) |
| smmand | smman | smmanDisp | 6mi$2732.u2 (52a6bcd4) | strekd.u6 (03344105) | 2008 Bally / Oliver, Six Million Dollar Man, The (/10 Scoring Free Play) |

The layouts give the first segment and the width of each display:

| layout | player 1 | player 2 | player 3 | player 4 | player 5 | player 6 | credits | ball in play and match |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| smmanDisp | 2, 6 | 10, 6 | 18, 6 | 26, 6 | 50, 6 | 42, 6 | 35, 2 | 38, 2 |
| smmanDisp7 | 1, 7 | 9, 7 | 17, 7 | 25, 7 | 49, 7 | 41, 7 | 35, 2 | 38, 2 |

In `src/wpc/by35.c` the display flags 0x01 and 0x80 latch the displays of players 5 and 6, one from the output port line that is also the continuous output 20, the other from the second lamp strobe.

The interface of the sound board SNDBRD_BY32 in `src/wpc/by35snd.c` has no handler for the sound diagnostic button, so the public switch -5 does nothing here. That agrees with the [sound module](sound-module.md), which has no button.
