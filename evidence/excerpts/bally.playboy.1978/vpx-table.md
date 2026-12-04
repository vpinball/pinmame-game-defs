# Playboy - retained table geometry

The retained table is `Playboy (Bally 1978).vpx` (65,806,336 bytes, SHA-256 `fe8d6199fbeaf1b5ed7673e3420897fa2a7d2776f53898e2f5cc0daa473eb8f6`), copied from the local table library. Its info block names it "Playboy (Bally 1978)" by HiRez00, Apophis, table version 5.0, saved Wed Aug 27 09:44:05 2025 (save revision 446); its description reads "mods as of 8-25" and credits Teisen's insert, lighting and target adjustments, DGrimmReaper's VR assets and HauntFreaks's small adjustments. It was extracted with `vpxtool git:v0.33.3` into 1,525 files totalling 74,890,868 bytes, verified against the canonical extraction manifest `5fc91e7d76757343856a7c843d809b584b907f16f4d28cae6d843a1553102a69`. Its playfield bounds are `left=0 top=0 right=952 bottom=1980.3`, so x = raw_x / 952, y = raw_y / 1980.3, rounded to six places. Wall objects use the mean of their drag points; Light, Trigger, Bumper, Flipper and Kicker objects their stored centre; HitTarget objects their stored position.

The objects are frozen in `tools/seeds/bally/playboy-1978-spatial.json` so the curator reproduces without the table; `tools/playboy_spatial_seed.py --check` rebuilds both that seed and this excerpt from the extraction.

## Objects

Every object the definition places a device on, with the gameitem it was read from, and the `creditlight_prim` primitive lamp 59's note names. Switches sit on the objects the script binds, except 38 and 39, whose handlers it crosses; coils sit on the parts they drive, which the script does not always bind (the outhole kicker on `Drain`, while the trough serves from `BallRelease`; the bumpers and slingshot walls, which kick the ball themselves). The script excerpt quotes the lines.

| object | VPX type | gameitem | point | raw x | raw y | x | y |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Bumper1 | Bumper | `gameitems/Bumper.Bumper1.json` | center | 428.6974 | 685.6514 | 0.450312 | 0.346236 |
| Bumper2 | Bumper | `gameitems/Bumper.Bumper2.json` | center | 534.9598 | 494.9218 | 0.561933 | 0.249923 |
| Bumper3 | Bumper | `gameitems/Bumper.Bumper3.json` | center | 325.2851 | 492.8389 | 0.341686 | 0.248871 |
| creditlight_prim (image `Apron Credit`) | Primitive | `gameitems/Primitive.creditlight_prim.json` | position | 167.0278 | 1742.7811 | 0.175449 | 0.880059 |
| Drain | Kicker | `gameitems/Kicker.Drain.json` | center | 450.7759 | 1928.9008 | 0.473504 | 0.974045 |
| LeftFlipper | Flipper | `gameitems/Flipper.LeftFlipper.json` | center | 266.0275 | 1645.7545 | 0.279441 | 0.831063 |
| LeftSlingShot | Wall | `gameitems/Wall.LeftSlingShot.json` | drag_point_centroid | 221.1607 | 1417.4755 | 0.232312 | 0.715788 |
| RightFlipper | Flipper | `gameitems/Flipper.RightFlipper.json` | center | 595.7769 | 1646.0621 | 0.625816 | 0.831219 |
| RightSlingShot | Wall | `gameitems/Wall.RightSlingShot.json` | drag_point_centroid | 642.1913 | 1417.1265 | 0.674571 | 0.715612 |
| sw1 | Wall | `gameitems/Wall.sw1.json` | drag_point_centroid | 642.4169 | 624.4878 | 0.674808 | 0.315350 |
| sw17 | HitTarget | `gameitems/HitTarget.sw17.json` | position | 428.3944 | 775.9796 | 0.449994 | 0.391849 |
| sw18 | Trigger | `gameitems/Trigger.sw18.json` | center | 581.8602 | 290.6195 | 0.611198 | 0.146755 |
| sw19 | Trigger | `gameitems/Trigger.sw19.json` | center | 481.3775 | 291.5023 | 0.505649 | 0.147201 |
| sw2 | Wall | `gameitems/Wall.sw2.json` | drag_point_centroid | 657.3148 | 674.838 | 0.690457 | 0.340776 |
| sw20 | Trigger | `gameitems/Trigger.sw20.json` | center | 382.5451 | 290.6116 | 0.401833 | 0.146751 |
| sw21 | Trigger | `gameitems/Trigger.sw21.json` | center | 279.9122 | 289.8934 | 0.294025 | 0.146389 |
| sw22 | Trigger | `gameitems/Trigger.sw22.json` | center | 810.9933 | 1398.8909 | 0.851884 | 0.706404 |
| sw23 | Trigger | `gameitems/Trigger.sw23.json` | center | 49.6219 | 1403.1439 | 0.052124 | 0.708551 |
| sw24 | Trigger | `gameitems/Trigger.sw24.json` | center | 114.7002 | 1403.8231 | 0.120483 | 0.708894 |
| sw24a | Trigger | `gameitems/Trigger.sw24a.json` | center | 743.9958 | 1399.4177 | 0.781508 | 0.706670 |
| sw25 | HitTarget | `gameitems/HitTarget.sw25.json` | position | 67.4436 | 1100.6675 | 0.070844 | 0.555808 |
| sw26 | HitTarget | `gameitems/HitTarget.sw26.json` | position | 85.6936 | 1030.9966 | 0.090014 | 0.520626 |
| sw27 | HitTarget | `gameitems/HitTarget.sw27.json` | position | 104.5448 | 962.0154 | 0.109816 | 0.485793 |
| sw28 | HitTarget | `gameitems/HitTarget.sw28.json` | position | 123.0887 | 893.1528 | 0.129295 | 0.451019 |
| sw29 | HitTarget | `gameitems/HitTarget.sw29.json` | position | 141.5224 | 824.1577 | 0.148658 | 0.416178 |
| sw3 | Wall | `gameitems/Wall.sw3.json` | drag_point_centroid | 673.1171 | 725.6059 | 0.707056 | 0.366412 |
| sw30 | Trigger | `gameitems/Trigger.sw30.json` | center | 147.481 | 668.0625 | 0.154917 | 0.337354 |
| sw31 | Trigger | `gameitems/Trigger.sw31.json` | center | 807.0453 | 636.6559 | 0.847737 | 0.321495 |
| sw32 | Kicker | `gameitems/Kicker.sw32.json` | center | 44.6141 | 867.6107 | 0.046864 | 0.438121 |
| sw33 | Wall | `gameitems/Wall.sw33.json` | drag_point_centroid | 705.0783 | 716.3236 | 0.740628 | 0.361725 |
| sw4 | Wall | `gameitems/Wall.sw4.json` | drag_point_centroid | 687.6917 | 774.3874 | 0.722365 | 0.391046 |
| sw5 | Wall | `gameitems/Wall.sw5.json` | drag_point_centroid | 702.8033 | 824.8267 | 0.738239 | 0.416516 |

