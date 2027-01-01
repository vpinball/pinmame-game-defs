# Pinball Magic: ROM service tests, three short games and the feature tests (pmv112)

Read from the ROM itself, run on LibPinMAME by the seven retained harness runs that the seed
`tools/seeds/capcom/pinball-magic-1995-service-readings.json` names. Each row pairs the public address the
step drove or that changed with the 128x32 DMD frame shown at that step. The text is literal, with ` / `
between display lines; `Frame` is the first 16 hex digits of the frame's pixel SHA-256 (the seed and
`evidence/runtime/capcom/pinball-magic-service-diagnostics.json` carry the full digests). The curator read each cited 128x32 DMD frame on 3x nearest-neighbour renders of the retained frames; text is literal, with ' / ' separating the display's lines, and a picture or the lit state of a word is described in lower case.

## Switch Test

Each public switch was held at 1 on its own while the test was showing, and the test named the position. 5-8, 15
and 16 are read from the test's own browsing with the right flipper button instead: 5-8 operate the menu, and while 15 or 16 is
held only the switch grid changes. The grid draws an opto sign instead of a contact at 25-30, 35, 60 and 74-76, and a plain contact at 61 and 62.

| Public | Display | Frame |
| ---: | --- | --- |
| 1 | COIN 1 / 01) GRN-BRN | `16ba786e1c0e42c1` |
| 2 | COIN 2 / 02) GRN-RED | `937d233f9f454e20` |
| 3 | COIN 3 / 03) GRN-ORG | `1b503137b5cebaba` |
| 4 | COIN 4 / 04) GRN-YEL | `d4eab7ba276269f6` |
| 5 | LEFT FLIPPER / 05) GRN-BLK | `f34e71b9f6a0ec2f` |
| 6 | RIGHT FLIPPER / 06) GRN-BLU | `b59263c1973ea4dd` |
| 7 | START BUTTON / 07) GRN-VIO | `d2258dc978822a19` |
| 8 | COIN DOOR / 08) GRN-GRY | `35547cf3ab90507c` |
| 9 | SLAM / 09) WHT-BRN | `7c61456b670d1320` |
| 10 | TILT / 10) WHT-RED | `82ddf334bf6d6ee9` |
| 11 | CONTINUE / 11) WHT-ORG | `acc838c7dca666f2` |
| 12 | UNUSED / 12) WHT-YEL | `467fd04359feadeb` |
| 13 | UNUSED / 13) WHT-GRN | `a2e0277f16084e6f` |
| 14 | UNUSED / 14) WHT-BLU | `c932bc722d502c2a` |
| 15 | UNUSED / 15) WHT-VIO | `148d4018efc0a75e` |
| 16 | DISPENSER NOTCH / 16) WHT-GRY | `d4b495fc4e581736` |
| 17 | MIRAC. SAVE / 17) BRN-BLK | `445a226b839c916a` |
| 18 | L INLANE / 18) BRN-RED | `42bd306d1f059434` |
| 19 | L SLINGSHOT / 19) BRN-ORG | `04119c98350457f7` |
| 20 | L FLPR EOS / 20) BRN-YEL | `380372a708730e2b` |
| 21 | R FLPR EOS / 21) BRN-GRN | `2381bb431f98b165` |
| 22 | R SLINGSHOT / 22) BRN-BLU | `6ebc4d02d4add903` |
| 23 | R INLANE / 23) BRN-VIO | `df5e94aa1b266079` |
| 24 | R OUTLANE / 24) BRN-GRY | `7adc327a923f1f19` |
| 25 | LOCK-BOTTOM / 25) RED-BRN | `63d2ce4083f73892` |
| 26 | LOCK-CENTER / 26) RED-BLK | `4b39823cd1bc8c11` |
| 27 | LOCK-TOP / 27) RED-ORG | `9de0fe2b61398dde` |
| 28 | GENIE-BOTTOM / 28) RED-YEL | `2874b4d08f212e8b` |
| 29 | GENIE-CENTER / 29) RED-GRN | `b6ddfcfe0c3614bc` |
| 30 | GENIE-TOP / 30) RED-BLU | `17eb6f14040ca4f7` |
| 31 | EXTRA BALL / 31) RED-VIO | `65892e8d79e8d198` |
| 32 | UNUSED / 32) RED-GRY | `2013f4dce52e6ef8` |
| 33 | SHOOTER GROOVE / 33) ORG-BRN | `2989306ba440f4df` |
| 34 | PRESTO CHANGEO / 34) ORG-RED | `fbdcefd4cb6c530f` |
| 35 | VANISHING ACT / 35) ORG-BLK | `2af81e74ea0735f9` |
| 36 | CRITIC-TOP / 36) ORG-YEL | `fad8f07f5fcb4ea4` |
| 37 | CRITIC-BOTTOM / 37) ORG-GRN | `c540f37bd0868d7b` |
| 38 | ORBIT-RIGHT / 38) ORG-BLU | `e6e1d0d25264a73a` |
| 39 | UNUSED / 39) ORG-VIO | `2440992e47be3465` |
| 40 | ORBIT-CENTER / 40) ORG-GRY | `41cc935b45d31af8` |
| 41 | DROP C / 41) YEL-BRN | `be1a36c808c65820` |
| 42 | DROP I / 42) YEL-RED | `322593d7bf50b5fc` |
| 43 | DROP G / 43) YEL-ORG | `d6ba83d2b92e9836` |
| 44 | DROP A / 44) YEL-BLK | `a04ed73d82d4b885` |
| 45 | DROP M / 45) YEL-GRN | `c3374371d5291005` |
| 46 | UPPER SLING / 46) YEL-BLU | `bee9ecf67c69252a` |
| 47 | UNUSED / 47) YEL-VIO | `9ae2d244e6a9ccb6` |
| 48 | UNUSED / 48) YEL-GRY | `0ca46924b3068888` |
| 49 | RAMP ENTRY / 49) GRN-BRN | `d0c270417b16df68` |
| 50 | UNUSED / 50) GRN-RED | `4c96fa284c0d228b` |
| 51 | WAND ENTRY / 51) GRN-ORG | `256861f7d23e6ab2` |
| 52 | WIREFORM ENTRY / 52) GRN-YEL | `fc02a517ac725544` |
| 53 | UNUSED / 53) GRN-BLK | `59c73e03eeca6760` |
| 54 | UNUSED / 54) GRN-BLU | `de257bd56e522d70` |
| 55 | UNUSED / 55) GRN-VIO | `94cc42bdd1100d54` |
| 56 | UNUSED / 56) GRN-GRY | `76dd2f376f3887be` |
| 57 | LIFT ENTRY / 57) BLU-BRN | `ef2584a02c3be86e` |
| 58 | LIFT UP / 58) BLU-RED | `43d6924454f70444` |
| 59 | LIFT DOWN / 59) BLU-ORG | `18165a35f77cd555` |
| 60 | STAGE / 60) BLU-YEL | `4a1266886b39a99a` |
| 61 | UNUSED / 61) BLU-GRN | `d6bed58bc0c011ed` |
| 62 | UNUSED / 62) BLU-BLK | `d0f093cb4eac2927` |
| 63 | UNUSED / 63) BLU-VIO | `d939ccfd6a058249` |
| 64 | UNUSED / 64) BLU-GRY | `00aa130616eb16d2` |
| 65 | CAPTIVE BALL / 65) VIO-BRN | `393265d9bf939b2f` |
| 66 | SPINNER / 66) VIO-RED | `03d5d7efefc71c0a` |
| 67 | WAND-LEFT / 67) VIO-ORG | `53b9e63551c7273c` |
| 68 | WAND-RIGHT / 68) VIO-YEL | `549c1ccaf18d5e2c` |
| 69 | BUMPER / 69) VIO-GRN | `bc3dc3385725da61` |
| 70 | STANDUP-TOP / 70) VIO-BLU | `bb2ce8f231710f91` |
| 71 | STANDUP-CENTER / 71) VIO-BLK | `57cc5fb72f6fc5e9` |
| 72 | STANDUP-BOTTOM / 72) VIO-GRY | `4943e021abdc284b` |
| 73 | BALL OUT / 73) GRY-BRN | `19f4f1973d3fb33a` |
| 74 | TROUGH LEFT / 74) GRY-RED | `86e456180067f2f6` |
| 75 | TROUGH CENTER / 75) GRY-ORG | `3bc01e97f433a9b9` |
| 76 | TROUGH RIGHT / 76) GRY-YEL | `fea4bd72141e7cff` |
| 77 | UNUSED / 77) GRY-GRN | `00215703deda5014` |
| 78 | UNUSED / 78) GRY-BLU | `05ba850e56b5c716` |
| 79 | UNUSED / 79) GRY-VIO | `32e9bf8c8a36ed8c` |
| 80 | UNUSED / 80) GRY-BLK | `4adaa32bd9ae0d58` |

