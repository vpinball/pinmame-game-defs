# Strikes and Spares - retained table objects

Read from the vpxtool git:v0.33.3 extraction of `Strikes and Spares (Bally 1978).vpx` (32assassin, version 1.1). Playfield bounds: left 0, top 0, right 952, bottom 1974. x = (raw_x - 0) / (952 - 0), y = (raw_y - 0) / (1974 - 0), rounded to six places. Wall and Rubber objects use the mean of their drag points; HitTarget objects their stored position; every other object its stored centre.

Every object the definition, the photo register or the knowledge note uses:

| Object | Type | x | y | Normalized x | Normalized y | Light flags |
| --- | --- | --- | --- | --- | --- | --- |
| `BallRelease` | Kicker | 820.875 | 1687.6 | 0.862264 | 0.854914 | - |
| `BallReleaseGate` | Gate | 852.413 | 1690.03 | 0.895392 | 0.856143 | - |
| `Bumper1` | Bumper | 269.556 | 468.702 | 0.283147 | 0.237438 | - |
| `Bumper2` | Bumper | 584.667 | 474.444 | 0.614146 | 0.240347 | - |
| `Bumper3` | Bumper | 431.778 | 619.778 | 0.453548 | 0.313971 | - |
| `Drain` | Kicker | 420.942 | 1915.6 | 0.442166 | 0.970415 | - |
| `Gate` | Gate | 236.316 | 150.609 | 0.248231 | 0.076297 | - |
| `Gate1` | Gate | 691.555 | 134.25 | 0.726423 | 0.068009 | - |
| `GI_1` | Light | 684.002 | 1389.86 | 0.71849 | 0.704082 | bulb true, mesh true |
| `GI_2` | Light | 684.099 | 1391.97 | 0.718591 | 0.705151 | bulb true, mesh false |
| `GI_3` | Light | 169.028 | 1381.97 | 0.17755 | 0.700084 | bulb true, mesh true |
| `GI_4` | Light | 169.125 | 1384.08 | 0.177652 | 0.701153 | bulb true, mesh false |
| `GI_5` | Light | 44.724 | 809.772 | 0.046979 | 0.410219 | bulb true, mesh true |
| `GI_6` | Light | 44.8209 | 811.883 | 0.047081 | 0.411288 | bulb true, mesh false |
| `GI_7` | Light | 159.163 | 529.595 | 0.167188 | 0.268285 | bulb true, mesh true |
| `GI_8` | Light | 159.26 | 531.706 | 0.167289 | 0.269354 | bulb true, mesh false |
| `GI_9` | Light | 831.983 | 590.76 | 0.873932 | 0.299271 | bulb true, mesh true |
| `GI_10` | Light | 832.08 | 592.871 | 0.874034 | 0.30034 | bulb true, mesh false |
| `GI_11` | Light | 745.168 | 241.525 | 0.782739 | 0.122353 | bulb true, mesh true |
| `GI_12` | Light | 745.264 | 243.636 | 0.782841 | 0.123422 | bulb true, mesh false |
| `GI_13` | Light | 165.082 | 61.9745 | 0.173405 | 0.031395 | bulb true, mesh true |
| `GI_14` | Light | 165.179 | 64.0856 | 0.173507 | 0.032465 | bulb true, mesh false |
| `GI_15` | Light | 90.1049 | 133.005 | 0.094648 | 0.067379 | bulb true, mesh true |
| `GI_16` | Light | 90.2018 | 135.117 | 0.09475 | 0.068448 | bulb true, mesh false |
| `GI_17` | Light | 774.764 | 63.9476 | 0.813828 | 0.032395 | bulb true, mesh true |
| `GI_18` | Light | 774.861 | 66.0587 | 0.813929 | 0.033464 | bulb true, mesh false |
| `GI_19` | Light | 188.759 | 342.152 | 0.198276 | 0.173329 | bulb true, mesh true |
| `GI_20` | Light | 188.856 | 344.263 | 0.198378 | 0.174399 | bulb true, mesh false |
| `GI_21` | Light | 830.01 | 405.291 | 0.871859 | 0.205314 | bulb true, mesh true |
| `GI_22` | Light | 830.107 | 407.402 | 0.871961 | 0.206384 | bulb true, mesh false |
| `GI_23` | Light | 54.5894 | 914.345 | 0.057342 | 0.463194 | bulb true, mesh true |
| `GI_24` | Light | 54.6863 | 916.457 | 0.057444 | 0.464264 | bulb true, mesh false |
| `GI_25` | Light | 58.5355 | 1164.93 | 0.061487 | 0.590135 | bulb true, mesh true |
| `GI_26` | Light | 58.6324 | 1167.04 | 0.061589 | 0.591205 | bulb true, mesh false |
| `GI_27` | Light | 206.517 | 1470.75 | 0.216929 | 0.745063 | bulb true, mesh true |
| `GI_28` | Light | 206.613 | 1472.87 | 0.217031 | 0.746132 | bulb true, mesh false |
| `GI_29` | Light | 646.514 | 1476.67 | 0.679111 | 0.748061 | bulb true, mesh true |
| `GI_30` | Light | 646.611 | 1478.78 | 0.679213 | 0.749131 | bulb true, mesh false |
| `GI_31` | Light | 814.225 | 1064.3 | 0.855279 | 0.539159 | bulb true, mesh true |
| `GI_32` | Light | 814.322 | 1066.41 | 0.855381 | 0.540228 | bulb true, mesh false |
| `GI_33` | Light | 810.279 | 784.122 | 0.851134 | 0.397225 | bulb true, mesh true |
| `GI_34` | Light | 810.376 | 786.233 | 0.851235 | 0.398294 | bulb true, mesh false |
| `GI_35` | Light | 856.318 | 130.813 | 0.899494 | 0.066268 | bulb true, mesh true |
| `GI_36` | Light | 856.415 | 132.924 | 0.899595 | 0.067337 | bulb true, mesh false |
| `GI_Bumper_1` | Light | 266 | 471 | 0.279412 | 0.238602 | bulb true, mesh true |
| `GI_Bumper_2` | Light | 578 | 475 | 0.607143 | 0.240628 | bulb true, mesh true |
| `GI_LaneGuide_1` | Light | 383.182 | 275.249 | 0.402502 | 0.139437 | bulb true, mesh true |
| `GI_LaneGuide_2` | Light | 478.039 | 275.249 | 0.502142 | 0.139437 | bulb true, mesh true |
| `GI_LaneGuide_3` | Light | 579.125 | 274.77 | 0.608325 | 0.139195 | bulb true, mesh true |
| `GI_LaneGuide_222222` | Light | 283.841 | 275.188 | 0.298152 | 0.139406 | bulb true, mesh true |
| `l1` | Light | 387.312 | 1600.97 | 0.406841 | 0.811028 | bulb false, mesh false |
| `l2` | Light | 386.562 | 1506.84 | 0.406053 | 0.763345 | bulb false, mesh false |
| `l3` | Light | 386.312 | 1412.97 | 0.40579 | 0.71579 | bulb false, mesh false |
| `l4` | Light | 681.5 | 1121.06 | 0.715861 | 0.567914 | bulb false, mesh false |
| `l5` | Light | 680.5 | 1027.56 | 0.714811 | 0.520548 | bulb false, mesh false |
| `l6` | Light | 431.75 | 992.812 | 0.453519 | 0.502945 | bulb false, mesh false |
| `l7` | Light | 430.5 | 797 | 0.452206 | 0.403749 | bulb false, mesh false |
| `l8` | Light | 487.75 | 699.562 | 0.512342 | 0.354388 | bulb false, mesh false |
| `l9` | Light | 255.188 | 1077.22 | 0.268054 | 0.545704 | bulb false, mesh false |
| `l10` | Light | 537.938 | 1077.72 | 0.56506 | 0.545957 | bulb false, mesh false |
| `l12` | Light | 607.875 | 1235.5 | 0.638524 | 0.625887 | bulb false, mesh false |
| `l14` | Light | 55.75 | 1285.44 | 0.058561 | 0.651184 | bulb false, mesh false |
| `l17` | Light | 480.062 | 1601.91 | 0.504267 | 0.811503 | bulb false, mesh false |
| `l18` | Light | 479.188 | 1506.97 | 0.503348 | 0.763409 | bulb false, mesh false |
| `l19` | Light | 479.188 | 1412.72 | 0.503348 | 0.715663 | bulb false, mesh false |
| `l20` | Light | 678.75 | 930.812 | 0.712973 | 0.471536 | bulb false, mesh false |
| `l21` | Light | 432.5 | 157.25 | 0.454307 | 0.079661 | bulb false, mesh false |
| `l22` | Light | 374.5 | 893.938 | 0.393382 | 0.452856 | bulb false, mesh false |
| `l23` | Light | 544.5 | 797.438 | 0.571954 | 0.40397 | bulb false, mesh false |
| `l24` | Light | 600.5 | 699.188 | 0.630777 | 0.354198 | bulb false, mesh false |
| `l25` | Light | 327.312 | 1077.97 | 0.343816 | 0.546083 | bulb false, mesh false |
| `l26` | Light | 609.312 | 1078.59 | 0.640034 | 0.5464 | bulb false, mesh false |
| `l28` | Light | 606.5 | 930.625 | 0.63708 | 0.471441 | bulb false, mesh false |
| `l30` | Light | 809.125 | 1287.38 | 0.849921 | 0.652166 | bulb false, mesh false |
| `l33` | Light | 386.812 | 1553.97 | 0.406316 | 0.787218 | bulb false, mesh false |
| `l34` | Light | 386.312 | 1460.72 | 0.40579 | 0.739979 | bulb false, mesh false |
| `l35` | Light | 435.062 | 1653.84 | 0.456998 | 0.837813 | bulb false, mesh false |
| `l36` | Light | 678.875 | 835.438 | 0.713104 | 0.423221 | bulb false, mesh false |
| `l37` | Light | 529.375 | 156.5 | 0.556066 | 0.079281 | bulb false, mesh false |
| `l38` | Light | 488.75 | 893.688 | 0.513393 | 0.452729 | bulb false, mesh false |
| `l39` | Light | 260.625 | 698.938 | 0.273766 | 0.354072 | bulb false, mesh false |
| `l40` | Light | 483.312 | 1235.22 | 0.507681 | 0.625744 | bulb false, mesh false |
| `l41` | Light | 395.188 | 1077.97 | 0.415113 | 0.546083 | bulb false, mesh false |
| `L42` | Light | 430 | 615 | 0.451681 | 0.31155 | bulb true, mesh true |
| `l43` | Light | 434.562 | 1722.41 | 0.456473 | 0.872546 | bulb false, mesh false |
| `l44` | Light | 432.438 | 1330.16 | 0.454241 | 0.673838 | bulb false, mesh false |
| `l46` | Light | 119.625 | 1287.31 | 0.125657 | 0.652134 | bulb false, mesh false |
| `l49` | Light | 479.438 | 1554.22 | 0.503611 | 0.787345 | bulb false, mesh false |
| `l50` | Light | 478.812 | 1460.09 | 0.502954 | 0.739663 | bulb false, mesh false |
| `l51` | Light | 168.054 | 742.679 | 0.176527 | 0.37623 | bulb false, mesh false |
| `l52` | Light | 679.625 | 741.812 | 0.713892 | 0.375792 | bulb false, mesh false |
| `l53` | Light | 331.5 | 154 | 0.348214 | 0.078014 | bulb false, mesh false |
| `l54` | Light | 317.5 | 797.188 | 0.333508 | 0.403844 | bulb false, mesh false |
| `l55` | Light | 374.25 | 699.062 | 0.39312 | 0.354135 | bulb false, mesh false |
| `l56` | Light | 382.438 | 1236.72 | 0.40172 | 0.626504 | bulb false, mesh false |
| `l57` | Light | 467.688 | 1076.84 | 0.491268 | 0.545514 | bulb false, mesh false |
| `l58` | Light | 432.062 | 112.094 | 0.453847 | 0.056785 | bulb false, mesh false |
| `L59` | Light | 152.851 | 1735.62 | 0.160558 | 0.879238 | bulb true, mesh false |
| `l60` | Light | 256.562 | 1234.28 | 0.269498 | 0.625269 | bulb false, mesh false |
| `l62` | Light | 744.375 | 1288.19 | 0.781907 | 0.652577 | bulb false, mesh false |
| `LeftFlipper` | Flipper | 270.905 | 1645.79 | 0.284564 | 0.833734 | - |
| `LeftSlingShot` | Wall | 216.418 | 1420.27 | 0.22733 | 0.719488 | - |
| `RightFlipper` | Flipper | 595.671 | 1645.79 | 0.625705 | 0.833734 | - |
| `RightSlingShot` | Wall | 648.279 | 1429.14 | 0.680965 | 0.723983 | - |
| `RubberTemp1` | Rubber | 61.6234 | 1137.62 | 0.06473 | 0.576302 | - |
| `RubberTemp3` | Rubber | 113.432 | 816.787 | 0.119151 | 0.413773 | - |
| `sw1` | Trigger | 433.25 | 272.625 | 0.455095 | 0.138108 | - |
| `sw2` | Trigger | 529.25 | 272.375 | 0.555935 | 0.137981 | - |
| `sw3` | Trigger | 334.75 | 273.375 | 0.351628 | 0.138488 | - |
| `sw4` | Trigger | 748.39 | 1409.25 | 0.786124 | 0.713906 | - |
| `sw5` | Trigger | 122.75 | 1408 | 0.128939 | 0.713273 | - |
| `sw12` | HitTarget | 81.4506 | 970.164 | 0.085557 | 0.491471 | - |
| `sw17` | Trigger | 431 | 992.516 | 0.452731 | 0.502794 | - |
| `sw18` | Trigger | 374 | 893.766 | 0.392857 | 0.452769 | - |
| `sw19` | Trigger | 489 | 893.766 | 0.513655 | 0.452769 | - |
| `sw20` | Trigger | 317.5 | 797.391 | 0.333508 | 0.403947 | - |
| `sw21` | Trigger | 431 | 798.141 | 0.452731 | 0.404327 | - |
| `sw22` | Trigger | 544.5 | 797.766 | 0.571954 | 0.404137 | - |
| `sw23` | Trigger | 260.75 | 699.891 | 0.273897 | 0.354555 | - |
| `sw24` | Trigger | 374.25 | 698.891 | 0.39312 | 0.354048 | - |
| `sw25` | Spinner | 134.005 | 673.116 | 0.140761 | 0.340991 | - |
| `sw26` | Trigger | 488.75 | 700.391 | 0.513393 | 0.354808 | - |
| `sw27` | Trigger | 601.75 | 698.891 | 0.63209 | 0.354048 | - |
| `sw28` | HitTarget | 761.99 | 1124.17 | 0.80041 | 0.569489 | - |
| `sw29` | HitTarget | 765.112 | 1029.59 | 0.803689 | 0.521576 | - |
| `sw30` | HitTarget | 762.927 | 934.697 | 0.801393 | 0.473504 | - |
| `sw31` | HitTarget | 762.302 | 837.307 | 0.800738 | 0.424168 | - |
| `sw32` | Kicker | 698.274 | 342.701 | 0.733481 | 0.173607 | - |
| `sw33` | HitTarget | 763.141 | 743.371 | 0.801619 | 0.376581 | - |
| `sw34` | Trigger | 812.14 | 1411.38 | 0.853088 | 0.714982 | - |
| `sw35` | Trigger | 58 | 1408.75 | 0.060924 | 0.713652 | - |

The table has no object `sw13`, `sw14`, `sw8`, `sw36` or `sw37`. Its lights `l1` to `l62` are insert overlays with no bulb. `L42` is the only lamp on an output that it draws with a bulb and a bulb model.
