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

Lines 25-26:

```c
#define capInvSw1  {0, 0x00, 0x3f, 0x04, 0x00, 0x00, 0x08, 0x00, 0x0e}
#define capInvSw2  {0, 0x00, 0x3f, 0x04, 0x00, 0x00, 0x08, 0x00, 0x0e}
```

Lines 40-41:

```c
#define capFlip1  FLIP(FLIP_L)
#define capFlip2  FLIP(FLIP_L)
```

Lines 132-159:

```c
/ Pinball Magic (10/95)
/-------------------------------------------------------------------*/
INITGAMEFF(pmv112, 1, cc_dispDMD128x32, 3, SNDBRD_CAPCOMS, 9, 0x9f3e)
//Version 1.0.12
CC_ROMSTART_4(pmv112,  "u1l_v112.bin",CRC(c8362623) SHA1(ebe37d3273e5cefd4fbc041ea3b15d59010b8160),
                       "u1h_v112.bin",CRC(f6232c74) SHA1(28bab61de2ece27aff4cbdd36b10c136a4b7c936),
                       "u2l_v10.bin", CRC(d3e4241d) SHA1(fe480ea2b3901e2e571f8871a0ebe63fbf152e28),
                       "u2h_v10.bin", CRC(9276fd62) SHA1(b80e6186a6a2ded21bd1d6dbd306590645a50523))
//It seems PM uses the same U24 image.. (still unconfirmed, but it seems to work)
CAPCOMS_SOUNDROM3("u24_v11.bin", CRC(d46212f4) SHA1(50f1279d995b597c468805b323e0252800b28274),
				  "u28_v10.bin", CRC(5c12fc2f) SHA1(2e768fb1b5bf56f97af16c4e5542446ef740db58),
				  "u29_v10.bin", CRC(74352bcd) SHA1(dc62fd651cf8408330f41b2e5387daecfe1d93d7),
				  "u30_v16.bin", CRC(a7c29b8f) SHA1(1d623c3a67a8e4bf39c22bbf0e008fb2f8920351))
CC_ROMEND
CORE_GAMEDEFNV(pmv112,"Pinball Magic (1.0.12)",1995,"Capcom",cc2,0)
//Redemption Version 1.0.12I
INITGAMEFF(pmv112r, 2, cc_dispDMD128x32, 3, SNDBRD_CAPCOMS, 9, 0x9f3e)
CC_ROMSTART_4(pmv112r, "u1lv112i.bin",CRC(28d35969) SHA1(e19856402855847286db73c17510614d8b40c882),
                       "u1hv112i.bin",CRC(f70da65c) SHA1(0f98c95edd6f2821e3a67ff1805aa752a4d018c0),
                       "u2l_v10.bin", CRC(d3e4241d) SHA1(fe480ea2b3901e2e571f8871a0ebe63fbf152e28),
                       "u2h_v10.bin", CRC(9276fd62) SHA1(b80e6186a6a2ded21bd1d6dbd306590645a50523))
CAPCOMS_SOUNDROM3a("u24_v11.bin", CRC(d46212f4) SHA1(50f1279d995b597c468805b323e0252800b28274),
				   "u28_v10.bin", CRC(5c12fc2f) SHA1(2e768fb1b5bf56f97af16c4e5542446ef740db58),
				   "u29_v10.bin", CRC(74352bcd) SHA1(dc62fd651cf8408330f41b2e5387daecfe1d93d7),
				   "u30_v16.bin", CRC(a7c29b8f) SHA1(1d623c3a67a8e4bf39c22bbf0e008fb2f8920351),
				   "u31_v19i.bin",CRC(24735815) SHA1(6fbc1f86090ce42ea27805c700d8b132eafa271f))
CC_ROMEND
CORE_CLONEDEFNV(pmv112r,pmv112,"Pinball Magic (Redemption 1.0.12)",1995,"Capcom",cc2,0)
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

Lines 871-875:

```c
  else if (strncasecmp(gn, "pmv", 3) == 0) { // Pinball Magic
    core_set_pwm_output_type(CORE_MODOUT_SOL0 + 21 - 1, 12, CORE_MODOUT_BULB_89_20V_DC_WPC);
    // "FLIPPER STRENGTH" (2..16, factory 10) as the power pattern of the left and right flipper descriptors
    cc_set_flip_strength(CC_FLIP_PATTERN16, 0x3958, 0x3970, 0, 0);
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

- Pinball Magic has a switch board (`hw.lampCol` is 9), so public 9-16 are read, with the cabinet word; 17-80 are internal columns
  1-8. The read inverts every bit, so outside the `capInvSw` mask a public 1 is a closed contact.
- The mask's bits are column 2 `0x3f` (public 25-30), column 3 `0x04` (35), column 6 `0x08` (60) and column 8 `0x0e` (74-76). For
  those a public 1 is a blocked beam. The two door optos 61 and 62 are not in the mask.
- `custSol` is 1 for both drivers (`INITGAMEFF`), so both publish solenoid 51, the byte at `0x9f3e`. Their masks and flipper declarations are equal.
- Solenoids 9 and 10 are mirrored to 47/48 and 45/46. `FLIP(FLIP_L)` declares no upper flipper, so 33-36 stay at 0 and 11 and 12
  are mirrored nowhere. 21-32 are typed as #89 flasher bulbs.
- `nLamps` is 64 + 9 x 8 = 136: matrix A at 1-64, matrix B at 65-128, the CPU and sound board LEDs at 129 and 130, and 131-136 unused.
- The redemption set replaces the first pair of program ROMs and loads a fifth sound ROM, `u31_v19i.bin`.
