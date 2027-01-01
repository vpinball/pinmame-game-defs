# Gold Wings in the pinned driver source

Source: PinMAME `src/wpc/gts80games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1438-1504. All six sets are declared INITGAME(name, GEN_GTS80B, FLIP616, dispAlpha, SNDBRD_GTS80B, GTS80_DISPALPHA, 0) on the machine driver gl_mGTS80BS1: no switch is inverted, the flipper buttons are copied to 6 and 16, and the display is two rows of 20 alphanumeric characters. All six load the same sound ROMs: drom1.snd (892dbb21), yrom1.snd (e17e9b1f), yrom2.snd (4e482023).

| set | clone of | program ROMs (CRC) | year, maker, description |
| --- | --- | --- | --- |
| goldwing |  | prom2.cpu (a5318c20), prom1.cpu (bf242185) | 1986 Gottlieb, "Gold Wings" |
| goldwgfp | goldwing | prom2.cpu (a5318c20), prom1_fp.cpu (58f19602) | 1986 Flipprojets, "Gold Wings (Free Play)" |
| gldwingg | goldwing | prom2g.cpu (f69c963c), prom1g.cpu (a9349b2f) | 1986 Gottlieb, "Gold Wings (German)", #707Y |
| gldwggfp | goldwing | prom2g.cpu (f69c963c), prom1g_fp.cpu (912c5086) | 1986 Flipprojets, "Gold Wings (German Free Play)" |
| gldwingf | goldwing | prom2f.cpu (50337adf), prom1f.cpu (ec046fc0) | 1986 Gottlieb, "Gold Wings (French)", #707X |
| gldwgffp | goldwing | prom2f.cpu (50337adf), prom1f_fp.cpu (90dd07b7) | 1986 Flipprojets, "Gold Wings (French Free Play)" |
