# What the retained Hurricane table script binds

Source: `script.vbs` of `Hurricane (Williams 1991).vpx`, version 1.0.1 by Herweh (2019), 1710 lines, SHA-256
472acabfbdc40d0cc5bd1309c5b20ca252777d319665b6f68a753a3509d995c2. Read from the extraction; line numbers are the script's.

- ROM `hurr_l2` (132), `LoadVPM "01560000", "WPC.VBS", 3.50` (145), `UseSolenoids = 2` (112). `HandleMech` is 0 (115), but
  `.HandleMechanics = 1` (174) lets PinMAME clear the drop targets as well.
- `GICallback2` is `UpdateGI` (186). String 2 dims the lower half and string 4 the upper half of the table.
- Trough: `InitSw 0,18,17,16` (196) with three balls. The drain pulses 15 (248).
- Drop targets: 33, 34 and 35 (204).

| Solenoid | Callback (343 to 362) |
| --- | --- |
| 2 | `SolResetDropTargets` |
| 4 | `SolLeftJuggler` |
| 5 | `SolRightJuggler` |
| 6 | `SolWheelDrive` |
| 7 | knocker sound |
| 9 | `bsTrough.SolIn` |
| 10 | `bsTrough.SolOut` |
| 17 to 28 | flashers, commented Right Side, Top Right, All Scores 5X, Comet Mil, Jackpot, Ferris Wheel, Top Left, Bottom Left, Bottom Right, Jet Bumper, Dunk Dummy, Left Side |
| 31 | `TiltSol`, enables the flippers |

Solenoid 1 has no callback.

| Switch | Handler |
| --- | --- |
| 36, 25 | pulsed by the left and right slingshot (422, 439) |
| 42 to 45, 55 | pulsed by the targets (482 to 486) |
| 26, 27, 37, 38, 28 | on with the ball, off without it (489 to 500) |
| 51 to 53 | pulsed by the bumpers (503 to 505) |
| 31 | on with the ball, off without it (508, 509) |
| 61 to 64 | pulsed (516 to 519) |
| 56 | set by the left juggler's kicker (543) |

**Juggler.** Solenoid 4 clears 56 and moves the ball in a half circle from the left hole to the right one. Solenoid 5 kicks it
out of the right hole.

**Ferris wheels.** Solenoid 6 turns both wheels together, one degree for each timer step. A wheel takes a ball only while one of
its four slots stands at the entrance. The ball leaves each wheel after about 195 degrees: from the blue wheel over a short
ramp to the red one, and from the red one onto the left wire ramp. The same routine makes the bumpers and flippers live.

**What the table does not show as the machine has it.** Lamps 65 to 67 light the jet bumpers, which have no controlled lamps on
the machine. Switches 62 and 64 stand elsewhere on their ramps than on the machine. Lamp 85 uses the flasher holes of 24 and 25. The
flasher objects are light pictures whose positions mean nothing.
