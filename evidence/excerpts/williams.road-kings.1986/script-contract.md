# Road Kings: what the retained table's script does

Source: `script.vbs` of `Road Kings (Williams 1986).vpx` by Sliderpoint, SHA-256
`df56365bf667525eaf600764cfe0149b904089e0c2bf054d2285747ee11a8328`. Read from the exact retained file. Neither pinned script
corpus has a Road Kings table, so this is the only script. It loads `S11.VBS`, runs `rdkng_l4` and sends the keys to
`vpmKeyDown`/`vpmKeyUp`. Two balls.

| Solenoid | Handler |
| ---: | --- |
| 1, 2 | `bsTrough.SolIn`, `bsTrough.SolOut` (`InitSw 40,41,42`, kicker `BallRelease`) |
| 3 | `bsLeft.SolOut` (`Kicker1`, switch 37, direction 239, strength 25) |
| 4 | `bsCenter.SolOut` (`Kicker2`, switch 38, direction 118, strength 22) |
| 5 | `RearGI`, commented "Rear playfield flashers": lights 26 and 27 and two walls |
| 6 | `SolKickback`, fires `Plunger1` |
| 7 | `vpmFlasher Array(Flash7, Flash1, Flash2, Flash3)`, "left bolt" |
| 8 | `vpmFlasher Array(Flash4, Flash5, Flash6, Flash8)`, "right bolt" |
| 9, 10 | `vpmSolGate Gate3`, `vpmSolGate Gate2` |
| 11 | `SolGI`: enabled turns the lights off |
| 12, 16 | none |
| 13 | knocker sound |
| 14 | `BoardGI`, "Mid-insert board flashers" |
| 15 | commented out |
| 17-22 | sounds of the slingshots and bumpers |
| 25 | `bsLeftLock.SolOut` (`LeftLock`, switch 34, direction 0, strength 60) |
| 26, 27 | `SolRampUp` sets switch 23 to 0, `SolRampDown` sets it to 1 |
| 28 | `dtDrop.SolDropUp` (`DropTarget`, switch 30) |
| `sLRFlipper`, `sLLFlipper` | the two flippers |

Switches: 9-17 pulse from `T9`-`T17`; 24-27 from the bumpers `Bumper1b` (24), `Bumper3b` (25), `Bumper2b` (26) and
`Bumper4b` (27); 43 and 44 from the slingshots; 31 from `Gate9`. 18-22, 28, 29, 35, 36, 39 and 54 follow the hit and unhit
events of `SW` triggers, 32 those of `Gate6`. 33 and 45 are written for `Rubber24` and `Rubber7`, which the table does not
contain, so they never close. 46 is not written.

`SW20` and its lamp `L20` stand in the left return lane and `SW21` and `L21` in the right one. The lamp drawing of the manual, the
ROM and the wires of the machine have 20 on the right and 21 on the left. The table is wrong here.
