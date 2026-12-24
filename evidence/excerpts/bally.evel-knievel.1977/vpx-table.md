# Evel Knievel - retained table objects

Read from the vpxtool git:v0.33.3 extraction of `Evel Knievel (Bally 1977) HF 32A v4.0.1.vpx`. Playfield bounds: left 0, top 0, right 952, bottom 1974. x = (raw_x - 0) / (952 - 0), y = (raw_y - 0) / (1974 - 0), rounded to six places. Wall objects use the mean of their drag points; HitTarget objects their stored position; every other object its stored centre.

Every object the definition, the photo register or the knowledge note uses, and every light that no script line binds to a lamp:

| Object | Type | x | y | Normalized x | Normalized y | Light flags |
| --- | --- | --- | --- | --- | --- | --- |
| `BallRelease` | Kicker | 820 | 1681 | 0.861345 | 0.85157 | - |
| `Bumper1` | Bumper | 529.5 | 595 | 0.556197 | 0.301418 | - |
| `Bumper2` | Bumper | 309.25 | 659.625 | 0.324842 | 0.334157 | - |
| `Bumper3` | Bumper | 432.75 | 833.625 | 0.454569 | 0.422302 | - |
| `Bumper4` | Bumper | 324 | 297 | 0.340336 | 0.150456 | - |
| `Bumper5` | Bumper | 545.5 | 291.407 | 0.573004 | 0.147623 | - |
| `Drain` | Kicker | 428 | 1902 | 0.44958 | 0.963526 | - |
| `Gate` | Gate | 774.5 | 213.5 | 0.81355 | 0.108156 | - |
| `Gate1` | Gate | 855.7 | 1686.29 | 0.898845 | 0.854251 | - |
| `Gate2` | Gate | 117.125 | 287.625 | 0.12303 | 0.145707 | - |
| `Gate3` | Gate | 884.5 | 640 | 0.929097 | 0.324215 | - |
| `gi10` | Light | 204.5 | 1442 | 0.214811 | 0.730496 | bulb true, mesh false |
| `gi11` | Light | 678.662 | 1445.62 | 0.71288 | 0.732329 | bulb true, mesh false |
| `gi12` | Light | 892 | 907.48 | 0.936975 | 0.459716 | bulb true, mesh false |
| `gi13` | Light | 719.513 | 513.58 | 0.755791 | 0.260172 | bulb true, mesh true |
| `gi14` | Light | -25.5 | 846.48 | -0.026786 | 0.428814 | bulb true, mesh false |
| `GI_Bumper_4` | Light | 322.125 | 293.625 | 0.338367 | 0.148746 | bulb true, mesh true |
| `GI_Bumper_5` | Light | 541.125 | 291.625 | 0.568409 | 0.147733 | bulb true, mesh true |
| `L1` | Light | 386.15 | 1553.94 | 0.405619 | 0.787205 | bulb false, mesh false |
| `L10` | Light | 696.548 | 982.904 | 0.731668 | 0.497925 | bulb false, mesh false |
| `L17` | Light | 479.996 | 1554.12 | 0.504198 | 0.787294 | bulb false, mesh false |
| `L18` | Light | 480.733 | 1411.68 | 0.504971 | 0.715137 | bulb false, mesh false |
| `L19` | Light | 478.739 | 1268.24 | 0.502878 | 0.642473 | bulb false, mesh false |
| `L2` | Light | 386.356 | 1411.8 | 0.405836 | 0.715196 | bulb false, mesh false |
| `L20` | Light | 397.718 | 152.771 | 0.417771 | 0.077391 | bulb false, mesh false |
| `L20a` | Light | 363.488 | 1046.3 | 0.381815 | 0.530041 | bulb false, mesh false |
| `L22` | Light | 195.471 | 939.071 | 0.205326 | 0.47572 | bulb false, mesh false |
| `L23` | Light | 363.487 | 1129.7 | 0.381814 | 0.572288 | bulb false, mesh false |
| `L25` | Light | 659.774 | 251.48 | 0.69304 | 0.127396 | bulb false, mesh false |
| `L26` | Light | 713.048 | 1077.86 | 0.749 | 0.546028 | bulb false, mesh false |
| `L3` | Light | 385.483 | 1268.23 | 0.404919 | 0.642466 | bulb false, mesh false |
| `L33` | Light | 385.493 | 1482.57 | 0.404929 | 0.751049 | bulb false, mesh false |
| `L34` | Light | 385.976 | 1339.31 | 0.405437 | 0.678476 | bulb false, mesh false |
| `L36` | Light | 436.652 | 113.257 | 0.458668 | 0.057374 | bulb false, mesh false |
| `L36a` | Light | 435.195 | 1045.91 | 0.457138 | 0.529842 | bulb false, mesh false |
| `L37` | Light | 434.13 | 839.716 | 0.456019 | 0.425388 | bulb true, mesh false |
| `L38` | Light | 185.18 | 1011.59 | 0.194516 | 0.512457 | bulb false, mesh false |
| `L39` | Light | 434.894 | 1128.56 | 0.456821 | 0.571711 | bulb false, mesh false |
| `L4` | Light | 397.931 | 205.902 | 0.417995 | 0.104307 | bulb false, mesh false |
| `L40` | Light | 705.743 | 880.386 | 0.741327 | 0.445991 | bulb false, mesh false |
| `L41` | Light | 813.771 | 1319.3 | 0.854802 | 0.668337 | bulb false, mesh false |
| `L42` | Light | 727.335 | 1169.27 | 0.764007 | 0.592334 | bulb false, mesh false |
| `L43` | Light | 433.341 | 1690.71 | 0.45519 | 0.856488 | bulb false, mesh false |
| `L49` | Light | 480.243 | 1482.83 | 0.504457 | 0.751181 | bulb false, mesh false |
| `L4a` | Light | 291.695 | 1046.78 | 0.306403 | 0.530281 | bulb false, mesh false |
| `L5` | Light | 473.01 | 205.285 | 0.496859 | 0.103995 | bulb false, mesh false |
| `L50` | Light | 480.606 | 1339.58 | 0.504838 | 0.67861 | bulb false, mesh false |
| `L51` | Light | 432.845 | 1613.15 | 0.454669 | 0.817198 | bulb false, mesh false |
| `L52` | Light | 473.495 | 151.942 | 0.497369 | 0.076972 | bulb false, mesh false |
| `L52a` | Light | 506.222 | 1044.56 | 0.531746 | 0.529158 | bulb false, mesh false |
| `L53` | Light | 529.895 | 600.031 | 0.556612 | 0.303967 | bulb true, mesh false |
| `L53a` | Light | 309.42 | 662.815 | 0.325021 | 0.335772 | bulb true, mesh false |
| `L54` | Light | 173.284 | 1084.55 | 0.182021 | 0.549418 | bulb false, mesh false |
| `L55` | Light | 506.998 | 1129.01 | 0.532561 | 0.571941 | bulb false, mesh false |
| `L56` | Light | 147.092 | 698.594 | 0.154508 | 0.353898 | bulb false, mesh false |
| `L57` | Light | 56.1975 | 1316.47 | 0.059031 | 0.666906 | bulb false, mesh false |
| `L59` | Light | 152.851 | 1735.62 | 0.160558 | 0.879238 | bulb true, mesh false |
| `L5a` | Light | 577.401 | 1043.32 | 0.606514 | 0.528531 | bulb false, mesh false |
| `L7` | Light | 290.967 | 1129.75 | 0.305638 | 0.572314 | bulb false, mesh false |
| `L8` | Light | 578.37 | 1128.85 | 0.607532 | 0.571858 | bulb false, mesh false |
| `L9` | Light | 205.908 | 252.272 | 0.21629 | 0.127797 | bulb false, mesh false |
| `LeftFlipper` | Flipper | 260 | 1652.5 | 0.273109 | 0.837133 | - |
| `LeftSlingShot` | Wall | 220.508 | 1428.2 | 0.231626 | 0.723508 | - |
| `Light1` | Light | 720.204 | 514.101 | 0.756517 | 0.260436 | bulb true, mesh false |
| `Light13` | Light | 255.093 | 367.233 | 0.267955 | 0.186035 | bulb true, mesh false |
| `Light14` | Light | 148.427 | 361.115 | 0.155911 | 0.182936 | bulb true, mesh false |
| `Light15` | Light | 840 | 912 | 0.882353 | 0.462006 | bulb true, mesh false |
| `Light16` | Light | 856 | 1048 | 0.89916 | 0.530902 | bulb true, mesh false |
| `Light17` | Light | 94 | 88 | 0.098739 | 0.04458 | bulb true, mesh false |
| `Light18` | Light | 738.517 | 332.084 | 0.775753 | 0.168229 | bulb true, mesh false |
| `Light19` | Light | 871 | 111 | 0.914916 | 0.056231 | bulb true, mesh false |
| `Light2` | Light | 221.554 | 1522.54 | 0.232724 | 0.771296 | bulb true, mesh false |
| `Light23` | Light | 824.975 | 965.87 | 0.866571 | 0.489296 | bulb true, mesh false |
| `Light24` | Light | 698.501 | 360.793 | 0.73372 | 0.182773 | bulb true, mesh false |
| `Light25` | Light | 602.772 | 363.109 | 0.633164 | 0.183946 | bulb true, mesh false |
| `Light3` | Light | 646.835 | 1527.87 | 0.679449 | 0.773997 | bulb true, mesh false |
| `Light4` | Light | 216.22 | 1501.8 | 0.227122 | 0.760788 | bulb true, mesh false |
| `Light5` | Light | 651.576 | 1507.72 | 0.684428 | 0.76379 | bulb true, mesh true |
| `Light6` | Light | 129 | 120 | 0.135504 | 0.06079 | bulb true, mesh true |
| `Light7` | Light | 846 | 168 | 0.888655 | 0.085106 | bulb true, mesh true |
| `Light8` | Light | 38.3117 | 837.511 | 0.040243 | 0.424271 | bulb true, mesh true |
| `Light9` | Light | 53.908 | 1039.44 | 0.056626 | 0.526566 | bulb true, mesh true |
| `RightFlipper` | Flipper | 606 | 1659.5 | 0.636555 | 0.840679 | - |
| `RightSlingShot` | Wall | 651.349 | 1426.81 | 0.68419 | 0.722803 | - |
| `SW1` | HitTarget | 79.6877 | 1096.98 | 0.083706 | 0.555712 | - |
| `SW17` | HitTarget | 811.123 | 1136.97 | 0.85202 | 0.575972 | - |
| `SW18` | HitTarget | 794.623 | 1041.97 | 0.834688 | 0.527846 | - |
| `SW19` | HitTarget | 778.123 | 950.968 | 0.817356 | 0.481747 | - |
| `SW2` | HitTarget | 88.3345 | 1042.54 | 0.092788 | 0.528136 | - |
| `SW20` | Trigger | 655.567 | 363.317 | 0.688621 | 0.184051 | - |
| `SW21` | Trigger | 201.777 | 362.92 | 0.21195 | 0.18385 | - |
| `SW22` | HitTarget | 433.623 | 920.968 | 0.455486 | 0.466549 | - |
| `SW23` | Trigger | 811.473 | 1434.05 | 0.852388 | 0.726471 | - |
| `SW24` | Trigger | 58.6337 | 1433.71 | 0.06159 | 0.726297 | - |
| `SW26A` | HitTarget | 298.123 | 414.218 | 0.313154 | 0.209837 | - |
| `SW26B` | HitTarget | 564.623 | 410.468 | 0.593091 | 0.207937 | - |
| `SW29` | Kicker | 432.5 | 354.75 | 0.454307 | 0.179711 | - |
| `SW3` | HitTarget | 97.2648 | 987.75 | 0.102169 | 0.50038 | - |
| `sw30` | Spinner | 713.5 | 809.75 | 0.749475 | 0.410208 | - |
| `sw31` | Spinner | 111.5 | 608.5 | 0.117122 | 0.308257 | - |
| `SW32A` | Trigger | 122.5 | 1432.34 | 0.128676 | 0.725602 | - |
| `SW32B` | Trigger | 746.75 | 1433.18 | 0.784401 | 0.72603 | - |
| `SW4` | HitTarget | 106.17 | 932.5 | 0.111523 | 0.472391 | - |
| `SW5` | HitTarget | 115.14 | 877.201 | 0.120945 | 0.444377 | - |
