# Reads on the bare-board scan

Source: `images/Playfield.jpg` of the second retained table's extraction (SHA-256 `dfc9f40d2f5db96bff97e733c05ae22095acce004bf38ade2b30409cabdc6082`), a flat 3045x6488 scan of the bare factory playfield with its printed legends, slots and holes. Independent readers read each pixel on the scan without any table data; the retained table's object was matched afterwards.

Offset is the distance in the normalized space between the read, mapped by a homography fitted on every control at least 0.02 away from the part, and the table object. "Enclosed" says whether the part lies inside the hull of those controls and the board's side edges, which meet the table's x bounds within 0.015. A part is confirmed when it is enclosed, its offset is at most 0.025 and the second table's bound object, where it binds one, is as close. For the 7 parts marked "overruled" the table object meets the board within 0.01 while the second table's lies beyond the limit from the board itself: sw11: the board's right pop bumper opening; sw21: the board's only grooved ball hole; sw105: the board's upper standup target cut-out; sw106: the only slot in the board's top right lane; sw115: the board's lower standup target cut-out; Light50: the legend LOAD BASES printed on the insert; Light51: the legend SPELL BIG HURT printed on the insert. Light85, Light86, Light87 are placed where the scan shows the insert, and there the second table is compared with the scan.

| Part on the scan | Pixel | Table object | Control | Offset | Enclosed | Second table | Confirmed |
| --- | --- | --- | --- | ---: | --- | ---: | --- |
| the round insert between the pop bumpers | 2087, 1361 | F22 | yes | 0.0026 | yes | 0.0036 | yes |
| the round insert between the flippers | 1405, 5273 | Light0 | yes | 0.0016 | yes | 0.0079 | yes |
| the insert printed COMBO | 1029, 3048 | Light2 | yes | 0.0025 | yes | 0.0056 | yes |
| the insert printed 50 MILLION | 306, 1385 | Light20 | yes | 0.0023 | yes | 0.0050 | yes |
| the insert printed 500 MILLION | 284, 1159 | Light21 | yes | 0.0039 | yes | 0.0020 | yes |
| the insert printed ? MILLION | 325, 909 | Light22 | yes | 0.0007 | yes | 0.0025 | yes |
| the insert printed COMBO | 608, 2546 | Light23 | yes | 0.0049 | yes | 0.0088 | yes |
| the insert printed EXTRA BALL | 533, 2297 | Light24 | yes | 0.0035 | yes | 0.0016 | yes |
| the insert printed ADV JACKPOT | 480, 2069 | Light25 | yes | 0.0041 | yes | 0.0003 | yes |
| the insert printed 500 THOUSAND | 415, 1837 | Light26 | yes | 0.0039 | yes | 0.0061 | yes |
| the insert printed 5 MILLION | 356, 1606 | Light27 | yes | 0.0047 | yes | 0.0066 | yes |
| the insert printed WALK | 997, 2815 | Light3 | yes | 0.0043 | yes | 0.0099 | yes |
| the insert printed GOLDEN GLOVE | 1402, 4106 | Light31 | yes | 0.0014 | yes | 0.0085 | yes |
| the insert printed FRANK'S HR DERBY | 1408, 3927 | Light32 | yes | 0.0004 | yes | 0.0084 | yes |
| the insert printed STEAL HOME | 1405, 3754 | Light33 | yes | 0.0040 | yes | 0.0066 | yes |
| the insert printed #35 ALL STARS | 1409, 3576 | Light34 | yes | 0.0067 | yes | 0.0075 | yes |
| the insert printed FRANK THOMAS CARDS | 1410, 3398 | Light35 | yes | 0.0019 | yes | 0.0207 | yes |
| the insert printed NIGHT GAME | 1410, 3224 | Light36 | yes | 0.0028 | yes | 0.0042 | yes |
| the insert printed WORLD SERIES | 1407, 3046 | Light37 | yes | 0.0005 | yes | 0.0047 | yes |
| the insert printed ATTEMPT STEAL | 960, 2592 | Light4 | yes | 0.0034 | yes | 0.0086 | yes |
| the insert printed 100 MILLION | 2036, 3391 | Light5 | yes | 0.0016 | yes | 0.0066 | yes |
| the insert printed LOAD BASES | 2100, 411 | Light50 | yes | 0.0023 | yes | 0.0709 (overruled) | yes |
| the insert printed SPELL BIG HURT | 2300, 225 | Light51 | yes | 0.0045 | yes | 0.0727 (overruled) | yes |
| the 1st base insert | 1721, 4915 | Light52 | yes | 0.0018 | yes | 0.0072 | yes |
| the 2nd base insert | 1414, 4568 | Light53 | yes | 0.0012 | yes | 0.0071 | yes |
| the 3rd base insert | 1097, 4913 | Light54 | yes | 0.0028 | yes | 0.0083 | yes |
| the insert printed LEFT GAP | 1135, 4397 | Light55 | yes | 0.0033 | yes | 0.0071 | yes |
| the insert printed GLOVE | 1413, 4312 | Light56 | yes | 0.0018 | yes | 0.0070 | yes |
| the insert printed RIGHT GAP | 1684, 4395 | Light57 | yes | 0.0053 | yes | 0.0056 | yes |
| the insert printed BIG ORBIT SHOT | 2145, 3169 | Light6 | yes | 0.0005 | yes | 0.0048 | yes |
| the insert printed FRANK THOMAS CARDS | 268, 4235 | Light60 | yes | 0.0017 | yes | 0.0078 | yes |
| the insert printed RAISE RAMP | 467, 4147 | Light61 | yes | 0.0031 | yes | 0.0078 | yes |
| the insert printed COMBO | 331, 2998 | Light65 | yes | 0.0013 | yes | 0.0031 | yes |
| the insert printed CARD | 590, 2888 | Light66 | yes | 0.0012 | yes | 0.0096 | yes |
| the insert printed TRADE | 771, 2363 | Light67 | yes | 0.0050 | yes | 0.0066 | yes |
| the insert printed BIG HURT SHOT | 2249, 2947 | Light7 | yes | 0.0021 | yes | 0.0073 | yes |
| the insert printed SPECIAL | 2544, 4237 | Light70 | yes | 0.0067 | yes | 0.0123 | yes |
| the insert printed RAISE RAMP | 2353, 4149 | Light71 | yes | 0.0013 | yes | 0.0065 | yes |
| the insert printed CARD TRADE | 2178, 3859 | Light75 | yes | 0.0024 | yes | 0.0052 | yes |
| the insert printed BEGIN ROUND | 2268, 3713 | Light76 | yes | 0.0019 | yes | 0.0060 | yes |
| the insert printed EXTRA BALL | 1940, 3617 | Light77 | yes | 0.0036 | yes | 0.0073 | yes |
| the insert printed COMBO | 1824, 3093 | Light80 | yes | 0.0007 | yes | 0.0050 | yes |
| the insert printed SAFE | 1682, 2944 | Light81 | yes | 0.0004 | yes | 0.0115 | yes |
| the insert printed HOME RUN | 1405, 2830 | Light82 | yes | 0.0012 | yes | 0.0067 | yes |
| the insert printed GRAND SLAM | 1397, 2580 | Light83 | yes | 0.0042 | yes | 0.0022 | yes |
| the insert printed DOUBLE | 1406, 2332 | Light84 | yes | 0.0011 | yes | 0.0045 | yes |
| baseball insert #1 before the drop targets | 1734, 2599 | Light85 | no | 0.0238 | yes | 0.0043 | yes |
| baseball insert #2 before the drop targets | 1870, 2728 | Light86 | no | 0.0231 | yes | 0.0034 | yes |
| baseball insert #3 before the drop targets | 2015, 2870 | Light87 | no | 0.0221 | yes | 0.0041 | yes |
| the round hole at the top right | 2662, 1198 | DropPost | yes | 0.0033 | yes | 0.0560 | no |
| the lower pop bumper opening | 1964, 1830 | Light40 | no | 0.0035 | yes | 0.0051 | yes |
| the right pop bumper opening | 2428, 1365 | Light41 | no | 0.0035 | yes | 0.0089 | yes |
| the lower pop bumper opening | 1964, 1830 | sw10 | yes | 0.0029 | yes | 0.0038 | yes |
| the upper standup target cut-out | 660, 2115 | sw105 | yes | 0.0036 | yes | 0.0339 (overruled) | yes |
| the slot in the top right lane | 2098, 809 | sw106 | yes | 0.0022 | yes | 0.0421 (overruled) | yes |
| the captive ball lane slot | 258, 2310 | sw107 | yes | 0.0032 | yes | none bound | yes |
| the right pop bumper opening | 2428, 1365 | sw11 | yes | 0.0079 | yes | 0.0892 (overruled) | yes |
| the ball hole at the upper left | 714, 1111 | sw110 | yes | 0.0019 | yes | 0.0016 | yes |
| the lower standup target cut-out | 421, 2733 | sw115 | yes | 0.0012 | yes | 0.0484 (overruled) | yes |
| the slanted slot at the right side | 2628, 2097 | sw116 | yes | 0.0009 | yes | none bound | yes |
| the left kicker-arm opening | 750, 4545 | sw12 | yes | 0.0039 | yes | 0.0072 | yes |
| the right kicker-arm opening | 2065, 4549 | sw13 | yes | 0.0068 | yes | 0.0162 | yes |
| the middle of the 3-bank opening | 2012.5, 2321.5 | sw17 | yes | 0.0007 | yes | 0.0040 | yes |
| the grooved ball hole at the right side | 2449, 3445 | sw21 | yes | 0.0005 | yes | 0.0380 (overruled) | yes |
| the ball hole at the top right | 2302, 481 | sw22 | yes | 0.0034 | yes | 0.0023 | yes |
| the last third of the 3-bank opening | 2157.5, 2428.5 | sw27 | no | 0.0019 | yes | 0.0054 | yes |
| the first third of the 3-bank opening | 1867.5, 2214.5 | sw7 | no | 0.0037 | yes | 0.0032 | yes |
| the left outlane slot | 256, 4629 | sw85 | yes | 0.0012 | yes | 0.0076 | yes |
| the right outlane slot | 2558, 4708 | sw86 | yes | 0.0034 | yes | 0.0076 | yes |
| the left return lane slot | 463, 4497 | sw95 | yes | 0.0015 | yes | 0.0070 | yes |
| the right return lane slot | 2351, 4637 | sw96 | yes | 0.0013 | yes | 0.0079 | yes |

