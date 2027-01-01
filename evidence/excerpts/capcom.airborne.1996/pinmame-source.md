# Pinned PinMAME source

`vpinball/pinmame` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`. Every quoted line is copied verbatim, trailing blanks removed.

## `src/wpc/capgames.c`

Line 8:

```c
#define FLIP(x) (FLIP_SWNO(5,6) + FLIP_SOL(x))
```

Line 23:

```c
// sw. row number:  0   1     2     3     4     5     6     7     8
```

Lines 27-28:

```c
#define capInvSw3  {0, 0x00, 0x70, 0x40, 0x78, 0x00, 0x40, 0x80, 0x03}
#define capInvSw4  {0, 0x00, 0x70, 0x40, 0x78, 0x00, 0x40, 0x80, 0x03}
```

Lines 42-43:

```c
#define capFlip3  FLIP(FLIP_L)
#define capFlip4  FLIP(FLIP_L)
```

Lines 162-202:

```c
/ Airborne (03/96)
/-------------------------------------------------------------------*/
//Version 1.6
INITGAMEFF(abv106, 3, cc_dispDMD128x32, 3, SNDBRD_CAPCOMS, 9, 0x0a7c6)
CC_ROMSTART_4(abv106,  "u1l_v16.bin", CRC(59b258f1) SHA1(764496114609d65648e1c7b12409ec582037d8df),
                       "u1h_v16.bin", CRC(a4571905) SHA1(62fabc45e81c49125c047c6e5d268d4093b860bc),
                       "u2l_v10.bin", CRC(a15b1ec0) SHA1(673a283ddf670109a9728fefac2bcf493d70f23d),
                       "u2h_v10.bin", CRC(c22e3338) SHA1(1a25c85a1ed59647c40f9a4d417d78cccff7e51c))
CAPCOMS_SOUNDROM3("u24_v11.bin", CRC(d46212f4) SHA1(50f1279d995b597c468805b323e0252800b28274),
				  "u28_v10.bin", CRC(ca3c6954) SHA1(44345c0a720c78c312459425c54180a4c5413c0d),
				  "u29_v10.bin", CRC(8989d566) SHA1(f1827fb5c1d917a324fffe2035e87fcca77f362f),
				  "u30_v11.bin", CRC(e16f1c4d) SHA1(9aa0ff87c303c6a8c95ef1c0e5382abad6179e21))
CC_ROMEND
CORE_GAMEDEFNV(abv106,"Airborne (1.6)",1996,"Capcom",cc2,0)

//Version 1.5
INITGAME(abv105, 3, cc_dispDMD128x32, 3, SNDBRD_CAPCOMS, 9)
CC_ROMSTART_4(abv105,  "u1l_v15.bin", CRC(c66e8abc) SHA1(06e5b36dcb98eb33c7239592bb8e2485814789b3),
                       "u1h_v15.bin", CRC(de642229) SHA1(cb62d966f8088d069d66faec1554c63e504f18d6),
                       "u2l_v10.bin", CRC(a15b1ec0) SHA1(673a283ddf670109a9728fefac2bcf493d70f23d),
                       "u2h_v10.bin", CRC(c22e3338) SHA1(1a25c85a1ed59647c40f9a4d417d78cccff7e51c))
CAPCOMS_SOUNDROM3("u24_v11.bin", CRC(d46212f4) SHA1(50f1279d995b597c468805b323e0252800b28274),
				  "u28_v10.bin", CRC(ca3c6954) SHA1(44345c0a720c78c312459425c54180a4c5413c0d),
				  "u29_v10.bin", CRC(8989d566) SHA1(f1827fb5c1d917a324fffe2035e87fcca77f362f),
				  "u30_v11.bin", CRC(e16f1c4d) SHA1(9aa0ff87c303c6a8c95ef1c0e5382abad6179e21))
CC_ROMEND
CORE_CLONEDEFNV(abv105,abv106,"Airborne (1.5)",1996,"Capcom",cc2,0)

