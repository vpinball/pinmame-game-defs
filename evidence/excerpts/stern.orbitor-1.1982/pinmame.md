# Orbitor 1 in PinMAME

Source: PinMAME revision `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/stgames.c:1325-1385`. Attribution: PinMAME contributors; GPL-2.0-or-later.

```c
static core_tLCDLayout dispOrbitor[] = {
  {0, 0, 1,7,CORE_SEG87F},{0,16, 9,7,CORE_SEG87F},
  {2, 0,17,7,CORE_SEG87F},{2,16,25,7,CORE_SEG87F},
  {4, 4,36,2,CORE_SEG7}, {4,10,38,2,CORE_SEG7}, {4,20,33,3,CORE_SEG7},{0}
};
INITGAME(orbitor1,GEN_STMPU200,dispOrbitor,FLIP_SW(FLIP_L),0,SNDBRD_ST300V,0)
CORE_GAMEDEFNV(orbitor1,"Orbitor 1",1982,"Stern",by35_mST200v,0)
```

The seven displays are the four scores, the credits, the ball or match number and a three-digit ball timer. LibPinMAME adds an eighth display, a 128 x 32 dot picture of the segments, which is not a part of the machine.

All five programs share this layout, the board generation and the sound ROMs `snd_u9.716` and `snd_u10.716`. They differ in the CPU ROMs:

| Driver | Replaced CPU ROMs | Description |
| --- | --- | --- |
| orbitor1 | | Orbitor 1 |
| orbitofp | U5, U2 | Orbitor 1 (Free Play) |
| orbitora | U1, U5 | Orbitor 1 (MOD) |
| orbitorb | U1, U5, U2 | Orbitor 1 (MOD Free Play) |
| orbitorc | U1, U5 | Orbitor 1 (MOD No Timed Game) |