## Solenoid Test

Each output selected with the right flipper button and fired with Start. `Fired` lists the public solenoid
addresses that went active on the fire step.

| Public | Display | Fired | Frame |
| ---: | --- | --- | --- |
| 1 | S01 - LOCK RELEASE / BRN-BLK J14/13.1 / VIO PWR 50V | 1 | `f31d55fe99910e90` |
| 2 | S02 - GENIE BOTTLE / BRN-RED J14/13.2 / VIO PWR 50V | 2 | `e57790d26bce8338` |
| 3 | S03 - LEFT SLINGSHOT / BRN-ORG J14/13.3 / VIO PWR 50V | 3 | `942669a6c54b9008` |
| 4 | S04 - RIGHT SLINGSHOT / BRN-YEL J14/13.4 / VIO PWR 50V | 4 | `094968d287fa6a8c` |
| 5 | S05 - MIRACULOUS SAVE / BRN-GRN J14/13.5 / VIO PWR 50V | 5 | `50f27208426819c9` |
| 6 | S06 - TROUGH EJECT / BRN-BLU J14/13.6 / VIO PWR 50V | 6 | `e624b4dfb3259cc7` |
| 7 | S07 - TROUGH OUTHOLE / BRN-VIO J14/13.7 / VIO PWR 50V | 7 | `a983b7e1c586de7e` |
| 8 | S08 - KNOCKER / BRN-GRY J14/13.9 / VIO PWR 50V | 8 | `1366b09e427de61f` |
| 9 | S09 - LEFT FLIPPER / GRN-BRN J18/17.1 / VIO PWR 50V | 9, 47, 48 | `f513a1f6e83abfd7` |
| 10 | S10 - RIGHT FLIPPER / GRN-RED J18/17.2 / VIO PWR 50V | 10, 45, 46 | `7f768f3790e0d5e3` |
| 11 | S11 - STAGE DOOR / GRN-ORG J18/17.3 / VIO PWR 50V | 11 | `c27ba7aa7768f528` |
| 12 | S12 - STAGE KICKER / GRN-YEL J18/17.4 / VIO PWR 50V | 12 | `77f6a3f343ef31ee` |
| 13 | S13 - STAGE DIVERTER / GRN-BLK J18/17.5 / VIO PWR 50V | 13 | `386db8f508dbd99b` |
| 14 | S14 - WAND DIVERTER / GRN-BLU J18/17.7 / VIO PWR 50V | 14 | `052347080437f997` |
| 15 | S15 - STAR BUMPER / GRN-VIO J18/17.8 / VIO PWR 50V | 15 | `9bcbefef468de980` |
| 16 | S16 - UPPER SLINGSHOT / GRN-GRY J18/17.9 / VIO PWR 50V | 16 | `6a1abb5ef1efdbf9` |
| 17 | S17 - WAND MOTOR / VIO-BRN J21/20.1 / YEL PWR 12V | 17 | `71510593828702fa` |
| 18 | S18 - STAGE MOTOR / VIO-RED J21/20.2 / YEL PWR 12V | 18 | `43e8138f57631978` |
| 19 | S19 - DROP TRGT RESET / VIO-ORG J21/20.3 / VIO PWR 50V | 19 | `5b4e65b2cc85705b` |
| 20 | S20 - WAND MAGNET / VIO-YEL J21/20.4 / VIO PWR 50V | 20 | `1e3b44517e88a002` |
| 21 | S21 - FLASH BACK 2 / VIO-GRN J21/20.5 / RED PWR 20V | 21 | `1e55bed78d250331` |
| 22 | S22 - FLASH BACK 1 / VIO-BLU J21/20.6 / RED PWR 20V | 22 | `6d6d42a60acd8470` |
| 23 | S23 - FLASH PINBALL / VIO-BLK J21/20.8 / RED PWR 20V | 23 | `2c462f7121115ad6` |
| 24 | S24 - FLASH WAND/BB / VIO-GRY J21/20.9 / RED PWR 20V | 24 | `3adf1a93a5b41981` |
| 25 | S25 - FLASH BACK 3 / GRY-BRN J25/24.1 / RED PWR 20V | 25 | `4ba56dd6e73b57d9` |
| 26 | S26 - FLASH GENIE / GRY-RED J25/24.2 / RED PWR 20V | 26 | `9de49648cc72e86e` |
| 27 | S27 - FLASH SHE/BBHAND / GRY-ORG J25/24.3 / RED PWR 20V | 27 | `3f987a46b387b9ec` |
| 28 | S28 - FLASH PACK/MAGIC / GRY-YEL J25/24.5 / RED PWR 20V | 28 | `0cbe673e74f28ed4` |
| 29 | S29 - FLASH SPINNER / GRY-GRN J25/24.6 / RED PWR 20V | 29 | `31a43cd559302e27` |
| 30 | S30 - FLASH STAGE / GRY-BLU J25/24.7 / RED PWR 20V | 30 | `1be1a96a365ef509` |
| 31 | S31 - FLASH BUMPER / GRY-VIO J25/24.8 / RED PWR 20V | 31 | `a316976753694bb6` |
| 32 | S32 - FLASH SKILL/CHAM / GRY-BLK J25/24.9 / RED PWR 20V | 32 | `fa5bebcbf2ddafb7` |

## Lamp Test

The single-lamp walk; at each step only the listed public lamp was lit.

