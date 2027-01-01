# Raven in the pinned driver source

Source: PinMAME `src/wpc/gts80games.c` at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, lines 1163-1228. All six sets are declared INITGAME(name, GEN_GTS80B, FLIP616, dispAlpha, SNDBRD_GTS80B, GTS80_DISPALPHA, 0) on the machine driver gl_mGTS80BS1: no switch is inverted, the flipper buttons are copied to 6 and 16, and the display is two rows of 20 alphanumeric characters. All six load the same sound ROMs: drom1.snd (a04bf7d0), yrom1.snd (ee5f868b).

| set | clone of | program ROMs (CRC) | year, maker, description |
| --- | --- | --- | --- |
| raven |  | prom2.cpu (481f3fb8), prom1.cpu (edc88561) | 1986 Gottlieb, "Raven" |
| ravena | raven | prom2a.cpu (a693785e), prom1.cpu (edc88561) | 1986 Gottlieb, "Raven (rev. 1)" |
| ravenfp | raven | prom2.cpu (481f3fb8), prom1_fp.cpu (d6e5120b) | 1986 Flipprojets, "Raven (Free Play)" |
| raveng | raven | prom2g.cpu (4ca540a5), prom1g.cpu (3441aeda) | 1986 Gottlieb, "Raven (German)", #702Y |
| ravengfp | raven | prom2g.cpu (4ca540a5), prom1g_fp.cpu (ab3bbef5) | 1986 Flipprojets, "Raven (German Free Play)" |
| ravenafp | raven | prom2a.cpu (a693785e), prom1_fp.cpu (d6e5120b) | 1986 Flipprojets, "Raven (rev. 1 Free Play)" |

A further clone of `raven` follows in the file, `rambo`. It is an unofficial retheme of later years and no part of this record.