//Redemption Version 1.6I
INITGAME(abv106r, 4, cc_dispDMD128x32, 3, SNDBRD_CAPCOMS, 9)
CC_ROMSTART_4(abv106r, "u1l_v16i.bin",CRC(7d7d2d85) SHA1(5c83022d7c0b61b15455942b3bdd0cf89fc75b57),
                       "u1h_v16i.bin",CRC(b9bc0c5a) SHA1(e6fc393b970a2c354e0b0150dafbbbea2a85b92d),
                       "u2l_v10.bin", CRC(a15b1ec0) SHA1(673a283ddf670109a9728fefac2bcf493d70f23d),
                       "u2h_v10.bin", CRC(c22e3338) SHA1(1a25c85a1ed59647c40f9a4d417d78cccff7e51c))
CAPCOMS_SOUNDROM3a("u24_v11.bin", CRC(d46212f4) SHA1(50f1279d995b597c468805b323e0252800b28274),
				   "u28_v10.bin", CRC(ca3c6954) SHA1(44345c0a720c78c312459425c54180a4c5413c0d),
				   "u29_v10.bin", CRC(8989d566) SHA1(f1827fb5c1d917a324fffe2035e87fcca77f362f),
				   "u30_v11.bin", CRC(e16f1c4d) SHA1(9aa0ff87c303c6a8c95ef1c0e5382abad6179e21),
				   "u31_v11i.bin",CRC(57794507) SHA1(9ec7648d948893a37dcda3a9c5ff56c7ce725291))
CC_ROMEND
CORE_CLONEDEFNV(abv106r,abv106,"Airborne (Redemption 1.6)",1996,"Capcom",cc2,0)
```

## `src/wpc/capcom.c`

Line 107:

```c
#define HAS_SWITCH_BOARD (core_gameData->hw.lampCol > 1)
```

Lines 211-219:

```c
static SWITCH_UPDATE(cc) {
  if (inports) {
    CORE_SETKEYSW(inports[CORE_COREINPORT],0xcf,9);
    if (HAS_SWITCH_BOARD)
      CORE_SETKEYSW(inports[CORE_COREINPORT]>>8,0xff,0);
    else
      CORE_SETKEYSW(((inports[CORE_COREINPORT]>>8)<<4),0xf0,2);
  }
}
```

The switch board's read:

Line 593:

```c
        data = (coreGlobals.swMatrix[swcol+4] << 8 | coreGlobals.swMatrix[swcol]) ^ 0xffff; //Switches are inverted
