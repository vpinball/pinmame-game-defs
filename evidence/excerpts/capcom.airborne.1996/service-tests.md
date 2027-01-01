# Airborne: ROM service tests and three short games (abv106)

Read from the ROM itself, run on LibPinMAME by the six retained harness runs that the seed
`tools/seeds/capcom/airborne-1996-service-readings.json` names. Each row pairs the public address the
step drove or that changed with the 128x32 DMD frame shown at that step. The text is literal, with ` / `
between display lines; `Frame` is the first 16 hex digits of the frame's pixel SHA-256 (the seed and
`evidence/runtime/capcom/airborne-service-diagnostics.json` carry the full digests). The curator read each cited 128x32 DMD frame on 3x nearest-neighbour renders of the retained frames; text is literal, with ' / ' separating the display's lines, and a picture is described in lower case.

## Switch Test

Each public switch was held at 1 on its own while the test was showing, and the test named the position. 5-8, 15
and 16 are read from the test's own browsing with the right flipper button instead: 5-8 operate the menu, and while 15 or 16 is
held only the switch grid changes. The grid draws an opto sign instead of a contact at 29, 30, 31, 39, 44-47, 63 and 72-74.

| Public | Display | Frame |
| ---: | --- | --- |
| 1 | COIN 1 / 01) GRN-BRN | `8acbb52256043647` |
| 2 | COIN 2 / 02) GRN-RED | `611d5b98580568df` |
| 3 | COIN 3 / 03) GRN-ORG | `0d36c746ae9ea394` |
| 4 | COIN 4 / 04) GRN-YEL | `ea2b77dff077f12c` |
| 5 | LEFT FLIPPER / 05) GRN-BLK | `b76d441268cc0674` |
| 6 | RIGHT FLIPPER / 06) GRN-BLU | `822f2b1554199561` |
| 7 | START BUTTON / 07) GRN-VIO | `68ef08a5c6155f0f` |
| 8 | COIN DOOR / 08) GRN-GRY | `8b09d8a07f539cd6` |
| 9 | SLAM / 09) WHT-BRN | `147c53064dcba65c` |
| 10 | TILT / 10) WHT-RED | `ee274071eb972094` |
| 11 | BUY IN / 11) WHT-ORG | `91d6b44f5ae5c08a` |
| 12 | UNUSED / 12) WHT-YEL | `b7b96fb8be942daf` |
| 13 | UNUSED / 13) WHT-GRN | `1b0fd5ce5884351a` |
| 14 | UNUSED / 14) WHT-BLU | `40c63f864fd3970e` |
| 15 | UNUSED / 15) WHT-VIO | `ca8e6fd5adc19e54` |
| 16 | UNUSED / 16) WHT-GRY | `beefa1ffc2affb4b` |
| 17 | UNUSED / 17) BRN-BLK | `723dc1753e6c2c78` |
| 18 | UNUSED / 18) BRN-RED | `33446d0253f8fa0e` |
| 19 | UNUSED / 19) BRN-ORG | `01d9a07b4d860693` |
| 20 | UNUSED / 20) BRN-YEL | `91245d64ecf7d577` |
| 21 | UNUSED / 21) BRN-GRN | `a7152efb5dfa51d0` |
| 22 | UNUSED / 22) BRN-BLU | `0acc3dedd050a160` |
| 23 | UNUSED / 23) BRN-VIO | `6404625acd7198aa` |
| 24 | UNUSED / 24) BRN-GRY | `a32ee9a8a209b859` |
| 25 | L FLIPPER EOS / 25) RED-BRN | `fcd9eae60bfb6f67` |
| 26 | R FLIPPER EOS / 26) RED-BLK | `7da051e845cad772` |
| 27 | SHOOTER LANE / 27) RED-ORG | `f39a08d731efa772` |
| 28 | OUTHOLE / 28) RED-YEL | `0a13067579fd89da` |
| 29 | TROUGH 1 / 29) RED-GRN | `b0a6fb9e0b988b97` |
| 30 | TROUGH 2 / 30) RED-BLU | `9713c6cd96dc3cf7` |
| 31 | TROUGH 3 / 31) RED-VIO | `db2880a7b2acf0d4` |
| 32 | UNUSED / 32) RED-GRY | `4d932e6344efd266` |
| 33 | L SLING / 33) ORG-BRN | `2ef2b0fdf5dc8c7d` |
| 34 | R SLING / 34) ORG-RED | `c71cdadd3ec60065` |
| 35 | L INLANE / 35) ORG-BLK | `b1f0e2ae96d61433` |
| 36 | L OUTLANE / 36) ORG-YEL | `d9354317c5dcdaac` |
| 37 | R INLANE / 37) ORG-GRN | `67791471ac5bd7de` |
| 38 | R OUTLANE / 38) ORG-BLU | `2d926610219e580f` |
| 39 | LOCK L OPTO / 39) ORG-VIO | `1390fb054cff64ca` |
| 40 | UNUSED / 40) ORG-GRY | `f56fd151ea5e59cb` |
| 41 | RAMP C STAND L / 41) YEL-BRN | `8bbdcc7fa732d93c` |
| 42 | RAMP C STAND C / 42) YEL-RED | `e5ec04bbb6f31051` |
| 43 | RAMP C STAND R / 43) YEL-ORG | `fd3a9cd6f316a9bf` |
| 44 | JET LANE LEFT / 44) YEL-BLK | `11ca3602b97973ff` |
| 45 | JET LANE RIGHT / 45) YEL-GRN | `a4e64b36ee89edd3` |
| 46 | JET LOCK BACK / 46) YEL-BLU | `fdf2642f01f190d6` |
| 47 | JET LOCK FRONT / 47) YEL-VIO | `8339d45f154b0c43` |
| 48 | UNUSED / 48) YEL-GRY | `fb6f6bfa86a06237` |
| 49 | STAND R TOP / 49) GRN-BRN | `ddaeb177569f2c1e` |
| 50 | STAND R BOTTOM / 50) GRN-RED | `a9be72e9269e8781` |
| 51 | DROP R / 51) GRN-ORG | `74c51e625bb0315b` |
| 52 | DROP I / 52) GRN-YEL | `0002900eb696f122` |
| 53 | DROP A / 53) GRN-BLK | `edc589f69228e30c` |
| 54 | SPINNER / 54) GRN-BLU | `fa08d899f78d12e4` |
| 55 | RAMP R / 55) GRN-VIO | `2530bf84314f2989` |
| 56 | LOCK R / 56) GRN-GRY | `338fcd57b4e05f7f` |
| 57 | LEFT SAUCER / 57) BLU-BRN | `7e25f82d4ac90cac` |
| 58 | DROP W / 58) BLU-RED | `2e5896d1daa0f54e` |
| 59 | DROP O / 59) BLU-ORG | `55a8e82319f809cc` |
| 60 | DROP H / 60) BLU-YEL | `2c99d30ec6bec941` |
| 61 | DROP S / 61) BLU-GRN | `2111014d596fea8a` |
| 62 | RAMP L STAND / 62) BLU-BLK | `6a35a5a11f063c66` |
| 63 | LEFT RAMP OPTO / 63) BLU-VIO | `e9ee872814209ec3` |
| 64 | TOWER EXIT / 64) BLU-GRY | `f52948b4a901fa1c` |
| 65 | STAND L TOP / 65) VIO-BRN | `c0193b3b858a58fd` |
| 66 | STAND L BOT / 66) VIO-RED | `590146b641bb6e89` |
| 67 | L.RAMP DOWN / 67) VIO-ORG | `00b5e0afacb784cd` |
| 68 | UNUSED / 68) VIO-YEL | `da071a8487c88dbb` |
| 69 | LANE J / 69) VIO-GRN | `d7744be026906e95` |
| 70 | LANE E / 70) VIO-BLU | `e9f8e41d44a9cb18` |
| 71 | LANE T / 71) VIO-BLK | `6c9b9c586cb1afe7` |
| 72 | UNDER L RAMP OP / 72) VIO-GRY | `4f4e910168b33afa` |
| 73 | SCOOP L OPTO / 73) GRY-BRN | `a4f4df47c75ad64f` |
| 74 | SCOOP R OPTO / 74) GRY-RED | `05044a7424cd4464` |
| 75 | HIGH ORBIT / 75) GRY-ORG | `3a1ee3912010ac65` |
| 76 | UNUSED / 76) GRY-YEL | `7288a8871aa28223` |
| 77 | UNUSED / 77) GRY-GRN | `0c7806e7785f29d9` |
| 78 | STAR R / 78) GRY-BLU | `0a564ae35bd6d516` |
| 79 | STAR L / 79) GRY-VIO | `ebe2fdf1e8c110ed` |
| 80 | STAR C / 80) GRY-BLK | `3d99446308a65ec2` |

