# Power Play in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 168-190. The three sets share GEN_BY17, dispBy6, the lower left and right flipper inputs, input_ports_by35 and GAME_USES_CHIMES.

| set | clone of | U2 (CRC) | U6 (CRC) | ROM layout | year, maker, description |
| --- | --- | --- | --- | --- | --- |
| pwerplay | | 724-25_2.716 (43012f35) | 720-20_6.716 (0c17aa4d) | BY17_ROMSTARTx88 | 1978 Bally, Power Play |
| pwerplab | pwerplay | powr2732.u2 (6d18b4a2) | 72132fn.u6 (dad6fdf1) | BY35_ROMSTARTx00 | 2008 Bally / Oliver, Power Play (Free Play) |
| pwerplac | pwerplay | PowerPlay_U2.2716 (ed6a58d5) | System-17_U6.2716 (7171d600) | BY17_ROMSTARTx88 | 2018 Bally, Power Play (Free Play+) |
