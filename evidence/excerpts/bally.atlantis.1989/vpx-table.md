# Atlantis - retained table geometry

The retained table is `Atlantis (Bally 1989) w VR Room v2.0.vpx` (157,622,272 bytes, SHA-256 `50567f5b924e8e5c600b057a65083d7e19266090ef7b60c3e662995c22d07076`), copied from the local table library. Its info block names it "Atlantis" by Herweh and UnclePaulie, version 2.0. `vpxtool git:v0.33.3` extracted 2,891 files totalling 192,868,197 bytes, canonical manifest `fc3d76fee5bdbb375aca853190640aac8e3e4cd075f671f95cb35c8cf278c2b4`. Normalized: x = raw x / 964, y = raw y / 2000, rounded to six places.

The embedded script (SHA-256 `c41c17e9386ef2d6ee5dcf2adc0806006bdd7ef4e9ffe2ff09d7f81470967a4d`) binds the same switches, coils and lamps as the pinned corpus script of [runtime-bindings.md](runtime-bindings.md).

The objects are frozen in `tools/seeds/bally/atlantis-1989-spatial.json`; `tools/atlantis_spatial_seed.py --check` rebuilds that seed and this file from the extraction.

## Objects

| Object | Devices | Point | Raw x | Raw y | x | y |
|---|---|---|---:|---:|---:|---:|
| Bumper.Bumper17 | switch.17, solenoid.4 | center | 498.6691 | 465.4974 | 0.517292 | 0.232749 |
| Bumper.Bumper18 | switch.18, solenoid.5 | center | 599.8871 | 637.8804 | 0.622290 | 0.318940 |
| Bumper.Bumper19 | switch.19, solenoid.6 | center | 699.6231 | 466.3836 | 0.725750 | 0.233192 |
| Flasher.l85 | lamp.85 | middle of the drag points' extent | 604.2252 | 9.7036 | 0.626790 | 0.004852 |
| Flipper.LeftFlipper | solenoid.48 | center | 279.0944 | 1652.8894 | 0.289517 | 0.826445 |
| Flipper.RightFlipper | solenoid.46 | center | 601.8287 | 1652.5254 | 0.624304 | 0.826263 |
| HitTarget.sw25 | switch.25 | position | 66.3828 | 908.0797 | 0.068862 | 0.454040 |
| HitTarget.sw26 | switch.26 | position | 62.2347 | 956.9356 | 0.064559 | 0.478468 |
| HitTarget.sw27 | switch.27 | position | 57.7791 | 1006.9768 | 0.059937 | 0.503488 |
| HitTarget.sw28 | switch.28 | position | 793.3218 | 946.7718 | 0.822948 | 0.473386 |
| HitTarget.sw29 | switch.29 | position | 798.1041 | 997.1674 | 0.827909 | 0.498584 |
| HitTarget.sw30 | switch.30 | position | 801.9631 | 1047.3628 | 0.831912 | 0.523681 |
| HitTarget.sw33 | switch.33 | position | 288.4074 | 520.7656 | 0.299178 | 0.260383 |
| HitTarget.sw34 | switch.34 | position | 274.7779 | 571.7284 | 0.285039 | 0.285864 |
| HitTarget.sw35 | switch.35 | position | 261.5432 | 620.7162 | 0.271310 | 0.310358 |
| Kicker.BallRelease | switch.48 | center | 798.4854 | 1750.3782 | 0.828304 | 0.875189 |
| Kicker.kSaucerKicker | solenoid.11 | center | 335.0543 | 201.2933 | 0.347567 | 0.100647 |
| Kicker.kVUKKicker | solenoid.1 | center | 600.5896 | 217.9153 | 0.623018 | 0.108958 |
| Kicker.sw44 | switch.44 | center | 207.0927 | 319.9724 | 0.214826 | 0.159986 |
| Kicker.sw46 | switch.46 | center | 669.3106 | 1832.106 | 0.694306 | 0.916053 |
| Kicker.sw47 | switch.47 | center | 735.1366 | 1788.7645 | 0.762590 | 0.894382 |
| Light.FlasherBulb13 | lamp.13 | center | 102.4765 | 49.6528 | 0.106303 | 0.024826 |
| Light.FlasherBulb91 | lamp.91 | center | 845.4155 | 211.8444 | 0.876987 | 0.105922 |
| Light.FlasherBulb92 | lamp.92 | center | 274.9442 | 133.8386 | 0.285212 | 0.066919 |
| Light.GIBulb10 | lamp.33 | center | 43.1132 | 928.7074 | 0.044723 | 0.464354 |
| Light.GIBulb10r | lamp.17 | center | 42.9051 | 827.7796 | 0.044507 | 0.413890 |
| Light.GIBulb11 | lamp.33 | center | 103.8549 | 685.4752 | 0.107733 | 0.342738 |
| Light.GIBulb11r | lamp.17 | center | 95.2227 | 661.3049 | 0.098779 | 0.330652 |
| Light.GIBulb12b | lamp.33 | center | 44.4159 | 591.7538 | 0.046075 | 0.295877 |
| Light.GIBulb12r | lamp.17 | center | 44.4159 | 570.0499 | 0.046075 | 0.285025 |
| Light.GIBulb13b | lamp.33 | center | 46.3889 | 428.4813 | 0.048121 | 0.214241 |
| Light.GIBulb13r | lamp.17 | center | 41.4562 | 406.2842 | 0.043004 | 0.203142 |
| Light.GIBulb14b | lamp.33 | center | 242.2172 | 631.5442 | 0.251263 | 0.315772 |
| Light.GIBulb14r | lamp.17 | center | 248.1364 | 611.1556 | 0.257403 | 0.305578 |
| Light.GIBulb15b | lamp.33 | center | 113.9669 | 248.7666 | 0.118223 | 0.124383 |
| Light.GIBulb15r | lamp.17 | center | 121.2016 | 225.7473 | 0.125728 | 0.112874 |
| Light.GIBulb16b | lamp.33 | center | 55.4322 | 94.8663 | 0.057502 | 0.047433 |
| Light.GIBulb16r | lamp.17 | center | 77.7938 | 81.7124 | 0.080699 | 0.040856 |
| Light.GIBulb17b | lamp.33 | center | 144.8786 | 57.3778 | 0.150289 | 0.028689 |
| Light.GIBulb17r | lamp.17 | center | 170.5286 | 50.1432 | 0.176897 | 0.025072 |
| Light.GIBulb19b | lamp.33 | center | 405.8854 | 238.6738 | 0.421043 | 0.119337 |
| Light.GIBulb19r | lamp.17 | center | 397.5709 | 316.3629 | 0.412418 | 0.158181 |
| Light.GIBulb20b | lamp.33 | center | 499.9437 | 230.3594 | 0.518614 | 0.115180 |
| Light.GIBulb20r | lamp.17 | center | 499.6838 | 251.9252 | 0.518344 | 0.125963 |
| Light.GIBulb21b | lamp.33 | center | 703.0149 | 228.4828 | 0.729269 | 0.114241 |
| Light.GIBulb21r | lamp.17 | center | 702.553 | 250.6549 | 0.728789 | 0.125327 |
| Light.GIBulb22b | lamp.33 | center | 819.5212 | 179.5193 | 0.850126 | 0.089760 |
| Light.GIBulb22r | lamp.17 | center | 827.7332 | 157.142 | 0.858644 | 0.078571 |
| Light.GIBulb23b | lamp.33 | center | 797.7597 | 242.135 | 0.827552 | 0.121068 |
| Light.GIBulb23r | lamp.17 | center | 820.753 | 240.2874 | 0.851404 | 0.120144 |
| Light.GIBulb24b | lamp.33 | center | 823.6272 | 308.2408 | 0.854385 | 0.154120 |
| Light.GIBulb24r | lamp.17 | center | 837.1768 | 328.1547 | 0.868441 | 0.164077 |
| Light.GIBulb25 | lamp.33 | center | 853.0024 | 811.9698 | 0.884857 | 0.405985 |
| Light.GIBulb25r | lamp.17 | center | 852.8402 | 781.7987 | 0.884689 | 0.390899 |
| Light.GIBulb26 | lamp.33 | center | 827.0487 | 884.8022 | 0.857934 | 0.442401 |
| Light.GIBulb26r | lamp.17 | center | 828.6709 | 858.3619 | 0.859617 | 0.429181 |
| Light.GIBulb27 | lamp.33 | center | 837.9169 | 1004.9999 | 0.869208 | 0.502500 |
| Light.GIBulb27r | lamp.17 | center | 836.9436 | 979.8572 | 0.868199 | 0.489929 |
| Light.GIBulb28 | lamp.33 | center | 836.1326 | 1072.8037 | 0.867357 | 0.536402 |
| Light.GIBulb28r | lamp.17 | center | 837.1058 | 1047.6611 | 0.868367 | 0.523831 |
| Light.GIBulb29 | lamp.33 | center | 819.6892 | 1169.4691 | 0.850300 | 0.584735 |
| Light.GIBulb29r | lamp.17 | center | 815.8442 | 1146.3992 | 0.846311 | 0.573200 |
| Light.GIBulb3 | lamp.33 | center | 212.3168 | 1463.9427 | 0.220246 | 0.731971 |
| Light.GIBulb30b | lamp.33 | center | 629.4906 | 770.9058 | 0.652999 | 0.385453 |
| Light.GIBulb30r | lamp.17 | center | 546.8649 | 698.4133 | 0.567287 | 0.349207 |
| Light.GIBulb4 | lamp.33 | center | 172.8107 | 1362.807 | 0.179264 | 0.681404 |
| Light.GIBulb7 | lamp.33 | center | 659.5267 | 1459.9045 | 0.684156 | 0.729952 |
| Light.GIBulb8 | lamp.33 | center | 700.9642 | 1359.4711 | 0.727141 | 0.679736 |
| Light.GIBulb9 | lamp.33 | center | 64.6514 | 1159.0723 | 0.067066 | 0.579536 |
| Light.GIBulb9r | lamp.17 | center | 64.6514 | 1132.8519 | 0.067066 | 0.566426 |
| Light.l1 | lamp.46 | center | 759.462 | 1272.9152 | 0.787824 | 0.636458 |
| Light.l10 | lamp.10 | center | 637.5136 | 83.8037 | 0.661321 | 0.041902 |
| Light.l11 | lamp.11 | center | 58.1233 | 1271.6454 | 0.060294 | 0.635823 |
| Light.l12 | lamp.12 | center | 424.533 | 858.7141 | 0.440387 | 0.429357 |
| Light.l15 | lamp.15 | center | 730.0847 | 853.6541 | 0.757349 | 0.426827 |
| Light.l18 | lamp.18 | center | 747.6269 | 155.3148 | 0.775547 | 0.077657 |
| Light.l19 | lamp.19 | center | 281.8209 | 1542.9098 | 0.292345 | 0.771455 |
| Light.l2 | lamp.2 | center | 456.4794 | 153.943 | 0.473526 | 0.076972 |
| Light.l20 | lamp.20 | center | 437.8835 | 1316.8373 | 0.454236 | 0.658419 |
| Light.l21 | lamp.21 | center | 473.9732 | 1228.1177 | 0.491673 | 0.614059 |
| Light.l22 | lamp.22 | center | 439.0117 | 1120.1783 | 0.455406 | 0.560089 |
| Light.l23 | lamp.23 | center | 342.8299 | 310.7719 | 0.355633 | 0.155386 |
| Light.l24 | lamp.24 | center | 480.3542 | 1582.2461 | 0.498293 | 0.791123 |
| Light.l25 | lamp.25 | center | 566.6617 | 83.4294 | 0.587823 | 0.041715 |
| Light.l26 | lamp.26 | center | 670.9438 | 97.525 | 0.696000 | 0.048763 |
| Light.l27 | lamp.27 | center | 824.2997 | 1273.6332 | 0.855083 | 0.636817 |
| Light.l3 | lamp.3 | center | 343.0675 | 438.1862 | 0.355879 | 0.219093 |
| Light.l30 | lamp.30 | center | 910.9677 | 258.0863 | 0.944987 | 0.129043 |
| Light.l31 | lamp.31 | center | 55.7522 | 711.1595 | 0.057834 | 0.355580 |
| Light.l34 | lamp.34 | center | 106.9284 | 822.0756 | 0.110922 | 0.411038 |
| Light.l35 | lamp.35 | center | 437.4221 | 1039.0737 | 0.453757 | 0.519537 |
| Light.l36 | lamp.36 | center | 292.6098 | 1203.4434 | 0.303537 | 0.601722 |
| Light.l37 | lamp.37 | center | 404.5091 | 1228.9861 | 0.419615 | 0.614493 |
| Light.l38 | lamp.38 | center | 597.5923 | 1543.193 | 0.619909 | 0.771597 |
| Light.l39 | lamp.39 | center | 342.8299 | 262.5183 | 0.355633 | 0.131259 |
| Light.l4 | lamp.4 | center | 578.1304 | 1205.1284 | 0.599720 | 0.602564 |
| Light.l40 | lamp.40 | center | 362.4282 | 1590.5425 | 0.375963 | 0.795271 |
| Light.l41 | lamp.41 | center | 602.0877 | 79.0636 | 0.624572 | 0.039532 |
| Light.l42 | lamp.42 | center | 600.1707 | 351.8381 | 0.622584 | 0.175919 |
| Light.l46 | lamp.46 | center | 121.1915 | 1269.3798 | 0.125717 | 0.634690 |
| Light.l47 | lamp.47 | center | 104.4167 | 422.3336 | 0.108316 | 0.211167 |
| Light.l5 | lamp.5 | center | 495.2464 | 1161.6134 | 0.513741 | 0.580807 |
| Light.l51 | lamp.51 | center | 211.6388 | 842.8569 | 0.219542 | 0.421428 |
| Light.l52 | lamp.52 | center | 124.6462 | 990.8633 | 0.129301 | 0.495432 |
| Light.l53 | lamp.53 | center | 732.0101 | 1015.704 | 0.759347 | 0.507852 |
| Light.l55 | lamp.55 | center | 308.0813 | 704.9698 | 0.319586 | 0.352485 |
| Light.l56 | lamp.56 | center | 499.6004 | 829.1846 | 0.518258 | 0.414592 |
| Light.l6 | lamp.6 | center | 383.265 | 1161.6643 | 0.397578 | 0.580832 |
| Light.l60 | lamp.60 | center | 107.8531 | 821.4158 | 0.111881 | 0.410708 |
| Light.l66 | lamp.66 | center | 424.533 | 858.7141 | 0.440387 | 0.429357 |
| Light.l67 | lamp.67 | center | 284.9112 | 913.2488 | 0.295551 | 0.456624 |
| Light.l68 | lamp.68 | center | 121.0394 | 1054.1124 | 0.125560 | 0.527056 |
| Light.l69 | lamp.69 | center | 738.868 | 1078.0122 | 0.766461 | 0.539006 |
| Light.l7 | lamp.7 | center | 342.7689 | 358.9597 | 0.355569 | 0.179480 |
| Light.l70 | lamp.70 | center | 340.7533 | 583.9061 | 0.353479 | 0.291953 |
| Light.l71 | lamp.71 | center | 400.0193 | 793.9701 | 0.414958 | 0.396985 |
| Light.l72 | lamp.72 | center | 550.7117 | 868.1635 | 0.571278 | 0.434082 |
| Light.l8 | lamp.8 | center | 497.8193 | 1649.3083 | 0.516410 | 0.824654 |
| Light.l82 | lamp.82 | center | 228.2315 | 754.9415 | 0.236755 | 0.377471 |
| Light.l83 | lamp.83 | center | 132.2109 | 928.3779 | 0.137148 | 0.464189 |
| Light.l84 | lamp.84 | center | 727.4271 | 952.5421 | 0.754592 | 0.476271 |
| Light.l86 | lamp.86 | center | 323.0205 | 644.0417 | 0.335084 | 0.322021 |
| Light.l87 | lamp.87 | center | 449.2746 | 794.7018 | 0.466052 | 0.397351 |
| Light.l88 | lamp.88 | center | 550.4926 | 918.6964 | 0.571050 | 0.459348 |
| Light.l9 | lamp.9 | center | 533.3091 | 97.2629 | 0.553225 | 0.048631 |
| Light.lp2 | lamp.78 | center | 441.1409 | 1724.8796 | 0.457615 | 0.862440 |
| Primitive.Flasherbase1 | lamp.77 | position | 456.1469 | -17.7554 | 0.473181 | -0.008878 |
| Primitive.Flasherbase2 | lamp.45 | position | 595.5167 | -17.5492 | 0.617756 | -0.008775 |
| Primitive.Flasherbase3 | lamp.62 | position | 731.5707 | -16.7195 | 0.758891 | -0.008360 |
| Primitive.Flasherbase4 | lamp.43 | position | 41.177 | 901.8266 | 0.042715 | 0.450913 |
| Primitive.Flasherbase5 | lamp.76 | position | 828.7944 | 931.1946 | 0.859745 | 0.465597 |
| Primitive.cprod | switch.22, solenoid.9 | position | 440.8201 | 1724.4474 | 0.457282 | 0.862224 |
| Spinner.sw36 | switch.36 | center | 753.1678 | 791.1921 | 0.781294 | 0.395596 |
| Trigger.sw12 | switch.12 | center | 456.0035 | 237.2117 | 0.473033 | 0.118606 |
| Trigger.sw13 | switch.13 | center | 746.0248 | 238.7231 | 0.773885 | 0.119362 |
| Trigger.sw16 | switch.16 | center | 908.7571 | 1751.2372 | 0.942694 | 0.875619 |
| Trigger.sw23 | switch.23 | center | 56.819 | 1377.5474 | 0.058941 | 0.688774 |
| Trigger.sw24 | switch.24 | center | 823.4706 | 1377.227 | 0.854223 | 0.688613 |
| Trigger.sw32 | switch.32 | center | 104.4645 | 823.514 | 0.108366 | 0.411757 |
| Trigger.sw38a | switch.38 | center | 122.88 | 1376.3057 | 0.127469 | 0.688153 |
| Trigger.sw38b | switch.38 | center | 759.1814 | 1377.3127 | 0.787533 | 0.688656 |
| Trigger.sw39 | switch.39 | center | 335.4465 | 200.8684 | 0.347974 | 0.100434 |
| Trigger.sw40 | switch.40 | center | 600.4697 | 217.2128 | 0.622894 | 0.108606 |
| Trigger.sw42 | switch.42 | center | 332.6671 | 265.8882 | 0.345090 | 0.132944 |
| Trigger.sw43 | switch.43 | center | 333.8263 | 206.6547 | 0.346293 | 0.103327 |
| Trigger.sw45a | switch.45 | center | 59.5572 | 274.4852 | 0.061781 | 0.137243 |
| Trigger.sw45b | switch.45 | center | 899.8946 | 158.9017 | 0.933501 | 0.079451 |
| Wall.sw1 | switch.1, solenoid.2 | mean of the drag points | 504.2249 | 713.7649 | 0.523055 | 0.356882 |
| Wall.sw2 | switch.2, solenoid.2 | mean of the drag points | 543.859 | 747.7475 | 0.564169 | 0.373874 |
| Wall.sw3 | switch.3, solenoid.2 | mean of the drag points | 583.6866 | 781.2748 | 0.605484 | 0.390637 |
| Wall.sw31a | switch.31 | mean of the drag points | 90.3437 | 1107.2622 | 0.093718 | 0.553631 |
| Wall.sw31b | switch.31 | mean of the drag points | 779.8207 | 1129.8666 | 0.808943 | 0.564933 |
| Wall.sw31c | switch.31 | mean of the drag points | 808.5306 | 330.362 | 0.838725 | 0.165181 |
| Wall.sw4 | switch.4, solenoid.2 | mean of the drag points | 624.3981 | 815.4365 | 0.647716 | 0.407718 |