## Solenoid Test

Each output selected with the right flipper button and fired with Start. `Fired` lists the public solenoid
addresses that went active on the fire step.

| Public | Display | Fired | Frame |
| ---: | --- | --- | --- |
| 1 | S01 - OUTHOLE / BRN-BLK J14/13.1 / VIO PWR 50V | 1 | `cfd0f11304ccca0e` |
| 2 | S02 - TROUGH / BRN-RED J14/13.2 / VIO PWR 50V | 2 | `23b550e86ca18545` |
| 3 | S03 - KNOCKER / BRN-ORG J14/13.3 / VIO PWR 50V | 3 | `7a85244668274429` |
| 4 | S04 - LEFT SLING / BRN-YEL J14/13.4 / VIO PWR 50V | 4 | `91f05b08ccd77cce` |
| 5 | S05 - RIGHT SLING / BRN-GRN J14/13.5 / VIO PWR 50V | 5 | `53fefc43cceb092c` |
| 6 | S06 - NEAR LOCK KICKER / BRN-BLU J14/13.6 / VIO PWR 50V | 6 | `0608e6e65a356001` |
| 7 | S07 - NEAR LOCK DOOR / BRN-VIO J14/13.7 / VIO PWR 50V | 7 | `fb70592f424aed32` |
| 8 | S08 - NEAR SAUCER / BRN-GRY J14/13.9 / VIO PWR 50V | 8 | `780a744aea7859c5` |
| 9 | S09 - LEFT FLIPPER / GRN-BRN J18/17.1 / VIO PWR 50V | 9, 47, 48 | `25d8cb534e196f83` |
| 10 | S10 - RIGHT FLIPPER / GRN-RED J18/17.2 / VIO PWR 50V | 10, 45, 46 | `c1ed9b7c07a502f9` |
| 11 | S11 - DROP SHOW / GRN-ORG J18/17.3 / VIO PWR 50V | 11 | `1300065a13bb1bcd` |
| 12 | S12 - NEAR RIGHT SAVE / GRN-YEL J18/17.4 / VIO PWR 50V | 12 | `0a749741047b6f0d` |
| 13 | S13 - CENTER BUMPER / GRN-BLK J18/17.5 / VIO PWR 50V | 13 | `75716f878aa413f5` |
| 14 | S14 - LEFT BUMPER / GRN-BLU J18/17.7 / VIO PWR 50V | 14 | `3cca526e0ef7c69c` |
| 15 | S15 - RIGHT BUMPER / GRN-VIO J18/17.8 / VIO PWR 50V | 15 | `6922f2909aa15a45` |
| 16 | S16 - DROP AIR / GRN-GRY J18/17.9 / VIO PWR 50V | 16 | `d05013e29964585a` |
| 17 | S17 - TOWER DIVERTOR / VIO-BRN J21/20.1 / VIO PWR 50V | 17 | `ebe5e6f231252bca` |
| 18 | S18 - UNUSED / VIO-RED J21/20.2 | 18 | `215666773fed311f` |
| 19 | S19 - LEFT RAMP / VIO-ORG J21/20.3 / VIO PWR 50V | 19 | `6eb1edd2f94616c5` |
| 20 | S20 - L RAMP FLASHER / VIO-YEL J21/20.4 / RED PWR 20V | 20 | `18b8d91c641539f2` |
| 21 | S21 - DROP SHOW FLASH / VIO-GRN J21/20.5 / RED PWR 20V | 21 | `17c7296628636bd3` |
| 22 | S22 - RAMP L STNT FLASH / VIO-BLU J21/20.6 / RED PWR 20V | 22 | `f0788ec55f9d8227` |
| 23 | S23 - R STAND FLASH / VIO-BLK J21/20.8 / RED PWR 20V | 23 | `503cdc6c36ccbd1e` |
| 24 | S24 - R RAMP FLASH / VIO-GRY J21/20.9 / RED PWR 20V | 24 | `aed58b827c943490` |
| 25 | S25 - RIGHT DROP FLASH / GRY-BRN J25/24.1 / RED PWR 20V | 25 | `9564ba70c78cbfc3` |
| 26 | S26 - RIGHT RAMP FLASH / GRY-RED J25/24.2 / RED PWR 20V | 26 | `a608e41aa3c6e35d` |
| 27 | S27 - BACK FLASHERS / GRY-ORG J25/24.3 / RED PWR 20V | 27 | `01ce0c6c6cb34466` |
| 28 | S28 - LEFT STAND FLASH / GRY-YEL J25/24.5 / RED PWR 20V | 28 | `9fc6c7cabfaacc4b` |
| 29 | S29 - BACK KICKER / GRY-GRN J25/24.6 / VIO PWR 50V | 29 | `44cd3ef5879f637f` |
| 30 | S30 - CENTER LOCK / GRY-BLU J25/24.7 / VIO PWR 50V | 30 | `f23a400f8101be5e` |
| 31 | S31 - RIGHT DIV / GRY-VIO J25/24.8 / VIO PWR 50V | 31 | `3f38e0d28a704e34` |
| 32 | S32 - RIGHT LOCK / GRY-BLK J25/24.9 / VIO PWR 50V | 32 | `d543f25dad34ee5f` |

