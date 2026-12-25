# Retained Orbitor 1 table

`Orbitor 1 (Stern 1982).vpx`, SHA-256 `5ec62465b12fdc3221dfb9029318d43f7aa34aad470f3250fef402e6387c5988`, table version 1.0 by 32assassin. Bounds 0 to 952 and 0 to 1974. The script runs `orbitor1` with `stern.vbs`. It is retained locally and not redistributed.

## Bindings

| Address | Binding |
| --- | --- |
| Solenoids 1, 2, 3 | Reset of the seven targets, the right bank and the left bank |
| Solenoid 4 | Ball out of the trough at `BallRelease` |
| Solenoid 5 | Ball out of the holder `sw35` |
| Solenoid 6 | Knocker |
| Solenoids 9 to 15 | Drop targets 32, 31, 30, 29, 28, 27 and 26 |
| Solenoid 18 | `SolRotor` |
| Solenoid 19 | Flippers enabled |
| Switches 4, 10 to 16, 19 to 24, 26 to 32 | Targets of the same number |
| Switch 5 | Spinner `sw5` |
| Switch 8 | Gates `sw8` and `sw8a` |
| Switch 9 | Either flipper key |
| Switches 17, 25 | `Bumper2`, `Bumper1` |
| Switch 18 | Trigger `sw18` in the shooter lane |
| Switches 33, 34 | Trough of two balls |
| Switch 35 | Ball holder |
| Switches 37, 38 | Walls `sw37`, `sw38` |
| Switches 39, 40 | `LeftSlingShot`, `RightSlingShot` |

## Where the table differs from the machine

- It turns the rotors with solenoid 18. The wire of the motor relay is on Q18, which is public 20. Public 18 is Q19, without a load.
- It holds switch 18 closed while a ball rests at the plunger, and its trigger reaches from y 1556 to 1728. The machine's contact is further up the lane. The ROM turns the shooter-lane indicator off when it closes.
- `Set Lights(10)=L10` and `Set Lights(26)=L26` exchange the inserts 2X and 3X. The object L10 lies on the insert printed 3X.
- Lights are bound to 38 and 52, which have no bulb.
- Three magnets that never switch off stand for the pull of the contoured playfield. The machine has no magnet.
- Its light objects miss the inserts of photographed boards by up to 0.022 of the playfield. Its playfield picture is painted for the table and is not a scan.
