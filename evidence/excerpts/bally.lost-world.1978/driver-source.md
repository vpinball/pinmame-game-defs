# Lost World in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 308-328. Both sets share GEN_BY35, the six-digit display layout, the lower left and right flipper inputs, no auxiliary lamp columns, the sound board SNDBRD_BY32 and its ROM. The comment above them reads "All games below use Sound Module -32".

| set | clone of | display layout | program ROMs (CRC) | sound (CRC) | year, maker, description |
| --- | --- | --- | --- | --- | --- |
| lostwrld | | dispBy6 | 729-33_1.716 (4ca40b95), 729-48_2.716 (963bffd8), 720-28_6.716 (f24cce3e) | 729-18_3.123 (7b6b7d45) | 1978 Bally, "Lost World" |
| lostwldb | lostwrld | dispBy6 | lost2732.u2 (5aa7a39a), 72832fn.u6 (ea0f70b7) | 729-18_3.123 (7b6b7d45) | 2008 Bally / Oliver, "Lost World (Free Play)" |

The interface of the SNDBRD_BY32 board in `src/wpc/by35snd.c`, line 89, has no handler for the sound diagnostic button, and `sndbrd_diag` in `src/wpc/sndbrd.c`, lines 81-85, calls a handler only when there is one, so the public switch -5 does nothing here. That agrees with the [sound module](sound-module.md), which has no button.