```

The cabinet read:

Lines 611-612:

```c
      if (HAS_SWITCH_BOARD) {
        data = coreGlobals.swMatrix[0] << 8 | coreGlobals.swMatrix[9];
```

Lines 729-737:

```c
      // Mirror the flipper coils (solenoids 9..12) to PinMAME's flipper outputs, which tables (sLRFlipper etc.) and DOF use;
      // the coils stay on 9..12 too. Each goes to the power output locals.flipMirror (0: none, see CAPCOM_LEGACY_FLIPPER_SWAP)
      // and the hold output after it, as binary mode reports the hold coil on with either coil
      for (int i = 0; i < 4; i++)
        if (locals.flipMirror[i]) {
          core_write_pwm_output(CORE_MODOUT_SOL0 + locals.flipMirror[i] - 1, 1, (soldata >> (8 + i)) & 0x01);
          core_write_pwm_output(CORE_MODOUT_SOL0 + locals.flipMirror[i]    , 1, (soldata >> (8 + i)) & 0x01);
        }
      break;
```

Lines 797-801:

```c
  coreGlobals.nLamps = 64 + core_gameData->hw.lampCol * 8; // Lamp Matrix A & B, +1 col for PWM diag LED
  core_set_pwm_output_type(CORE_MODOUT_LAMP0, coreGlobals.nLamps - 8, CORE_MODOUT_BULB_44_20V_DC_CC);
  core_set_pwm_output_type(CORE_MODOUT_LAMP0 + coreGlobals.nLamps - 8, 8, CORE_MODOUT_NONE); // Unused
  core_set_pwm_output_type(CORE_MODOUT_LAMP0 + coreGlobals.nLamps - 8, 1, CORE_MODOUT_LED); // CPU Board Diagnostic LED
  core_set_pwm_output_type(CORE_MODOUT_LAMP0 + coreGlobals.nLamps - 7, 1, CORE_MODOUT_LED); // Sound Board Diagnostic LED
```

Line 802:

```c
  coreGlobals.nSolenoids = CORE_FIRSTCUSTSOL - 1 + core_gameData->hw.custSol;
```

Lines 817-820:

```c
  locals.flipMirror[0] = CAPCOM_LEGACY_FLIPPER_SWAP ? sLRFlipPow : sLLFlipPow;
  locals.flipMirror[1] = CAPCOM_LEGACY_FLIPPER_SWAP ? sLLFlipPow : sLRFlipPow;
  locals.flipMirror[2] = sURFlipPow;
  locals.flipMirror[3] = sULFlipPow;
```

Lines 823-827:

```c
  if (strncasecmp(gn, "abv", 3) == 0) { // Airborne
    core_set_pwm_output_type(CORE_MODOUT_SOL0 + 20 - 1, 9, CORE_MODOUT_BULB_89_20V_DC_WPC);
    // "FLIPPER STRENGTH" (2..16, factory 12) as the power pattern of the left and right flipper descriptors
    cc_set_flip_strength(CC_FLIP_PATTERN16, 0x397e, 0x3996, 0, 0);
  }
```

Lines 876-879:

```c
  // No mirror to an upper flipper the game doesn't declare (capgames.c): 11/12 drive other devices there
  for (int i = 2; i < 4; i++)
    if (!(core_gameData->hw.flippers & FLIP_SOL(locals.flipMirror[i] == sURFlipPow ? FLIP_UR : FLIP_UL)))
      locals.flipMirror[i] = 0;
```

Lines 1005-1011:

```c
static int cc_m2sw(int col, int row) {
  // col 0..8 => 0 is cabinet switch, 1..8 is playfield matrix => 9..80
  if (col < 9)
     return 9 + row + col * 8;
  // col 9 => base cabinet switch (all games) => 1..8
  if (col == 9)
     return 1 + row;
```

## `src/wpc/core.c`

Lines 1832-1834:

```c
    /*-- set switches in matrix for non-fliptronic games --*/
    if (FLIP_SWL(flip)) core_setSw(FLIP_SWL(flip), swFlip & CORE_SWLLFLIPBUTBIT);
    if (FLIP_SWR(flip)) core_setSw(FLIP_SWR(flip), swFlip & CORE_SWLRFLIPBUTBIT);
```

## What the definition derives from these lines

- Airborne has a switch board (`hw.lampCol` is 9), so public 9-16 are read, with the cabinet word; 17-80 are internal columns
  1-8. The read inverts every bit, so outside the `capInvSw` mask a public 1 is a closed contact.
- The mask's bits are column 2 `0x70` (public 29-31), column 3 `0x40` (39), column 4 `0x78` (44-47), column 6 `0x40` (63),
  column 7 `0x80` (72) and column 8 `0x03` (73, 74). For those a public 1 is a blocked beam. 64 and 75 are not in the mask.
- `custSol` is 1 only for `abv106` (`INITGAMEFF`), so only that driver publishes solenoid 51, the byte at `0xa7c6`.
- Solenoids 9 and 10 are mirrored to 47/48 and 45/46. `FLIP(FLIP_L)` declares no upper flipper, so 33-36 stay at 0 and 11 and 12
  are mirrored nowhere. 20-28 are typed as #89 flasher bulbs.
- `nLamps` is 64 + 9 x 8 = 136: matrix A at 1-64, matrix B at 65-128, the CPU and sound board LEDs at 129 and 130, and 131-136 unused.
- The redemption set loads a fifth sound ROM, `u31_v11i.bin`; its switch mask and flipper declaration are game 4's, equal to game 3's.
