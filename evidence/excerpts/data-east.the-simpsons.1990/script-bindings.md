# The Simpsons (Data East 1990): bindings of the retained table

Source: `script.vbs` (SHA-256 `3cf05b3db2ce7c5470032cb28f7382750796f61aaa3ce425794011c39c3940c5`) of `Simpsons, The (Data East 1990).vpx`, 32assassin, version 1.0. Read from the file. `cGameName = "simp"`, `HandleMechanics = 0`, `HandleKeyboard = 0`.

## Solenoid callbacks, lines 27-52

| Output | Callback |
| --- | --- |
| 1 to 7 | SetLamp 101 to 107, the flash lamps of side A |
| 8 | commented out, `8A Backglass only`; lamp 108 still exists and is never set |
| 9 | SetLamp 109 |
| 11 | PFGI: on switches the GI collection off |
| 12 to 15 | SetLamp 112 to 115 |
| 16 | kicksaver: fires Plunger1 |
| 22 | dtRDrop.SolDropUp |
| 25 | bsTrough.SolIn |
| 26 | bsTrough.SolOut |
| 27 | bsSaucer.SolOut |
| 28 | sw29Pop |
| 30 | sw37Pop |
| 31 | dtCDrop.SolDropUp |
| 32 | knocker sound |
| 46, 48 | right and left flipper |

17 to 21 have no callback: bumpers and slingshots kick by themselves in the table.

## Switches, lines 125-307 and 635-668

| Switch | Object |
| --- | --- |
| 1 | vpmNudge.TiltSwitch |
| 10, 11, 12, 13 | bsTrough.InitSw 10, 11, 12, 13 with three balls; Drain adds a ball |
| 14, 17, 18, 19, 20, 30, 49, 50, 51 | triggers, 1 while the ball is on them |
| 25, 26, 27 | stand-up targets, pulsed |
| 28 | bsSaucer, one ball, kicked out at 140 degrees |
| 29, 37 | kickers; the callback raises the ball and kicks it out at the top |
| 33, 34, 35 | dtCDrop |
| 36 | spinner, pulsed |
| 38, 39 | ramp gates, pulsed |
| 41 to 45 | dtRDrop |
| 46, 47, 48 | Bumper1, Bumper2, Bumper3, pulsed |
| 21, 22 | LeftSlingShot and RightSlingShot, pulsed, lines 635-668 |

## Lamps, lines 353-456

Lamps 1 to 3 drive two lights each (L1 and L1a to L3 and L3a). 4 to 11, 13 to 16, 25 to 44, 52 and 55 to 64 drive the light of the same number. 17 to 24, 49 and 51 drive flashers on the back wall and on the ramp, with a bulb cover for 49 and 51. The lines of 12 and 50 are commented out. 45 to 48, 53 and 54 have no line.
