# VPinMAME script libraries the table relies on

Read 2027-01-01. Line numbers are those of the retained files.

## `sys80.vbs`

"Last Updated in VBS v3.61", SHA-256 `b5df74099fea0e06bfa1494ab8f04a0e63e282262a1a530e9781864ad490d133`.

| Line | Constant | Public address |
| --- | --- | --- |
| 21 | GameOnSolenoid | solenoid 10 |
| 23 | swTest | 07 |
| 24 | swCoin1 | 17 |
| 25 | swCoin2 | 27 |
| 26 | swCoin3 | 37 |
| 27 | swStartButton | 47 |
| 28 | swTilt | 57 |
| 29 | swSlamTilt | -1 |
| 31 | swLRFlip | 112 |
| 32 | swLLFlip | 114 |
| 33 | swURFlip | 113 |
| 34 | swULFlip | 115 |

The flipper keys set 112 and 114. 113 and 115 are written only for tables with separate upper-flipper solenoids. The slam key sets -1 to True while it is held.

## `core.vbs`

`VPinMAMEDriverVer = 3.62`, SHA-256 `17f84a29128a1f1ce24651842ee3a0abbf353c08ad5d77b031c3dd106dba33b2`.

| Lines | Member | What it does |
| --- | --- | --- |
| 1004 | cvpmBallStack.AddBall | queues the ball that fell into the drain |
| 980 | cvpmBallStack.Update | moves the ball to the stack and sets the switch of its position |
| 1033, 1046 | cvpmBallStack.ExitSol_On, KickOut | takes the ball out, clears its switch and creates the ball at the exit kicker |
| 1338 | cvpmDropTarget.Hit | drops the target and sets its switch, which stays on |
| 1379 | cvpmDropTarget.SolDropUp | raises all targets of the bank and clears their switches |
| 3213, 3214 | sLRFlipper = 46, sLLFlipper = 48 | the solenoids the flipper callbacks follow |
