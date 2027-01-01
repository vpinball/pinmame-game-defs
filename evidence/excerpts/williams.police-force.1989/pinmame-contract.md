# Pinned PinMAME source - the Police Force driver contract

`reviewed: true`; copied by the curator from the pinned checkout on 2027-01-01
`source: https://github.com/vpinball/pinmame at 46e1a01a0f73dc5ce163d98db1ae435883ecc450`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges.

## src/wpc/driver.c

```c
2815: DRIVER(polic,l2)        //S11-573:  08/89 W Police Force (LA-2)
2816: DRIVER(polic,l3)        //          09/89 W Police Force (LA-3)
2817: DRIVER(polic,l4)        //          10/89 W Police Force (LA-4)
2818: DRIVER(polic,g4)        //          10/89 W Police Force (LG-4 German)
2819: DRIVER(polic,lx5)       //          12/25   Police Force (LX-5a MOD)
2820: DRIVER(polic,lx5pi)     //          03/26   Police Force (LX-5pi (Post INDISC) MOD)
```

## src/wpc/s11games.c

```c
902: /*-----------------------
903: / Police Force 9/89
904: /-----------------------*/
905: // tournament MOD exists (allentownpinball)
906: static core_tLCDLayout dispPolic[] = {
907:   { 0,8,20, 8,CORE_SEG8H },
908:   { 2,0, 0,16,CORE_SEG16 },
909:   { 4,0,20,16,CORE_SEG8},{0}
910: };
911: INITGAME(polic,GEN_S11B, dispPolic, 12, FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2)
912: S11_ROMSTART48(polic,l4,"pfrc_u26.l4", CRC(1a1409e9) SHA1(775d35a22483bcf8c4b03841e0aca22b6504a48f),
913:                         "pfrc_u27.l4", CRC(641ed5d4) SHA1(f98b8bb64184aba062715555bd1de679d6382ac3))
914: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
915:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
916: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
917:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
918: S11_ROMEND
919: #define input_ports_polic input_ports_s11
920: CORE_GAMEDEF(polic,l4, "Police Force (LA-4)", 1989, "Williams", s11_mS11BS,0)
921:
922: S11_ROMSTART48(polic,g4,"pfrc_u26.l4", CRC(1a1409e9) SHA1(775d35a22483bcf8c4b03841e0aca22b6504a48f),
923:                         "pfrc_u27.lg4",CRC(058322e7) SHA1(87847065c0785dbd4dff61cc256ed73ff929c40d))
924: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
925:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
926: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
927:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
928: S11_ROMEND
929: CORE_CLONEDEF(polic,g4,l4,"Police Force (LG-4 German)", 1989, "Williams", s11_mS11BS,0)
930:
931: S11_ROMSTART48(polic,l3,"pfrc_u26.l4", CRC(1a1409e9) SHA1(775d35a22483bcf8c4b03841e0aca22b6504a48f),
932:                         "pfrc_u27.lx3",CRC(ef5d4808) SHA1(89cf62640e39397899776ab1d132645a5eab9e0e))
933: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
934:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
935: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
936:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
937: S11_ROMEND
938: CORE_CLONEDEF(polic,l3,l4,"Police Force (LA-3)", 1989, "Williams", s11_mS11BS,0)
939:
940: S11_ROMSTART48(polic,l2,"pfrc_u26.l2", CRC(4bc972dc) SHA1(7d6e421945832bd2c95a7b8e27d5573a42109379),
941:                         "pfrc_u27.l2", CRC(46ae36f2) SHA1(6685efa858a14b21fae5e3192ab714750ff51341))
942: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
943:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
944: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
945:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
946: S11_ROMEND
947: CORE_CLONEDEF(polic,l2,l4,"Police Force (LA-2)", 1989, "Williams", s11_mS11BS,0)
948:
949: //S11_ROMSTART48(polic,lx5,"pfrc_u26.lx5",CRC(272A8459) SHA1(82f4c0b07ef757a60880a850ea13e0fa01579dd3), // old version
950: //                        "pfrc_u27.lx5",CRC(BA0AEEC6) SHA1(a3a83c86ff845e8f960e617024910429340ad33c))
951: S11_ROMSTART48(polic,lx5,"pfrc_u26.lx5a",CRC(A306D235) SHA1(a31a5eb42789646510423846d408bd1c14cdd989),
952:                         "pfrc_u27.lx5a",CRC(F8C3E4F0) SHA1(7d5c4cd6f266789a0233eb23fc934401580966b8))
953: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
954:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
955: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
956:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
957: S11_ROMEND
958: CORE_CLONEDEF(polic,lx5,l4,"Police Force (LX-5a MOD)", 2025, "Williams", s11_mS11BS,0)
959: // even newer one:
960: S11_ROMSTART48(polic,lx5pi,"pfrc_u26.lx5pi",CRC(05177864) SHA1(389e8e81b97e89f1a192a32cbfb2cef2aea68a6c),
961:                         "pfrc_u27.lx5pi",CRC(3ABBB6A0) SHA1(230c1d253a31f201525ee4c110625e58228d8296))
962: S11XS_SOUNDROM88(       "pfrc_u21.l1", CRC(7729afd3) SHA1(9cd2898a7a4203cf3b2dcd203e25cde5dd582ee7),
963:                         "pfrc_u22.l1", CRC(40f5e6b2) SHA1(4af2e2658720b08d03d24c9d314a6e5074b2c747))
964: S11CS_SOUNDROM88(       "pfrc_u4.l2",  CRC(8f431529) SHA1(0f479990715a31fd860c000a066cffb70da502c2),
965:                         "pfrc_u19.l1", CRC(abc4caeb) SHA1(6faef2de9a49a1015b4038ab18849de2f25dbded))
966: S11_ROMEND
967: CORE_CLONEDEF(polic,lx5pi,l4,"Police Force (LX-5pi (Post INDISC) MOD)", 2026, "Williams", s11_mS11BS,0)
```

## src/wpc/core.c

```c
1423: 			else if (strncasecmp(GameName, "polic", 5) == 0) // Police force has an additional display (jackpot)
1424: 				layout = CORE_SEGLAYOUT_1x7Num_1x16Alpha_1x16Num;
...
1446: 			if (strncasecmp(GameName, "polic", 5) == 0)
1447: 				layout = CORE_SEGLAYOUT_1x7Num_1x16Alpha_1x16Num;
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
800:   if ((core_gameData->hw.gameSpecific1 & S11_MUXSW2) && core_gameData->sxx.muxSol)
801:     core_setSw(2, core_getSol(core_gameData->sxx.muxSol));
...
1051:   else if (strncasecmp(gn, "polic_", 6) == 0) { // Police Force
1052:      core_set_pwm_output_type(CORE_MODOUT_SOL0 +  9 - 1, 1, CORE_MODOUT_BULB_89_25V_DC_S11);
1053:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 10 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Playfield GI output
1054:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 11 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Backbox GI output
1055:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 13 - 1, 2, CORE_MODOUT_BULB_89_25V_DC_S11);
1056:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 25 - 1, 8, CORE_MODOUT_BULB_89_25V_DC_S11); // 8 muxed flasher outputs (Mux relay is solenoid #12)
1057:   }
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
```

## src/wpc/gen.h

```c
19: #define GEN_S11X        U64(0x0000000000100) /* S11C sound board */
20: #define GEN_S11A        GEN_S11X
21: #define GEN_S11B        GEN_S11X
22: #define GEN_S11B2       U64(0x0000000000200) /* Jokerz! sound board */
```
