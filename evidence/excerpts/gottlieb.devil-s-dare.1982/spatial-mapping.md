# Devil's Dare: table objects and their positions

Source: retained table `Devil_s Dare (Gottlieb 1982).vpx`, extracted with vpxtool git:v0.33.3. Playfield bounds 0, 0, 1116, 2186. Normalized x = x/1116, y = y/2186, rounded once to six decimals; x runs left to right, y from the rear to the apron.

Method: read from the extracted `gameitems` JSON with the repository's `_item_point` helper. "Used for" names the public address each object stands for in this definition.

| object | type | point taken | x | y | normalized x | normalized y | used for |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sw0 | HitTarget | position | 170.513 | 805.489 | 0.152789 | 0.368476 | switch 00 |
| sw1 | HitTarget | position | 467.257 | 908.959 | 0.418689 | 0.415809 | switch 01 |
| sw2 | HitTarget | position | 326.107 | 168.032 | 0.292211 | 0.076867 | switch 02 |
| sw3 | HitTarget | position | 982.374 | 907.681 | 0.880263 | 0.415225 | switch 03 |
| sw4 | HitTarget | position | 658.79 | 117.498 | 0.590314 | 0.05375 | switch 04 |
| Kicker | Kicker | center | 56.351 | 559.529 | 0.050494 | 0.25596 | switch 05, solenoid 2 |
| Hole | Kicker | center | 76.029 | 659.652 | 0.068126 | 0.301762 | switch 06, solenoid 3 |
| sw10 | HitTarget | position | 181.945 | 761.145 | 0.163033 | 0.348191 | switch 10 |
| sw11 | HitTarget | position | 513.141 | 926.204 | 0.459804 | 0.423698 | switch 11 |
| sw12 | HitTarget | position | 372.051 | 147.014 | 0.333379 | 0.067253 | switch 12 |
| sw13 | HitTarget | position | 982.374 | 960.692 | 0.880263 | 0.439475 | switch 13 |
| sw14 | HitTarget | position | 705.685 | 107.592 | 0.632334 | 0.049219 | switch 14, solenoid 1 |
| sw15 | Spinner | center | 274.25 | 522.25 | 0.245744 | 0.238907 | switch 15 |
| sw16 | Gate | center | 485.0 | 772.75 | 0.434588 | 0.3535 | switch 16 |
| sw20 | HitTarget | position | 193.724 | 710.911 | 0.173588 | 0.325211 | switch 20, solenoid 5 |
| sw21 | HitTarget | position | 559.949 | 943.141 | 0.501746 | 0.431446 | switch 21, solenoid 6 |
| sw22 | HitTarget | position | 418.565 | 124.66 | 0.375058 | 0.057027 | switch 22 |
| sw23 | HitTarget | position | 983.035 | 1015.477 | 0.880856 | 0.464537 | switch 23 |
| sw24 | HitTarget | position | 755.551 | 96.12 | 0.677017 | 0.043971 | switch 24 |
| sw25 | HitTarget | position | 850.349 | 101.922 | 0.761961 | 0.046625 | switch 25 |
| sw25a | HitTarget | position | 929.449 | 138.784 | 0.83284 | 0.063488 | switch 25 |
| sw26 | Spinner | center | 929.5 | 656.75 | 0.832885 | 0.300435 | switch 26 |
| sw30 | HitTarget | position | 203.771 | 660.677 | 0.182591 | 0.302231 | switch 30 |
| sw31 | HitTarget | position | 606.449 | 961.002 | 0.543413 | 0.439617 | switch 31 |
| sw32 | HitTarget | position | 469.072 | 101.196 | 0.420315 | 0.046293 | switch 32 |
| sw33 | HitTarget | position | 983.693 | 1071.647 | 0.881445 | 0.490232 | switch 33 |
| Bumper1 | Bumper | center | 489.049 | 486.799 | 0.438216 | 0.222689 | switch 34 |
| Bumper2 | Bumper | center | 642.607 | 345.052 | 0.575813 | 0.157846 | switch 34 |
| Bumper3 | Bumper | center | 689.495 | 555.458 | 0.617827 | 0.254098 | switch 34 |
| sw35a | Wall | drag_point_centroid | 568.251 | 920.945 | 0.509185 | 0.421292 | switch 35 |
| sw35b | Wall | drag_point_centroid | 853.528 | 591.921 | 0.76481 | 0.270778 | switch 35 |
| sw36 | Trigger | center | 975.428 | 1463.372 | 0.874039 | 0.669429 | switch 36 |
| sw40 | HitTarget | position | 215.436 | 612.517 | 0.193043 | 0.2802 | switch 40 |
| sw41 | HitTarget | position | 652.025 | 979.171 | 0.584252 | 0.447928 | switch 41 |
| sw42 | Trigger | center | 48.875 | 1547.586 | 0.043795 | 0.707953 | switch 42 |
| sw43 | Trigger | center | 114.233 | 1479.528 | 0.102359 | 0.67682 | switch 43 |
| sw44 | Trigger | center | 179.426 | 1491.717 | 0.160776 | 0.682396 | switch 44 |
| sw45 | HitTarget | position | 103.985 | 1104.424 | 0.093177 | 0.505226 | switch 45 |
| sw46 | HitTarget | position | 106.027 | 1195.745 | 0.095006 | 0.547001 | switch 46 |
| sw52a | Wall | drag_point_centroid | 320.582 | 396.006 | 0.28726 | 0.181156 | switch 52 |
| sw52b | Wall | drag_point_centroid | 691.897 | 744.704 | 0.619979 | 0.34067 | switch 52 |
| sw52c | Wall | drag_point_centroid | 964.068 | 1215.172 | 0.86386 | 0.555888 | switch 52 |
| LeftSlingShot | Wall | drag_point_centroid | 300.374 | 1518.233 | 0.269152 | 0.694526 | switch 52 |
| RightSlingShot | Wall | drag_point_centroid | 735.338 | 1509.289 | 0.658905 | 0.690434 | switch 52 |
| sw54 | Trigger | center | 914.558 | 1467.014 | 0.819496 | 0.671095 | switch 53 |
| sw53 | Trigger | center | 853.293 | 1524.48 | 0.764599 | 0.697383 | switch 54 |
| Drain | Kicker | center | 598.196 | 2073.655 | 0.536018 | 0.948607 | switch 55 |
| Lamp3 | Light | center | 521.465 | 1854.455 | 0.467263 | 0.848333 | lamp 3 |
| Lamp4 | Light | center | 897.573 | 946.3 | 0.804277 | 0.432891 | lamp 4 |
| Lamp5 | Light | center | 897.323 | 1005.987 | 0.804053 | 0.460195 | lamp 5 |
| Lamp7 | Light | center | 897.642 | 1064.704 | 0.804339 | 0.487056 | lamp 6 |
| Lamp6 | Light | center | 897.704 | 1120.223 | 0.804394 | 0.512453 | lamp 7 |
| Lamp15 | Light | center | 955.49 | 1366.6 | 0.856174 | 0.62516 | lamp 15 |
| l16a | Light | center | 487.813 | 488.216 | 0.437108 | 0.223338 | lamp 16 |
| l16b | Light | center | 643.889 | 346.815 | 0.576961 | 0.158653 | lamp 16 |
| l16c | Light | center | 685.37 | 556.593 | 0.614131 | 0.254617 | lamp 16 |
| Lamp17 | Light | center | 892.204 | 1365.828 | 0.799466 | 0.624807 | lamp 17 |
| Lamp18 | Light | center | 309.172 | 906.353 | 0.277036 | 0.414617 | lamp 18 |
| Lamp19 | Light | center | 316.552 | 851.751 | 0.283649 | 0.389639 | lamp 19 |
| Lamp20 | Light | center | 327.665 | 795.465 | 0.293607 | 0.363891 | lamp 20 |
| Lamp21 | Light | center | 340.748 | 740.442 | 0.30533 | 0.33872 | lamp 21 |
| Lamp22 | Light | center | 350.314 | 682.591 | 0.313901 | 0.312256 | lamp 22 |
| Lamp23 | Light | center | 745.174 | 262.086 | 0.667719 | 0.119893 | lamp 23 |
| Lamp24 | Light | center | 797.862 | 244.681 | 0.71493 | 0.111931 | lamp 24 |
| Lamp25 | Light | center | 856.792 | 236.268 | 0.767735 | 0.108082 | lamp 25 |
| Lamp26 | Light | center | 463.182 | 1055.768 | 0.415038 | 0.482968 | lamp 26 |
| Lamp27 | Light | center | 521.267 | 1089.343 | 0.467085 | 0.498327 | lamp 27 |
| Lamp28 | Light | center | 576.024 | 1120.723 | 0.516151 | 0.512682 | lamp 28 |
| Lamp29 | Light | center | 631.945 | 1139.121 | 0.566259 | 0.521098 | lamp 29 |
| Lamp30 | Light | center | 685.746 | 1151.481 | 0.614468 | 0.526753 | lamp 30 |
| Lamp31 | Light | center | 262.761 | 523.766 | 0.235449 | 0.2396 | lamp 31 |
| Lamp32 | Light | center | 922.802 | 765.732 | 0.826884 | 0.350289 | lamp 32 |
| Lamp33 | Light | center | 81.07 | 877.261 | 0.072643 | 0.401309 | lamp 33 |
| Lamp34 | Light | center | 129.356 | 998.633 | 0.11591 | 0.456831 | lamp 34 |
| Lamp35 | Light | center | 347.368 | 587.108 | 0.311262 | 0.268576 | lamp 35 |
| Lamp36 | Light | center | 168.727 | 1107.083 | 0.151189 | 0.506442 | lamp 36 |
| Lamp37 | Light | center | 169.727 | 1194.338 | 0.152085 | 0.546358 | lamp 37 |
| Lamp38 | Light | center | 463.165 | 1670.227 | 0.415022 | 0.764056 | lamp 38 |
| Lamp39 | Light | center | 558.854 | 1670.366 | 0.500765 | 0.76412 | lamp 39 |
| Lamp40a | Light | center | 193.515 | 1391.543 | 0.173401 | 0.63657 | lamp 40 |
| Lamp40b | Light | center | 850.073 | 1426.705 | 0.761714 | 0.652656 | lamp 40 |
| Lamp41 | Light | center | 136.828 | 1379.631 | 0.122606 | 0.631121 | lamp 41 |
| Lamp42 | Light | center | 732.505 | 1008.453 | 0.656366 | 0.461323 | lamp 42 |
| Lamp43 | Light | center | 746.683 | 929.268 | 0.669071 | 0.4251 | lamp 43 |
| Lamp44 | Light | center | 346.451 | 257.885 | 0.31044 | 0.117971 | lamp 44 |
| Lamp45 | Light | center | 402.244 | 232.595 | 0.360434 | 0.106402 | lamp 45 |
| Lamp46 | Light | center | 461.821 | 205.858 | 0.413818 | 0.094171 | lamp 46 |
| Lamp47 | Light | center | 517.549 | 176.584 | 0.463754 | 0.08078 | lamp 47 |

Lamp3 to Lamp47 are VPX Lights with `is_bulb_light` and `show_bulb_mesh` off and the playfield image as their texture, so each lights the artwork of an insert and shows no bulb. l16a, l16b and l16c are bulb lights without a mesh on the bumper centres.

Exchanged numbers: the table calls the outer right return lane sw54 and the inner one sw53, and binds the third right bottom insert to lamp 7 and the fourth to lamp 6. The table above already follows the manual's drawing and the ROM.

Not used: GI_1 to GI_18, bulbs with a rendered mesh, because the bare board has other holes and more of them; BallSaveA, BallSaveB and xLBallSaver, script-driven lights of a circuit without a public address; BallRelease (977.3, 1906.7) and Drain as coil positions, because the assembly drawing and the photographs put both coils elsewhere under the apron; sw16 and sw35a, because the switches' own holes in the board are 0.02 and 0.03 away.
