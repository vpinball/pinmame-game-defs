# Sinbad: bindings of the two pinned corpus scripts

Both are files of sverrewl/vpxtable_scripts at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`. Transcribed by a
curator on 2026-12-24. Line numbers count CR, LF and CRLF each as one line end.

## `Sinbad_1.0.0.vbs`

SHA-256 `520bf08fdcdf154db3d25ea8b7efb9429a80e51c45a389faad081bf491cc3f9e`. A changed version of the retained table's script.

| Lines | Binding |
| --- | --- |
| 129, 132 | `cGameName="sinbad"`, UseSolenoids=2, UseLamps=0, UseGI=0; loads gts1.vbs |
| 138-140 | `WYTar=6`, `PTar=7`, `RTar=8` |
| 142-146 | solenoid 1 `bsTrough.SolOut`, 2 the knocker, 3, 4 and 5 the sounds `10pts`, `100pts` and `1000pts` |
| 147-148, 200, 208 | `sLLFlipper` turns LeftFlipper and Flipper2, `sLRFlipper` turns RightFlipper and Flipper1 |
| 149-151 | solenoid 6 raises the white and yellow targets, 7 the purple, 8 the red ones |
| 285 | tilt switch 4 |
| 290, 466 | the outhole on switch 66; `Drain_Hit` puts the ball there |
| 294 | TW1, TY1, TY2 on switches 20, 21, 24 |
| 298 | TP1, TP2, TP3 on switches 30, 31, 34 |
| 302 | TR1 to TR4 on switches 50, 51, 60, 61 |
| 378-379 | Bumper1 and Bumper2 pulse switch 14 |
| 383-390 | lanes: SW70 on 70, SW71 on 71, SW40 on 40, SW41 on 41, on at Hit and off at UnHit |
| 393-400 | the star buttons SW74a to SW74d on 74 |
| 402 | Spinner1 pulses switch 10 |
| 405, 408 | TargetSW41a and TargetSW41c pulse switch 41 |
| 411-412, 472-473 | SW44 and SW44b on 44 |
| 431-439 | SW54a to SW54h pulse switch 54 |
| 470-471 | SW40b on 40 |
| 536-566 | lamps 4-11 and 14-34, each to the light of its number |

It also adds a skill shot of its own, which is not a rule of the machine.

## `Sinbad (Gottlieb 1978) Designone Mod.vbs`

SHA-256 `7fdee81a82c9800676495c22a15f89e1ea72a847e5c71023fddbcdc502df0572`. The bindings are the same with these exceptions:

| Lines | Binding |
| --- | --- |
| 131-147 | the upper flippers are called LeftFlipper1 and RightFlipper1 |
| 305 | Bumper2 pulses switch 13 |
| 377, 957-1036 | six more rubbers pulse switch 54 |

Switch 13 is not wired in the machine: the chart prints "Not Used" and has "Pop Bumper Switches (2)" on 14. The ROM scores 100
points if the host closes 13, so the table's bumper scores all the same. The line is a mistake of that table.
