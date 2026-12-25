# Big Hurt retained-table objects

Source: `Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx` (SHA-256 `c4e9edd4e677979548486928b9c3f8c659757a2ad1bca3817d04c22d229c28da`), vpxtool git:v0.33.3 extraction (manifest SHA-256 `2f792004fe7b8b27cd167a2c9755ea7766e83492726c388c1e4a5ef003bd4225`) and `export obj --units vpu` (SHA-256 `135862ea1d58d862dc56160e71706c3612df3155e36096e98efeec7c3acad514`). Bounds left=0 top=0 right=966 bottom=2140; normalized x = x/966, y = y/2140, rounded to six places.

Each row is a placed object, the addresses placed on it with their status, its coordinate as read from the extraction (or the OBJ export for primitives whose stored position is not the part's centre), and the distance in the normalized space to the object the second table (SHA-256 `0069389ad74fa97cf0b01fadf90fba9717d9105c4ea38d8d9e64e967dff3c574`) binds to the same address. The normalized columns give the placed position, which for three lights is the bare board's instead of the table's own: Light85 (0.555464, 0.43065), Light86 (0.605398, 0.451203), Light87 (0.656667, 0.472255). The addresses marked "placed on photographs instead" are listed in `measured-photographs.md` and the spatial report.

| Object | Addresses | x | y | Normalized x | Normalized y | Second table's object | Distance |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| HitTarget sw7 | switch 7 (validated), coil 9 (validated) | 597.7541 | 754.4572 | 0.618793 | 0.35255 | Wall `sw7` | 0.0032 |
| HitTarget sw17 | switch 17 (validated), coil 8 (validated), coil 10 (validated) | 643.70544 | 788.32886 | 0.666362 | 0.368378 | Wall `sw17` | 0.0040 |
| HitTarget sw27 | switch 27 (validated), coil 11 (validated) | 690.23474 | 820.8578 | 0.714529 | 0.383578 | Wall `sw27` | 0.0054 |
| Bumper sw10 | switch 10 (validated), coil 1 (validated) | 627.36334 | 619.9928 | 0.649444 | 0.289716 | Bumper `Bumper1` | 0.0038 |
| Bumper sw11 | switch 11 (validated), coil 2 (validated) | 788.19543 | 461.35373 | 0.815937 | 0.215586 | Bumper `Bumper2` | 0.0892 |
| Wall sw12 | switch 12 (observed), coil 3 (validated) | 222.5421275 | 1518.1372999999999 | 0.230375 | 0.70941 | Wall `LeftSlingShot` | 0.0072 |
| Wall sw13 | switch 13 (observed), coil 4 (validated) | 655.08366 | 1518.1386 | 0.67814 | 0.709411 | Wall `RightSlingShot` | 0.0162 |
| Trigger sw20 | switch 20 (observed), coil 5 (placed on photographs instead) | 911.0744 | 1875.1426 | 0.943141 | 0.876235 | Trigger `swplunger` | 0.0226 |
| Kicker sw21 | switch 21 (observed), coil 6 (validated) | 790.766 | 1158.1938 | 0.818598 | 0.541212 | Kicker `sw21` | 0.0380 |
| Kicker sw22 | switch 22 (observed), coil 13 (validated) | 737.4342 | 184.20567 | 0.763389 | 0.086077 | Kicker `Sw22` | 0.0023 |
| Trigger sw80 | switch 80 (observed) | 330.9588 | 71.40601 | 0.342607 | 0.033367 | Trigger `sw80` | 0.1449 |
| Trigger sw81 | switch 81 (observed) | 886.8564 | 280.14264 | 0.918071 | 0.130908 | Trigger `sw81` | 0.0916 |
| Trigger sw85 | switch 85 (validated) | 54.710293 | 1548.3721 | 0.056636 | 0.723538 | Trigger `sw85` | 0.0076 |
| Trigger sw86 | switch 86 (validated) | 824.47473 | 1574.0819 | 0.853494 | 0.735552 | Trigger `sw86` | 0.0076 |
| Trigger sw87 | switch 87 (observed) | 324.46216 | 201.68883 | 0.335882 | 0.094247 | Wall `sw87` | 0.2264 |
| Trigger sw90 | switch 90 (observed) | 116.07112 | 119.76526 | 0.120156 | 0.055965 | Gate `sw90` | 0.0785 |
| Trigger sw91 | switch 91 (observed) | 873.38885 | 114.23966 | 0.904129 | 0.053383 | Trigger `sw91` | 0.0550 |
| Trigger sw95 | switch 95 (validated) | 121.63789 | 1505.1311 | 0.125919 | 0.703332 | Trigger `sw95` | 0.0070 |
| Trigger sw96 | switch 96 (validated) | 756.433 | 1550.8204 | 0.783057 | 0.724682 | Trigger `sw96` | 0.0079 |
| Trigger sw97 | switch 97 (observed) | 576.9817 | 197.53554 | 0.59729 | 0.092306 | Wall `sw97` | 0.2765 |
| Trigger sw100 | switch 100 (observed) | 393.77905 | 234.17673 | 0.407639 | 0.109428 | Kicker `sw100` | 0.0474 |
| Trigger sw101 | switch 101 (observed) | 272.60513 | 813.9072 | 0.2822 | 0.38033 | Trigger `sw101` | 0.0532 |
| HitTarget sw105 | switch 105 (validated) | 190.81592 | 728.0383 | 0.197532 | 0.340205 | HitTarget `sw105` | 0.0339 |
| Trigger sw106 | switch 106 (validated) | 669.86316 | 287.4982 | 0.69344 | 0.134345 | Trigger `sw106` | 0.0421 |
| Trigger sw107 | switch 107 (validated) | 52.49115 | 781.7076 | 0.054339 | 0.365284 | none bound |  |
| Kicker sw110 | switch 110 (observed), coil 7 (validated) | 208.9135 | 389.60944 | 0.216267 | 0.18206 | Kicker `Sw110` | 0.0016 |
| HitTarget sw115 | switch 115 (validated) | 110.38065 | 924.9252 | 0.114266 | 0.432208 | HitTarget `sw115` | 0.0484 |
| Trigger sw116 | switch 116 (validated) | 851.1712 | 713.0553 | 0.88113 | 0.333203 | none bound |  |
| Kicker Slot1 | switch 14 (placed on photographs instead), coil 28 (observed) | 724.63904 | 1862.8553 | 0.750144 | 0.870493 | not compared |  |
| Kicker Drain | switch 24 (placed on photographs instead), coil 29 (placed on photographs instead) | 439.17453 | 2027.3536 | 0.454632 | 0.947361 | Kicker `Drain` | 0.0491 |
| Wall DropPost | coil 16 (observed) | 864.2606991666667 | 419.09558666666663 | 0.89468 | 0.195839 | Wall `Plungergate` | 0.0560 |
| Gate TopGate | coil 17 (observed) | 480.81006 | 63.25627 | 0.497733 | 0.029559 | Wall `Topgate` | 0.0910 |
| Light Light0 | lamp 0 (validated) | 438.45065 | 1758.4259 | 0.453883 | 0.821694 | Light `Light0` | 0.0079 |
| Light Light2 | lamp 2 (observed) | 310.6699 | 1025.6821 | 0.321604 | 0.479291 | Light `Light2` | 0.0056 |
| Light Light3 | lamp 3 (observed) | 298.0212 | 950.5884 | 0.308511 | 0.4442 | Light `Light3` | 0.0099 |
| Light Light4 | lamp 4 (observed) | 286.52844 | 876.53455 | 0.296613 | 0.409596 | Light `Light4` | 0.0086 |
| Light Light5 | lamp 5 (placed on photographs instead) | 651.97345 | 1143.0193 | 0.674921 | 0.534121 | Light `Light5` | 0.0066 |
| Light Light6 | lamp 6 (observed) | 687.9403 | 1067.8771 | 0.712154 | 0.499008 | Light `Light6` | 0.0048 |
| Light Light7 | lamp 7 (observed) | 724.74713 | 994.8516 | 0.750256 | 0.464884 | Light `Light7` | 0.0073 |
| Light Light10 | lamp 10 (observed) | 43.20671 | 1415.2056 | 0.044727 | 0.661311 | Light `Light10` | 0.0784 |
| Light Light20 | lamp 20 (observed) | 69.28972 | 479.60593 | 0.071728 | 0.224115 | Light `Light20` | 0.0050 |
| Light Light21 | lamp 21 (observed) | 65.036026 | 400.91278 | 0.067325 | 0.187342 | Light `Light21` | 0.0020 |
| Light Light22 | lamp 22 (observed) | 76.99179 | 327.2091 | 0.079702 | 0.152901 | Light `Light22` | 0.0025 |
| Light Light23 | lamp 23 (observed) | 173.61418 | 872.53766 | 0.179725 | 0.407728 | Light `Light23` | 0.0088 |
| Light Light24 | lamp 24 (placed on photographs instead) | 149.0601 | 776.2778 | 0.154307 | 0.362747 | Light `Light24` | 0.0016 |
| Light Light25 | lamp 25 (observed) | 126.23828 | 700.78296 | 0.130681 | 0.327469 | Light `Light25` | 0.0003 |
| Light Light26 | lamp 26 (placed on photographs instead) | 103.825386 | 629.205 | 0.10748 | 0.294021 | Light `Light26` | 0.0061 |
| Light Light27 | lamp 27 (placed on photographs instead) | 83.92476 | 550.10016 | 0.086879 | 0.257056 | Light `Light27` | 0.0066 |
| Light Light30 | lamp 30 (observed) | 811.0111 | 413.96683 | 0.839556 | 0.193442 | Light `Light30` | 0.0806 |
| Light Light31 | lamp 31 (validated) | 438.59482 | 1378.757 | 0.454032 | 0.644279 | Light `Light31` | 0.0085 |
| Light Light32 | lamp 32 (validated) | 440.26477 | 1316.5162 | 0.455761 | 0.615194 | Light `Light32` | 0.0084 |
| Light Light33 | lamp 33 (placed on photographs instead) | 437.63135 | 1252.3444 | 0.453035 | 0.585208 | Light `Light33` | 0.0066 |
| Light Light34 | lamp 34 (placed on photographs instead) | 434.6153 | 1207.3898 | 0.449912 | 0.564201 | Light `Light34` | 0.0075 |
| Light Light35 | lamp 35 (validated) | 442.33057 | 1144.5142 | 0.457899 | 0.53482 | Light `Light35` | 0.0207 |
| Light Light36 | lamp 36 (validated) | 438.1967 | 1087.3741 | 0.45362 | 0.508119 | Light `Light36` | 0.0042 |
| Light Light37 | lamp 37 (validated) | 439.3828 | 1027.6127 | 0.454848 | 0.480193 | Light `Light37` | 0.0047 |
| Light Light40 | lamp 40 (observed) | 624.39856 | 620.3644 | 0.646375 | 0.28989 | Light `Light40` | 0.0051 |
| Light Light41 | lamp 41 (observed) | 781.81274 | 479.90164 | 0.80933 | 0.224253 | Light `Light41` | 0.0089 |
| Light Light50 | lamp 50 (observed) | 672.51587 | 154.28513 | 0.696186 | 0.072096 | Light `Light50` | 0.0709 |
| Light Light51 | lamp 51 (placed on photographs instead) | 736.04944 | 101.483665 | 0.761956 | 0.047422 | Light `Light51` | 0.0727 |
| Light Light52 | lamp 52 (validated) | 546.8471 | 1641.5105 | 0.566094 | 0.767061 | Light `Light52` | 0.0072 |
| Light Light53 | lamp 53 (placed on photographs instead) | 443.13663 | 1529.2573 | 0.458734 | 0.714606 | Light `Light53` | 0.0071 |
| Light Light54 | lamp 54 (validated) | 338.14584 | 1641.6249 | 0.350047 | 0.767114 | Light `Light54` | 0.0083 |
| Light Light55 | lamp 55 (validated) | 350.3177 | 1477.2732 | 0.362648 | 0.690315 | Light `Light55` | 0.0071 |
| Light Light56 | lamp 56 (validated) | 443.36636 | 1444.7208 | 0.458971 | 0.675103 | Light `Light56` | 0.0070 |
| Light Light57 | lamp 57 (validated) | 527.8866 | 1470.5137 | 0.546466 | 0.687156 | Light `Light57` | 0.0056 |
| Light Light60 | lamp 60 (validated) | 56.76337 | 1421.1814 | 0.058761 | 0.664103 | Light `Light60` | 0.0078 |
| Light Light61 | lamp 61 (validated) | 126.82593 | 1393.2169 | 0.13129 | 0.651036 | Light `Light61` | 0.0078 |
| Light Light65 | lamp 65 (observed) | 78.28741 | 1009.8635 | 0.081043 | 0.471899 | Light `Light65` | 0.0031 |
| Light Light66 | lamp 66 (placed on photographs instead) | 166.898 | 976.0748 | 0.172772 | 0.45611 | Light `Light66` | 0.0096 |
| Light Light67 | lamp 67 (placed on photographs instead) | 229.26082 | 811.06647 | 0.23733 | 0.379003 | Light `Light67` | 0.0066 |
| Light Light70 | lamp 70 (validated) | 828.3466 | 1422.3392 | 0.857502 | 0.664644 | Light `Light70` | 0.0123 |
| Light Light71 | lamp 71 (validated) | 757.18115 | 1392.0787 | 0.783831 | 0.650504 | Light `Light71` | 0.0065 |
| Light Light75 | lamp 75 (observed) | 697.75275 | 1290.439 | 0.722311 | 0.603009 | Light `Light75` | 0.0052 |
| Light Light76 | lamp 76 (placed on photographs instead) | 728.0027 | 1243.7664 | 0.753626 | 0.581199 | Light `Light76` | 0.0060 |
| Light Light77 | lamp 77 (placed on photographs instead) | 615.4681 | 1215.5486 | 0.637131 | 0.568013 | Light `Light77` | 0.0073 |
| Light Light80 | lamp 80 (validated) | 579.59357 | 1040.7109 | 0.599993 | 0.486314 | Light `Light80` | 0.0050 |
| Light Light81 | lamp 81 (validated) | 532.3707 | 993.1452 | 0.551108 | 0.464087 | Light `Light81` | 0.0115 |
| Light Light82 | coil 20 (observed), lamp 82 (observed) | 440.00873 | 954.5196 | 0.455496 | 0.446037 | Light `Light82` | 0.0067 |
| Light Light83 | coil 21 (observed), lamp 83 (observed) | 439.94836 | 870.2892 | 0.455433 | 0.406677 | Light `Light83` | 0.0022 |
| Light Light84 | lamp 84 (placed on photographs instead) | 439.08038 | 794.0884 | 0.454535 | 0.371069 | Light `Light84` | 0.0045 |
| Light Light85 | lamp 85 (placed on photographs instead) | 536.578 | 921.5916 | 0.5688 | 0.4109 | Light `Light85` | 0.0042 |
| Light Light86 | lamp 86 (placed on photographs instead) | 584.81464 | 965.5754 | 0.6162 | 0.4307 | Light `Light86` | 0.0034 |
| Light Light87 | lamp 87 (validated) | 634.34033 | 1010.62585 | 0.6667 | 0.4525 | Light `Light87` | 0.0041 |
| Light Light91 | lamp 91 (observed) | 320.8356 | 192.82487 | 0.332128 | 0.090105 | not compared |  |
| Light Light92 | lamp 92 (observed) | 439.61884 | 188.15936 | 0.455092 | 0.087925 | not compared |  |
| Light Light93 | lamp 93 (observed) | 549.173 | 188.25107 | 0.568502 | 0.087968 | not compared |  |
| Light F18a | coil 18 (observed) | 49.98609 | 1793.3793 | 0.051745 | 0.838028 | Light `Flasher18` | 0.0748 |
| Light F19a | coil 19 (observed) | 835.97003 | 1787.9829 | 0.865393 | 0.835506 | Light `Flasher19` | 0.0773 |
| Light F22 | coil 22 (placed on photographs instead) | 670.3792 | 470.33078 | 0.693974 | 0.219781 | Light `Flasher22` | 0.0036 |
| Light F1 | lamp 120 (observed) | 361.29263 | 398.75446 | 0.374009 | 0.186334 | not compared |  |
| Light F3 | lamp 122 (observed) | 80.92301 | 141.89517 | 0.083771 | 0.066306 | not compared |  |
| Light F4 | lamp 123 (placed on photographs instead) | 544.5477 | 428.38742 | 0.563714 | 0.200181 | not compared |  |
| Light F6 | lamp 125 (observed) | 862.94415 | 167.61679 | 0.893317 | 0.078326 | not compared |  |
| Light F7 | lamp 126 (observed) | 161.34262 | 581.39246 | 0.167021 | 0.271679 | not compared |  |
| Light F8b | lamp 127 (observed) | 846.4162 | 1107.122 | 0.876207 | 0.517347 | not compared |  |
| Light Gi1 | coil 31 (placed on photographs instead) | 206.93578 | 1585.1752 | 0.214219 | 0.740736 | not compared |  |
| Light Gi2 | coil 31 (observed) | 172.80759 | 1533.1514 | 0.17889 | 0.716426 | not compared |  |
| Light Gi3 | coil 31 (observed) | 708.4524 | 1533.7753 | 0.733388 | 0.716717 | not compared |  |
| Light Gi4 | coil 31 (placed on photographs instead) | 671.6191 | 1587.4644 | 0.695258 | 0.741806 | not compared |  |
| Light Gi5 | coil 31 (observed) | 54.320065 | 1256.9167 | 0.056232 | 0.587344 | not compared |  |
| Light Gi6 | coil 31 (placed on photographs instead) | 832.70044 | 1244.8007 | 0.862009 | 0.581683 | not compared |  |
| Light Gi7 | coil 31 (observed) | 861.55676 | 1008.77094 | 0.891881 | 0.471388 | not compared |  |
| Light Gi8 | coil 31 (observed) | 726.4007 | 777.1806 | 0.751968 | 0.363169 | not compared |  |
| Light Gi9 | coil 31 (placed on photographs instead) | 588.285 | 487.13782 | 0.608991 | 0.227634 | not compared |  |
| Light Gi10 | coil 31 (placed on photographs instead) | 300.21524 | 490.0973 | 0.310782 | 0.229017 | not compared |  |
| Light Gi11 | coil 31 (observed) | 149.27454 | 489.1108 | 0.154529 | 0.228556 | not compared |  |
| Light Gi12 | coil 31 (placed on photographs instead) | 44.701237 | 607.4956 | 0.046275 | 0.283876 | not compared |  |
| Light Gi13 | coil 31 (observed) | 61.472435 | 234.58328 | 0.063636 | 0.109618 | not compared |  |
| Light Gi14 | coil 31 (placed on photographs instead) | 791.51245 | 62.925365 | 0.819371 | 0.029404 | not compared |  |
| Light Gi15 | coil 31 (observed) | 924.69507 | 209.91988 | 0.957241 | 0.098093 | not compared |  |
| Light Gi16 | coil 31 (observed) | 150.261 | 128.03702 | 0.15555 | 0.05983 | not compared |  |
| Light Gi17 | coil 31 (placed on photographs instead) | 52.59355 | 1088.2698 | 0.054445 | 0.508537 | not compared |  |
| Light Gi18 | coil 31 (placed on photographs instead) | 170.97847 | 1702.5555 | 0.176996 | 0.795587 | not compared |  |
| Light Gi19 | coil 31 (placed on photographs instead) | 699.7641 | 1710.4478 | 0.724393 | 0.799275 | not compared |  |
| Light Gi20 | coil 31 (observed) | 786.7748 | 466.1842 | 0.814467 | 0.217843 | not compared |  |
| Light Gi22 | coil 31 (observed) | 818.2914 | 357.40955 | 0.847093 | 0.167014 | not compared |  |
| Light Gi23 | coil 31 (observed) | 629.99506 | 285.77173 | 0.652169 | 0.133538 | not compared |  |
| Light Gi24 | coil 31 (observed) | 708.7276 | 285.77173 | 0.733672 | 0.133538 | not compared |  |
| Light Gi25 | coil 31 (placed on photographs instead) | 859.1416 | 838.2836 | 0.889381 | 0.391721 | not compared |  |
| Primitive GloveToy (world mesh centre) | switch 23 (observed), switch 117 (observed), coil 25 (observed) | 436.46699 | 335.14913 | 0.451829 | 0.156612 | not compared |  |
| Primitive CenterRamp (world mesh centre) | coil 12 (observed) | 436.976535 | 494.92015 | 0.452357 | 0.231271 | not compared |  |
| Primitive ShootRamp (world mesh centre) | coil 14 (observed) | 912.270775 | 1516.613 | 0.94438 | 0.708698 | not compared |  |
