# Pinned PinMAME source - the Game Show driver contract

`reviewed: true`; copied by the curator from the pinned checkout on 2027-01-01
`source: https://github.com/vpinball/pinmame at 46e1a01a0f73dc5ce163d98db1ae435883ecc450`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges.

## src/wpc/driver.c

```c
2850: DRIVER(gs,la3)          //S11-985:  02/90 B Game Show (LA-3)
2851: DRIVER(gs,lu3)          //          ??/90 B Game Show (LU-3 Europe)
2852: DRIVER(gs,lu4)          //          02/90 B Game Show (LU-4 Europe)
2853: DRIVER(gs,lg6)          //          ??/90 B Game Show (LG-6 German)
```

## src/wpc/s11games.c

```c
45: static core_tLCDLayout disp16oneline[] = { \
46:   {0,0,0,16,CORE_SEG16},{0,33,20,16,CORE_SEG16}, {0}
47: };
...
1245: /*--------------------
1246: / Game Show 4/90
1247: /--------------------*/
1248: INITGAME(gs   ,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)
1249: S11_ROMSTART48(gs,la3,"gshw_u26.l3", CRC(3419bfb2) SHA1(7ce294a3118d20c7cdc3d5cd946e4c43090c5151),
1250:                         "gshw_u27.l3", CRC(4f3babb6) SHA1(87091a6786fc6817529cfed7f60396babe153d8d))
1251: S11CS_SOUNDROM000(      "gshw_u4.l2",  CRC(e89e0116) SHA1(e96bee143d1662d078f21531f405d838fdace693),
1252:                         "gshw_u19.l1", CRC(8bae0813) SHA1(a2b1beca13796892d8ee1533e395cabdbbb11f88),
1253:                         "gshw_u20.l1", CRC(75ccbdf7) SHA1(7dce8ae427a621919caad8d8b08b06bb0adad850))
1254: S11_ROMEND
1255: #define input_ports_gs input_ports_s11
1256:
1257: S11_ROMSTART48(gs,lu4,"gshw_u26.l3", CRC(3419bfb2) SHA1(7ce294a3118d20c7cdc3d5cd946e4c43090c5151),
1258:                         "u27-lu4.rom", CRC(ba265978) SHA1(66ac8e83e35cdfd72f1d3aa8ce6d92c2c833f304))
1259: S11CS_SOUNDROM000(      "gshw_u4.l2",  CRC(e89e0116) SHA1(e96bee143d1662d078f21531f405d838fdace693),
1260:                         "gshw_u19.l1", CRC(8bae0813) SHA1(a2b1beca13796892d8ee1533e395cabdbbb11f88),
1261:                         "gshw_u20.l1", CRC(75ccbdf7) SHA1(7dce8ae427a621919caad8d8b08b06bb0adad850))
1262: S11_ROMEND
1263:
1264: S11_ROMSTART48(gs,lu3,"gameshow_u26-lu3.rom", CRC(4fa15683) SHA1(789bac55090a54d5b5180a0ef49c3903238f407f),
1265:                         "gameshow_u27-lu3.rom", CRC(22270bd2) SHA1(a24a5e199179fd7c7ae8cd1b24c1d21b2fadf8da))
1266: S11CS_SOUNDROM000(      "gshw_u4.l2",  CRC(e89e0116) SHA1(e96bee143d1662d078f21531f405d838fdace693),
1267:                         "gshw_u19.l1", CRC(8bae0813) SHA1(a2b1beca13796892d8ee1533e395cabdbbb11f88),
1268:                         "gshw_u20.l1", CRC(75ccbdf7) SHA1(7dce8ae427a621919caad8d8b08b06bb0adad850))
1269: S11_ROMEND
1270:
1271: S11_ROMSTART48(gs,lg6,"gshw_u26.l3", CRC(3419bfb2) SHA1(7ce294a3118d20c7cdc3d5cd946e4c43090c5151),
1272:                         "u27-lg6.bin", CRC(02c75b24) SHA1(29bc0404c8598393cb1d0f17fb157e84f3b9a794))
1273: S11CS_SOUNDROM000(      "gshw_u4.l2",  CRC(e89e0116) SHA1(e96bee143d1662d078f21531f405d838fdace693),
1274:                         "gshw_u19.l1", CRC(8bae0813) SHA1(a2b1beca13796892d8ee1533e395cabdbbb11f88),
1275:                         "gshw_u20.l1", CRC(75ccbdf7) SHA1(7dce8ae427a621919caad8d8b08b06bb0adad850))
1276: S11_ROMEND
1277:
1278: CORE_GAMEDEF(gs,lu4,"Game Show (LU-4 Europe)", 1990, "Bally", s11c_one,0)
1279: CORE_CLONEDEF(gs,la3,lu4,"Game Show (LA-3)", 1990, "Bally", s11c_one,0)
1280: CORE_CLONEDEF(gs,lu3,lu4,"Game Show (LU-3 Europe)", 1990, "Bally", s11c_one,0)
1281: CORE_CLONEDEF(gs,lg6,lu4,"Game Show (LG-6 German)", 1990, "Bally", s11c_one,0)
```