| Public | Display | Frame |
| ---: | --- | --- |
| 1 | 11A - COIN 1/COIN 2 / COL-SM1A J6/7.1 YEL-BRN / ROW-M1A J1/2.1 RED-BRN | `caf12595207a7660` |
| 2 | 12A - COIN 3/COIN 4 / COL-SM1A J6/7.1 YEL-BRN / ROW-M2A J1/2.2 RED-BLK | `88c5e273d51bb2f6` |
| 3 | 13A - START / COL-SM1A J6/7.1 YEL-BRN / ROW-M3A J1/2.3 RED-ORG | `f3d5cc9e3fc1e013` |
| 4 | 14A - CONTINUE / COL-SM1A J6/7.1 YEL-BRN / ROW-M4A J1/2.5 RED-YEL | `2aebd02a80801c62` |
| 5 | 15A - LEFT INLANE / COL-SM1A J6/7.1 YEL-BRN / ROW-M5A J1/2.6 RED-GRN | `60c53e67860fbde2` |
| 6 | 16A - MIRACULOUS SAVE / COL-SM1A J6/7.1 YEL-BRN / ROW-M6A J1/2.7 RED-BLU | `325c75d388da103d` |
| 7 | 17A - GENIE / COL-SM1A J6/7.1 YEL-BRN / ROW-M7A J1/2.8 RED-VIO | `d8fc25a4f918550a` |
| 8 | 18A - EXTRA BALL / COL-SM1A J6/7.1 YEL-BRN / ROW-M8A J1/2.9 RED-GRY | `2965b7034a45fcaa` |
| 9 | 21A - RIGHT OUTLANE / COL-SM2A J6/7.2 YEL-RED / ROW-M1A J1/2.1 RED-BRN | `f978db5621ee6d0b` |
| 10 | 22A - GI 1AB / COL-SM2A J6/7.2 YEL-RED / ROW-M2A J1/2.2 RED-BLK | `2e2e12f7d0c799e8` |
| 11 | 23A - GI 2AB / COL-SM2A J6/7.2 YEL-RED / ROW-M3A J1/2.3 RED-ORG | `2a7851183427b430` |
| 12 | 24A - RIGHT INLANE / COL-SM2A J6/7.2 YEL-RED / ROW-M4A J1/2.5 RED-YEL | `110d296c54b18d25` |
| 13 | 25A - MATRA FACE AB / COL-SM2A J6/7.2 YEL-RED / ROW-M5A J1/2.6 RED-GRN | `057934d93a3966cc` |
| 14 | 26A - MATRA WAND POWER / COL-SM2A J6/7.2 YEL-RED / ROW-M6A J1/2.7 RED-BLU | `96acf59f6ac7f0c3` |
| 15 | 27A - MATRA TRIPLE PWR / COL-SM2A J6/7.2 YEL-RED / ROW-M7A J1/2.8 RED-VIO | `9f75565b3a654072` |
| 16 | 28A - MATRA CRITICS / COL-SM2A J6/7.2 YEL-RED / ROW-M8A J1/2.9 RED-GRY | `23a7f30f99c33f2c` |
| 17 | 31A - CB LITE XBALL / COL-SM3A J6/7.3 YEL-ORG / ROW-M1A J1/2.1 RED-BRN | `666d8c5875421b81` |
| 18 | 32A - CB ADVANCE TRICK / COL-SM3A J6/7.3 YEL-ORG / ROW-M2A J1/2.2 RED-BLK | `f8cccb3d610ed370` |
| 19 | 33A - GI 3AB / COL-SM3A J6/7.3 YEL-ORG / ROW-M3A J1/2.3 RED-ORG | `c25cadfd9e473068` |
| 20 | 34A - GI 4AB / COL-SM3A J6/7.3 YEL-ORG / ROW-M4A J1/2.5 RED-YEL | `f3ad0c4c4f0f97ae` |
| 21 | 35A - CB SHOWTIME / COL-SM3A J6/7.3 YEL-ORG / ROW-M5A J1/2.6 RED-GRN | `e94494ccab4ba867` |
| 22 | 36A - CB SPINNER / COL-SM3A J6/7.3 YEL-ORG / ROW-M6A J1/2.7 RED-BLU | `f1f8f943fb9f9b66` |
| 23 | 37A - CB LOOPS / COL-SM3A J6/7.3 YEL-ORG / ROW-M7A J1/2.8 RED-VIO | `a3ce7a3a168abbb7` |
| 24 | 38A - CB BALL / COL-SM3A J6/7.3 YEL-ORG / ROW-M8A J1/2.9 RED-GRY | `61fe742eb8a8aa4b` |
| 25 | 41A - CABAL BLUE / COL-SM4A J6/7.4 YEL-BLK / ROW-M1A J1/2.1 RED-BRN | `d2fe9d56d8321ddf` |
| 26 | 42A - CABAL GREEN / COL-SM4A J6/7.4 YEL-BLK / ROW-M2A J1/2.2 RED-BLK | `682dceac04f485fb` |
| 27 | 43A - CABAL WHITE / COL-SM4A J6/7.4 YEL-BLK / ROW-M3A J1/2.3 RED-ORG | `cdb56551b3b1474d` |
| 28 | 44A - GI 5 / COL-SM4A J6/7.4 YEL-BLK / ROW-M4A J1/2.5 RED-YEL | `c3d41d57bffb7887` |
| 29 | 45A - GI 6 / COL-SM4A J6/7.4 YEL-BLK / ROW-M5A J1/2.6 RED-GRN | `2efecf5009327f52` |
| 30 | 46A - CABAL ORANGE / COL-SM4A J6/7.4 YEL-BLK / ROW-M6A J1/2.7 RED-BLU | `fe3638c71d4d0972` |
| 31 | 47A - CABAL YELLOW / COL-SM4A J6/7.4 YEL-BLK / ROW-M7A J1/2.8 RED-VIO | `57330d85d1168cc2` |
| 32 | 48A - CABAL RED / COL-SM4A J6/7.4 YEL-BLK / ROW-M8A J1/2.9 RED-GRY | `4ffdff902e99f11c` |
| 33 | 51A - HANSEN 3-LOCK / COL-SM5A J6/7.5 YEL-GRN / ROW-M1A J1/2.1 RED-BRN | `8af7317579cb9e4a` |
| 34 | 52A - HANSEN 2-SWORDS / COL-SM5A J6/7.5 YEL-GRN / ROW-M2A J1/2.2 RED-BLK | `2847b4f67c466747` |
| 35 | 53A - HANSEN 1-FLOAT / COL-SM5A J6/7.5 YEL-GRN / ROW-M3A J1/2.3 RED-ORG | `695ebb56166707a8` |
| 36 | 54A - HANSEN FACE / COL-SM5A J6/7.5 YEL-GRN / ROW-M4A J1/2.5 RED-YEL | `f7b35ef783b98fcf` |
| 37 | 55A - GI 7AB / COL-SM5A J6/7.5 YEL-GRN / ROW-M5A J1/2.6 RED-GRN | `feda242a36a12bf2` |
| 38 | 56A - GI 8AB / COL-SM5A J6/7.5 YEL-GRN / ROW-M6A J1/2.7 RED-BLU | `9fd8b5b38438ba3e` |
| 39 | 57A - NOST 3-WORLD / COL-SM5A J6/7.5 YEL-GRN / ROW-M7A J1/2.8 RED-VIO | `9c3a42bfceed0765` |
| 40 | 58A - NOST FACE / COL-SM5A J6/7.5 YEL-GRN / ROW-M8A J1/2.9 RED-GRY | `db78340339f9ca18` |
| 41 | 61A - SHAMAN 1-SWORD / COL-SM6A J6/7.7 YEL-BLU / ROW-M1A J1/2.1 RED-BRN | `3aa32ff24f63acaf` |
| 42 | 62A - SHAMAN 2-SNAKE / COL-SM6A J6/7.7 YEL-BLU / ROW-M2A J1/2.2 RED-BLK | `50c8221a4ecb1d2b` |
| 43 | 63A - SHAMAN 3-MAGIC / COL-SM6A J6/7.7 YEL-BLU / ROW-M3A J1/2.3 RED-ORG | `145f8154e3f6dd5f` |
| 44 | 64A - SHAMAN FACE / COL-SM6A J6/7.7 YEL-BLU / ROW-M4A J1/2.5 RED-YEL | `97d8bc6bf9a15da5` |
| 45 | 65A - ENCORE / COL-SM6A J6/7.7 YEL-BLU / ROW-M5A J1/2.6 RED-GRN | `606aa084ba3c5684` |
| 46 | 66A - GI 9AB / COL-SM6A J6/7.7 YEL-BLU / ROW-M6A J1/2.7 RED-BLU | `826656d56eed55c5` |
| 47 | 67A - NOST 1-SPOON / COL-SM6A J6/7.7 YEL-BLU / ROW-M7A J1/2.8 RED-VIO | `724f4e0efa342c27` |
| 48 | 68A - NOST 2-MORPH / COL-SM6A J6/7.7 YEL-BLU / ROW-M8A J1/2.9 RED-GRY | `08eb259ada4ff5ad` |
| 49 | 71A - JADUGAR 3-PRESTO / COL-SM7A J6/7.8 YEL-VIO / ROW-M1A J1/2.1 RED-BRN | `d6fbc8d252000a7c` |
| 50 | 72A - JADUGAR 2-GENIE / COL-SM7A J6/7.8 YEL-VIO / ROW-M2A J1/2.2 RED-BLK | `f3db9f6fc551459d` |
| 51 | 73A - JADUGAR 1-CARPET / COL-SM7A J6/7.8 YEL-VIO / ROW-M3A J1/2.3 RED-ORG | `a730d3b0c629aa4c` |
| 52 | 74A - JADUGAR FACE / COL-SM7A J6/7.8 YEL-VIO / ROW-M4A J1/2.5 RED-YEL | `d15ccef88232244e` |
| 53 | 75A - MYSTIQUE 3-FLOAT / COL-SM7A J6/7.8 YEL-VIO / ROW-M5A J1/2.6 RED-GRN | `3fee4731f8ad2b38` |
| 54 | 76A - MYSTIQUE FACE / COL-SM7A J6/7.8 YEL-VIO / ROW-M6A J1/2.7 RED-BLU | `39cb857138aabc1a` |
| 55 | 77A - GI 10AB / COL-SM7A J6/7.8 YEL-VIO / ROW-M7A J1/2.8 RED-VIO | `026b517a62a5ed25` |
| 56 | 78A - GI 11AB / COL-SM7A J6/7.8 YEL-VIO / ROW-M8A J1/2.9 RED-GRY | `683f17b37fd5ca3b` |
| 57 | 81A - KENZO 1-RING / COL-SM8A J6/7.9 YEL-GRY / ROW-M1A J1/2.1 RED-BRN | `e32a4aae1e15bd74` |
| 58 | 82A - KENZO 2-ELEPHANT / COL-SM8A J6/7.9 YEL-GRY / ROW-M2A J1/2.2 RED-BLK | `d4a62dcc077552bf` |
| 59 | 83A - KENZO 3-MAGIC 8 / COL-SM8A J6/7.9 YEL-GRY / ROW-M3A J1/2.3 RED-ORG | `2e2b50707bcd3448` |
| 60 | 84A - KENZO FACE / COL-SM8A J6/7.9 YEL-GRY / ROW-M4A J1/2.5 RED-YEL | `d16d6588078e11f9` |
| 61 | 85A - MYSTIQUE 1-TRUNK / COL-SM8A J6/7.9 YEL-GRY / ROW-M5A J1/2.6 RED-GRN | `a8bfd2e1cb88de0a` |
| 62 | 86A - MYSTIQUE 2-SLEEVE / COL-SM8A J6/7.9 YEL-GRY / ROW-M6A J1/2.7 RED-BLU | `aadb3f9aa9679ea1` |
| 63 | 87A - REAPPEARING BALL / COL-SM8A J6/7.9 YEL-GRY / ROW-M7A J1/2.8 RED-VIO | `928044c1df40e13d` |
| 64 | 88A - GI 12AB / COL-SM8A J6/7.9 YEL-GRY / ROW-M8A J1/2.9 RED-GRY | `4f3b4d91eff24d9b` |
| 65 | 11B - BB 1AB / COL-SM1B J9/10.1 BLU-BRN / ROW-M1B J4/5.1 ORG-BRN | `7d5f727aac525b49` |
| 66 | 12B - BB 2AB / COL-SM1B J9/10.1 BLU-BRN / ROW-M2B J4/5.2 ORG-RED | `2aef7bf10eea9507` |
| 67 | 13B - BB 1 / COL-SM1B J9/10.1 BLU-BRN / ROW-M3B J4/5.4 ORG-BLK | `315e2f2ca27ac8e0` |
| 68 | 14B - BB 2 / COL-SM1B J9/10.1 BLU-BRN / ROW-M4B J4/5.5 ORG-YEL | `bd8df187f2b1fdeb` |
| 69 | 15B - BB 3 / COL-SM1B J9/10.1 BLU-BRN / ROW-M5B J4/5.6 ORG-GRN | `3118130b3ddddf88` |
| 70 | 16B - BB 4 / COL-SM1B J9/10.1 BLU-BRN / ROW-M6B J4/5.7 ORG-BLU | `257817e09743e065` |
| 71 | 17B - BB 5 / COL-SM1B J9/10.1 BLU-BRN / ROW-M7B J4/5.8 ORG-VIO | `626088db4a4fb3e4` |
| 72 | 18B - BB 6 / COL-SM1B J9/10.1 BLU-BRN / ROW-M8B J4/5.9 ORG-GRY | `d6fa326a9501c79f` |
| 73 | 21B - BB 7 / COL-SM2B J9/10.2 BLU-RED / ROW-M1B J4/5.1 ORG-BRN | `f223facd6f6bdc63` |
| 74 | 22B - BB 3AB / COL-SM2B J9/10.2 BLU-RED / ROW-M2B J4/5.2 ORG-RED | `c57c2e908b6c048f` |
| 75 | 23B - BB 8 / COL-SM2B J9/10.2 BLU-RED / ROW-M3B J4/5.4 ORG-BLK | `9c0ed48e506adee8` |
| 76 | 24B - DROP M / COL-SM2B J9/10.2 BLU-RED / ROW-M4B J4/5.5 ORG-YEL | `bce8e85ac9387085` |
| 77 | 25B - DROP A / COL-SM2B J9/10.2 BLU-RED / ROW-M5B J4/5.6 ORG-GRN | `bc033d752810d88c` |
| 78 | 26B - DROP G / COL-SM2B J9/10.2 BLU-RED / ROW-M6B J4/5.7 ORG-BLU | `2692f4262183a04e` |
| 79 | 27B - DROP I / COL-SM2B J9/10.2 BLU-RED / ROW-M7B J4/5.8 ORG-VIO | `72c234a9bf7d670c` |
| 80 | 28B - DROP C / COL-SM2B J9/10.2 BLU-RED / ROW-M8B J4/5.9 ORG-GRY | `4e6d868145048084` |
| 81 | 31B - MAGIC MAYHEM / COL-SM3B J9/10.3 BLU-ORG / ROW-M1B J4/5.1 ORG-BRN | `a4ac3920f01b8012` |
| 82 | 32B - VANISHING ACT / COL-SM3B J9/10.3 BLU-ORG / ROW-M2B J4/5.2 ORG-RED | `17b4f238136b126c` |
| 83 | 33B - BB 4AB / COL-SM3B J9/10.3 BLU-ORG / ROW-M3B J4/5.4 ORG-BLK | `ff4dfa9d351a71bf` |
| 84 | 34B - BB 9 / COL-SM3B J9/10.3 BLU-ORG / ROW-M4B J4/5.5 ORG-YEL | `5ff3b6c75a3cc17a` |
| 85 | 35B - BUILD JACKPOT / COL-SM3B J9/10.3 BLU-ORG / ROW-M5B J4/5.6 ORG-GRN | `72449a3018122ed0` |
| 86 | 36B - LOOP 2 / COL-SM3B J9/10.3 BLU-ORG / ROW-M6B J4/5.7 ORG-BLU | `514c18677b19abfc` |
| 87 | 37B - CRITIC TOP / COL-SM3B J9/10.3 BLU-ORG / ROW-M7B J4/5.8 ORG-VIO | `90626e95b1180ace` |
| 88 | 38B - CRITIC BOTTOM / COL-SM3B J9/10.3 BLU-ORG / ROW-M8B J4/5.9 ORG-GRY | `a24b1509d49f9d13` |
| 89 | 41B - MAGIC CARPET RIDE / COL-SM4B J9/10.4 BLU-YEL / ROW-M1B J4/5.1 ORG-BRN | `885c9fc4c1a0a098` |
| 90 | 42B - JACKPOT / COL-SM4B J9/10.4 BLU-YEL / ROW-M2B J4/5.2 ORG-RED | `fc5ad091f3db830a` |
| 91 | 43B - SILENCE CRITICS / COL-SM4B J9/10.4 BLU-YEL / ROW-M3B J4/5.4 ORG-BLK | `3252035446ebe328` |
| 92 | 44B - BB 10 / COL-SM4B J9/10.4 BLU-YEL / ROW-M4B J4/5.5 ORG-YEL | `da75d2563d1523cd` |
| 93 | 45B - BB 11 / COL-SM4B J9/10.4 BLU-YEL / ROW-M5B J4/5.6 ORG-GRN | `1c393de26e120b41` |
| 94 | 46B - STANDUP TOP / COL-SM4B J9/10.4 BLU-YEL / ROW-M6B J4/5.7 ORG-BLU | `b9d4fa2dd2dd17a8` |
| 95 | 47B - STANDUP CENTER / COL-SM4B J9/10.4 BLU-YEL / ROW-M7B J4/5.8 ORG-VIO | `10595b4914d8482b` |
| 96 | 48B - STANDUP BOTTOM / COL-SM4B J9/10.4 BLU-YEL / ROW-M8B J4/5.9 ORG-GRY | `98a2781c90ab3341` |
| 97 | 51B - RAMP LOCK 2 / COL-SM5B J9/10.5 BLU-GRN / ROW-M1B J4/5.1 ORG-BRN | `dde4e00fe4355bfb` |
| 98 | 52B - TRUNK ESCAPE / COL-SM5B J9/10.5 BLU-GRN / ROW-M2B J4/5.2 ORG-RED | `d85878b5284be3b8` |
| 99 | 53B - RAMP LOCK 1 / COL-SM5B J9/10.5 BLU-GRN / ROW-M3B J4/5.4 ORG-BLK | `a7028931d66889fd` |
| 100 | 54B - SWORD TRICK / COL-SM5B J9/10.5 BLU-GRN / ROW-M4B J4/5.5 ORG-YEL | `85fccab7725f1b78` |
| 101 | 55B - BB 12 / COL-SM5B J9/10.5 BLU-GRN / ROW-M5B J4/5.6 ORG-GRN | `c302e6246afd6fbf` |
| 102 | 56B - BB 13 / COL-SM5B J9/10.5 BLU-GRN / ROW-M6B J4/5.7 ORG-BLU | `85d2692aecc1f355` |
| 103 | 57B - SUPER SPINNER / COL-SM5B J9/10.5 BLU-GRN / ROW-M7B J4/5.8 ORG-VIO | `ef08fe89e9fb52bc` |
| 104 | 58B - LOOP 1 / COL-SM5B J9/10.5 BLU-GRN / ROW-M8B J4/5.9 ORG-GRY | `28525f01e6214b8c` |
| 105 | 61B - GI 13 / COL-SM6B J9/10.6 BLU-BLK / ROW-M1B J4/5.1 ORG-BRN | `937390fad2814493` |
| 106 | 62B - GI 14 / COL-SM6B J9/10.6 BLU-BLK / ROW-M2B J4/5.2 ORG-RED | `3c4fab1ddb70bb5a` |
| 107 | 63B - GI 15 / COL-SM6B J9/10.6 BLU-BLK / ROW-M3B J4/5.4 ORG-BLK | `7a1da490d5409f74` |
| 108 | 64B - UNUSED / COL-SM6B J9/10.6 BLU-BLK / ROW-M4B J4/5.5 ORG-YEL | `504834ebd7dcd80c` |
| 109 | 65B - SHOWTIME / COL-SM6B J9/10.6 BLU-BLK / ROW-M5B J4/5.6 ORG-GRN | `d886b1c10d07bf94` |
| 110 | 66B - BB 14 / COL-SM6B J9/10.6 BLU-BLK / ROW-M6B J4/5.7 ORG-BLU | `87fb54a5ccaed80d` |
| 111 | 67B - BB 15 / COL-SM6B J9/10.6 BLU-BLK / ROW-M7B J4/5.8 ORG-VIO | `edc60cdf8771df61` |
| 112 | 68B - BEND THE SPOON / COL-SM6B J9/10.6 BLU-BLK / ROW-M8B J4/5.9 ORG-GRY | `4d04461c100ec74b` |
| 113 | 71B - SIGN 1 MILLION / COL-SM7B J9/10.8 BLU-VIO / ROW-M1B J4/5.1 ORG-BRN | `392bb8b0cf5662d8` |
| 114 | 72B - SIGN 3 MILLION / COL-SM7B J9/10.8 BLU-VIO / ROW-M2B J4/5.2 ORG-RED | `9a9a61310fa45955` |
| 115 | 73B - SIGN 10 MILLION / COL-SM7B J9/10.8 BLU-VIO / ROW-M3B J4/5.4 ORG-BLK | `e2ff271d2a69b9ea` |
| 116 | 74B - SIGN 4 MILLION / COL-SM7B J9/10.8 BLU-VIO / ROW-M4B J4/5.5 ORG-YEL | `d553fcc26a7b0b97` |
| 117 | 75B - SIGN 2 MILLION / COL-SM7B J9/10.8 BLU-VIO / ROW-M5B J4/5.6 ORG-GRN | `251aa7a1c8031f46` |
| 118 | 76B - WAND RING / COL-SM7B J9/10.8 BLU-VIO / ROW-M6B J4/5.7 ORG-BLU | `c7d8d327f850bfbc` |
| 119 | 77B - BB 16 / COL-SM7B J9/10.8 BLU-VIO / ROW-M7B J4/5.8 ORG-VIO | `d8fa617c2e4be57a` |
| 120 | 78B - BB 17 / COL-SM7B J9/10.8 BLU-VIO / ROW-M8B J4/5.9 ORG-GRY | `beb7888258d67e55` |
| 121 | 81B - PRESTO CHANGEO / COL-SM8B J9/10.9 BLU-GRY / ROW-M1B J4/5.1 ORG-BRN | `1a42fc3a502c8d11` |
| 122 | 82B - BB 18 / COL-SM8B J9/10.9 BLU-GRY / ROW-M2B J4/5.2 ORG-RED | `b284737bacc7e4fe` |
| 123 | 83B - BB 19 / COL-SM8B J9/10.9 BLU-GRY / ROW-M3B J4/5.4 ORG-BLK | `87d3523e4ecdd4d2` |
| 124 | 84B - BB 20 / COL-SM8B J9/10.9 BLU-GRY / ROW-M4B J4/5.5 ORG-YEL | `25a057fe024ef520` |
| 125 | 85B - BB 21 / COL-SM8B J9/10.9 BLU-GRY / ROW-M5B J4/5.6 ORG-GRN | `624c7c0c6820e698` |
| 126 | 86B - BB 22 / COL-SM8B J9/10.9 BLU-GRY / ROW-M6B J4/5.7 ORG-BLU | `7a8fb9964c390e88` |
| 127 | 87B - BB 23 / COL-SM8B J9/10.9 BLU-GRY / ROW-M7B J4/5.8 ORG-VIO | `230a997a41cb451e` |
| 128 | 88B - BB 24 / COL-SM8B J9/10.9 BLU-GRY / ROW-M8B J4/5.9 ORG-GRY | `2d5e8b83b30b8dc3` |