## Lamp Test

The single-lamp walk; at each step only the listed public lamp was lit.

| Public | Display | Frame |
| ---: | --- | --- |
| 1 | 11A - COIN 1/3 / COL-SM1A J6/7.1 YEL-BRN / ROW-M1A J1/2.1 RED-BRN | `9f6451f172b52f1c` |
| 2 | 12A - COIN 2/4 / COL-SM1A J6/7.1 YEL-BRN / ROW-M2A J1/2.2 RED-BLK | `98db14ffe56cd48b` |
| 3 | 13A - START / COL-SM1A J6/7.1 YEL-BRN / ROW-M3A J1/2.3 RED-ORG | `1a06175fc4508e45` |
| 4 | 14A - BUYIN / COL-SM1A J6/7.1 YEL-BRN / ROW-M4A J1/2.5 RED-YEL | `604c10c194c74dfc` |
| 5 | 15A - EJECT LOCK / COL-SM1A J6/7.1 YEL-BRN / ROW-M5A J1/2.6 RED-GRN | `74e946cb011e1497` |
| 6 | 16A - LEFT OUTLANE / COL-SM1A J6/7.1 YEL-BRN / ROW-M6A J1/2.7 RED-BLU | `8c3430a0bd99bcf6` |
| 7 | 17A - LEFT SPECIAL / COL-SM1A J6/7.1 YEL-BRN / ROW-M7A J1/2.8 RED-VIO | `91e6cc07deefea67` |
| 8 | 18A - LEFT GI 1 / COL-SM1A J6/7.1 YEL-BRN / ROW-M8A J1/2.9 RED-GRY | `98204af05e628843` |
| 9 | 21A - NIGHT VISION / COL-SM2A J6/7.2 YEL-RED / ROW-M1A J1/2.1 RED-BRN | `5c352fdc3ee7e106` |
| 10 | 22A - SAUCER GI / COL-SM2A J6/7.2 YEL-RED / ROW-M2A J1/2.2 RED-BLK | `3db4070c3d8d0669` |
| 11 | 23A - R LANE GI 1 & 2 / COL-SM2A J6/7.2 YEL-RED / ROW-M3A J1/2.3 RED-ORG | `5d8620bc97d2d7aa` |
| 12 | 24A - R SLING GI 1 & 2 / COL-SM2A J6/7.2 YEL-RED / ROW-M4A J1/2.5 RED-YEL | `7aa8873bccddf384` |
| 13 | 25A - BONUS X2 / COL-SM2A J6/7.2 YEL-RED / ROW-M5A J1/2.6 RED-GRN | `54602fffddaad609` |
| 14 | 26A - BONUS X3 / COL-SM2A J6/7.2 YEL-RED / ROW-M6A J1/2.7 RED-BLU | `52b291f3bfc5f3d3` |
| 15 | 27A - BONUS X5 / COL-SM2A J6/7.2 YEL-RED / ROW-M7A J1/2.8 RED-VIO | `48e8b242119c477c` |
| 16 | 28A - FLY AGAIN / COL-SM2A J6/7.2 YEL-RED / ROW-M8A J1/2.9 RED-GRY | `514ce6297faba68b` |
| 17 | 31A - RANK ACE / COL-SM3A J6/7.3 YEL-ORG / ROW-M1A J1/2.1 RED-BRN | `90bfd74b8744b706` |
| 18 | 32A - RANK COLONEL / COL-SM3A J6/7.3 YEL-ORG / ROW-M2A J1/2.2 RED-BLK | `d8661096a0ab6c48` |
| 19 | 33A - RANK MAJOR / COL-SM3A J6/7.3 YEL-ORG / ROW-M3A J1/2.3 RED-ORG | `7db054abd9f68a19` |
| 20 | 34A - RANK CAPTAIN / COL-SM3A J6/7.3 YEL-ORG / ROW-M4A J1/2.5 RED-YEL | `f963109a9a201361` |
| 21 | 35A - RANK LIEUTENANT / COL-SM3A J6/7.3 YEL-ORG / ROW-M5A J1/2.6 RED-GRN | `5ac5b8aa0bf3e7a7` |
| 22 | 36A - RANK SERGEANT / COL-SM3A J6/7.3 YEL-ORG / ROW-M6A J1/2.7 RED-BLU | `e6a4f0ffc6c400db` |
| 23 | 37A - L LANE GI 1 & 2 / COL-SM3A J6/7.3 YEL-ORG / ROW-M7A J1/2.8 RED-VIO | `4162becf795fe18e` |
| 24 | 38A - L SLING GI 1 & 2 / COL-SM3A J6/7.3 YEL-ORG / ROW-M8A J1/2.9 RED-GRY | `be44dd2d98389d30` |
| 25 | 41A - JET LANE GI 1 / COL-SM4A J6/7.4 YEL-BLK / ROW-M1A J1/2.1 RED-BRN | `bb62a448b8ec91a5` |
| 26 | 42A - JET LANE GI 2 / COL-SM4A J6/7.4 YEL-BLK / ROW-M2A J1/2.2 RED-BLK | `50fb134be2fd92c9` |
| 27 | 43A - JET LANE GI 3 / COL-SM4A J6/7.4 YEL-BLK / ROW-M3A J1/2.3 RED-ORG | `cba17e009a84ab08` |
| 28 | 44A - JET LANE GI 4 / COL-SM4A J6/7.4 YEL-BLK / ROW-M4A J1/2.5 RED-YEL | `bec43b2346e64451` |
| 29 | 45A - TOWER GI 1 & 2 / COL-SM4A J6/7.4 YEL-BLK / ROW-M5A J1/2.6 RED-GRN | `a11685190496ab9d` |
| 30 | 46A - LEFT GI 9 / COL-SM4A J6/7.4 YEL-BLK / ROW-M6A J1/2.7 RED-BLU | `d6211c93a67e64f6` |
| 31 | 47A - TOWER TOP / COL-SM4A J6/7.4 YEL-BLK / ROW-M7A J1/2.8 RED-VIO | `c305a8b594cdad76` |
| 32 | 48A - LEFT GI 10 / COL-SM4A J6/7.4 YEL-BLK / ROW-M8A J1/2.9 RED-GRY | `7fe6cde266ae2e86` |
| 33 | 51A - LEFT SAUCER LOCK / COL-SM5A J6/7.5 YEL-GRN / ROW-M1A J1/2.1 RED-BRN | `c0e65d249c54d6f2` |
| 34 | 52A - EXTRA BALL / COL-SM5A J6/7.5 YEL-GRN / ROW-M2A J1/2.2 RED-BLK | `c46d7b09506f6901` |
| 35 | 53A - LEFT GI 2 & 3 / COL-SM5A J6/7.5 YEL-GRN / ROW-M3A J1/2.3 RED-ORG | `e7453e01c6458e37` |
| 36 | 54A - DROP S / COL-SM5A J6/7.5 YEL-GRN / ROW-M4A J1/2.5 RED-YEL | `d9e9cba603e013b2` |
| 37 | 55A - DROP H / COL-SM5A J6/7.5 YEL-GRN / ROW-M5A J1/2.6 RED-GRN | `af3b56deac88d71b` |
| 38 | 56A - DROP O / COL-SM5A J6/7.5 YEL-GRN / ROW-M6A J1/2.7 RED-BLU | `eb93b04edc9caac4` |
| 39 | 57A - DROP W / COL-SM5A J6/7.5 YEL-GRN / ROW-M7A J1/2.8 RED-VIO | `1688c935ac53f8ce` |
| 40 | 58A - DROP SHOW STUNT / COL-SM5A J6/7.5 YEL-GRN / ROW-M8A J1/2.9 RED-GRY | `e51503f62b7dc4d4` |
| 41 | 61A - TOWER FLYBY / COL-SM6A J6/7.7 YEL-BLU / ROW-M1A J1/2.1 RED-BRN | `c9af5b287249e9b2` |
| 42 | 62A - BACK LOCK / COL-SM6A J6/7.7 YEL-BLU / ROW-M2A J1/2.2 RED-BLK | `b4995ca153226924` |
| 43 | 63A - L RAMP STANDUP / COL-SM6A J6/7.7 YEL-BLU / ROW-M3A J1/2.3 RED-ORG | `a34d97e10ba9b412` |
| 44 | 64A - LEFT GI 4 / COL-SM6A J6/7.7 YEL-BLU / ROW-M4A J1/2.5 RED-YEL | `2e8cc5736ced7dc4` |
| 45 | 65A - LEFT GI 5 / COL-SM6A J6/7.7 YEL-BLU / ROW-M5A J1/2.6 RED-GRN | `5521cb0b1ba18e7d` |
| 46 | 66A - LEFT GI 6 & 7 / COL-SM6A J6/7.7 YEL-BLU / ROW-M6A J1/2.7 RED-BLU | `ab153e9d89888259` |
| 47 | 67A - LEFT GI 8 / COL-SM6A J6/7.7 YEL-BLU / ROW-M7A J1/2.8 RED-VIO | `34d9f6d25b224b8f` |
| 48 | 68A - LEFT RAMP STUNT / COL-SM6A J6/7.7 YEL-BLU / ROW-M8A J1/2.9 RED-GRY | `0aa0681679f55343` |
| 49 | 71A - ANGEL 6 / COL-SM7A J6/7.8 YEL-VIO / ROW-M1A J1/2.1 RED-BRN | `91aa225fff7ad17c` |
| 50 | 72A - ANGEL 4 / COL-SM7A J6/7.8 YEL-VIO / ROW-M2A J1/2.2 RED-BLK | `9d10aabb5c3e27fa` |
| 51 | 73A - ANGEL 5 / COL-SM7A J6/7.8 YEL-VIO / ROW-M3A J1/2.3 RED-ORG | `9260fd4c6b1c6390` |
| 52 | 74A - ANGEL 1 / COL-SM7A J6/7.8 YEL-VIO / ROW-M4A J1/2.5 RED-YEL | `7e5ec6be9e185138` |
| 53 | 75A - ANGEL 2 / COL-SM7A J6/7.8 YEL-VIO / ROW-M5A J1/2.6 RED-GRN | `3cb67aabfacabaac` |
| 54 | 76A - ANGEL 3 / COL-SM7A J6/7.8 YEL-VIO / ROW-M6A J1/2.7 RED-BLU | `3e38d775a25b873e` |
| 55 | 77A - CENTER GI 3 / COL-SM7A J6/7.8 YEL-VIO / ROW-M7A J1/2.8 RED-VIO | `82966b77a15e9f60` |
| 56 | 78A - CENTER GI 4 / COL-SM7A J6/7.8 YEL-VIO / ROW-M8A J1/2.9 RED-GRY | `f88bb9c1a79dc94c` |
| 57 | 81A - ENGLAND / COL-SM8A J6/7.9 YEL-GRY / ROW-M1A J1/2.1 RED-BRN | `cf190d3f3c91964b` |
| 58 | 82A - SPAIN / COL-SM8A J6/7.9 YEL-GRY / ROW-M2A J1/2.2 RED-BLK | `0f0499679e6bf6dd` |
| 59 | 83A - GERMANY / COL-SM8A J6/7.9 YEL-GRY / ROW-M3A J1/2.3 RED-ORG | `4c38f0428419f89f` |
| 60 | 84A - ITALY / COL-SM8A J6/7.9 YEL-GRY / ROW-M4A J1/2.5 RED-YEL | `534810cb23e02dbc` |
| 61 | 85A - FRANCE / COL-SM8A J6/7.9 YEL-GRY / ROW-M5A J1/2.6 RED-GRN | `419dc4d5b67a399f` |
| 62 | 86A - USA / COL-SM8A J6/7.9 YEL-GRY / ROW-M6A J1/2.7 RED-BLU | `739c6beb7057d15a` |
| 63 | 87A - COPILOT / COL-SM8A J6/7.9 YEL-GRY / ROW-M7A J1/2.8 RED-VIO | `ccad147d39f77e5b` |
| 64 | 88A - REFUEL / COL-SM8A J6/7.9 YEL-GRY / ROW-M8A J1/2.9 RED-GRY | `55752223d2c3107c` |
| 65 | 11B - TARGETTING / COL-SM1B J9/10.1 BLU-BRN / ROW-M1B J4/5.1 ORG-BRN | `f6c0b346c053fcec` |
| 66 | 12B - ENGINE UPGRADE / COL-SM1B J9/10.1 BLU-BRN / ROW-M2B J4/5.2 ORG-RED | `2a46e58380199e58` |
| 67 | 13B - R STANDUP STUNT / COL-SM1B J9/10.1 BLU-BRN / ROW-M3B J4/5.4 ORG-BLK | `118715ab98686eeb` |
| 68 | 14B - R STANDUP TOP / COL-SM1B J9/10.1 BLU-BRN / ROW-M4B J4/5.5 ORG-YEL | `550e7f40b0f44e4e` |
| 69 | 15B - R STANDUP BOTTOM / COL-SM1B J9/10.1 BLU-BRN / ROW-M5B J4/5.6 ORG-GRN | `08d25116811a3dbf` |
| 70 | 16B - RIGHT GI 1 / COL-SM1B J9/10.1 BLU-BRN / ROW-M6B J4/5.7 ORG-BLU | `b2eff0918686444c` |
| 71 | 17B - RIGHT SPECIAL / COL-SM1B J9/10.1 BLU-BRN / ROW-M7B J4/5.8 ORG-VIO | `65e724ba9ac2849a` |
| 72 | 18B - RIGHT OUTLANE / COL-SM1B J9/10.1 BLU-BRN / ROW-M8B J4/5.9 ORG-GRY | `c58a1739fc08af33` |
| 73 | 21B - R RAMP STUNT / COL-SM2B J9/10.2 BLU-RED / ROW-M1B J4/5.1 ORG-BRN | `6390247b7aa6f791` |
| 74 | 22B - R RAMP JET LT / COL-SM2B J9/10.2 BLU-RED / ROW-M2B J4/5.2 ORG-RED | `59e0f18be9b660c0` |
| 75 | 23B - R RAMP JET RT / COL-SM2B J9/10.2 BLU-RED / ROW-M3B J4/5.4 ORG-BLK | `31caa255edcf8b06` |
| 76 | 24B - R RAMP JET TOP / COL-SM2B J9/10.2 BLU-RED / ROW-M4B J4/5.5 ORG-YEL | `8159ef061f21f10d` |
| 77 | 25B - RIGHT GI 2 / COL-SM2B J9/10.2 BLU-RED / ROW-M5B J4/5.6 ORG-GRN | `ca701eca08a2207a` |
| 78 | 26B - RIGHT GI 3 / COL-SM2B J9/10.2 BLU-RED / ROW-M6B J4/5.7 ORG-BLU | `5602ef4a81150dcb` |
| 79 | 27B - RIGHT GI 4 / COL-SM2B J9/10.2 BLU-RED / ROW-M7B J4/5.8 ORG-VIO | `90c93b9e55a8fb47` |
| 80 | 28B - RIGHT GI 5 / COL-SM2B J9/10.2 BLU-RED / ROW-M8B J4/5.9 ORG-GRY | `c0be5b591a2c1e5b` |
| 81 | 31B - DROP AIR STUNT / COL-SM3B J9/10.3 BLU-ORG / ROW-M1B J4/5.1 ORG-BRN | `7059a40f890d32aa` |
| 82 | 32B - DROP A / COL-SM3B J9/10.3 BLU-ORG / ROW-M2B J4/5.2 ORG-RED | `14c03bbeea394cc0` |
| 83 | 33B - DROP I / COL-SM3B J9/10.3 BLU-ORG / ROW-M3B J4/5.4 ORG-BLK | `dd2423ad7c6d9718` |
| 84 | 34B - DROP R / COL-SM3B J9/10.3 BLU-ORG / ROW-M4B J4/5.5 ORG-YEL | `d5b7dc7f0ceac9a6` |
| 85 | 35B - RIGHT GI 6 / COL-SM3B J9/10.3 BLU-ORG / ROW-M5B J4/5.6 ORG-GRN | `82dd757051c729c0` |
| 86 | 36B - RIGHT GI 7 / COL-SM3B J9/10.3 BLU-ORG / ROW-M6B J4/5.7 ORG-BLU | `1360eff2302b2b72` |
| 87 | 37B - RIGHT GI 8 & 9 / COL-SM3B J9/10.3 BLU-ORG / ROW-M7B J4/5.8 ORG-VIO | `e50db87b6ab2f448` |
| 88 | 38B - BACKBOX 31 / COL-SM3B J9/10.3 BLU-ORG / ROW-M8B J4/5.9 ORG-GRY | `8d529acefaacddfb` |
| 89 | 41B - BUMPER R / COL-SM4B J9/10.4 BLU-YEL / ROW-M1B J4/5.1 ORG-BRN | `8bb72199e18208fc` |
| 90 | 42B - BUMPER C / COL-SM4B J9/10.4 BLU-YEL / ROW-M2B J4/5.2 ORG-RED | `fd485fbed8f7cb2d` |
| 91 | 43B - BUMPER L / COL-SM4B J9/10.4 BLU-YEL / ROW-M3B J4/5.4 ORG-BLK | `958055c65798aa44` |
| 92 | 44B - CENTER GI 1 / COL-SM4B J9/10.4 BLU-YEL / ROW-M4B J4/5.5 ORG-YEL | `d08d805a36c37d13` |
| 93 | 45B - CENTER GI 2 / COL-SM4B J9/10.4 BLU-YEL / ROW-M5B J4/5.6 ORG-GRN | `2132d8c51ee6c24b` |
| 94 | 46B - L STANDUP STUNT / COL-SM4B J9/10.4 BLU-YEL / ROW-M6B J4/5.7 ORG-BLU | `f43be4acafe2c04d` |
| 95 | 47B - L STANDUP TOP / COL-SM4B J9/10.4 BLU-YEL / ROW-M7B J4/5.8 ORG-VIO | `b1f7f00afd29a200` |
| 96 | 48B - L STANDUP BOTTOM / COL-SM4B J9/10.4 BLU-YEL / ROW-M8B J4/5.9 ORG-GRY | `0e4d30ee311de941` |
| 97 | 51B - MACH 1 / COL-SM5B J9/10.5 BLU-GRN / ROW-M1B J4/5.1 ORG-BRN | `27f4d662f071aef1` |
| 98 | 52B - MACH 2 / COL-SM5B J9/10.5 BLU-GRN / ROW-M2B J4/5.2 ORG-RED | `4b7684f2715558d9` |
| 99 | 53B - MACH 3 / COL-SM5B J9/10.5 BLU-GRN / ROW-M3B J4/5.4 ORG-BLK | `a54bb8e072eb57f0` |
| 100 | 54B - RIGHT GI 10 / COL-SM5B J9/10.5 BLU-GRN / ROW-M4B J4/5.5 ORG-YEL | `972eeb9df0c7b37f` |
| 101 | 55B - LANE J / COL-SM5B J9/10.5 BLU-GRN / ROW-M5B J4/5.6 ORG-GRN | `a1eba1956b76a7d0` |
| 102 | 56B - LANE E / COL-SM5B J9/10.5 BLU-GRN / ROW-M6B J4/5.7 ORG-BLU | `998e5c7931d8889c` |
| 103 | 57B - LANE T / COL-SM5B J9/10.5 BLU-GRN / ROW-M7B J4/5.8 ORG-VIO | `c698d64f39242298` |
| 104 | 58B - SPINNER GI 1 & 2 / COL-SM5B J9/10.5 BLU-GRN / ROW-M8B J4/5.9 ORG-GRY | `3f2b331dd2eb3bf8` |
| 105 | 61B - BACKBOX 21 / COL-SM6B J9/10.6 BLU-BLK / ROW-M1B J4/5.1 ORG-BRN | `2cfe2e87287eb026` |
| 106 | 62B - BACKBOX 22 / COL-SM6B J9/10.6 BLU-BLK / ROW-M2B J4/5.2 ORG-RED | `e69d331fe9027cb7` |
| 107 | 63B - BACKBOX 23 / COL-SM6B J9/10.6 BLU-BLK / ROW-M3B J4/5.4 ORG-BLK | `7e5ba2a6a3fc16fa` |
| 108 | 64B - BACKBOX 24 / COL-SM6B J9/10.6 BLU-BLK / ROW-M4B J4/5.5 ORG-YEL | `2f5281fc42fce5ba` |
| 109 | 65B - BACKBOX 25 & 26 / COL-SM6B J9/10.6 BLU-BLK / ROW-M5B J4/5.6 ORG-GRN | `c7b6381f9d3da65f` |
| 110 | 66B - BACKBOX 27 & 28 / COL-SM6B J9/10.6 BLU-BLK / ROW-M6B J4/5.7 ORG-BLU | `341723bd4b074e3e` |
| 111 | 67B - BACKBOX 29 / COL-SM6B J9/10.6 BLU-BLK / ROW-M7B J4/5.8 ORG-VIO | `1f521328aedead3e` |
| 112 | 68B - BACKBOX 30 / COL-SM6B J9/10.6 BLU-BLK / ROW-M8B J4/5.9 ORG-GRY | `b89c4a911a9af38a` |
| 113 | 71B - BACKBOX 11 / COL-SM7B J9/10.8 BLU-VIO / ROW-M1B J4/5.1 ORG-BRN | `f05f42be1b629c00` |
| 114 | 72B - BACKBOX 12 / COL-SM7B J9/10.8 BLU-VIO / ROW-M2B J4/5.2 ORG-RED | `8b3f0280e3ebce63` |
| 115 | 73B - BACKBOX 13 & 14 / COL-SM7B J9/10.8 BLU-VIO / ROW-M3B J4/5.4 ORG-BLK | `436db56c25946e67` |
| 116 | 74B - BACKBOX 15 & 16 / COL-SM7B J9/10.8 BLU-VIO / ROW-M4B J4/5.5 ORG-YEL | `415434f1fcd556ed` |
| 117 | 75B - BACKBOX 17 / COL-SM7B J9/10.8 BLU-VIO / ROW-M5B J4/5.6 ORG-GRN | `4a4276731e99a26d` |
| 118 | 76B - BACKBOX 18 / COL-SM7B J9/10.8 BLU-VIO / ROW-M6B J4/5.7 ORG-BLU | `c7f3aa0a9cbf5b4c` |
| 119 | 77B - BACKBOX 19 / COL-SM7B J9/10.8 BLU-VIO / ROW-M7B J4/5.8 ORG-VIO | `142ff676a3485943` |
| 120 | 78B - BACKBOX 20 / COL-SM7B J9/10.8 BLU-VIO / ROW-M8B J4/5.9 ORG-GRY | `6c60f0dab6cc675f` |
| 121 | 81B - BACKBOX 1 & 2 / COL-SM8B J9/10.9 BLU-GRY / ROW-M1B J4/5.1 ORG-BRN | `6119ca9eae7a4e5e` |
| 122 | 82B - BACKBOX 3 & 4 / COL-SM8B J9/10.9 BLU-GRY / ROW-M2B J4/5.2 ORG-RED | `305ec8196ca80e35` |
| 123 | 83B - BACKBOX 5 / COL-SM8B J9/10.9 BLU-GRY / ROW-M3B J4/5.4 ORG-BLK | `526507c32810c064` |
| 124 | 84B - BACKBOX 6 / COL-SM8B J9/10.9 BLU-GRY / ROW-M4B J4/5.5 ORG-YEL | `3525a63737297308` |
| 125 | 85B - BACKBOX 7 / COL-SM8B J9/10.9 BLU-GRY / ROW-M5B J4/5.6 ORG-GRN | `976f5c64d240966d` |
| 126 | 86B - BACKBOX 8 / COL-SM8B J9/10.9 BLU-GRY / ROW-M6B J4/5.7 ORG-BLU | `8e4c5d857d75b05d` |
| 127 | 87B - BACKBOX 9 / COL-SM8B J9/10.9 BLU-GRY / ROW-M7B J4/5.8 ORG-VIO | `cf0aa7354e53ec34` |
| 128 | 88B - BACKBOX 10 / COL-SM8B J9/10.9 BLU-GRY / ROW-M8B J4/5.9 ORG-GRY | `bdad48f4ee6a5261` |

