# Eight Ball - retained table geometry

The retained table is `Eight Ball  new plastics (Bally 1977).vpx` (22,024,192 bytes, SHA-256 `1a457d863c4d1950f3b4b7701062150a121d0235f9baaf80c5a95535afa6f8fe`), copied from the local table library. Its info block names it "Professional Pinball Player Challenger I" by 32assassin, table version 1.0, described as "Eight Ball-Bally re-skined with an original table design."; the first is a title left over from another table: the script runs `eightbll` and the playfield art, inserts and switches are Eight Ball's. It was extracted with `vpxtool git:v0.33.3` into 751 files totalling 25,925,175 bytes, verified against the canonical extraction manifest `d89011d75a450e48dd2f87121fc67c9206f8adf0b024b01f441cc017d95683ed`. Its playfield bounds are `left=0 top=0 right=952 bottom=1974`, so x = raw_x / 952, y = raw_y / 1974, rounded to six places. Wall objects use the mean of their drag points; Light, Trigger, Bumper, Flipper, Kicker and Spinner objects their stored centre; HitTarget objects their stored position; the KickBack plunger the point where its head ends its stroke (stored centre y minus stroke).

The objects are frozen in `tools/seeds/bally/eight-ball-1977-spatial.json` so the curator reproduces without the table; `tools/eight_ball_spatial_seed.py --check` rebuilds both that seed and this excerpt from the extraction.

## Objects

Every object the definition places a switch or coil on, with the gameitem it was read from. Switches sit on the objects the script binds; coils sit on the parts they drive.

| object | VPX type | gameitem | point | raw x | raw y | x | y |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Bumper1 | Bumper | `gameitems/Bumper.Bumper1.json` | center | 326.183 | 608.9136 | 0.342629 | 0.308467 |
| Bumper2 | Bumper | `gameitems/Bumper.Bumper2.json` | center | 537.358 | 572.2222 | 0.564452 | 0.289880 |
| Bumper3 | Bumper | `gameitems/Bumper.Bumper3.json` | center | 465.9506 | 770.0987 | 0.489444 | 0.390121 |
| Drain | Kicker | `gameitems/Kicker.Drain.json` | center | 425.5675 | 1904.3333 | 0.447025 | 0.964708 |
| KickBack | Plunger | `gameitems/Plunger.KickBack.json` | stroke_end (centre y 1799.7267 minus stroke 180) | 43.7077 | 1619.7267 | 0.045911 | 0.820530 |
| LeftFlipper | Flipper | `gameitems/Flipper.LeftFlipper.json` | center | 254.537 | 1610.4855 | 0.267371 | 0.815849 |
| LeftSlingShot | Wall | `gameitems/Wall.LeftSlingShot.json` | drag_point_centroid | 176.3911 | 1482.0851 | 0.185285 | 0.750803 |
| RightFlipper | Flipper | `gameitems/Flipper.RightFlipper.json` | center | 583.0513 | 1612.3684 | 0.612449 | 0.816803 |
| RightSlingShot | Wall | `gameitems/Wall.RightSlingShot.json` | drag_point_centroid | 646.4333 | 1397.8973 | 0.679027 | 0.708155 |
| sw17 | Spinner | `gameitems/Spinner.sw17.json` | center | 172.0469 | 903.603 | 0.180722 | 0.457752 |
| sw1a | Wall | `gameitems/Wall.sw1a.json` | drag_point_centroid | 654.8913 | 236.0858 | 0.687911 | 0.119598 |
| sw1b | Wall | `gameitems/Wall.sw1b.json` | drag_point_centroid | 150.5202 | 562.2099 | 0.158109 | 0.284807 |
| sw1c | Wall | `gameitems/Wall.sw1c.json` | drag_point_centroid | 676.6848 | 745.4225 | 0.710803 | 0.377620 |
| sw2 | HitTarget | `gameitems/HitTarget.sw2.json` | position | 191.6872 | 417.589 | 0.201352 | 0.211545 |
| sw25 | HitTarget | `gameitems/HitTarget.sw25.json` | position | 733.0317 | 482.2985 | 0.769991 | 0.244325 |
| sw26 | Trigger | `gameitems/Trigger.sw26.json` | center | 742.6276 | 1378.0175 | 0.780071 | 0.698084 |
| sw27 | HitTarget | `gameitems/HitTarget.sw27.json` | position | 803.9814 | 967.4782 | 0.844518 | 0.490111 |
| sw28 | HitTarget | `gameitems/HitTarget.sw28.json` | position | 64.7742 | 986.7312 | 0.068040 | 0.499864 |
| sw29 | Trigger | `gameitems/Trigger.sw29.json` | center | 581.2012 | 340.4214 | 0.610505 | 0.172453 |
| sw3 | Trigger | `gameitems/Trigger.sw3.json` | center | 793.125 | 362.5 | 0.833114 | 0.183637 |
| sw30 | Trigger | `gameitems/Trigger.sw30.json` | center | 480.7393 | 341.5 | 0.504978 | 0.172999 |
| sw31 | Trigger | `gameitems/Trigger.sw31.json` | center | 381.1987 | 342.4975 | 0.400419 | 0.173504 |
| sw32 | Trigger | `gameitems/Trigger.sw32.json` | center | 281.7393 | 341.8808 | 0.295945 | 0.173192 |
| sw33 | Trigger | `gameitems/Trigger.sw33.json` | center | 808.125 | 1375.2223 | 0.848871 | 0.696668 |
| sw34 | Trigger | `gameitems/Trigger.sw34.json` | center | 45.2546 | 1568.7902 | 0.047536 | 0.794727 |

