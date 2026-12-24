# VPinMAME core library: the parts the table relies on

`core.vbs`, `VPinMAMEDriverVer = 3.61`, SHA-256
`a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`. Read 2026-12-23. Line numbers are those of
the retained file.

| Lines | Member | What it does |
| --- | --- | --- |
| 948-970 | `cvpmBallStack.AddBall` | Destroys the ball that fell into the drain and queues it; without an entry switch it goes to the stack positions. |
| 924-946 | `cvpmBallStack.Update` | Moves the queued ball to the first position and sets that position's switch to True. |
| 974 | `cvpmBallStack.SolOut` | Kicks out on the rising edge only. |
| 990-1024 | `cvpmBallStack.KickOut` | Does nothing without a ball. Otherwise takes the ball out of position 1, sets its switch to False and creates the ball at the exit kicker. |
| 1032-1036 | `cvpmBallStack.InitNoTrough` | One ball, lying on the given switch from the start. |
| 1280-1294 | `cvpmDropTarget.Hit` | Drops the target's wall and sets its switch to True. The switch stays True. |
| 1321-1328 | `cvpmDropTarget.SolDropUp` | On the rising edge only: raises all targets of the bank and sets all their switches to False. |
| 1330 | `cvpmDropTarget.DropSol_On` | `SolDropUp True`. |
| 1156-1172 | `cvpmNudge.SolGameOn` | True restores the hit threshold of the registered bumpers and slingshots, False sets it to 100, which disables them. |
| 2457-2479 | solenoid dispatch | Calls the table's `SolCallback` for every changed solenoid when `UseSolenoids` is set. The fast-flip path needs `UseSolenoids > 1`; the retained table has 1, so its flippers follow the published solenoids; the corpus script has 2. |

```
Const sLRFlipper = 46
Const sLLFlipper = 48
Const sURFlipper = 34
Const sULFlipper = 36
```

Lines 2862-2865. The table uses the first two.