## Game: gameplay

One ball past every switch once, with a full trough, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 20-28, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| boot into attract with three balls in the trough |  | - |  |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) | REPLAY / AT / 50,000,000 | - | `18d3cd7f000b6eea` |
| Start with a credit and a full trough |  | 2, 11, 16 |  |
| the served ball leaves the trough (31 clears) | INJECTOR / KICKS IN LANES WITH / FLIPPERS | - | `ce9e08e74a674dce` |
| the ball reaches the shooter lane (27) | 4 MIL / LOCK / 1 MIL | - | `039150f38cdfb2f0` |
| the ball leaves the shooter lane | 4 MIL / LOCK / 1 MIL | - | `039150f38cdfb2f0` |
| top lane J (69) | USA / TIME ALLOWED | - | `65ad3ac263f74f5c` |
| hold the left flipper button bit (84) |  | 9, 47, 48 |  |
| release the left flipper button bit | USA / 75 SECONDS | - | `d8f6550cb46c27b3` |
| hold the right flipper button bit (82) |  | 10, 45, 46 |  |
| release the right flipper button bit | 110,000 / PLAYER 1 / BALL 1 | - | `5a0cfe49104d46f6` |
| left star bumper (79) | 310,000 / PLAYER 1 / BALL 1 | 14 | `7ecd1458bb61df46` |
| right star bumper (78) | 510,000 / PLAYER 1 / BALL 1 | 15 | `93b54855cdd1d3f8` |
| center star bumper (80) | 710,000 / PLAYER 1 / BALL 1 | 13 | `c20ff5cd8831469c` |
| left slingshot (33) | HIT / LEFT / RAMP | 4 | `631fc13b327c9ae2` |
| right slingshot (34) | BUZZ / THE / TOWER | 5 | `65306032e22cff5d` |
| drop S (61) down | four flags, S on the first | - | `2341e5e1ff820329` |
| drop H (60) down | four flags, S and H on the first two | - | `efacdc12c65d8937` |
| drop O (59) down | four flags, S, H and O on the first three | - | `0dac6ad4bb145d0b` |
| drop W (58) down: the SHOW bank is complete | 1,075,020 / PLAYER 1 / BALL 1 | 11 | `b8393e54b7f404d2` |
| 61 back up |  | - |  |
| 60 back up |  | - |  |
| 59 back up |  | - |  |
| 58 back up |  | 11 |  |
| drop A (53) down | three flags, A on the first | - | `473796c1475529bf` |
| drop I (52) down | three flags, A and I on the first two | - | `2a11598225fe5742` |
| drop R (51) down: the AIR bank is complete | QUALIFIED / RIGHT SAUCER LOCK | 16, 19 | `3dcea26647538cf4` |
| 53 back up |  | - |  |
| 52 back up | AIR / QUALIFIED / RIGHT SAUCER LOCK | - | `d67d1ec88000cd97` |
| 51 back up | 1,330,020 / PLAYER 1 / BALL 1 | - | `cdeb87cb4e2042e1` |
| high orbit (75) | 2,000,000 under a control tower | - | `4b533ca04f57cde1` |
| tower exit (64) | LVL 1 LTN | - | `633bb329a739a608` |
| ball under the left ramp (72) | SCORE THE / BARREL ROLL | 31 | `e98529a3b45b18a7` |
| ball under the left ramp a second time (72) | 8,555,020 / PLAYER 1 / BALL 1 | - | `344f658af72d4f3e` |
| left ramp opto (63) | 9,555,020 / PLAYER 1 / BALL 1 | 17 | `6790cdcb86b364ed` |
| tower exit (64) after the left ramp | 9,555,020 / PLAYER 1 / BALL 1 | - | `5191055d20eb2534` |
| spinner (54) | JET SPEED / 97 KPH | - | `295c7046bf2eb153` |
| right ramp (55) | SCORE THE / BARREL ROLL | - | `f2f6a72ea04c52f8` |
| ball in the left saucer (57) | 11,200,030 / MOVE IT!! / AIRSHOW BONUS / 350,000 | 8 | `39d880456ee3a732` |
| the ball leaves the left saucer |  | - |  |
| ball in the right saucer lock (56) | EJECT COPILOT? / NO / YES | 19 | `ca66391ea6efbf7e` |
| the ball leaves the right saucer lock | FRANCE / TIME ALLOWED | 2 | `932f6b517c17a781` |
| jet lane left opto (44) | 12,320,030 / PLAYER 1 / BALL 1 | 2 | `96e636ed97768ca0` |
| jet lane right opto (45) | RACE TO MACH 1 | 2 | `acd5bb58c3607580` |
| ball at the back of the jet lock (46) |  | - |  |
| ball at the front of the jet lock (47) | 13,570,030 / PLAYER 1 / BALL 1 | 2 | `cd7b06876a4f13c6` |
| the front of the jet lock clears |  | 2 |  |
| the back of the jet lock clears |  | 2, 19 |  |
| left scoop opto (73) | 14,020,030 / PLAYER 1 / BALL 1 | 2 | `c096c7919ad9a0d9` |
| right scoop opto (74) |  | 2 |  |
| left outlane (36) |  | 7 |  |
| the ball clears the left outlane |  | 2 |  |
| ball in the lower left lock (39) | 16,525,040 / PLAYER 1 / BALL 1 | 2, 6, 7 | `c9854c289a55a042` |
| the ball leaves the lower left lock |  | 6, 7 |  |
| right outlane (38) |  | - |  |
| the ball reaches the outhole (28) | 16,580,050 / PLAYER 1 / BALL 1 | 1 | `8bd580233912cf8d` |
| the outhole clears |  | - |  |
| the ball is back in the trough (31) |  | - |  |
| tilt bob, first touch |  | - |  |
| tilt bob, second touch |  | - |  |
| tilt bob, third touch | TILT! | - | `01b23cb733f05c17` |
| slam tilt (9) | CAPCOM | - | `c363aa6fb2fa6737` |