## Lamp lights

The Light or Lights each `Set Lights(n)` or `Lights(n) = array(...)` line binds, with their stored bulb flags. None shows a bulb mesh, so each point is the insert it lights, not a measured socket.

| lamp | light | gameitem | image | is_bulb_light | show_bulb_mesh | raw x | raw y | x | y |
| ---: | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | L1 | `gameitems/Light.L1.json` | Playfield | false | false | 281.1741 | 192.0925 | 0.295351 | 0.097311 |
| 2 | L2 | `gameitems/Light.L2.json` | Playfield | false | false | 138.2599 | 1053.1909 | 0.145231 | 0.533531 |
| 3 | L3 | `gameitems/Light.L3.json` | Playfield | false | false | 281.4516 | 244.1228 | 0.295642 | 0.123669 |
| 4 | L4 | `gameitems/Light.L4.json` | Playfield | false | false | 174.0099 | 1091.9604 | 0.182783 | 0.553171 |
| 5 | L5 | `gameitems/Light.L5.json` | Playfield | false | false | 710.2509 | 888.2606 | 0.746062 | 0.449980 |
| 6 | L6 | `gameitems/Light.L6.json` | Playfield | false | false | 788.875 | 668.5199 | 0.828650 | 0.338663 |
| 7 | LightP01 | `gameitems/Light.LightP01.json` | Playfield | false | false | 264.375 | 1215.9886 | 0.277705 | 0.616002 |
| 8 | LightP05 | `gameitems/Light.LightP05.json` | Playfield | false | false | 599.7405 | 1216.8273 | 0.629980 | 0.616427 |
| 9 | LightP09 | `gameitems/Light.LightP09.json` | Playfield | false | false | 556.2404 | 1286.1501 | 0.584286 | 0.651545 |
| 10 | LightP13 | `gameitems/Light.LightP13.json` | Playfield | false | false | 390.125 | 1434.9886 | 0.409795 | 0.726945 |
| 11 | L11 | `gameitems/Light.L11.json` | Playfield | false | false | 793.8683 | 368.666 | 0.833895 | 0.186761 |
| 12 | L12 | `gameitems/Light.L12.json` | Playfield | false | false | 432.3371 | 963.232 | 0.454136 | 0.487959 |
| 17 | L17 | `gameitems/Light.L17.json` | Playfield | false | false | 380.9241 | 191.7601 | 0.400130 | 0.097143 |
| 18 | L18 | `gameitems/Light.L18.json` | Playfield | false | false | 743.6768 | 1033.6757 | 0.781173 | 0.523645 |
| 19 | L19 | `gameitems/Light.L19.json` | Playfield | false | false | 380.6466 | 244.565 | 0.399839 | 0.123893 |
| 20 | L20 | `gameitems/Light.L20.json` | Playfield | false | false | 708.1183 | 1072.9844 | 0.743822 | 0.543558 |
| 21 | L21 | `gameitems/Light.L21.json` | Playfield | false | false | 729.9062 | 832.8123 | 0.766708 | 0.421891 |
| 22 | L22 | `gameitems/Light.L22.json` | Playfield | false | false | 807.7045 | 612.9993 | 0.848429 | 0.310537 |
| 23 | LightP02 | `gameitems/Light.LightP02.json` | Playfield | false | false | 348.375 | 1215.7386 | 0.365940 | 0.615876 |
| 24 | LightP06 | `gameitems/Light.LightP06.json` | Playfield | false | false | 306.375 | 1289.4886 | 0.321822 | 0.653236 |
| 25 | LightP10 | `gameitems/Light.LightP10.json` | Playfield | false | false | 348.625 | 1361.9886 | 0.366203 | 0.689964 |
| 26 | LightP14 | `gameitems/Light.LightP14.json` | Playfield | false | false | 475.875 | 1430.5618 | 0.499869 | 0.724702 |
| 28 | L28 | `gameitems/Light.L28.json` | Playfield | false | false | 522.991 | 1066.9893 | 0.549360 | 0.540521 |
| 33 | L33 | `gameitems/Light.L33.json` | Playfield | false | false | 480.0917 | 191.5375 | 0.504298 | 0.097030 |
| 34 | L34 | `gameitems/Light.L34.json` | Playfield | false | false | 742.0099 | 1216.056 | 0.779422 | 0.616036 |
| 35 | L35 | `gameitems/Light.L35.json` | Playfield | false | false | 480.7016 | 244.0101 | 0.504939 | 0.123612 |
| 36 | L36 | `gameitems/Light.L36.json` | Playfield | false | false | 741.1448 | 1269.3734 | 0.778513 | 0.643046 |
| 37 | L37 | `gameitems/Light.L37.json` | Playfield | false | false | 749.1946 | 778.0928 | 0.786969 | 0.394171 |
| 38 | L38 | `gameitems/Light.L38.json` | Playfield | false | false | 807.5166 | 1247.312 | 0.848232 | 0.631870 |
| 39 | LightP03 | `gameitems/Light.LightP03.json` | Playfield | false | false | 434.125 | 1214.9886 | 0.456014 | 0.615496 |
| 40 | LightP07 | `gameitems/Light.LightP07.json` | Playfield | false | false | 391.625 | 1289.2386 | 0.411371 | 0.653110 |
| 41 | LightP11 | `gameitems/Light.LightP11.json` | Playfield | false | false | 434.375 | 1362.9886 | 0.456276 | 0.690470 |
| 42 | LightP15 | `gameitems/Light.LightP15.json` | Playfield | false | false | 432.3553 | 1503.3118 | 0.454155 | 0.761556 |
| 43 | L43 | `gameitems/Light.L43.json` | Playfield | false | false | 107.8239 | 1290.9757 | 0.113260 | 0.653990 |
| 43 | L43a | `gameitems/Light.L43a.json` | Playfield | false | false | 200.8531 | 975.1764 | 0.210980 | 0.494010 |
| 44 | L44 | `gameitems/Light.L44.json` | Playfield | false | false | 436.4988 | 1067.8815 | 0.458507 | 0.540973 |
| 49 | L49 | `gameitems/Light.L49.json` | Playfield | false | false | 581.3513 | 192.885 | 0.610663 | 0.097713 |
| 50 | L50 | `gameitems/Light.L50.json` | Playfield | false | false | 691.9579 | 579.9388 | 0.726847 | 0.293789 |
| 51 | L51 | `gameitems/Light.L51.json` | Playfield | false | false | 582.9791 | 243.8699 | 0.612373 | 0.123541 |
| 52 | L52 | `gameitems/Light.L52.json` | Playfield | false | false | 392.7129 | 444.0096 | 0.412514 | 0.224929 |
| 53 | L53 | `gameitems/Light.L53.json` | Playfield | false | false | 769.2313 | 722.4376 | 0.808016 | 0.365976 |
| 54 | L54 | `gameitems/Light.L54.json` | Playfield | false | false | 432.5083 | 1605.6791 | 0.454315 | 0.813414 |
| 55 | LightP04 | `gameitems/Light.LightP04.json` | Playfield | false | false | 516.0366 | 1216.9926 | 0.542055 | 0.616511 |
| 56 | LightP08 | `gameitems/Light.LightP08.json` | Playfield | false | false | 475.625 | 1289.2386 | 0.499606 | 0.653110 |
| 57 | LightP12 | `gameitems/Light.LightP12.json` | Playfield | false | false | 518.625 | 1361.9886 | 0.544774 | 0.689964 |
| 58 | L58 | `gameitems/Light.L58.json` | Playfield | false | false | 471.6273 | 446.354 | 0.495407 | 0.226117 |
| 59 | L59 | `gameitems/Light.L59.json` | (blank) | true | false | 152.8514 | 1735.6167 | 0.160558 | 0.879238 |
| 60 | L60 | `gameitems/Light.L60.json` | Playfield | false | false | 334.4218 | 1066.5228 | 0.351283 | 0.540285 |

