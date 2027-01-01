# Riverboat Gambler: what the scripts bind

## The retained table

Source: `script.vbs` of `Riverboat Gambler (Williams 1990) nFozzy-Fleep 1.0.vpx`, SHA-256 `c479f7579bd140041155f5a12fd41ee2c36a28e074577163350c07d93404c277`, 3768 lines. Read from the exact retained file. It loads `S11.VBS` and runs `rvrbt_l3`.

| Solenoid | Handler (lines 219-240) |
| ---: | --- |
| 1, 2 | `bsTrough.SolIn`, `SolBallRelease` (`bsTrough.InitSw 10, 13, 12, 11`, three balls) |
| 3, 4 | `SolDTBankLeft`, `SolDTBankMiddle`: the resets of 49-52 and 53-56 |
| 5, 8 | `SolRampRaise`, `SolRampLower` |
| 6 | `bsSlot.SolOut` (switch 44) |
| 7 | `SolKnocker` |
| 9, 32 | the right and the left back flasher |
| 10 | `PFGI`: energized turns the general illumination off |
| 13 | `SolRampDiverter`: swaps the diverter's two walls and lets the ball on 48 go |
| 14, 15 | the two phases of a `cvpmMech`, one turn 200 steps; 59 is closed on positions 15 and 0-6 of 16 |
| 23 | `vpmNudge.SolGameOn` |
| 25-31 | flashers: left and right kicker, left and right bank, standup targets, left and right ramp |

- 45 is written 1 when the ramp goes down and 0 when it goes up (lines 493-510). **45 is closed while the ramp is down.** The script changes it at once, without the ramp's travel.
- 14-20, 22-27, 39 and 42 follow the hit and unhit events of their triggers; 28-32, 33-37, 40, 43, 49-56 and 64 pulse. 64 has three rubbers.
- The locker kicks its ball at 44 to the rear, so that it runs back over the left ramp's upper part (`bsSlot.InitKick sw44, 0, 30`).
- 11 and 16, the wheel flashers, have no handler, and nothing writes the tilt.
- The cabinet's magna-save and flipper keys also write the four front buttons: 60 left and 63 right magna-save, 62 left and 61 right flipper key (lines 279-296).

## The corpus script

`Riverboat Gambler (Williams 1990) 1.0.vbs` of the pinned corpus `sverrewl/vpxtable_scripts` at `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, 1101 lines, SHA-256 `f49bc5cdf79b2ffdbe7c83e2220c1f3bae25d26217b79e3eb32b2b7193957b08`, is the script this table grew from. It binds the same solenoids
and switches to the same devices. Its unhit handler of 22 writes switch 2 by mistake (line 246).