Primitive.Flasherbase1, Primitive.Flasherbase2, Primitive.Flasherbase3 stand just behind the playfield's rear edge, on the back panel. The definition clamps their y to 0.

## How the script binds them

- Insert lamps: `Lampz.MassAssign(n)` binds each lamp's light, named `l` and the public address. Lamp 46 drives `l1` and `l46`. Every light is a glow under its insert without a bulb mesh.
- Lamp 78 drives `lp2` at the drain post, and the post itself.
- `LampzTimer_Timer` (4862-4920) flashes the domes: 77 to `Flasherbase1`, 45 to `Flasherbase2`, 62 to `Flasherbase3`, 43 to `Flasherbase4` and 76 to `Flasherbase5`. It flashes 13, 91 and 92 through the `FlasherBulb` lights of the same number (1421-1427).
- `SetGIIllumination` (1776) and `InitGI` (1518) split the bulbs by name: an `r` at the end is red, switched by 17 and 65; the others are white, switched by 33 and 81.
- `BallRelease`, the kicker that serves the ball, stands for switch 48 (617-618).
- Switches 39 and 40 close once a ball within 20 units of `sw39` or `sw40` has almost stopped; for 39 it must also be below z 75 (1164-1182). The kickers beside those triggers belong to coils 11 and 1.
- `l60`: the script lights this one and `l34`, both at the jackpot insert, with the jackpot flasher (60). The lamp drawing prints that bulb behind the left targets; [photos-undersides.md](photos-undersides.md) says why the table is followed.

## Not used

- `GIBulb1x`, `GIBulb2x`, `GIBulb5x`, `GIBulb6x`: bulbs under the inlanes that the author offers as an option (`EnableGIInlane`). The playfield scan shows solid wood there.
- `Drain`: catches the ball at (0.475, 0.969), in front of the outhole. It is not the switch 8 position.
- The table has no object for coils 3, 7, 8, 10, 12, 14 and 18, or for switches 8, 20, 21 and 37, that marks the part's position.