## Run: gameplay

One ball past the playfield switches once, with a full trough, then a tilt and a slam tilt, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 21-32, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| power-up: both motors start |  | 17, 18 |  |
| power-up: the wand leaves the left (67 to 0) | PINBALL MAGIC / V1.0.12 | - | `25ad2dec38f3b5c0` |
| power-up: the lift reaches the top (58 to 0) |  | - |  |
| power-up: the wand is back at the left (67 to 1) |  | - |  |
| power-up: the top switch closes again (58 to 1) | NON-VOLATILE RAM / CORRUPTED! / RESET COMPLETE | - | `53c6ee634ba62fb6` |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) |  | - |  |
| Start with a credit and a full trough | PLAYER 1 IS UP / 0 | 6, 19 | `112f4761389b70d0` |
| the served ball leaves and the other two roll down (74 clears) |  | - |  |
| the ball reaches the shooter groove (33) | SKILL SHOT / SHOOT INTO / THE HAT | - | `2b5cb5eac6eb5181` |
| the ball leaves the shooter groove |  | - |  |
| orbit centre (40), the first trick | PLAYER 1 IS UP / 10,250,000 | - | `f41c68b15e2aeafc` |
| hold the left flipper button bit (84) |  | 9, 47, 48 |  |
| release the left flipper button bit | 10,250,000 / PLAYER 1 / BALL 1 | - | `aa54cdc62ecedb0c` |
| hold the right flipper button bit (82) |  | 10, 45, 46 |  |
| release the right flipper button bit |  | - |  |
| star bumper (69) | $2K between two lines BONUS | 15 | `ef608d8e0cb4cf30` |
| upper slingshot (46) | 10,265,000 / PLAYER 1 / BALL 1 | 16 | `5d7974e19054a8b3` |
| left slingshot (19) | 10,265,110 / PLAYER 1 / BALL 1 | 3 | `0d75eae5123f94ca` |
| right slingshot (22) | 10,265,220 / PLAYER 1 / BALL 1 | 4 | `8496b7eb35ad2263` |
| left inlane (18) | 10,270,520 / PLAYER 1 / BALL 1 | - | `8cb7429c6c014172` |
| right inlane (23) | 10,275,820 / PLAYER 1 / BALL 1 | - | `3ba39ae51cdcd74b` |
| spinner (66) | 10,280,820 / PLAYER 1 / BALL 1 | - | `40d380ee913f05ce` |
| orbit right (38) | 10,530,820 / PLAYER 1 / BALL 1 | - | `65de2672d5d44e9b` |
| Presto Changeo target (34) | 10,582,820 / PLAYER 1 / BALL 1 | - | `4e6ac591ebc076d4` |
| extra ball target (31) | 10,582,950 / PLAYER 1 / BALL 1 | - | `9e1a367fa205997c` |
| critic top rollover (36) | 10,582,950 / PLAYER 1 / BALL 1 | - | `b9644850531ee746` |
| critic bottom rollover (37) | 10,582,950 / PLAYER 1 / BALL 1 | - | `793268f80d12811d` |
| standup top (70) | 10,702,950 / PLAYER 1 / BALL 1 | - | `bb06aacfd9282186` |
| standup center (71) | 10,822,950 / PLAYER 1 / BALL 1 | - | `936a58dcc953cebc` |
| standup bottom (72), which completes the three | MIRACULOUS SAVE / IS LIT! | - | `0b61eaf87531632e` |
| genie bottle: passes the top opto (30) |  | - |  |
| genie bottle: passes the centre opto (29) |  | - |  |
| genie bottle: rests at the bottom opto (28) | 11,442,950 / PLAYER 1 / BALL 1 | 2 | `3c09af13c4ecedf5` |
| genie bottle: kicked out (28 clears) |  | - |  |
| under the magic hat (35) | a bird on a perch beside a top hat | - | `4c6f7c9e070aba39` |
| through the hidden tunnel: passes the top opto (30) |  | - |  |
| through the hidden tunnel: passes the centre opto (29) |  | - |  |
| through the hidden tunnel: rests at the bottom opto (28) | 11,942,950 / PLAYER 1 / BALL 1 | 2 | `1e9f7d9409666cfc` |
| through the hidden tunnel: kicked out (28 clears) |  | - |  |
| drop M (45) down | M, then four pictures | - | `9dbfc222e2ee5a67` |
| drop A (44) down | 12,182,950 / PLAYER 1 / BALL 1 | - | `2acb66e97100a500` |
| drop G (43) down | M, A, G, then two pictures | - | `5eda35330dbd306f` |
| drop I (42) down | 12,422,950 / PLAYER 1 / BALL 1 | - | `0b1b7e13ec07af6d` |
| drop C (41) down: the MAGIC bank is complete | 2X | 19 | `832f2bba5e8c6750` |
| 45 back up | 12,542,950 / PLAYER 1 / BALL 1 | - | `dcb5fad3ebb73b97` |
| 44 back up |  | - |  |
| 43 back up |  | - |  |
| 42 back up |  | - |  |
| 41 back up |  | - |  |
| left outlane, miraculous save lit (17) | 12,555,680 / PLAYER 1 / BALL 1 | 5 | `293cc9d8ebb328df` |
| right outlane (24) | 15,555,680 / PLAYER 1 / BALL 1 | - | `8f79029a38d6f226` |
| the drained ball at the ball-out switch (73) |  | 7 |  |
| the ball-out switch clears |  | - |  |
| three balls in the trough again (74) | PLAYER 1 IS UP / 18,022,540 | 6, 19 | `684e4743a81c91b8` |
| the next ball leaves (74 clears) |  | - |  |
| ball 2 in the shooter groove (33) | 18,022,540 / PLAYER 1 / BALL 2 | - | `48647ac9099192d8` |
| ball 2 leaves the shooter groove |  | - |  |
| orbit centre (40), ball 2 | 18,272,540 / PLAYER 1 / BALL 2 | - | `be52bc37199983be` |
| spinner (66), ball 2 | 18,277,540 / PLAYER 1 / BALL 2 | - | `9e8ab3e9ccea4a48` |
| tilt bob, first touch |  | - |  |
| tilt bob, second touch |  | - |  |
| tilt bob, third touch | TILT | 2, 3, 4, 5, 7, 11, 12, 13, 15, 16, 17, 18, 19 | `a94a9952c6a4d202` |
| slam tilt (9) | PINBALL MAGIC / V1.0.12 | 7, 17, 18 | `25ad2dec38f3b5c0` |

