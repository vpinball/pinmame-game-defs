# Super Mario Bros. retained-table objects

Source: `Super Mario Bros (Gottlieb 1992).vpx` (SHA-256 `e090f2219627f599582ddbba6d2be0875598e474534258e0536cdb6df1be8109`), vpxtool git:v0.33.3
extraction (manifest SHA-256 `a5d751a2d62d763714b5cf7f2b2ea8707d8d479c016eacf6c4613b19fdb7c51d`). Bounds left=0 top=0 right=952
bottom=2162; normalized x = x/952, y = y/2162, rounded to six places.

Each row is a placed object, the controller addresses placed on it and its coordinate as read from the extraction. An object with
a negative y stands on the back panel and is placed at y = 0. Solenoid 21 is not placed at an object: see
`machine-photographs.md`. The lights of the collection `GI` are `light1` to `light18`.

| Addresses | Object | x | y | Point | Normalized x | Normalized y |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| switch 10, solenoid 1 | Bumper `Bumper1` | 432.1313 | 735.9343 | stored centre | 0.453919 | 0.340395 |
| switch 11, solenoid 2 | Bumper `Bumper3` | 646.0525 | 680.8474 | stored centre | 0.678627 | 0.314916 |
| switch 12, solenoid 3 | Bumper `Bumper2` | 595.946 | 897.7511 | stored centre | 0.625994 | 0.415241 |
| switch 13, solenoid 4 | Wall `LeftSlingShot` | 226.5003475 | 1529.9654249999999 | drag-point mean | 0.237921 | 0.707662 |
| switch 14, solenoid 5 | Wall `RightSlingShot` | 645.9381175 | 1529.9654249999999 | drag-point mean | 0.678506 | 0.707662 |
| switch 16, solenoid 10 | Kicker `sw16a` | 125.7836 | 1163.4786 | stored centre | 0.132126 | 0.538149 |
| switch 17 | Trigger `sw17` | 782.78204 | 389.7181 | stored centre | 0.82225 | 0.180258 |
| switch 20 | HitTarget `sw20` | 403.91257 | 827.9294 | stored position | 0.424278 | 0.382946 |
| switch 21 | HitTarget `sw21` | 291.16257 | 484.23953 | stored position | 0.305843 | 0.223978 |
| switch 21 | HitTarget `sw21a` | 320.53757 | 484.11453 | stored position | 0.336699 | 0.22392 |
| switch 22 | HitTarget `sw22` | 588.3895 | 980.1794 | stored position | 0.618056 | 0.453367 |
| switch 23 | HitTarget `sw23` | 224.78893 | 863.387 | stored position | 0.236123 | 0.399346 |
| switch 24 | HitTarget `sw24` | 329.573 | 178.17929 | stored position | 0.34619 | 0.082414 |
| switch 26, solenoid 11 | Kicker `sw26a` | 749.5052 | 1161.2201 | stored centre | 0.787295 | 0.537105 |
| switch 27 | Kicker `sw27` | 638.18976 | 359.4325 | stored centre | 0.670367 | 0.16625 |
| switch 30, solenoid 6, solenoid 7 | Wall `sw30` | 437.512715 | 1846.9431 | drag-point mean | 0.459572 | 0.854275 |
| switch 32 | Trigger `sw32` | 900.47784 | 1923.4214 | stored centre | 0.94588 | 0.889649 |
| switch 33, solenoid 29 | Kicker `Drain` | 435.13675 | 2033.2189 | stored centre | 0.457076 | 0.940434 |
| switch 34 | Kicker `Slot3` | 627.25 | 1927.75 | stored centre | 0.658876 | 0.891651 |
| switch 36, solenoid 12 | Kicker `sw36` | 230.384 | 130.66 | stored centre | 0.242 | 0.060435 |
| switch 40 | Trigger `sw40` | 792.7421 | 366.69223 | stored centre | 0.832712 | 0.169608 |
| switch 41 | Trigger `sw41` | 54.81555 | 1646.5 | stored centre | 0.057579 | 0.761563 |
| switch 42 | Trigger `sw42` | 124.87805 | 1554.3438 | stored centre | 0.131174 | 0.718938 |
| switch 43 | Trigger `sw43` | 746.14105 | 1554.4688 | stored centre | 0.783762 | 0.718996 |
| switch 44 | Trigger `sw44` | 814.26605 | 1555.1562 | stored centre | 0.855321 | 0.719314 |
| switch 46 | Trigger `sw46` | 137.25 | 212.65625 | stored centre | 0.14417 | 0.098361 |
| solenoid 8 | Kicker `ballsaver` | 56.463963 | 1671.0925 | stored centre | 0.059311 | 0.772938 |
| solenoid 9 | Plunger `Plunger` | 901.0 | 2121.2158 | stored centre | 0.946429 | 0.981136 |
| solenoid 17 | Primitive `Prim_Dome2` | 197.87796 | 738.7823 | stored position | 0.207855 | 0.341712 |
| solenoid 18 | Primitive `Prim_Dome4` | 757.6127 | 1129.1964 | stored position | 0.795812 | 0.522293 |
| solenoid 19 | Light `F19` | 273.75 | 565.25 | stored centre | 0.287553 | 0.261448 |
| solenoid 20 | Light `F20` | 604.5 | 277.0 | stored centre | 0.634979 | 0.128122 |
| solenoid 20 | Light `F20a` | 688.5 | 300.0 | stored centre | 0.723214 | 0.13876 |
| solenoid 22 | Primitive `Prim_Dome5` | 261.80002 | -2.112833 | stored position | 0.275 | 0.0 |
| solenoid 23 | Primitive `Prim_Dome1` | 450.36926 | 401.97092 | stored position | 0.473077 | 0.185925 |
| solenoid 23 | Primitive `Prim_Dome6` | 476.0 | -2.112833 | stored position | 0.5 | 0.0 |
| solenoid 24 | Primitive `Prim_Dome3` | 855.80054 | 835.4347 | stored position | 0.89895 | 0.386418 |
| solenoid 24 | Primitive `Prim_Dome7` | 690.2 | -2.112833 | stored position | 0.725 | 0.0 |
| solenoid 25 | Primitive `Prim_Castle` | 648.4322 | 261.40723 | stored position | 0.681126 | 0.12091 |
| solenoid 28 | Kicker `Slot1` | 737.676 | 1860.4847 | stored centre | 0.77487 | 0.860539 |
| solenoid 31, emitter 1 | Light `light1` | 679.7187 | 1730.874 | stored centre | 0.71399 | 0.800589 |
| solenoid 31, emitter 2 | Light `light2` | 174.2031 | 1540.7472 | stored centre | 0.182986 | 0.712649 |
| solenoid 31, emitter 3 | Light `light3` | 699.46 | 1541.1073 | stored centre | 0.734727 | 0.712816 |
| solenoid 31, emitter 4 | Light `light4` | 826.83484 | 1229.9908 | stored centre | 0.868524 | 0.568913 |
| solenoid 31, emitter 5 | Light `light5` | 708.8263 | 550.2767 | stored centre | 0.744565 | 0.254522 |
| solenoid 31, emitter 6 | Light `light6` | 476.0651 | 424.7791 | stored centre | 0.500068 | 0.196475 |
| solenoid 31, emitter 7 | Light `light7` | 745.7682 | 325.00446 | stored centre | 0.78337 | 0.150326 |
| solenoid 31, emitter 8 | Light `light8` | 186.09534 | 713.1898 | stored centre | 0.195478 | 0.329875 |
| solenoid 31, emitter 9 | Light `light9` | 66.83356 | 1044.4727 | stored centre | 0.070203 | 0.483105 |
| solenoid 31, emitter 10 | Light `light10` | 56.70022 | 1283.7759 | stored centre | 0.059559 | 0.593791 |
| solenoid 31, emitter 11 | Light `light11` | 551.0973 | 372.46124 | stored centre | 0.578884 | 0.172276 |
| solenoid 31, emitter 12 | Light `light12` | 206.37006 | 1594.3495 | stored centre | 0.216775 | 0.737442 |
| solenoid 31, emitter 13 | Light `light13` | 193.8738 | 1729.8347 | stored centre | 0.203649 | 0.800109 |
| solenoid 31, emitter 14 | Light `light14` | 120.54092 | 1689.7155 | stored centre | 0.126619 | 0.781552 |
| solenoid 31, emitter 15 | Light `light15` | 666.863 | 1595.4861 | stored centre | 0.700486 | 0.737968 |
| solenoid 31, emitter 16 | Light `light16` | 381.5901 | 501.05066 | stored centre | 0.40083 | 0.231753 |
| solenoid 31, emitter 17 | Light `light17` | 753.0516 | 1690.7548 | stored centre | 0.791021 | 0.782033 |
| solenoid 31, emitter 18 | Light `light18` | 844.466 | 116.00086 | stored centre | 0.887044 | 0.053654 |
| solenoid 31, emitter 19 | Primitive `bulbcover1` | 86.632 | -1.172833 | stored position | 0.091 | 0.0 |
| solenoid 31, emitter 20 | Primitive `bulbcover2` | 143.752 | -1.172833 | stored position | 0.151 | 0.0 |
| solenoid 31, emitter 21 | Primitive `bulbcover3` | 200.87201 | -1.172833 | stored position | 0.211 | 0.0 |
| solenoid 31, emitter 22 | Primitive `bulbcover4` | 334.62802 | -1.172833 | stored position | 0.3515 | 0.0 |
| solenoid 31, emitter 23 | Primitive `bulbcover5` | 400.316 | -1.172833 | stored position | 0.4205 | 0.0 |
| solenoid 31, emitter 24 | Primitive `bulbcover6` | 553.588 | -1.172833 | stored position | 0.5815 | 0.0 |
| solenoid 31, emitter 25 | Primitive `bulbcover7` | 619.276 | -1.172833 | stored position | 0.6505 | 0.0 |
| solenoid 31, emitter 26 | Primitive `bulbcover8` | 757.792 | -1.172833 | stored position | 0.796 | 0.0 |
| solenoid 31, emitter 27 | Primitive `bulbcover9` | 814.91205 | -1.172833 | stored position | 0.856 | 0.0 |
| solenoid 31, emitter 28 | Primitive `bulbcover10` | 872.03204 | -1.172833 | stored position | 0.916 | 0.0 |
| lamp 0 | Light `l0` | 436.1955 | 1696.4307 | stored centre | 0.458189 | 0.784658 |
| lamp 1 | Light `l1` | 471.39764 | 1991.9308 | stored centre | 0.495166 | 0.921337 |
| lamp 2 | Light `l2` | 514.54535 | 1967.0378 | stored centre | 0.540489 | 0.909823 |
| lamp 3 | Light `l3` | 555.66754 | 1941.2065 | stored centre | 0.583684 | 0.897875 |
| lamp 4 | Light `l4` | 597.5216 | 1916.7845 | stored centre | 0.627649 | 0.886579 |
| lamp 5 | Light `l5` | 638.0879 | 1890.7733 | stored centre | 0.67026 | 0.874548 |
| lamp 6 | Light `l6` | 678.0793 | 1869.0101 | stored centre | 0.712268 | 0.864482 |
| lamp 7 | Light `l7` | 720.2013 | 1843.3444 | stored centre | 0.756514 | 0.852611 |
| lamp 10 | Light `l10` | 380.78442 | 1624.7102 | stored centre | 0.399984 | 0.751485 |
| lamp 11 | Light `l11` | 436.1851 | 1624.8932 | stored centre | 0.458178 | 0.751569 |
| lamp 12 | Light `l12` | 494.8977 | 1625.5776 | stored centre | 0.519851 | 0.751886 |
| lamp 13 | Light `l13` | 436.43152 | 1544.7368 | stored centre | 0.458436 | 0.714494 |
| lamp 14 | Light `l14` | 437.90698 | 1453.663 | stored centre | 0.459986 | 0.67237 |
| lamp 15 | Light `l15` | 438.08536 | 1397.2129 | stored centre | 0.460174 | 0.646259 |
| lamp 16 | Light `l16` | 437.38306 | 1337.3231 | stored centre | 0.459436 | 0.618558 |
| lamp 17 | Light `l17` | 437.57483 | 1276.7954 | stored centre | 0.459637 | 0.590562 |
| lamp 20 | Light `l20` | 257.79623 | 1423.2498 | stored centre | 0.270794 | 0.658302 |
| lamp 21 | Light `l21` | 227.38028 | 1365.443 | stored centre | 0.238845 | 0.631565 |
| lamp 22 | Light `l22` | 200.41551 | 1307.6682 | stored centre | 0.21052 | 0.604842 |
| lamp 23 | Light `l23` | 172.31679 | 1246.7317 | stored centre | 0.181005 | 0.576657 |
| lamp 24 | Light `l24` | 217.22398 | 1118.0245 | stored centre | 0.228176 | 0.517125 |
| lamp 25 | Light `l25` | 194.50648 | 1039.2985 | stored centre | 0.204314 | 0.480712 |
| lamp 26 | Light `l26` | 169.06909 | 987.35144 | stored centre | 0.177594 | 0.456684 |
| lamp 27 | Light `l27` | 140.56357 | 912.2655 | stored centre | 0.147651 | 0.421954 |
| lamp 30 | Light `l30` | 287.33597 | 1274.5118 | stored centre | 0.301823 | 0.589506 |
| lamp 31 | Light `l31` | 354.13254 | 1214.2653 | stored centre | 0.371988 | 0.56164 |
| lamp 32 | Light `l32` | 435.2472 | 1192.5789 | stored centre | 0.457192 | 0.551609 |
| lamp 33 | Light `l33` | 518.7266 | 1213.9722 | stored centre | 0.544881 | 0.561504 |
| lamp 34 | Light `l34` | 586.65546 | 1274.8309 | stored centre | 0.616235 | 0.589654 |
| lamp 35 | Light `l35` | 632.161 | 1390.1489 | stored centre | 0.664035 | 0.642992 |
| lamp 36 | Light `l36` | 663.3617 | 1327.689 | stored centre | 0.696809 | 0.614102 |
| lamp 37 | Light `l37` | 691.1307 | 1269.0768 | stored centre | 0.725978 | 0.586992 |
| lamp 40 | Light `l40` | 57.330814 | 1555.0487 | stored centre | 0.060221 | 0.719264 |
| lamp 41 | Light `l41` | 58.57548 | 1447.0006 | stored centre | 0.061529 | 0.669288 |
| lamp 42 | Light `l42` | 126.619736 | 1447.713 | stored centre | 0.133004 | 0.669617 |
| lamp 43 | Light `l43` | 746.2482 | 1448.2878 | stored centre | 0.783874 | 0.669883 |
| lamp 44 | Light `l44` | 816.2491 | 1447.2107 | stored centre | 0.857405 | 0.669385 |
| lamp 45 | Light `l45a` | 430.70142 | 732.3749 | stored centre | 0.452417 | 0.338749 |
| lamp 46 | Light `l46a` | 645.1459 | 682.15265 | stored centre | 0.677674 | 0.315519 |
| lamp 47 | Light `l47a` | 598.9235 | 886.9934 | stored centre | 0.629121 | 0.410265 |
| lamp 50 | Light `l50` | 459.72757 | 1067.6714 | stored centre | 0.482907 | 0.493835 |
| lamp 51 | Light `l51` | 478.55865 | 972.9362 | stored centre | 0.502688 | 0.450017 |
| lamp 52 | Light `l52` | 500.68677 | 880.51776 | stored centre | 0.525931 | 0.40727 |
| lamp 53 | Light `l53` | 521.298 | 786.46436 | stored centre | 0.547582 | 0.363767 |
| lamp 54 | Light `l54` | 534.7048 | 721.23956 | stored centre | 0.561665 | 0.333598 |
| lamp 55 | Light `l55` | 547.02264 | 652.4231 | stored centre | 0.574604 | 0.301768 |
| lamp 56 | Light `l56` | 570.4468 | 555.4812 | stored centre | 0.599209 | 0.256929 |
| lamp 57 | Light `l57` | 592.60754 | 457.4344 | stored centre | 0.622487 | 0.211579 |
| lamp 60 | Light `l60` | 266.12717 | 1060.129 | stored centre | 0.279545 | 0.490346 |
| lamp 61 | Light `l61` | 248.8696 | 971.94885 | stored centre | 0.261418 | 0.44956 |
| lamp 62 | Light `l62` | 298.69257 | 930.79877 | stored centre | 0.313753 | 0.430527 |
| lamp 63 | Light `l63` | 298.8159 | 882.33923 | stored centre | 0.313882 | 0.408113 |
| lamp 64 | Light `l64` | 299.0152 | 836.5058 | stored centre | 0.314092 | 0.386913 |
| lamp 65 | Light `l65` | 299.23138 | 787.1483 | stored centre | 0.314319 | 0.364083 |
| lamp 66 | Light `l66` | 297.70087 | 729.2453 | stored centre | 0.312711 | 0.337301 |
| lamp 67 | Light `l67` | 292.6757 | 646.19995 | stored centre | 0.307432 | 0.29889 |
| lamp 70 | Light `l70` | 386.4615 | 966.1812 | stored centre | 0.405947 | 0.446892 |
| lamp 71 | Light `l71` | 404.00665 | 888.8607 | stored centre | 0.424377 | 0.411129 |
| lamp 72 | Light `l72` | 551.8081 | 1115.8975 | stored centre | 0.57963 | 0.516141 |
| lamp 73 | Light `l73` | 577.76666 | 1043.0709 | stored centre | 0.606898 | 0.482456 |
| lamp 74 | Light `l74` | 632.9328 | 1152.0756 | stored centre | 0.664845 | 0.532875 |
| lamp 75 | Light `l75` | 666.3771 | 1079.0306 | stored centre | 0.699976 | 0.499089 |
| lamp 76 | Light `l76` | 681.4132 | 1020.5818 | stored centre | 0.71577 | 0.472054 |
| lamp 77 | Light `l77` | 708.5898 | 947.493 | stored centre | 0.744317 | 0.438248 |
| lamp 81 | Light `l81` | 643.43304 | 862.31555 | stored centre | 0.675875 | 0.398851 |
| lamp 82 | Light `l82` | 660.18304 | 828.80853 | stored centre | 0.69347 | 0.383353 |
| lamp 83 | Light `l83` | 676.7958 | 788.4861 | stored centre | 0.71092 | 0.364702 |
| lamp 84 | Light `l84` | 694.01263 | 752.22894 | stored centre | 0.729005 | 0.347932 |
| lamp 85 | Light `l85` | 711.25806 | 724.3502 | stored centre | 0.74712 | 0.335037 |
| lamp 86 | Light `l86` | 732.47186 | 681.7502 | stored centre | 0.769403 | 0.315333 |
| lamp 87 | Light `l87` | 746.3747 | 639.1205 | stored centre | 0.784007 | 0.295615 |
| lamp 90 | Light `l90` | 216.79048 | 338.71375 | stored centre | 0.227721 | 0.156667 |
| lamp 91 | Light `l91` | 220.90727 | 282.21362 | stored centre | 0.232045 | 0.130534 |
| lamp 92 | Light `l92` | 228.60027 | 223.76828 | stored centre | 0.240126 | 0.103501 |
| lamp 93 | Light `l93` | 294.64154 | 322.0406 | stored centre | 0.309497 | 0.148955 |
| lamp 94 | Light `l94` | 309.42755 | 255.37216 | stored centre | 0.325029 | 0.118118 |
| lamp 95 | Light `L95` | 362.799 | 335.92886 | stored centre | 0.381091 | 0.155379 |
| lamp 96 | Light `l96` | 385.20966 | 284.87082 | stored centre | 0.404632 | 0.131763 |
| lamp 97 | Light `l97` | 408.05502 | 232.65694 | stored centre | 0.428629 | 0.107612 |

Solenoid 21's light in the table, which is not used: Light `F21` at (111.0, 1087.2), normalized (0.1166, 0.5029).