## Lamp lights

The Light each `Set Lights(n)` line binds. Every one is a bulb light (`is_bulb_light` true) that shows no bulb mesh, under the insert or feature it lights.

| lamp | light | gameitem | image | is_bulb_light | show_bulb_mesh | raw x | raw y | x | y |
| ---: | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | l1 | `gameitems/Light.l1.json` | pf | true | false | 322.3396 | 1515.1903 | 0.338592 | 0.765132 |
| 2 | l2 | `gameitems/Light.l2.json` | pf | true | false | 373.6518 | 1274.7928 | 0.392491 | 0.643737 |
| 3 | l3 | `gameitems/Light.l3.json` | pf | true | false | 540.1014 | 1464.1002 | 0.567333 | 0.739333 |
| 4 | l4 | `gameitems/Light.l4.json` | (blank) | true | false | 281.9221 | 192.0243 | 0.296137 | 0.096967 |
| 5 | l5 | `gameitems/Light.l5.json` | (blank) | true | false | 429.9576 | 870.6444 | 0.451636 | 0.439653 |
| 6 | l6 | `gameitems/Light.l6.json` | pf | true | false | 43.185 | 514.9855 | 0.045362 | 0.260054 |
| 7 | l7 | `gameitems/Light.l7.json` | pf | true | false | 43.0533 | 727.6213 | 0.045224 | 0.367430 |
| 8 | l8 | `gameitems/Light.l8.json` | pf | true | false | 210.0307 | 843.9298 | 0.220620 | 0.426163 |
| 9 | l9 | `gameitems/Light.l9.json` | pf | true | false | 137.0669 | 1119.4691 | 0.143978 | 0.565303 |
| 17 | l17 | `gameitems/Light.l17.json` | pf | true | false | 322.3396 | 1462.1898 | 0.338592 | 0.738368 |
| 18 | l18 | `gameitems/Light.l18.json` | pf | true | false | 487.1056 | 1275.2694 | 0.511666 | 0.643978 |
| 19 | l19 | `gameitems/Light.l19.json` | pf | true | false | 541.4135 | 1517.2863 | 0.568712 | 0.766190 |
| 20 | l20 | `gameitems/Light.l20.json` | (blank) | true | false | 382.8436 | 192.9065 | 0.402147 | 0.097413 |
| 21 | l21 | `gameitems/Light.l21.json` | pf | true | false | 78.4319 | 382.272 | 0.082386 | 0.193037 |
| 22 | l22 | `gameitems/Light.l22.json` | pf | true | false | 43.4385 | 567.801 | 0.045629 | 0.286725 |
| 23 | l23 | `gameitems/Light.l23.json` | pf | true | false | 430.2518 | 1181.0559 | 0.451945 | 0.596403 |
| 24 | l24 | `gameitems/Light.l24.json` | pf | true | false | 194.4801 | 913.2882 | 0.204286 | 0.461187 |
| 25 | l25 | `gameitems/Light.l25.json` | pf | true | false | 146.9753 | 666.8592 | 0.154386 | 0.336747 |
| 33 | l33 | `gameitems/Light.l33.json` | pf | true | false | 320.4899 | 1327.3644 | 0.336649 | 0.670285 |
| 34 | l34 | `gameitems/Light.l34.json` | pf | true | false | 539.3771 | 1275.6488 | 0.566573 | 0.644169 |
| 35 | l35 | `gameitems/Light.l35.json` | pf | true | false | 430.0954 | 1246.4629 | 0.451781 | 0.629431 |
| 36 | l36 | `gameitems/Light.l36.json` | (blank) | true | false | 485.1467 | 193.53 | 0.509608 | 0.097728 |
| 37 | l37 | `gameitems/Light.l37.json` | pf | true | false | 777.51 | 954.4961 | 0.816712 | 0.481996 |
| 38 | l38 | `gameitems/Light.l38.json` | pf | true | false | 43.3951 | 621.2563 | 0.045583 | 0.313718 |
| 39 | l39 | `gameitems/Light.l39.json` | pf | true | false | 498.7155 | 1211.4414 | 0.523861 | 0.611746 |
| 40 | l40 | `gameitems/Light.l40.json` | pf | true | false | 172.5554 | 981.4181 | 0.181256 | 0.495591 |
| 41 | l41 | `gameitems/Light.l41.json` | pf | true | false | 210.0967 | 582.8328 | 0.220690 | 0.294315 |
| 43 | l43 | `gameitems/Light.l43.json` | pf | true | false | 429.5114 | 1599.2616 | 0.451167 | 0.807586 |
| 44 | l44 | `gameitems/Light.l44.json` | pf | true | false | 810.1541 | 1260.8585 | 0.851002 | 0.636701 |
| 49 | l49 | `gameitems/Light.l49.json` | pf | true | false | 321.791 | 1275.1439 | 0.338016 | 0.643915 |
| 50 | l50 | `gameitems/Light.l50.json` | pf | true | false | 541.2709 | 1328.1914 | 0.568562 | 0.670702 |
| 51 | l51 | `gameitems/Light.l51.json` | pf | true | false | 432.8495 | 121.6244 | 0.454674 | 0.061417 |
| 52 | l52 | `gameitems/Light.l52.json` | (blank) | true | false | 584.2364 | 193.3382 | 0.613694 | 0.097631 |
| 53 | l53 | `gameitems/Light.l53.json` | pf | true | false | 592.5496 | 751.6768 | 0.622426 | 0.379577 |
| 54 | l54 | `gameitems/Light.l54.json` | pf | true | false | 43.0 | 674.358 | 0.045168 | 0.340533 |
| 55 | l55 | `gameitems/Light.l55.json` | pf | true | false | 358.4339 | 1211.7037 | 0.376506 | 0.611879 |
| 56 | l56 | `gameitems/Light.l56.json` | pf | true | false | 155.776 | 1050.7402 | 0.163630 | 0.530596 |
| 57 | l57 | `gameitems/Light.l57.json` | pf | true | false | 208.5 | 754.3207 | 0.219013 | 0.380912 |
| 59 | l59 | `gameitems/Light.l59.json` | (blank) | true | false | 167.0634 | 1742.5967 | 0.175487 | 0.879966 |
| 60 | l60 | `gameitems/Light.l60.json` | pf | true | false | 50.4249 | 1238.7393 | 0.052967 | 0.625531 |

