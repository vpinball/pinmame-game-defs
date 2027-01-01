# Dolly Parton in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 586-601. Both sets share GEN_BY35, the lower left and right flipper inputs, no auxiliary lamp columns, the sound board SNDBRD_BY50 and its ROM.

| set | clone of | display layout | U1 / U2 (CRC) | U6 (CRC) | sound (CRC) | year, maker, description |
| --- | --- | --- | --- | --- | --- | --- |
| dollyptn | | dispBy6 | 777-10_1.716 (ca88cb9a), 777-13_2.716 (7fc93ea3) | 720-35_6.716 (78d6d289) | 729-51_3.123 (6e7d3e8b) | 1979 Bally |
| dollyptb | dollyptn | dispBy7 | doll2732.u2 (cd649da3) | 720-3532.u6b (b5e6a3d5) | 729-51_3.123 (6e7d3e8b) | 2004 Bally / Oliver, 7-digit conversion, rev. 90 |

`src/wpc/sndbrd.h` defines SNDBRD_BY50 as SNDBRD_BY32. The interface of that board in `src/wpc/by35snd.c`, line 89, has no handler for the sound diagnostic button, and `sndbrd_diag` in `src/wpc/sndbrd.c`, lines 81-85, calls a handler only when there is one, so the public switch -5 does nothing here. That agrees with the [sound module](sound-module.md), which has no button.
