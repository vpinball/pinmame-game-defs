# What the retained Popeye Saves the Earth table script binds

Source: `script.vbs` of `Popeye saves the Earth (Bally 1994) 1.1 JPJ - Mfuegemann - Team PP.vpx`, version 1.1, 1873 lines, SHA-256
f63f884b99cdd915dcce9dec00c62c5c0f6e5b0df610489358509bef097d8013. Read from the extraction; line numbers are the script's.

- ROM `pop_lx5` (175), `LoadVPM "01560000", "WPC.VBS", 3.1` (47), `.HandleMechanics = 0` (211).
- At the start 22 and 24 are 1, and 57 and 64 to 68 are 0 (288 to 295). Six balls lie in the trough.
- Lamps: `vpmMapLights` with two collections (232, 233), by the number of each light.
- Illumination: `UpdateGI` (452) switches the lights of string 0 and ignores the other four.

| Solenoid | Callback (70 to 97) |
| --- | --- |
| 1, 2, 8 | `bsRightPopper.SolOut`, `bsLeftPopper.SolOut`, `bsEscalatorPopper.SolOut` |
| 3 | `AutoPlunger` |
| 4 | `SolAnimalDiverter`, five kicker arms on the animal ramp that move together |
| 5 | `bsTrough.SolOut` |
| 6, 16 | `bsLockKickout.SolOut`; `SolLockupRelease`, which moves one ball from the lock to the kicker |
| 7 | `Solknocker` |
| 9 to 13 | commented out; the table's bumpers and slingshots act by themselves |
| 14, 15 | `LeftGate.Open`, `RightGate.Open` |
| 17 | the `cvpmMech` object of the wheel (280 to 284) |
| 18 to 24, 26 to 28 | one routine for each flasher |
| flippers | `SolLFlipper`, `SolRFlipper` on the lower coils (111, 112), `SolULFlipper`, `SolURFlipper` on the upper ones (134, 135) |

| Switch | Handler |
| --- | --- |
| 51 to 56 | trough (275) |
| 31, 32, 36 | poppers (259, 253, 247) |
| 45, 44, 43 | lock, in this order (265); 87 the lock kicker (269) |
| 81 | pulsed when the ball falls through the upper playfield's exit (352) |
| 46, 47, 48 | set from the wheel's angle when a ball leaves it, and back to 0 after 500 ms (755 to 798) |
| 37 | pulsed with them (795) |
| 76, 77 | pulsed by the slingshots (1079, 1062) |
| 23, 12 | launch and buy-in keys (868 to 881) |
| the other lanes, targets, gates and light barriers | 930 to 1055 |

The wheel's sectors, in rising angle, with the levels of 46, 47 and 48: OYL 0 1 1, Spinach Can 0 0 1, Lite Lock 0 1 0, 10 Million 0 0 0, 100 K 1 1 1, Spot Item 1 0 1, 2 Million 1 1 0, Spot Animal
1 0 0. The order is that of the label on the wheel, and the ROM awards the same for each of the eight codes.

**What the table does not show as the machine has it.** The three codes of the wheel stay at 0 until a ball leaves it; on the machine they change all the time while the wheel turns. The lines 892 to 926 hold
nine target routines of another game, which pulse 33 to 35, 41 to 43 and 49 to 51; the table has no such targets. Only one of the three illumination strings of the playfields is bound.
