# Back to the Future (Data East 1990): bindings of the retained table

Source: `script.vbs` (SHA-256 `33819082569953cec4239379cbd2e565086df737f1591004a88ccfee69a0c784`) of `Back To The Future (Data East 1990) 1.4.vpx`. Its head names a VP911 version by JPSalas, March 2011, and a VPX version by cyberpez. Read from the file. `cGameName = "bttf_a27"` (line 174), `UseSolenoids = 2` (175), `HandleMech = 0`, `.HandleKeyboard = 0` (210).

## Solenoid callbacks, lines 1938-1967

| Output | Callback |
| --- | --- |
| 1 to 6, 8, 9, 12 to 16 | SetLamp 101 to 106, 108, 109 and 112 to 116, the flash lamps |
| 7 | commented out, with the remark `center` |
| 11 | SolGi: on switches the general illumination off |
| 25 | kisort: kicks the ball from Drain into the trough |
| 26 | KickBallToLane: kicks the ball at switch 13 into the shooter lane |
| 27 | CRBallLock: opens the lock for a moment, so that the balls in it roll out |
| 28 | bsTR.SolOut: the saucer at switch 45 |
| 29 | KickBallUp: the up-kicker at switch 29 |
| 30 | ResetDrops |
| 32 | knocker sound |
| 46, 48 | right and left flipper |

10 and 17 to 21 have no callback: bumpers and slingshots kick by themselves in the table. 31 has none either.

## Switches

| Switch | Line | Object |
| --- | --- | --- |
| 1 | 225 | vpmNudge.TiltSwitch |
| 10 | 2063 | Drain, 1 while the ball is in it |
| 11, 12, 13 | 2038-2043 | Kicker3, Kicker2 and Kicker1; the balls move up from 11 to 13 |
| 14, 17, 18, 19, 20 | 1438-1611 | triggers, 1 while the ball is on them |
| 21, 22 | 1271, 1285 | LeftSlingShot and RightSlingShot, pulsed |
| 25, 26, 27 | 1823-1849 | stand-up targets, pulsed; a hit between two of them pulses both. Line 1847 pulses 326 instead of 26 |
| 28 | 1925 | spinner, pulsed |
| 29 | 1397 | kicker, 1 while the ball is in it |
| 30, 31 | 1605-1609 | triggers on the ramps, 1 while the ball is on them |
| 33 to 37 | 1860-1913 | stand-up targets, pulsed |
| 38, 39, 40 | 1141-1168 | triggers in the lock, 1 while a ball stands on them; 40 is the first that a ball passes |
| 41, 42, 43 | 233 | DTBank, the drop targets |
| 45 | 240 | bsTR, a saucer for one ball |
| 46, 47, 48 | 1363-1383 | Bumper1, Bumper2, Bumper3, pulsed |

The script never writes 15 and 16 itself.

## Lamps, lines 2290-2367

1 to 15, 17 to 32, 40 to 45, 49 to 55, 57 to 59 and 61 to 64 drive the light of the same number; those of 25 to 32 are called `l25d` to `l32d` and stand on the back wall. 34 to 39 drive flashers in the back box. 15, 46 to 48, 56 and 60 drive lights at the signs on the ramps. The lines of 16 and 33 are commented out.

## Flash lamps, lines 2370-2432

1, 2 and 3 drive four lights each below the ramps, `f1a` to `f1d`, `f2a` to `f2d` and `f3a` to `f3d`. 4 drives `f4a` at the lock, 5 `f5a`, 12 `f12a` and 16 `f16a` with their domes, 8 `f8ca` at the clock tower. 6 and 9 drive two lights each in the rear corners and further ones on the back wall. 13, 14 and 15 drive one light each.
