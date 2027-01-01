# Hollywood Heat in the pinned driver source

Source: PinMAME `src/wpc/gts80games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1279-1341. All six sets are declared INITGAME(name, GEN_GTS80B, FLIP616, dispAlpha, SNDBRD_GTS80B, GTS80_DISPALPHA, 0) on the machine driver gl_mGTS80BS1: no switch is inverted, the flipper buttons are copied to 6 and 16, and the display is two rows of 20 alphanumeric characters. All six load the same sound ROMs: drom1.snd (a698ec33), yrom1.snd (9232591e), yrom2.snd (51709c2f).

| set | clone of | program ROMs (CRC) | year, maker, description |
| --- | --- | --- | --- |
| hlywoodh |  | prom2.cpu (a465e5f3), prom1.cpu (0493e27a) | 1986 Gottlieb, "Hollywood Heat" |
| hlywdhfp | hlywoodh | prom2.cpu (a465e5f3), prom1_fp.cpu (63bc8395) | 1986 Flipprojets, "Hollywood Heat (Free Play)" |
| hlywodhg | hlywoodh | prom2g.cpu (bf60b631), prom1g.cpu (0f212d15) | 1986 Gottlieb, "Hollywood Heat (German)", #703Y |
| hlywhgfp | hlywoodh | prom2g.cpu (bf60b631), prom1g_fp.cpu (11fa2432) | 1986 Flipprojets, "Hollywood Heat (German Free Play)" |
| hlywodhf | hlywoodh | prom2f.cpu (969ca81f), prom1f.cpu (ddc45d2d) | 1986 Gottlieb, "Hollywood Heat (French)", #703X |
| hlywhffp | hlywoodh | prom2f.cpu (969ca81f), prom1f_fp.cpu (9b7df518) | 1986 Flipprojets, "Hollywood Heat (French Free Play)" |

Three further clones of `hlywoodh` follow in the file, `bubba`, `beachbms` and `tomjerry`. They are unofficial rethemes of later years and no part of this record.
