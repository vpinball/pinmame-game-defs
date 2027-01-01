# Pinned PinMAME source - the Pool Sharks driver contract

`reviewed: true`; copied by the curator from the pinned checkout on 2027-01-01
`source: https://github.com/vpinball/pinmame at 46e1a01a0f73dc5ce163d98db1ae435883ecc450`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges.

## src/wpc/driver.c

```c
2866: DRIVER(pool,p7)         //S11-1848: 09/89?B Pool Sharks (PA-7 Prototype)
2867: DRIVER(pool,le2)        //          03/90?B Pool Sharks (LE-2 Europe)
2868: DRIVER(pool,l5)         //          05/90 B Pool Sharks (LA-5)
2869: DRIVER(pool,l6)         //          05/90 B Pool Sharks (LA-6)
2870: DRIVER(pool,l7)         //          01/91 B Pool Sharks (LA-7)
2871: DRIVER(pool,l7c)        //          10/19 B Pool Sharks (LA-7C Competition MOD)
```

## src/wpc/s11games.c

```c
45: static core_tLCDLayout disp16oneline[] = { \
46:   {0,0,0,16,CORE_SEG16},{0,33,20,16,CORE_SEG16}, {0}
47: };
...
1402: /*--------------------
1403: / Pool Sharks 6/90
1404: /--------------------*/
1405: INITGAME(pool ,GEN_S11C,disp16oneline,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2|S11_SNDDELAY)
1406: S11_ROMSTART48(pool ,l7,"pool_u26.l7", CRC(cee98aed) SHA1(5b652684c10ab4945783089d848b2f663d3b2547),
1407:                         "pool_u27.l7", CRC(356d9a89) SHA1(ce795c535d03a14d28fb3f2071cae48ccdb1a856))
1408: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1409:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1410:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1411: S11_ROMEND
1412: #define input_ports_pool input_ports_s11
1413: CORE_GAMEDEF(pool , l7, "Pool Sharks (LA-7)", 1991, "Bally", s11c_one,0)
1414:
1415: S11_ROMSTART48(pool,l5, "pool_u26.l5",CRC(373d18d9) SHA1(320d72777380971c16fe59cb1ed2314dec76705d),
1416:                         "pool_u27.l5",CRC(1a2f0717) SHA1(cb8a7a62e0aac721ce68ae0bb1157b92edda62cb))
1417: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1418:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1419:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1420: S11_ROMEND
1421: CORE_CLONEDEF(pool,l5,l7,"Pool Sharks (LA-5)", 1989, "Bally", s11c_one,0)
1422:
1423: S11_ROMSTART48(pool,l6, "pool_u26.la6",CRC(fec70d5a) SHA1(bc155a590f64f2b43b8799c1a6d2336dde45a10c),
1424:                         "pool_u27.la6",CRC(91fb5231) SHA1(538ddc66a5885e4b7a840d35a1e62b92f73b39ad))
1425: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1426:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1427:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1428: S11_ROMEND
1429: CORE_CLONEDEF(pool,l6,l7,"Pool Sharks (LA-6)", 1990, "Bally", s11c_one,0)
1430:
1431: S11_ROMSTART48(pool,le2,"pool_u26.le2",CRC(70526965) SHA1(69c7b74fff8fcc351e8bd9b8fce7655aebf7205c),
1432:                         "pool_u27.le2",CRC(90911f02) SHA1(ef3d32b3c5bafcd886bbde8b897cb225c0c04464))
1433: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1434:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1435:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1436: S11_ROMEND
1437: CORE_CLONEDEF(pool,le2,l7,"Pool Sharks (LE-2 Europe)", 1990, "Bally", s11c_one,0)
1438:
1439: S11_ROMSTART48(pool,p7, "pool_u26.pa7",CRC(91d2aae9) SHA1(b3dbc80809bca8b0435c3d8a0ceb504acab4a04a),
1440:                         "pool_u27.pa7",CRC(eff6b940) SHA1(e0c3858803bbc5cacedefe57681efc2dc339e16d))
1441: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1442:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1443:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1444: S11_ROMEND
1445: CORE_CLONEDEF(pool,p7,l7,"Pool Sharks (PA-7 Prototype)", 1989, "Bally", s11c_one,0)
1446:
1447: //S11_ROMSTART48(pool,l7c,"Pool Sharks U26 game ROM rev LA-7 patch E586.rom",CRC(b4f78b93) SHA1(bb27e4dde0ebf7f9a9d04d9cdb34d39d25ade69b),
1448: //                        "Pool Sharks U27 game ROM rev LA-7 patch E586.rom",CRC(5b228b8f) SHA1(18d612154cda00c8f735305b475baf6de153919d))
1449: S11_ROMSTART48(pool,l7c,"Pool Sharks U26 game ROM rev LA-7 patch fa03.rom",CRC(28b0a4eb) SHA1(df827093c51c38ad64dc27ad3421edcc5cdb08c6),
1450:                         "Pool Sharks U27 game ROM rev LA-7 patch fa03.rom",CRC(53e57796) SHA1(a3e359c954868600c2d7a94138c36e0e2ba9bf04))
1451: S11CS_SOUNDROM000(      "pool_u4.l2",  CRC(04e95e10) SHA1(3873b3cd6c2961b3f2f28a1e17f8a63c6db808d2),
1452:                         "pool_u19.l2", CRC(0f45d02b) SHA1(58bbfdb3b98c43b66e11808cec7cd65a7f2dce6d),
1453:                         "pool_u20.l2", CRC(925f62d6) SHA1(21b8d6f9a8b98fce8a3cdf7f5f2d40200544a898))
1454: S11_ROMEND
1455: CORE_CLONEDEF(pool,l7c,l7,"Pool Sharks (LA-7C Competition MOD)", 2019, "Bally", s11c_one,0)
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
1058:   else if (strncasecmp(gn, "pool_", 5) == 0) { // Pool Shark
1059:      core_set_pwm_output_type(CORE_MODOUT_SOL0 +  9 - 1, 1, CORE_MODOUT_BULB_89_25V_DC_S11);
1060:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 10 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Playfield GI output
1061:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 11 - 1, 1, CORE_MODOUT_BULB_44_6_3V_AC_REV); // Backbox GI output
1062:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 15 - 1, 2, CORE_MODOUT_BULB_89_25V_DC_S11);
1063:      core_set_pwm_output_type(CORE_MODOUT_SOL0 + 25 - 1, 8, CORE_MODOUT_BULB_89_25V_DC_S11); // 8 muxed flasher outputs (Mux relay is solenoid #12)
1064:   }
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