`L11` is not used for a placement: the script binds lamp 11, the back box SHOOT AGAIN lamp, to a light under the bank shot rollover button (`sw3`), with the comment "Light is also Extra Ball Backglass".

## General illumination lights

The lights of the `GI` collection that show a bulb mesh. The table's other `GI_` lights stand beside them without a bulb and only add glow. They check the sockets measured on the photographs and place none.

| light | gameitem | raw x | raw y | x | y |
| --- | --- | ---: | ---: | ---: | ---: |
| GI_1 | `gameitems/Light.GI_1.json` | 644.4959 | 1443.6157 | 0.676991 | 0.731315 |
| GI_10 | `gameitems/Light.GI_10.json` | 826.8962 | 878.8761 | 0.868588 | 0.445226 |
| GI_11 | `gameitems/Light.GI_11.json` | 131.9704 | 1453.0225 | 0.138624 | 0.736080 |
| GI_12 | `gameitems/Light.GI_12.json` | 686.944 | 1361.8071 | 0.721580 | 0.689872 |
| GI_13 | `gameitems/Light.GI_13.json` | 85.8826 | 103.9945 | 0.090213 | 0.052682 |
| GI_14 | `gameitems/Light.GI_14.json` | 210.7036 | 67.5083 | 0.221327 | 0.034199 |
| GI_15 | `gameitems/Light.GI_15.json` | 718.6294 | 50.2255 | 0.754863 | 0.025443 |
| GI_16 | `gameitems/Light.GI_16.json` | 881.857 | 134.7197 | 0.926320 | 0.068247 |
| GI_2 | `gameitems/Light.GI_2.json` | 183.2335 | 1533.062 | 0.192472 | 0.776627 |
| GI_3 | `gameitems/Light.GI_3.json` | 818.1269 | 1087.5842 | 0.859377 | 0.550955 |
| GI_4 | `gameitems/Light.GI_4.json` | 62.2179 | 1091.0918 | 0.065355 | 0.552731 |
| GI_5 | `gameitems/Light.GI_5.json` | 197.2643 | 796.4452 | 0.207210 | 0.403468 |
| GI_6 | `gameitems/Light.GI_6.json` | 702.3731 | 696.4757 | 0.737787 | 0.352825 |
| GI_7 | `gameitems/Light.GI_7.json` | 719.9114 | 273.798 | 0.756209 | 0.138702 |
| GI_8 | `gameitems/Light.GI_8.json` | 174.4642 | 361.4905 | 0.183261 | 0.183126 |
| GI_9 | `gameitems/Light.GI_9.json` | 51.6948 | 899.9223 | 0.054301 | 0.455888 |
| GI_Bumper_1 | `gameitems/Light.GI_Bumper_1.json` | 325.7338 | 610.0987 | 0.342157 | 0.309067 |
| GI_Bumper_2 | `gameitems/Light.GI_Bumper_2.json` | 534.8805 | 570.637 | 0.561849 | 0.289076 |
| GI_Bumper_3 | `gameitems/Light.GI_Bumper_3.json` | 466.4803 | 767.9451 | 0.490000 | 0.389030 |
| GI_LaneGuide_1 | `gameitems/Light.GI_LaneGuide_1.json` | 532.2731 | 329.945 | 0.559110 | 0.167145 |
| GI_LaneGuide_2 | `gameitems/Light.GI_LaneGuide_2.json` | 330.1118 | 331.8139 | 0.346756 | 0.168092 |
| GI_LaneGuide_222222 | `gameitems/Light.GI_LaneGuide_222222.json` | 430.4477 | 326.4669 | 0.452151 | 0.165383 |
| GI_LaneGuide_3 | `gameitems/Light.GI_LaneGuide_3.json` | 231.056 | 330.8795 | 0.242706 | 0.167619 |
| GI_LaneGuide_4 | `gameitems/Light.GI_LaneGuide_4.json` | 631.0174 | 330.2565 | 0.662833 | 0.167303 |

## Objects not used

- `BallRelease`: the kicker in the shooter lane from which the script's `bsTrough` serves a ball; the machine has no trough, and its outhole kicker (7) acts at the outhole, the `Drain` kicker.
- `Gate1`, `Gate2` and `BallReleaseGate`: invisible one-way gates of the top arch and the shooter lane. The first two stand for the ball gates Figure II lists (A-1475-10 L., A-1475-9 R.); none has a switch.
- The `GI` collection's lights as placements: the script sets them on once when the table loads (`For each xx in GI:xx.State = 1`) and no lamp or solenoid output drives them.
- The `LED*` lights: the desktop view's score, credit and ball displays.
- `_star` and the rubbers, posts and plastics: scenery without a switch.