## Run: locks

Three balls locked in the trunk one after the other, and the trunk letting them go, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 21-32, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| power-up: both motors start |  | 17, 18 |  |
| power-up: the wand leaves the left (67 to 0) | PINBALL MAGIC / V1.0.12 | - | `25ad2dec38f3b5c0` |
| power-up: the lift reaches the top (58 to 0) |  | - |  |
| power-up: the wand is back at the left (67 to 1) |  | - |  |
| power-up: the top switch closes again (58 to 1) | NON-VOLATILE RAM / CORRUPTED! / RESET COMPLETE | - | `53c6ee634ba62fb6` |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) |  | - |  |
| Start with a credit and a full trough | PLAYER 1 IS UP / 0 | 6, 19 | `d6e9ece647ef5b00` |
| the served ball leaves and the other two roll down (74 clears) |  | - |  |
| the ball reaches the shooter groove (33) | SKILL SHOT / SHOOT INTO / THE HAT | - | `2b5cb5eac6eb5181` |
| the ball leaves the shooter groove |  | - |  |
| ball 1: orbit centre (40) |  | - |  |
| ball 1: standup top (70) |  | - |  |
| ball 1: standup center (71) |  | - |  |
| ball 1: standup bottom (72) lights the lock | PLAYER 1 IS UP / 10,610,000 | - | `4759dffde820c6d4` |
| ball 1: ramp entry (49) |  | 14 |  |
| ball 1: wand entry (51) |  | 20 |  |
| ball 1: passes 27 |  | - |  |
| ball 1: passes 26 | 10,610,000 / PLAYER 1 / BALL 1 | - | `7202e8439ad25731` |
| ball 1: rests at 25 | 15,610,000 / PLAYER 1 / BALL 1 | 6 | `d2ee6c968b4540f3` |
| ball 2 leaves the trough (75 clears) |  | - |  |
| ball 2 in the shooter groove (33) |  | - |  |
| ball 2 leaves the shooter groove |  | - |  |
| ball 2: orbit centre (40) |  | - |  |
| ball 2: standup top (70) |  | - |  |
| ball 2: standup center (71) |  | - |  |
| ball 2: standup bottom (72) lights the lock | 16,220,000 / PLAYER 1 / BALL 1 | - | `c0c0b2f21c1521a8` |
| ball 2: ramp entry (49) |  | 14 |  |
| ball 2: wand entry (51) |  | 20 |  |
| ball 2: passes 27 |  | - |  |
| ball 2: rests at 26 | LOCK 2 with a picture of the trunk | 6 | `d9624d224c93d411` |
| ball 3 leaves the trough (76 clears) |  | - |  |
| ball 3 in the shooter groove (33) |  | - |  |
| ball 3 leaves the shooter groove | 21,220,000 / PLAYER 1 / BALL 1 | - | `306588d661a62fbb` |
| ball 3: orbit centre (40) |  | - |  |
| ball 3: standup top (70) |  | - |  |
| ball 3: standup center (71) | SHOOT FOR / MAGIC / MAYHEM with a picture of the trunk | - | `0ba339be660aeb21` |
| ball 3: standup bottom (72) lights the lock | MIRACULOUS SAVE / IS LIT! | - | `7fbb6f2dd3d47d2a` |
| ball 3: ramp entry (49) |  | - |  |
| ball 3: wand entry (51) | SHOOT FOR / MAGIC / MAYHEM with a picture of the trunk | 20 | `8312d0dc7314e0d1` |
| ball 3: rests at 27 | 21,830,000 / PLAYER 1 / BALL 1 | 1 | `c81c396afbcd8dd9` |
| the trunk opens: the front ball leaves (25 clears) |  | - |  |
| the second ball rolls down (26 clears) |  | - |  |
| the third ball rolls down (27 clears) |  | - |  |