## src/wpc/s11.c

```c
371: /*-- Jumper W7 --*/
372: static READ_HANDLER (pia2a_r) { return core_getDip(0)<<7; }
...
537: static void setSSSol(int data, int solNo) {
538:                                     /*    WMS          DE */
539:   static const int ssSolNo[2][6] = {{5,4,1,2,0,3},{3,4,5,1,0,2}};
540:   int bit = CORE_SOLBIT(CORE_FIRSTSSSOL + ssSolNo[locals.deGame][solNo]);
541:   if (~data & 1)
542:     locals.switchedSol |= bit;
543:   else
544:     locals.switchedSol &= ~bit;
545:   if (locals.ssEn & (~data & 1))
546:   {
547:     coreGlobals.pulsedSolState |= bit;
548:     locals.solenoids |= bit;
549:     core_write_pwm_output(CORE_MODOUT_SOL0 + CORE_FIRSTSSSOL + ssSolNo[locals.deGame][solNo] - 1, 1, 1);
550:   }
551:   else
552:   {
553:     coreGlobals.pulsedSolState &= ~bit;
554:     core_write_pwm_output(CORE_MODOUT_SOL0 + CORE_FIRSTSSSOL + ssSolNo[locals.deGame][solNo] - 1, 1, 0);
555:   }
556: }
557:
558: static void updsol(void) {
559:   /* set new solenoids, preserve SSSol */
560:   coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0x00ff0000)
561:                              | (locals.solBits2 << 8)
562:                              | (locals.solBits1     );
563:
564:   /* if game has a MUX and it's active... */
565:   if ((core_gameData->sxx.muxSol) &&
566:       (coreGlobals.pulsedSolState & CORE_SOLBIT(core_gameData->sxx.muxSol))) {
567:     if (core_gameData->hw.gameSpecific1 & S11_RKMUX) /* special case WMS Road Kings */
568:       coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0x00ff8fef)      |
569:                                   ((coreGlobals.pulsedSolState & 0x00000010)<<20) |
570:                                   ((coreGlobals.pulsedSolState & 0x00007000)<<13);
571:     else
572:       coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0x00ffff00) |
573:                                    (coreGlobals.pulsedSolState << 24);
574:   }
575:
576:   // Simple implementation of modulated solenoids by pushing the pulsed state taking in account muxing to the physics emulation
577:   core_write_pwm_output_8b(CORE_MODOUT_SOL0     ,  coreGlobals.pulsedSolState        & 0x0FF); // Standard 'A'-side
578:   core_write_pwm_output_8b(CORE_MODOUT_SOL0 +  8, (coreGlobals.pulsedSolState >> 8)  & 0x0FF); // Standard
579:   // 17..22 are 6 special sol, processed either in fake VBlank if switch driven, or in setSSSol if PIA driven
580:   // 23 is GameOn, processed in pia0cb2_w (also filters out switched solenoids)
581:   core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 24, (coreGlobals.pulsedSolState >> 24) & 0x0FF); // Standard 'C'-side (Muxed solenoids)
582:
583:   locals.solenoids |= coreGlobals.pulsedSolState;
584: }
...
611: static WRITE_HANDLER(pia0cb2_w) {
612:   locals.ssEn = !data;
613:   coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & ~(1 << (S11_GAMEONSOL - 1))) | (data ? 0 : (1 << (S11_GAMEONSOL - 1)));
614:   core_write_pwm_output(CORE_MODOUT_SOL0 + S11_GAMEONSOL - 1, 1, locals.ssEn ? 1 : 0);
615:   core_write_pwm_output(CORE_MODOUT_SOL0 + CORE_FIRSTSSSOL - 1, 6, locals.ssEn ? locals.switchedSol : 0);
616: }
...
657: static WRITE_HANDLER(pia5b_w) {
658:   locals.sndCmd = data; sndbrd_1_data_w(0,data);
659:   /* with the sound overlay board, 00-1F drive the overlay's solenoids and are not strobed
660:      to the sound board (pia5cb2_w): log the sound commands only (data log off, see init) */
661:   if ((core_gameData->hw.gameSpecific1 & S11_SNDOVERLAY) && (data & 0xe0))
662:     snd_cmd_log(1, data);
663: }
664:
665: /*-- Sound board sound command available --*/
666: static WRITE_HANDLER(pia5cb2_w) {
667:   /* don't pass to sound board if a sound overlay board is available */
668:   if ((core_gameData->hw.gameSpecific1 & S11_SNDOVERLAY) &&
669:       ((locals.sndCmd & 0xe0) == 0)) {
670:     if (!data) {
671:        locals.extSol |= locals.extSolPulse = (~locals.sndCmd) & 0x1f;
672:        core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 40, locals.extSolPulse);
673:     }
674:   }
675:   else sndbrd_1_ctrl_w(0,data);
676: }
677: /*-- reset sound board CPU --*/
...
800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2) && core_gameData->sxx.muxSol)
801:     core_setSw(2, core_getSol(core_gameData->sxx.muxSol));
...
1010:   else if (strncasecmp(gn, "gs_", 3) == 0) { // Gameshow
1011:      core_set_pwm_output_type(CORE_MODOUT_SOL0 +  9 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Playfield GI output
1012:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 11 - 1, 1, CORE_MODOUT_BULB_89_25V_DC_S11);
1013:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 15 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Backbox GI output
1014:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 16 - 1, 1, CORE_MODOUT_BULB_89_25V_DC_S11);
1015:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 25 - 1, 8, CORE_MODOUT_BULB_89_25V_DC_S11); // 8 muxed flasher outputs (Mux relay is solenoid #12)
1016:   }
```

## src/wpc/s11.h

```c
89: #define S11_GAMEONSOL 23
90:
91: /*-- DE switch numbers --*/
92: #define DE_SWADVANCE     -7
93: #define DE_SWUPDN        -6
94:
95: /*-- S11 switch numbers --*/
96: #define S11_SWADVANCE     -7
97: #define S11_SWUPDN        -6
98: #define S11_SWCPUDIAG     -5
99: #define S11_SWSOUNDDIAG   -4
...
222: #define S11_LOWALPHA     0x04 // Alphanumeric second line display
223: #define S11_DISPINV      0x08 // Display signals are inverted
224: // Game specific options
225: #define S11_MUXSW2       0x01 // MUX Solenoid activates switch 2
226: #define S11_SNDOVERLAY   0x02 // Overlay solenoid board
```

## src/wpc/gen.h

```c
19: #define GEN_S11X        U64(0x0000000000100) /* S11C sound board */
20: #define GEN_S11A        GEN_S11X
21: #define GEN_S11B        GEN_S11X
22: #define GEN_S11B2       U64(0x0000000000200) /* Jokerz! sound board */
23: #define GEN_S11C        U64(0x0000000000400) /* No CPU board sound */
```
