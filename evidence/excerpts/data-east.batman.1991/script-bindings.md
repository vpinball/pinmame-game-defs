# Batman (Data East 1991): bindings of the retained table

Source: `script.vbs` (SHA-256 `f78f6b40b92c6acef4febe659fd891620773aa6a18715d2ace0cfa6565c1c53b`) of `Batman (Data East 1991) VPW v1.1.vpx`. Read from the file. `cGameName = "btmn_106"`.

## Solenoid callbacks, lines 201-235

| Output | Callback |
| --- | --- |
| 1 | bsTrough.SolIn: the drained ball goes into the trough |
| 2 | bsTrough.SolOut |
| 3 | ScoopKickL: sw39 kicks the ball up and 39 opens |
| 4 | SolAutoPlungerIM |
| 6 | ScoopKickR: sw52 kicks the ball up, 52 and 53 open |
| 8 | Solknocker |
| 9 | Sol9: SetLamp 109 and a light of the backglass |
| 11 | Sol11: on sets lamp 111 to 0, the general illumination off |
| 12, 13, 14 | Sol12 to Sol14: SetLamp 112 to 114 |
| 16 | commented out, 'Bar Motor'; the mechanism of lines 336-347 reads 16 itself |
| 17 to 21 | commented out, bumpers and slingshots in the order of the manual's table: they kick by themselves |
| 22 | SolDiv, 'Ramp Diverter' |
| 25 to 32 | Sol25 to Sol28, SetLamp 129, Sol30, Sol31, Flash132: lamps 125 to 132 |
| 46, 48 | right and left flipper |

## Bar motor, lines 336-347 and 352-355

`cvpmMech`, one solenoid, Sol1 = 16, there and back, length 130, 50 steps. Switch 50 is closed at step 0, 51 at steps 47 to 49. The wall of 49 is up below step 25 and down from step 45 on (lines 808-822).

## Ramp diverter, lines 355 and 825-838

The wall RampDiverter is dropped at the start and while 22 is off. It stands while 22 is on. The blade DivP turns from 203 to 220 degrees.

## Switches

| Switch | Object | Lines |
| --- | --- | --- |
| 1 | vpmNudge.TiltSwitch | 284 |
| 10 to 13 | trough of three balls, entry 10, 13 is ejected first | 292-302 |
| 14 | plunger trigger | 330 |
| 47, 48 | LeftSlingShot, RightSlingShot, pulsed | 1180-1215 |
| 54 | Bumper1B, pulsed | 1216-1219 |
| 56 | Bumper2B, pulsed | 1221-1224 |
| 55 | Bumper3B, pulsed | 1226-1229 |
| 17, 18, 19, 21 to 24, 28, 29 | triggers, 1 while the ball is on them | 1243-1281 |
| 33 to 35, 41 to 43 | targets, pulsed | 1284-1286, 1458-1460 |
| 36, 37, 38 | the Joker's three openings, 1 while the ball is on them | 1336-1416 |
| 39 | sw39, 1 until output 3 kicks | 1441-1452 |
| 49 | sw49, pulsed | 1499-1500 |
| 52, 53 | sw52 sets 52; 53 is set when a ball in the kicker is below the board | 1511-1523, 4200-4213 |

Bumper2B is the front bumper, at x 0.396 and y 0.283 of the playfield, and Bumper3B the right one, at x 0.536 and y 0.200. The manual's drawing, the lamps 45 and 46, which the table itself places there, and the ROM's names have 55 at the front and 56 on the right. The table has the two crossed.

## Lamps, lines 1683-2005

Every used lamp 1 to 24, 30 to 49 and 55 to 64 has `Lampz.MassAssign` lines with lights of its own number. 25 to 29 stand in commented lines and in the flasher code. 50 to 53, the insert panel, and 54, the start button, have none. Flash lamps: 109, 112, 114, 125 to 128, 130 and 131 have lines; 113, 129 and 132 are set elsewhere.