Reads that only serve as controls: a round lamp-socket hole at 717, 4736 (Gi1); a round lamp-socket hole at 988, 1413 (Gi10); a round lamp-socket hole at 541, 1411 (Gi11); a round lamp-socket hole at 233, 1767 (Gi12); a round lamp-socket hole at 269, 616 (Gi13); a round lamp-socket hole at 2462, 102 (Gi14); a round lamp-socket hole at 2855, 568 (Gi15); a round lamp-socket hole at 529, 292 (Gi16); a round lamp-socket hole at 250, 3225 (Gi17); a round lamp-socket hole at 594, 5093 (Gi18); a round lamp-socket hole at 2183, 5117 (Gi19); a round lamp-socket hole at 605, 4576 (Gi2); a round lamp-socket hole at 1981, 798 (Gi23); a round lamp-socket hole at 2214, 799 (Gi24); a round lamp-socket hole at 2651, 2484 (Gi25); a round lamp-socket hole at 2208, 4582 (Gi3); a round lamp-socket hole at 2098, 4742 (Gi4); a round lamp-socket hole at 259, 3740 (Gi5); a round lamp-socket hole at 2572, 3700 (Gi6); a round lamp-socket hole at 2651, 2982 (Gi7); a round lamp-socket hole at 2250, 2289 (Gi8); a round lamp-socket hole at 1840, 1413 (Gi9); a flipper pivot hole at 923, 5274 (LeftFlipper); the upper left flipper pivot hole at 349, 3501 (LeftFlipper1); a flipper pivot hole at 1888, 5277 (RightFlipper).
