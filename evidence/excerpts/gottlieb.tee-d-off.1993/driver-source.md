# PinMAME driver source

Source: `vpinball/pinmame` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, BSD-3-Clause.

`src/wpc/gts3games.c`, lines 449 to 480:

| Set | Name | Program ROM | Display ROM | Declaration |
| --- | --- | --- | --- | --- |
| teedoff | Tee'd Off | gprom.bin 0620365b | dsprom.bin 340b8a49 | `INITGAME2(teedoff, DMD, FLIP8182, 4, SNDBRD_GTS3, 4)`, `CORE_GAMEDEFNV(teedoff,"Tee'd Off",1993,"Gottlieb",mGTS3DMDS, 0)` |
| teedoff1 | Tee'd Off (rev. 1) | gprom1.bin 95760ab1 | dsprom1.bin 24f10ad2 | the same, `CORE_CLONEDEFNV(teedoff1,teedoff,...)` |
| teedoff3 | Tee'd Off (rev. 3) | gprom3.bin d7008579 | dsprom1.bin 24f10ad2 | the same, `CORE_CLONEDEFNV(teedoff3,teedoff,...)` |

All three share the sound ROMs yrom1.bin c51d98d8, drom1.bin 3868e77a, arom1.bin 9e442b71 and arom2.bin 3dad9508. The numbers are CRC-32.

`src/wpc/gts3.c`, lines 746 to 750:

```c
else if (strncasecmp(gn, "teedoff", 7) == 0) { // Tee'd Off
    core_set_pwm_output_type(CORE_MODOUT_SOL0 + 10, 13, CORE_MODOUT_BULB_89_20V_DC_GTS3); // Playfield flashers
    core_set_pwm_output_type(CORE_MODOUT_LAMP0 + 0 * 8 + 2, 6, CORE_MODOUT_LED_STROBE_1_10MS); // 'SKINS!' LEDs
    core_set_pwm_output_type(CORE_MODOUT_LAMP0 + 1 * 8 + 5, 6, CORE_MODOUT_LED_STROBE_1_10MS); // 'GOPHER' LEDs
}
```

The first line covers public solenoids 11 to 23, the second public lamps 2 to 7. The third starts at public lamp 15 and ends at 22, while the letters G-O-P-H-E-R are public lamps 12 to 17. This only concerns the brightness that PinMAME computes: with modulated outputs, lamps 12 to 14 are modelled as bulbs, and 21 and 22 as LEDs. On and off are not affected.
