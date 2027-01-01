# Hook (Data East 1992): bindings of the retained table

Source: `script.vbs` (SHA-256 `6b23d8f033d410835918f25788ba0797a28f1488fee722ef52153aea15a11e51`) of `Hook (Data East 1992).vpx`, `VPX table by Javier v1.0`. Read from the file. `cGameName = "Hook_408"`, `HandleMech = 0`.

## Solenoid callbacks, lines 715-746

| Output | Callback |
| --- | --- |
| 1 | bsTrough.SolIn: the drain kicks its ball into the trough |
| 2 | bsTrough.SolOut: a ball leaves for the shooter lane |
| 3 | bsLVuk.SolOut: kicks the ball out of Sw51 |
| 4 | SolKickback: kicks the ball out of the front hole of the skill shot |
| 5 | dtLDrop.SolDropUp |
| 6 | bsUpperEject.SolOut: kicks the ball out of the scoop |
| 8 | knocker sound |
| 9, 12, 13, 14 | flash lamps |
| 11 | SolGI: on switches the general illumination off |
| 15 | SolAutoPlunge: the kicker in the left outlane |
| 22 | SolRdiv: opens the diverter on the ramp; a timer of the table closes it again after 1450 ms |
| 24 | SolFlash24, an address that nothing drives |
| 25 to 31 | flash lamps 1B to 7B |
| 46, 48 | right and left flipper |

32, flash lamp 8B, and 20 and 21 are commented out; 17 to 19 have no line. Bumpers and slingshots kick by themselves in the table.

## Switches, lines 844-886 and 1511-1785

| Switch | Object |
| --- | --- |
| 1 | vpmNudge.TiltSwitch |
| 10 | Drain |
| 13, 12, 11 | the trough's stack, 13 first |
| 14, 17 to 19, 21 to 24, 29 to 31, 50 | triggers, 1 while the ball is on them |
| 32 | the kicker of the skill shot's front hole |
| 20, 33 to 35, 41 to 46, 49 | targets and a wall, pulsed |
| 25 to 28 | the drop target bank |
| 36, 37, 40 | triggers on the ramps |
| 47 | a trigger below the skull's hole, pulsed; the ball goes on to the scoop |
| 48 | kicker Sw48b in the scoop |
| 51 | kicker Sw51 |
| 52, 53 | slingshots, pulsed |

The three bumpers pulse 33, 35 and 34, lines 1544-1546, which are the targets on the skull's right side. The manual and the ROM's switch test have the bumpers on 54, 55 and 56. This is a defect of the table.

## Lamps, lines 1838-1905

The lights Light1 to Light64 have the number of their lamp, with these exceptions: 13 drives Light12 a second time, 17 to 19 and 31 have no line, and 38 drives EyeR and 39 EyeL. The manual and the ROM's lamp test have the left eye on 38 and the right eye on 39.