## Game: locks

Both outlane features, both saucer locks and the jet lock with three balls, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 20-28, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| boot into attract with three balls in the trough |  | - |  |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) | REPLAY / AT / 50,000,000 | - | `531dcd7f7c27179c` |
| Start with a credit and a full trough |  | 2, 11, 16 |  |
| ball 1 leaves the trough (31 clears) |  | - |  |
| ball 1 reaches the shooter lane (27) |  | - |  |
| ball 1 leaves the shooter lane |  | - |  |
| right flipper button during the plunger shot |  | 10, 29, 45, 46 |  |
| right flipper button again |  | 10, 45, 46 |  |
| top lane J (69) | USA / TIME ALLOWED | - | `7e108bf93fba3918` |
| control: right flipper button after the jet lane | USA / 74 SECONDS | 10, 45, 46 | `a15fc38738b0da13` |
| right ramp (55) | FOR REFUELING JET / 1 MIL / 1 MIL | - | `7cd704b37cd45fbc` |
| left flipper button right after the right ramp | 190,010 / PLAYER 1 / BALL 1 | 9, 29, 47, 48 | `859ccfbaee029730` |
| upper right standup (49) | 250,010 / PLAYER 1 / BALL 1 | - | `c189fb4efec4d4b3` |
| lower right standup (50) | R STANDUPS / QUALIFIED / RIGHT OUTLANE SAVE | 12 | `366001f7305dce48` |
| right inlane (37) | 340,020 / PLAYER 1 / BALL 1 | - | `46d95d06451e8687` |
| right outlane (38) after both right standups | 395,030 / PLAYER 1 / BALL 1 | - | `005b3d6da8c43d84` |
| upper left standup (65) | 455,030 / PLAYER 1 / BALL 1 | - | `1a2831c1549d2dc1` |
| lower left standup (66) | L STANDUPS / QUALIFIED / LEFT OUTLANE LOCK | - | `f2a04f08bee496f9` |
| left outlane (36) after both left standups | 570,040 / PLAYER 1 / BALL 1 | 7 | `fc6b673b1484b36d` |
| the ball clears the left outlane |  | - |  |
| the ball rests at the left lock opto (39) | HIT / LEFT / RAMP | 6, 7 | `37331496bc4fa5e0` |
| the ball leaves the left lock opto |  | - |  |
| the ball comes back up the left outlane (36) | 625,050 / PLAYER 1 / BALL 1 | 7 | `94980e07613752b4` |
| left ramp standup (62) | 250,000 | - | `ec3858d57eb52b83` |
| center standup L (41) |  | - |  |
| center standup C (42) |  | - |  |
| center standup R (43) |  | - |  |
| AIR bank: 53 down | three flags, A on the first | - | `8e5bdb4fbfe14446` |
| AIR bank: 52 down | three flags, A and I on the first two | - | `c79f0c59530554e8` |
| AIR bank: 51 down |  | 16, 19 |  |
| AIR bank: 53 back up |  | - |  |
| AIR bank: 52 back up | AIR / QUALIFIED / RIGHT SAUCER LOCK | - | `8aa42662d0ff5207` |
| AIR bank: 51 back up | 4,505,050 / PLAYER 1 / BALL 1 | - | `09f1700c5e1aefd9` |
| ball 1 locked in the right saucer (56) | 4,625,050 / BUSTER!! / AIRSHOW BONUS / 550,000 | 2 | `e3bf2f979f6614a9` |
| ball 2 leaves the trough (30 clears) |  | - |  |
| ball 2 reaches the shooter lane (27) |  | - |  |
| ball 2 leaves the shooter lane |  | - |  |
| top lane E (70) | 4,735,050 / MOVE IT!! / AIRSHOW BONUS / 300,000 | - | `4c8dbeaee38e8aed` |
| SHOW bank: 61 down | four flags, S on the first | - | `469f1ae16c48e430` |
| SHOW bank: 60 down | four flags, S and H on the first two | - | `dc02e635194f9fbb` |
| SHOW bank: 59 down | four flags, S, H and O on the first three | - | `777da32ded9eb3c0` |
| SHOW bank: 58 down | NIGHT / FLYING / ALL SHOTS / 500,000 | 11, 16 | `9fbd73cdf99c7222` |
| SHOW bank: 61 back up |  | - |  |
| SHOW bank: 60 back up |  | - |  |
| SHOW bank: 59 back up |  | - |  |
| SHOW bank: 58 back up |  | 11 |  |
| ball 2 locked in the left saucer (57) | 7,075,050 / BUSTER!! / AIRSHOW BONUS / 950,000 | 8 | `29e41d1605a5a4e4` |
| ball 3 leaves the trough (29 clears) |  | - |  |
| ball 3 reaches the shooter lane (27) |  | - |  |
| ball 3 leaves the shooter lane |  | - |  |
| ball 3 passes the back of the jet lock (46) | 7,325,050 / AIRSHOW BONUS / 850,000 | - | `2c6db37e6df46d5d` |
| ball 3 rests at the front of the jet lock (47): three locked balls | FRANCE / TIME ALLOWED | 19 | `79a45f75275a78f9` |
| the left saucer clears |  | - |  |
| the right saucer clears |  | - |  |
| the jet lock clears | 7,325,050 / PLAYER 1 / BALL 1 | 12, 17, 19, 31 | `ccb214cc50c123af` |
| ball under the left ramp (72) | 7,550,050 / PLAYER 1 / BALL 1 | 12 | `1a659da58d6addd9` |
| left center ramp opto (73) | 8,000,050 / PLAYER 1 / BALL 1 | - | `2779e59024737aff` |
| right center ramp opto (74) |  | - |  |
| left loop opto (44) |  | - |  |
| right loop opto (45) | REFUELING JET / AIRSHOW / EXTENDED 17 SECS | - | `87e57b678b93c818` |
| ball 1 drains to the outhole (28) | 12,450,050 / PLAYER 1 / BALL 1 | 1 | `b6ee7ace0dcce968` |
| the outhole clears |  | - |  |
| ball 1 is back in the trough (29) | TOTAL SCORE / 13,250,050 | - | `e60dbd3bec58bce8` |
| ball 2 drains to the outhole (28) |  | 1, 2, 11, 16 |  |
| the outhole clears |  | - |  |
| ball 2 is back in the trough (30) | INJECTOR / KICKS IN LANES WITH / FLIPPERS | - | `130b542f9a5c80ea` |
| ball 3 drains to the outhole (28) | 1 MIL / LOCK / 4 MIL | 1 | `803aae2f6d85507e` |
| the outhole clears |  | - |  |
| ball 3 is back in the trough (31) |  | - |  |
| end-of-ball bonus and the next serve | 13,250,050 / PLAYER 1 / BALL 2 | 2, 11, 16 | `45eec562a702cd51` |

