# Dungeons & Dragons - v2.4 table script

Script of `Dungeons and Dragons (Bally 1987) v.2.4.vpx`, extracted by `vpxtool git:v0.33.3`, SHA-256 `91dd57ecd10d4d9bd50a00e1b9786370dbbdefbe6632941740be75184bc5f1ef`. Line numbers count its own lines. The pinned corpus copy of v2.3.1 binds the same solenoid callbacks (lines 507-533).

| Lines | Binding |
|---|---|
| 216-218 | `If controller.Lamp(13)` flashes the middle dome (ObjLevel 2), `controller.Lamp(56)` the right one (3), `controller.Lamp(87)` the left one (1) |
| 221-223 | `Topper_FlasherLeft`, `Topper_FlasherRight` and `Topper_FlasherDragon` follow lamps 43, 60 and 44 |
| 337 | `vpmMapLights AllLights` "Lamp names are all messed up but the timer values are correct": a light's timer interval is its public lamp |
| 339-347 | Three balls are created at `sw46`, `sw47` and `sw48`; the three switches start at 1 |
| 349-350 | `pMillionRamp` starts up |
| 591-655 | The MagnaSave keys, or the flipper keys as an option, set `Controller.Switch(5)` and `Controller.Switch(7)` |
| 667-684 | `SolCallback`: 7 SolDTBank, 8 SolLeftKicker, 9 SolRightKicker, 10 SolLeftTeleporter, 11 SolRightTeleporter, 12 SolRelease, 14 SolDrain, 15 SolKnocker, 18 SolFlexsaveRight, 20 SolFlexsaveLeft, 19 vpmNudge.SolGameOn, sLRFlipper and sLLFlipper; `SolModCallback(17)` drives the G.I. |
| 859-893 | 14 kicks the ball from `sw8`, 12 from `sw48`, 8 and 9 from the two lair kickers |
| 902-989 | A ball in a teleport closes 31 and 32 (39 and 40 at the right) together and lowers the block; the coil's pulse raises it, opens the pair and kicks the ball out. The right capture lowers the million ramp, coil 11 raises it |
| 991-1007 | The million ramp turns between 0 and -23 degrees |
| 1016-1034 | 18 and 20 turn the `RightMagic` and `LeftMagic` flippers to their end position while they are on |

Public 17 is a switch strobe on this board, so it stays asserted while the ROM runs. The script's use of it for the general illumination is the table author's own, not the machine's wiring.
