# Wipe Out retained-table objects

Source: `Wipe Out (Premier 1993) 1.1.0.vpx` (SHA-256 `9365d68fd0106176f5a89c87ff0d572bd17143eab597a655f12fc3f736af18c5`), vpxtool git:v0.33.3 extraction (manifest SHA-256 `f4453517ae78113d7b005afad7d62876e98bcf2575d3f0d9a72a6cbcdb29ff74`) and `export obj --units vpu` (SHA-256 `954ccaf7e588c9bb32143bc25edcabeb98c18fcb8f7ba974ca15a93f7842e673`).
Bounds left=0 top=0 right=952 bottom=2162; normalized x = x/952, y = y/2162, rounded to six places.

Each row is a placed object, the controller addresses placed on it, its coordinate as read from the extraction (or the
OBJ export for primitives whose stored position is not the part's centre), and the first lines of the script that name it
outside comments. `GiL1` to `GiL22` are not named there: they are members of the collection `GI`, which line 1316
switches. A dome has no script line either; the light beside it has, l118-l121 on lines 1155-1162.

| Addresses | Object | x | y | Point | Normalized x | Normalized y | Script lines |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| switch 7 | HitTarget `sw7` | 198.25 | 1129.3337 | stored position | 0.208246 | 0.522356 | 203, 580, 581 |
| switch 10, solenoid 1, solenoid 14 | Bumper `Bumper1` | 445.0 | 438.0 | stored centre | 0.467437 | 0.20259 | 187, 450 |
| switch 11, solenoid 2, solenoid 15 | Bumper `Bumper3` | 317.0 | 610.5 | stored centre | 0.332983 | 0.282377 | 187, 452 |
| switch 12, solenoid 3, solenoid 16 | Bumper `Bumper2` | 406.0 | 810.0 | stored centre | 0.426471 | 0.374653 | 187, 451 |
| switch 13, solenoid 4 | Wall `LeftSlingShot` | 220.31717833333335 | 1506.5602333333334 | drag-point mean | 0.231426 | 0.696836 | 187, 219, 460, 475 |
| switch 14, solenoid 5 | Wall `RightSlingShot` | 644.1828216666667 | 1506.5602333333334 | drag-point mean | 0.676663 | 0.696836 | 187, 220, 493, 508 |
| switch 15, solenoid 6 | Wall `RightTopSlingShot` | 749.0664466666667 | 863.917605 | drag-point mean | 0.786835 | 0.399592 | 187, 221, 526, 539 |
| switch 16 | HitTarget `sw16` | 183.75 | 1096.1265 | stored position | 0.193015 | 0.506997 | 561 |
| switch 17 | HitTarget `sw17` | 211.25 | 1074.5 | stored position | 0.221901 | 0.496994 | 203, 582, 583 |
| switch 20 | Trigger `sw20` | 731.748 | 501.61945 | stored centre | 0.768643 | 0.232016 | 593, 594 |
| switch 21 | Trigger `sw21` | 759.02374 | 697.04297 | stored centre | 0.797294 | 0.322407 | 595, 596 |
| switch 22 | Trigger `sw22` | 786.5835 | 894.5082 | stored centre | 0.826243 | 0.413741 | 597, 598 |
| switch 23 | Trigger `sw23` | 733.88135 | 1046.6992 | stored centre | 0.770884 | 0.484135 | 570, 571, 572 |
| switch 24, solenoid 29 | Kicker `Drain` | 452.0 | 2037.0 | stored centre | 0.47479 | 0.942183 | 194, 440, 441 |
| switch 25 | Trigger `sw25` | 898.25 | 1893.0 | stored centre | 0.94354 | 0.875578 | 606, 607 |
| switch 26 | HitTarget `sw26` | 197.25 | 1040.6407 | stored position | 0.207195 | 0.481332 | 562, 977 |
| switch 27 | HitTarget `sw27` | 224.25 | 1019.0 | stored position | 0.235557 | 0.471323 | 203, 584, 585 |
| switch 30 | Trigger `sw30` | 811.94147 | 491.18726 | stored centre | 0.85288 | 0.227191 | 599, 600 |
| switch 31 | Trigger `sw31` | 839.9825 | 686.9813 | stored centre | 0.882335 | 0.317753 | 601, 602 |
| switch 32 | Trigger `sw32` | 866.9538 | 882.2861 | stored centre | 0.910666 | 0.408088 | 603, 604 |
| switch 33 | HitTarget `sw33` | 743.5 | 1035.0 | stored position | 0.780987 | 0.478723 | 573, 574 |
| switch 34, solenoid 28 | Kicker `Ballrelease` | 737.0 | 1889.0 | stored centre | 0.77416 | 0.873728 | 193, 195 |
| switch 35, solenoid 10 | Kicker `sw35` | 755.25 | 1184.25 | stored centre | 0.79333 | 0.547757 | 418, 421, 423, 427 |
| switch 36 | HitTarget `sw36` | 210.625 | 984.75 | stored position | 0.221245 | 0.455481 | 563 |
| switch 37 | HitTarget `sw37` | 237.55548 | 963.11145 | stored position | 0.249533 | 0.445472 | 203, 586, 587 |
| switch 80 | Trigger `sw80` | 76.0 | 931.0 | stored centre | 0.079832 | 0.43062 | 609, 610 |
| switch 85 | Trigger `sw85` | 494.55554 | 145.66669 | stored centre | 0.519491 | 0.067376 | 612, 613 |
| switch 92 | HitTarget `sw92` | 628.55554 | 486.6667 | stored position | 0.660247 | 0.2251 | 566 |
| switch 93 | HitTarget `sw93` | 633.125 | 538.5 | stored position | 0.665047 | 0.249075 | 567 |
| switch 94 | HitTarget `sw94` | 637.5 | 589.0 | stored position | 0.669643 | 0.272433 | 568 |
| switch 95 | HitTarget `sw95` | 641.88885 | 639.5556 | stored position | 0.674253 | 0.295817 | 569 |
| switch 100 | Trigger `sw100` | 732.2771 | 145.45253 | stored centre | 0.769199 | 0.067277 | 614, 615 |
| switch 102 | Trigger `sw102` | 51.5 | 1555.0 | stored centre | 0.054097 | 0.719241 | 616, 617 |
| switch 103 | Trigger `sw103` | 813.25 | 1555.0 | stored centre | 0.854254 | 0.719241 | 622, 623 |
| switch 104 | Trigger `sw104` | 51.53395 | 649.463 | stored centre | 0.054132 | 0.300399 | 624, 625 |
| switch 105 | HitTarget `sw105` | 397.0 | 902.29596 | stored position | 0.417017 | 0.417343 | 564 |
| switch 110 | Trigger `sw110` | 748.0 | 223.0 | stored centre | 0.785714 | 0.103145 | 627, 628, 695, 913 |
| switch 112 | Trigger `sw112` | 138.01877 | 1532.6356 | stored centre | 0.144978 | 0.708897 | 618, 619 |
| switch 113 | Trigger `sw113` | 726.99945 | 1532.6799 | stored centre | 0.763655 | 0.708918 | 620, 621 |
| switch 115 | HitTarget `sw115` | 303.0 | 708.5 | stored position | 0.318277 | 0.327706 | 565 |
| solenoid 7 | Flipper `GateF1` | 277.0 | 404.75 | stored centre | 0.290966 | 0.187211 | 228, 676, 677, 679 |
| solenoid 8, solenoid 9 | Bumper `BRubber` | 831.0 | 920.0 | stored centre | 0.872899 | 0.425532 | 94 |
| solenoid 11 | mean of HitTargets `sw7`, `sw17`, `sw27`, `sw37` | 217.82637 | 1046.4862875 | mean of four stored positions | 0.228809 | 0.484036 | 203 |
| solenoid 13 | Wall `BL2` | 768.0 | 246.0 | drag-point mean | 0.806723 | 0.113784 | 227, 694, 697 |
| solenoid 17 | Light `L117` | 142.5 | 1681.5 | stored centre | 0.149685 | 0.777752 | 1154 |
| solenoid 18 | Primitive `Dome2` | 143.5 | 1020.50002 | world mesh centre | 0.150735 | 0.472017 | - |
| solenoid 19 | Primitive `Dome3` | 59.759487 | 548.86433 | world mesh centre | 0.062773 | 0.253869 | - |
| solenoid 20 | Primitive `Dome4` | 645.06008 | 519.92624 | world mesh centre | 0.677584 | 0.240484 | - |
| solenoid 21 | Primitive `Dome1` | 767.223475 | 1053.96465 | world mesh centre | 0.805907 | 0.487495 | - |
| solenoid 22 | Light `L122` | 723.0 | 1681.5 | stored centre | 0.759454 | 0.777752 | 1163 |
| solenoid 25 | Primitive `PulegiaSL` | 164.0 | 341.0 | stored position | 0.172269 | 0.157724 | 766 |
| solenoid 31 | Light `GiL1` | 184.0 | 1712.0 | stored centre | 0.193277 | 0.791859 | - |
| solenoid 31 | Light `GiL10` | 792.5 | 904.0 | stored centre | 0.832458 | 0.418131 | - |
| solenoid 31 | Light `GiL11` | 76.0 | 777.5 | stored centre | 0.079832 | 0.359621 | - |
| solenoid 31 | Light `GiL12` | 241.0 | 728.5 | stored centre | 0.253151 | 0.336957 | - |
| solenoid 31 | Light `GiL13` | 682.0 | 558.5 | stored centre | 0.716387 | 0.258326 | - |
| solenoid 31 | Light `GiL14` | 235.0 | 511.5 | stored centre | 0.246849 | 0.236586 | - |
| solenoid 31 | Light `GiL15` | 664.5 | 418.0 | stored centre | 0.698004 | 0.19334 | - |
| solenoid 31 | Light `GiL16` | 57.5 | 408.0 | stored centre | 0.060399 | 0.188714 | - |
| solenoid 31 | Light `GiL17` | 394.5 | 295.5 | stored centre | 0.414391 | 0.136679 | - |
| solenoid 31 | Light `GiL18` | 484.0 | 295.5 | stored centre | 0.508403 | 0.136679 | - |
| solenoid 31 | Light `GiL19` | 87.0 | 196.0 | stored centre | 0.091387 | 0.090657 | - |
| solenoid 31 | Light `GiL2` | 681.0 | 1712.0 | stored centre | 0.715336 | 0.791859 | - |
| solenoid 31 | Light `GiL20` | 894.0 | 140.5 | stored centre | 0.939076 | 0.064986 | - |
| solenoid 31 | Light `GiL21` | 282.5 | 89.5 | stored centre | 0.296744 | 0.041397 | - |
| solenoid 31 | Light `GiL22` | 565.5 | 89.5 | stored centre | 0.594013 | 0.041397 | - |
| solenoid 31 | Light `GiL3` | 185.5 | 1550.0 | stored centre | 0.194853 | 0.716929 | - |
| solenoid 31 | Light `GiL4` | 679.5 | 1550.0 | stored centre | 0.713761 | 0.716929 | - |
| solenoid 31 | Light `GiL5` | 56.25 | 1278.0 | stored centre | 0.059086 | 0.591119 | - |
| solenoid 31 | Light `GiL6` | 819.5 | 1295.5 | stored centre | 0.860819 | 0.599214 | - |
| solenoid 31 | Light `GiL7` | 145.0 | 1078.0 | stored centre | 0.152311 | 0.498612 | - |
| solenoid 31 | Light `GiL8` | 169.5 | 963.5 | stored centre | 0.178046 | 0.445652 | - |
| solenoid 31 | Light `GiL9` | 806.5 | 1023.5 | stored centre | 0.847164 | 0.473404 | - |
| lamp 0 | Light `l0` | 432.49997 | 1781.0001 | stored centre | 0.454307 | 0.823774 | 1075 |
| lamp 11 | Light `l11` | 567.0 | 119.0 | stored centre | 0.595588 | 0.055042 | 1077 |
| lamp 12 | Light `l12` | 508.0 | 1961.0 | stored centre | 0.533613 | 0.907031 | 1079 |
| lamp 13 | Light `l13` | 551.5 | 1937.25 | stored centre | 0.579307 | 0.896045 | 1080 |
| lamp 14 | Light `l14` | 595.0 | 1913.25 | stored centre | 0.625 | 0.884944 | 1081 |
| lamp 15 | Light `l15` | 638.5 | 1889.5 | stored centre | 0.670693 | 0.873959 | 1082 |
| lamp 16 | Light `l16` | 682.0 | 1865.625 | stored centre | 0.716387 | 0.862916 | 1083 |
| lamp 17 | Light `l17` | 725.25 | 1841.75 | stored centre | 0.761817 | 0.851873 | 1084 |
| lamp 23 | Light `l23` | 55.74997 | 1455.7501 | stored centre | 0.058561 | 0.673335 | 1086 |
| lamp 24 | Light `l24` | 115.24997 | 1408.7501 | stored centre | 0.121061 | 0.651596 | 1087 |
| lamp 25 | Light `l25` | 257.24997 | 1386.5001 | stored centre | 0.270221 | 0.641304 | 1088 |
| lamp 26 | Light `l26` | 214.49997 | 1322.2501 | stored centre | 0.225315 | 0.611587 | 1089 |
| lamp 27 | Light `l27` | 170.74998 | 1259.2501 | stored centre | 0.179359 | 0.582447 | 1090 |
| lamp 33 | Light `l33` | 318.0 | 1100.0001 | stored centre | 0.334034 | 0.508788 | 1092 |
| lamp 34 | Light `l34` | 335.5 | 1024.5001 | stored centre | 0.352416 | 0.473867 | 1093 |
| lamp 35 | Light `l35` | 357.99997 | 1319.7501 | stored centre | 0.37605 | 0.61043 | 1094 |
| lamp 36 | Light `l36` | 329.49997 | 1246.0001 | stored centre | 0.346113 | 0.576318 | 1095 |
| lamp 37 | Light `l37` | 300.0 | 1175.0001 | stored centre | 0.315126 | 0.543478 | 1096 |
| lamp 42 | Primitive `l42p` | 682.805205 | 482.8069 | world mesh centre | 0.717232 | 0.223315 | 876, 924, 1098 |
| lamp 43 | Primitive `l43p` | 710.35865 | 684.4351 | world mesh centre | 0.746175 | 0.316575 | 876, 924, 1099 |
| lamp 44 | Primitive `l44p` | 738.96888 | 886.428565 | world mesh centre | 0.776228 | 0.410004 | 876, 924, 1100 |
| lamp 45 | Light `l45` | 554.5 | 1115.0001 | stored centre | 0.582458 | 0.515726 | 1101 |
| lamp 46 | Light `l46` | 587.5 | 1045.5001 | stored centre | 0.617122 | 0.48358 | 1102 |
| lamp 47 | Light `l47` | 620.0 | 975.5 | stored centre | 0.651261 | 0.451203 | 1103 |
| lamp 54 | Light `l54` | 554.25 | 1313.0001 | stored centre | 0.582195 | 0.607308 | 1105 |
| lamp 55 | Light `l55` | 592.25 | 1252.5001 | stored centre | 0.622111 | 0.579325 | 1106 |
| lamp 56 | Light `l56` | 629.75 | 1191.5001 | stored centre | 0.661502 | 0.55111 | 1107 |
| lamp 57 | Light `l57` | 673.75 | 1122.0001 | stored centre | 0.707721 | 0.518964 | 1108 |
| lamp 63 | Light `l63` | 749.75 | 1408.7501 | stored centre | 0.787553 | 0.651596 | 1110 |
| lamp 64 | Light `l64` | 809.25 | 1455.7501 | stored centre | 0.850053 | 0.673335 | 1111 |
| lamp 65 | Light `l65` | 596.5 | 1401.5001 | stored centre | 0.626576 | 0.648242 | 1112 |
| lamp 66 | Light `l66` | 640.0 | 1338.7501 | stored centre | 0.672269 | 0.619218 | 1113 |
| lamp 67 | Light `l67` | 687.0 | 1275.0001 | stored centre | 0.721639 | 0.589732 | 1114 |
| lamp 72 | Primitive `l72p` | 860.704175 | 458.88168 | world mesh centre | 0.904101 | 0.212249 | 876, 924, 1116 |
| lamp 73 | Primitive `l73p` | 885.8443 | 661.33198 | world mesh centre | 0.930509 | 0.305889 | 876, 924, 1117 |
| lamp 74 | Primitive `l74p` | 909.99301 | 863.9129 | world mesh centre | 0.955875 | 0.39959 | 876, 924, 1118 |
| lamp 75 | Light `l75` | 322.49997 | 933.5 | stored centre | 0.33876 | 0.431776 | 1119 |
| lamp 76 | Light `l76` | 304.99997 | 857.5 | stored centre | 0.320378 | 0.396623 | 1120 |
| lamp 77 | Light `l77` | 287.5 | 779.5001 | stored centre | 0.301996 | 0.360546 | 1121 |
| lamp 80 | Light `l80` | 347.12497 | 1637.2501 | stored centre | 0.364627 | 0.757285 | 1123 |
| lamp 81 | Light `l81` | 517.75 | 1637.2501 | stored centre | 0.543855 | 0.757285 | 1124 |
| lamp 82 | Light `l82` | 347.12497 | 1447.2501 | stored centre | 0.364627 | 0.669403 | 1125 |
| lamp 83 | Light `l83` | 517.75 | 1447.2501 | stored centre | 0.543855 | 0.669403 | 1126 |
| lamp 85 | Light `l85` | 431.99997 | 1129.0001 | stored centre | 0.453781 | 0.522202 | 1128 |
| lamp 86 | Light `l86` | 424.99997 | 1052.5001 | stored centre | 0.446429 | 0.486818 | 1129 |
| lamp 87 | Light `l87` | 418.5 | 975.5001 | stored centre | 0.439601 | 0.451203 | 1130 |
| lamp 90 | Light `l90` | 433.0 | 1715.25 | stored centre | 0.454832 | 0.793363 | 1133 |
| lamp 91 | Light `l91` | 433.0 | 1663.25 | stored centre | 0.454832 | 0.769311 | 1134 |
| lamp 92 | Light `l92` | 433.0 | 1609.75 | stored centre | 0.454832 | 0.744565 | 1135 |
| lamp 93 | Light `l93` | 432.375 | 1541.5001 | stored centre | 0.454175 | 0.712997 | 1136 |
| lamp 94 | Light `l94` | 432.49997 | 1462.0001 | stored centre | 0.454307 | 0.676226 | 1137 |
| lamp 95 | Light `l95` | 432.49997 | 1390.0001 | stored centre | 0.454307 | 0.642923 | 1138 |
| lamp 96 | Light `l96` | 432.49997 | 1318.7501 | stored centre | 0.454307 | 0.609968 | 1139 |
| lamp 97 | Light `l97` | 432.5 | 1234.0 | stored centre | 0.454307 | 0.570768 | 1140 |
| lamp 100 | Light `l100` | 450.0 | 610.75 | stored centre | 0.472689 | 0.282493 | 1142 |
| lamp 101 | Light `l101` | 564.25 | 236.25 | stored centre | 0.5927 | 0.109274 | 1143 |
| lamp 102 | Light `l102` | 564.5 | 363.75 | stored centre | 0.592962 | 0.168247 | 1144 |
| lamp 103 | Light `l103` | 565.125 | 442.0 | stored centre | 0.593619 | 0.20444 | 1145 |
| lamp 104 | Light `l104` | 539.7394 | 529.5383 | stored centre | 0.566953 | 0.24493 | 1146 |
| lamp 105 | Light `l105` | 538.5497 | 587.5015 | stored centre | 0.565703 | 0.27174 | 1147 |
| lamp 106 | Light `l106` | 539.0906 | 644.3832 | stored centre | 0.566272 | 0.29805 | 1148 |
| lamp 107 | Light `l107` | 539.0115 | 700.3593 | stored centre | 0.566189 | 0.32394 | 1149 |