Two of them light a feature rather than an insert: `l25` (lamp 25) lights the star rollover button, 0.000806 normalized from the `sw30` trigger of switch 30 that the button is, and `l59` (lamp 59) lights the apron's credit window, 0.000100 normalized from the `creditlight_prim` primitive whose image is `Apron Credit`.

## Objects not used

- `Trigger001`: a visible wire rollover in the Grotto lane beside the `sw32` kicker. The script names it nowhere; its only part is membership of the Rollovers collection, whose `Rollovers_Hit` plays a rollover sound. Switch 32 is read from the `sw32` kicker the script's saucer stack holds the ball in.
- `TriggerLF` and `TriggerRF`: invisible flipper physics helpers with no switch.
- `BallRelease`: the kicker the script's `bsTrough` kicks a new ball from (`bsTrough.InitKick BallRelease`); the machine has no trough, and its outhole kicker (7) acts at the outhole, the `Drain` kicker.
- The `GI_*`, `gi001`-`gi050` and `gi_extra_*` lights: general illumination; the script's UpdateMultipleLamps switches the GI_a, GI_b and GI_Extra collections from lamp 13, and none is a lamp output of its own.
- `pl1`-`pl4`: player lights the script copies from the back box lamps 15, 31, 47 and 63.
- `sw1a`-`sw5a` (walls) and `sw1p`-`sw5p` (primitives), which the script's DT1-DT5 arrays pair with the `sw1`-`sw5` walls, and the `psw17` and `psw25`-`psw29` primitives its ST arrays pair with the hit targets: animation parts the script moves. The `sw` walls and hit targets carry the switches.
