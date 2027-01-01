# Banzai Run: what the scripts bind

## The retained table

Source: `script.vbs` of `Banzai Run (Williams 1988).vpx` by arconovum (FSS, 1.0 beta), SHA-256
`6467dd85efe0ebd4863802617b0923298d0150f6ea2d9cd46edc63fe8ed1c859`, 3877 lines. Read from the exact retained file. It loads `S11.VBS`
and runs `bnzai_l3`. Three balls, and two more that stay captive.

| Solenoid | Handler (lines 741-780) |
| ---: | --- |
| 1, 2 | `bsTrough.SolIn`, `bsTrough.SolOut` (`InitSw 9,10,11,12`) |
| 3 | `bsUPF.SolOut`, the ball popper of the upper playfield |
| 4 | `bsCannon.SolOut` |
| 5 | `SolFlipperPost` |
| 6 | `SolFreestyleKicker` |
| 7 | knocker sound |
| 8, 16 | `bsCE.SolOut`; `SolLeftEjectHole`, which works only while the lower playfield is in play |
| 9, 10, 11, 12 | `SolUpperFlipperRelay`, `SolLPFGIRelay`, `SolUPFGIRelay`, `SolenoidSelectRelay` |
| 13, 15 | `SolBallLifterMagnet`, `SolBallLifterMotorRelay` |
| 14 | `SolKickback` |
| 18, 20 | `SolSlingL`, `SolSlingR` |
| 22 | `SolUpperLampRelay`, empty |
| 23 | `FastFlips.TiltSol` |
| 25-32 | `SetLamp 125` to `SetLamp 132` |

- 5 works as a toggle (lines 856-880): one pulse raises the post and writes switch 50 to 0, the next lowers it and writes 50 to 1. **50 is
  closed while the post is down.**
- The lifter's switches come from a timer (1085-1125) that runs while 15 is on. One turn of eight steps writes 63 twice and 51 twice. The order in time
  is 63, 51, 51, 63, that is two closures of one switch and then two of the other. The magnet takes the ball only when 13 is closed, and then opens 13.
- Targets and roll-unders pulse: 18, 37-41, 43-48 from `Target_n`; 42-44, 47-49, 55-58 and 60-62 from `UPF_Switch_n`; 53 and 54 from
  `UPF_Gate_53` and `_54`; 52 from `UPF_Switch_52`. The bumpers pulse 27, 28 and 29, the spinners 21 and 22.
- 14-16, 19, 20, 23, 24, 26, 32, 33 and 35 follow the hit and unhit events of the triggers.
- The slingshots pulse 30 and 31 (lines 822 and 841). `vpmNudge` writes the plumb bob tilt. Nothing writes 2 or 59.

## The corpus script

`Banzai Run (Williams 1988) v600.vbs` of the pinned corpus `sverrewl/vpxtable_scripts` at `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, by jpsalas,
binds the same solenoids to the same devices. It also toggles the post with 5 and writes 50 closed while the post is down (lines 580-592), and it pulses
59 for a ball in the mouse hole (402). It is another table, and no position comes from it.
