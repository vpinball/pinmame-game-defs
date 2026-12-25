# Silverball Mania in the pinned driver source

Source: PinMAME `src/wpc/by35games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 730-767. The four sets share GEN_BY35, the same flipper inputs, the sound board SNDBRD_BY51 and no auxiliary lamp columns.

| set | clone of | display layout | U1 / U2 (CRC) | U6 (CRC) | sound (CRC) | year, maker, description |
| --- | --- | --- | --- | --- | --- | --- |
| slbmania | | dispBy6 | 786-16_1.716 (c054733f), 786-17_2.716 (94af0298) | 720-35_6.716 (78d6d289) | 786-11_4.716 (2a3641e6) | 1980 Bally |
| slbmanib | slbmania | dispBy7 | silv2732.u2 (2687a4bc) | 720-3532.u6b (b5e6a3d5) | 786-11_4.716 (2a3641e6) | 2004 Bally / Oliver, 7-digit rev. 90 |
| slbmanic | slbmania | dispBy6 | SBM-PATCH-U1.716 (694fe1bb), 786-17_2.716 (94af0298) | 720-35_6.716 (78d6d289) | 786-11_4.716 (2a3641e6) | 2013 Bally / Idleman, Horseshoe Spot MOD rev. 13 |
| slbmanid | slbmania | dispBy6 | SBM_Remove_Spot_Letter_From_Carousel_786-16_1.716 (4f7861a2), 786-17_2.716 (94af0298) | 720-35_6.716 (78d6d289) | 786-11_4.716 (2a3641e6) | 2013 Bally / Idleman, Horseshoe No Spotting MOD rev. 13 |

slbmanic and slbmanid differ from slbmania in the U1 ROM alone.
