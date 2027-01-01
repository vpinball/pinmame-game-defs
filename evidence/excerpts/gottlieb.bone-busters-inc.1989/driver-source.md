# Bone Busters Inc. in the pinned driver source

Source: PinMAME `src/wpc/gts80games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 2387-2451. All six sets are declared INITGAME(name, GEN_GTS80B, FLIP616, dispAlpha, SNDBRD_GTS80B, GTS80_DISPALPHA, 0x80) on the machine driver gl_mGTS80BS3A: the flipper buttons are copied to 6 and 16, and the display is two rows of 20 alphanumeric characters. All six load the same sound ROMs: drom2.snd (d147d78d), drom1.snd (ec43f4e9), yrom1.snd (a95eedfc).

| set | clone of | program ROMs (CRC) | year, maker, description |
| --- | --- | --- | --- |
| bonebstr |  | prom2.cpu (681643df), prom1.cpu (052f97be) | 1989 Gottlieb, "Bone Busters Inc." |
| bonebsfp | bonebstr | prom2.cpu (681643df), prom1_fp.cpu (c5914b1f) | 1989 Flipprojets, "Bone Busters Inc. (Free Play)" |
| bonebstg | bonebstr | prom2g.cpu (3b85c8bd), prom1g.cpu (a0aab93e) | 1989 Gottlieb, "Bone Busters Inc. (German)", #719Y |
| bonebgfp | bonebstr | prom2g.cpu (3b85c8bd), prom1g_fp.cpu (0063411b) | 1989 Flipprojets, "Bone Busters Inc. (German Free Play)" |
| bonebstf | bonebstr | prom2f.cpu (73b6486e), prom1f.cpu (3d334065) | 1989 Gottlieb, "Bone Busters Inc. (French)", #719X |
| bonebffp | bonebstr | prom2f.cpu (73b6486e), prom1f_fp.cpu (5aa1bb17) | 1989 Flipprojets, "Bone Busters Inc. (French Free Play)" |