## Run: stage

The stage shot with its elevator, the captive ball and Amateur Hour, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 21-32, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| power-up: both motors start |  | 17, 18 |  |
| power-up: the wand leaves the left (67 to 0) | PINBALL MAGIC / V1.0.12 | - | `25ad2dec38f3b5c0` |
| power-up: the lift reaches the top (58 to 0) |  | - |  |
| power-up: the wand is back at the left (67 to 1) |  | - |  |
| power-up: the top switch closes again (58 to 1) | NON-VOLATILE RAM / CORRUPTED! / RESET COMPLETE | - | `53c6ee634ba62fb6` |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) |  | - |  |
| Start with a credit and a full trough | PLAYER 1 IS UP / 0 | 6, 19 | `112f4761389b70d0` |
| the served ball leaves and the other two roll down (74 clears) |  | - |  |
| the ball reaches the shooter groove (33) | SKILL SHOT / SHOOT INTO / THE HAT | - | `2b5cb5eac6eb5181` |
| the ball leaves the shooter groove |  | - |  |
| orbit centre (40), the first trick |  | - |  |
| captive ball (65), the second trick: the stage shot is next |  | 13, 18 |  |
| stage shot lit: the lift reaches the bottom (59 to 0) |  | - |  |
| stage shot lit: the bottom switch closes again (59 to 1) | PLAYER 1 IS UP / 26,250,000 | - | `f2ff349207ea5fca` |
| float the ball: the ball rests in the bucket (57) |  | 11, 18 |  |
| float the ball: the lift reaches the top (58 to 0) |  | - |  |
| float the ball: the top switch closes again (58 to 1) | PLAYER 1 IS UP / 27,250,000 | - | `78e42529bad8aceb` |
| float the ball: the ball leaves the bucket (57 clears) | 27,250,000 / PLAYER 1 / BALL 1 | - | `5f7b71b6ed7a71c1` |
| float the ball: wireform entry (52) | 37,250,000 / PLAYER 1 / BALL 1 | - | `d1bab5b162289a21` |
| captive ball (65), hit 2 | 39,250,000 / PLAYER 1 / BALL 1 | - | `1fd0668ef03462dc` |
| captive ball (65), hit 3 | 43,250,000 / PLAYER 1 / BALL 1 | - | `fe1d51da497a6447` |
| captive ball (65), hit 4 | 61,250,000 / PLAYER 1 / BALL 1 | - | `44072e90f494666c` |
| captive ball (65), hit 5 | 77,250,000 / PLAYER 1 / BALL 1 | 8 | `f017a52c776354db` |
| captive ball (65), hit 6 | 78,250,000 / PLAYER 1 / BALL 1 | - | `be9317014d61e19a` |
| captive ball (65), hit 7 | 80,250,000 / PLAYER 1 / BALL 1 | - | `ac27a7527e8bb6ec` |
| amateur hour: the ball is on the stage (60) | AMATEUR / HOUR | 11, 12 | `de38e4b59a8b3f97` |
| amateur hour: the ball is kicked through the doors (60 clears) | 26 / 40 HITS TO GO | 11, 12 | `ce67859851abfcd2` |
| left ramp entry (49), no lock lit | 22 / 39 HITS TO GO | 14 | `c3761ac2c7a441df` |
| left ramp: wireform entry (52) | 18 / 38 HITS TO GO | - | `bf11213076712262` |