## Game: injector

Flipper presses while the plunged ball is on its way, and a second ball into the occupied jet lock, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the
flashers 20-28, which the ROM's light shows pulse on a clock of their own; a dash means none.

| Step | Display | Fired | Frame |
| --- | --- | --- | --- |
| boot into attract with three balls in the trough |  | - |  |
| coin chute 1 (first coin) |  | - |  |
| coin chute 1 (second coin) | REPLAY / AT / 50,000,000 | - | `2ceac4f99e15f449` |
| Start with a credit and a full trough | INJECTOR / KICKS IN LANES WITH / FLIPPERS | 2, 11, 16 | `32503bf466ee5d8f` |
| ball 1 leaves the trough (31 clears) |  | - |  |
| ball 1 reaches the shooter lane (27) | 4 MIL / LOCK / 1 MIL | - | `111aa4a834defbe6` |
| ball 1 leaves the shooter lane |  | - |  |
| left flipper button 1 during ball 1's plunger shot |  | 9, 29, 47, 48 |  |
| right flipper button 2 during ball 1's plunger shot |  | 10, 45, 46 |  |
| left flipper button 3 during ball 1's plunger shot |  | 9, 47, 48 |  |
| right flipper button 4 during ball 1's plunger shot |  | 10, 45, 46 |  |
| left flipper button 5 during ball 1's plunger shot |  | 9, 47, 48 |  |
| right flipper button 6 during ball 1's plunger shot |  | 10, 45, 46 |  |
| ball 1 passes the back of the jet lock (46) | INJECTOR / KICKS IN LANES WITH / FLIPPERS | - | `09487f7c09c027ec` |
| ball 1 rests at the front of the jet lock (47) |  | 2 |  |
| ball 2 leaves the trough (30 clears) |  | - |  |
| ball 2 reaches the shooter lane (27) | MAYHEM / DOG / FIGHT between two lanes marked MIL | - | `3cf12b75f927fb85` |
| ball 2 leaves the shooter lane |  | - |  |
| left flipper button 1 during ball 2's plunger shot |  | 9, 29, 47, 48 |  |
| right flipper button 2 during ball 2's plunger shot |  | 10, 45, 46 |  |
| left flipper button 3 during ball 2's plunger shot | 4 MIL / MAYHEM / DOG / FIGHT / 1 MIL | 9, 47, 48 | `80262e27a7959123` |
| right flipper button 4 during ball 2's plunger shot |  | 10, 45, 46 |  |
| ball 2 rests behind ball 1 (46) |  | 30 |  |
| the released ball leaves the front of the lock (47) |  | 30 |  |
| the back of the lock clears (46) | a gun sight over an aircraft / SIMULATION | - | `7fd3098fadc39c8d` |
| right ramp (55) |  | - |  |
| left flipper button 1 after the right ramp |  | 9, 47, 48 |  |
| right flipper button 2 after the right ramp |  | 10, 45, 46 |  |
| left flipper button 3 after the right ramp |  | 9, 47, 48 |  |
| right flipper button 4 after the right ramp |  | 10, 45, 46 |  |
| left flipper button 5 after the right ramp |  | 9, 47, 48 |  |
| right flipper button 6 after the right ramp |  | 10, 45, 46 |  |
| high orbit (75) |  | - |  |
| left flipper button 1 after the high orbit |  | 9, 47, 48 |  |
| right flipper button 2 after the high orbit | 2,000,000 under a control tower | 10, 45, 46 | `4b533ca04f57cde1` |
| left flipper button 3 after the high orbit |  | 9, 47, 48 |  |
| right flipper button 4 after the high orbit |  | 10, 45, 46 |  |
| wait |  | - |  |
