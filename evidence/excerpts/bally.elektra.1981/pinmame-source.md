# Pinned PinMAME source for Elektra

- Source: `vpinball/pinmame` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`.
- `src/wpc/by35games.c` SHA-256 `1c00fca170c7549a399a89fb0f76d4318fce08a6620becd4558fe8cb803bf00d`.
- `src/wpc/by35.c` SHA-256 `91df5b0c8a8ba19c017fec5ea45b7a4e2b911f2a56b9a793de7ad1caddd6f6e2`.
- Method: copied verbatim from the pinned checkout; the lines are quoted in full.

## by35games.c lines 23-27: the shared seven-digit layout

```c
static core_tLCDLayout dispBy7[] = {
  {0, 0, 1,7,CORE_SEG87F}, {0,16, 9,7,CORE_SEG87F},
  {2, 0,17,7,CORE_SEG87F}, {2,16,25,7,CORE_SEG87F},
  {4, 4,35,2,CORE_SEG7}, {4,10,38,2,CORE_SEG7},{0}
};
```

## by35games.c lines 1382-1406: Elektra and its clone

```c
/ Elektra
/-------------------------------*/
static core_tLCDLayout elektraDisp[] = {
  DISP_SEG_IMPORT(dispBy7),
  {4,21,44,2,CORE_SEG7}, {0}
};
INITGAME2(elektra ,GEN_BY35,elektraDisp,FLIP_SW(FLIP_L),8,SNDBRD_BY61,0x80)
BY35_ROMSTARTx00(elektra,"857-04_2.732",CRC(d2476720) SHA1(372c210c4f19302ffe25722bba6bcaaa85c4b90d),
                         "720-53_6.732",CRC(c2e92f80) SHA1(61de956a4b6e9fb9ef2b25c01bff1fb5972284ad))
BY61_SOUNDROMx008(       "857-01_3.532",CRC(031548cc) SHA1(1f0204afd32dc07a301f404b4b064e34a83bd783),
                         "857-02_4.532",CRC(efc870d9) SHA1(45132c123b3191d616e2e9372948ab66ff221228),
                         "857-03_5.716",CRC(eae2c6a6) SHA1(ee3a9b01fa07e2df4eb6d2ab26da5f7f0e12475b))
BY35_ROMEND
#define input_ports_elektra input_ports_by35
CORE_GAMEDEFNV(elektra,"Elektra",1981,"Bally",by35_mBY35_61S,0)

#define init_elektraa init_elektra
BY35_ROMSTARTx00(elektraa,"857-04_2.732",CRC(d2476720) SHA1(372c210c4f19302ffe25722bba6bcaaa85c4b90d),
                         "7536fn.u6",   CRC(5c892af6) SHA1(a5dedf78de450747627769d03778d5b509930ba6))
BY61_SOUNDROMx008(       "857-01_3.532",CRC(031548cc) SHA1(1f0204afd32dc07a301f404b4b064e34a83bd783),
                         "857-02_4.532",CRC(efc870d9) SHA1(45132c123b3191d616e2e9372948ab66ff221228),
                         "857-03_5.716",CRC(eae2c6a6) SHA1(ee3a9b01fa07e2df4eb6d2ab26da5f7f0e12475b))
BY35_ROMEND
#define input_ports_elektraa input_ports_elektra
CORE_CLONEDEFNV(elektraa,elektra,"Elektra (Free Play)",2004,"Bally / Oliver",by35_mBY35_61S,0) // rev. 1
```

## by35games.c lines 36-38: the macro

```c
#define INITGAME2(name, gen, disp, flip, lamps, sb, db) \
static core_tGameData name##GameData = {gen,disp,{flip,0,lamps,0,sb,db,BY35GD_NOSOUNDE}}; \
static void init_##name(void) { core_gameData = &name##GameData; }
```

So Elektra declares `lamps = 8` auxiliary lamp columns (public lamps up to `(8 + 8) * 8 = 128`), the
`SNDBRD_BY61` Squawk & Talk sound board, and `db = 0x80`, the display flag whose 0x80 bit the
`core_gameData->hw.display & 0xf0` test below reads. The clone shares the U2 game ROM and the sound
ROMs and replaces only the U6 MPU ROM.

## by35.c line 243: the sixth switch column

```c
    else                                                   col |= (locals.b1 & 0x80)>>2;
```

PIA1 port B bit 7 selects switch column 6 (public switches 41-48).

## by35.c lines 339-341 and 357-359: the extra display and the continuous solenoid bank

```c
  // check for extra display connected to solenoids
  if (~locals.b1 & data & core_gameData->hw.display & 0xf0)
    { locals.bcd[5] = locals.a0>>4; by35_dispStrobe(0x20); }
```

```c
  data ^= 0xf0;
  coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0xfff0ffff) | ((data & 0xf0)<<12);
  locals.solenoids |= (data & 0xf0)<<12;
```

So port B bits 4-7 publish the complemented continuous bank as public solenoids 17-20, and a rising
bit 7 also strobes the BCD nibble into display digit 6, the two-digit display at index 6.
For Elektra, public solenoid 20 is therefore the same PB7 line that selects the sixth switch column
and strobes the Elektra feature display.