## Run: feature-tests

The ROM's own feature tests for the hidden balls, the floating ball and the magic wand, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 21-32, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| power-up: both motors start |  | 17, 18 |  |
| power-up: the wand leaves the left (67 to 0) | PINBALL MAGIC / V1.0.12 | - | `25ad2dec38f3b5c0` |
| power-up: the lift reaches the top (58 to 0) |  | - |  |
| power-up: the wand is back at the left (67 to 1) |  | - |  |
| power-up: the top switch closes again (58 to 1) | NON-VOLATILE RAM / CORRUPTED! / RESET COMPLETE | - | `53c6ee634ba62fb6` |
| attract mode |  | - |  |
| open the coin door (8): main menu |  | - |  |
| main menu right 1 |  | - |  |
| main menu right 2 |  | - |  |
| main menu right 3 |  | - |  |
| main menu right 4 |  | - |  |
| main menu right 5 |  | - |  |
| main menu right 6 |  | - |  |
| main menu right 7 |  | - |  |
| main menu right 8 |  | - |  |
| Start: enter C DIAGNOSTICS |  | - |  |
| C right 1 (C2 FEATURE TESTS) |  | - |  |
| Start: enter C2 FEATURE TESTS |  | - |  |
| C2 right 1 (02 HIDDEN BALL STATUS) |  | - |  |
| Start: HIDDEN BALL STATUS | an outline of the playfield seen from the side, no ball in the trunk or the bottle | - | `866c7e29fbbfa3e9` |
| hidden ball status: 25 at 1 |  | - |  |
| hidden ball status: 26 at 1 |  | - |  |
| hidden ball status: 27 at 1 | the outline with three balls in the trunk | - | `f2a924656d2c4cea` |
| hidden ball status: 28 at 1 |  | - |  |
| hidden ball status: 29 at 1 |  | - |  |
| hidden ball status: 30 at 1 | the outline with three balls in the trunk and three in the bottle | - | `61dc6ef891c09cbf` |
| hidden ball status: 30 at 0 |  | - |  |
| hidden ball status: 29 at 0 |  | - |  |
| hidden ball status: 28 at 0 |  | - |  |
| hidden ball status: 27 at 0 |  | - |  |
| hidden ball status: 26 at 0 |  | - |  |
| hidden ball status: 25 at 0 |  | - |  |
| hidden ball status: both flipper buttons, left |  | - |  |
| hidden ball status: both flipper buttons, right |  | - |  |
| hidden ball status: release right |  | - |  |
| hidden ball status: release left |  | - |  |
| C2 right 2 (03 FLOATING BALL) |  | - |  |
| Start: FLOATING BALL | FLOATING BALL TEST 0 / MOVING LIFT UP; no word of the line UP, DOWN, BUCKET, STAGE lit | 11, 18 | `aa5cb72e5dd5b93c` |
| floating ball: 58 at 0 | FLOATING BALL TEST 0 / MOVING LIFT UP; UP lit | - | `1be6459832b91be6` |
| floating ball: 58 at 1 | FLOATING BALL TEST 0 / LIFT UP; no word lit | - | `9b9b51aa3b6f5c40` |
| floating ball: 59 at 0 | FLOATING BALL TEST 0 / LIFT UP; DOWN lit | - | `9d89f9b1e55bd2ce` |
| floating ball: 59 at 1 | FLOATING BALL TEST 0 / LIFT UP; no word lit | - | `9b9b51aa3b6f5c40` |
| floating ball: 57 at 1 | FLOATING BALL TEST 0 / LIFT UP; BUCKET lit | - | `f038e7e2bc4af3cd` |
| floating ball: 57 at 0 | FLOATING BALL TEST 0 / LIFT UP; no word lit | - | `9b9b51aa3b6f5c40` |
| floating ball: 60 at 1 | FLOATING BALL TEST 0 / WAITING; STAGE lit | - | `36ebadb8a0ebae31` |
| floating ball: 60 at 0 | FLOATING BALL TEST 0 / MOVING LIFT DOWN; no word lit | 11, 18 | `8653bd91710c7188` |
| floating ball: both flipper buttons, left |  | - |  |
| floating ball: both flipper buttons, right |  | - |  |
| floating ball: release right |  | - |  |
| floating ball: release left |  | - |  |
| C2 right 3 (04 MAGIC WAND) |  | - |  |
| Start: MAGIC WAND | MAGIC WAND 0 / PRESS START TO TURN MAGNET ON FOR 2 SECONDS; LEFT lit, RIGHT and ENTRANCE dark | 17 | `c63a950d1dec3f6e` |
| magic wand: 67 at 0 | MAGIC WAND 0; LEFT, RIGHT and ENTRANCE dark | - | `ffea6bf05ae13e31` |
| magic wand: 68 at 1 | MAGIC WAND 0; RIGHT lit, LEFT and ENTRANCE dark | - | `36975865981ac743` |
| magic wand: Start with the wand at the right | MAGIC WAND 0; RIGHT lit, LEFT and ENTRANCE dark | 17, 20 | `36975865981ac743` |
| magic wand: 68 at 0 | MAGIC WAND 0; LEFT, RIGHT and ENTRANCE dark | - | `ffea6bf05ae13e31` |
| magic wand: 67 at 1 | MAGIC WAND 0; LEFT lit, RIGHT and ENTRANCE dark | - | `c63a950d1dec3f6e` |
| magic wand: 51 at 1 | MAGIC WAND 1; LEFT and ENTRANCE lit, RIGHT dark | - | `2f13dc7e0bf2f18b` |
| magic wand: 51 at 0 | MAGIC WAND 1; LEFT lit, RIGHT and ENTRANCE dark | - | `18d0dbcf47fb7526` |
