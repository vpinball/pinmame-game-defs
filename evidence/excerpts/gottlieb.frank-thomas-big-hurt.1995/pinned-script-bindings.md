# Big Hurt (Gottlieb 1995) LW.vbs: controller bindings

Source: `Big Hurt (Gottlieb 1995) LW.vbs` in the pinned `sverrewl/vpxtable_scripts` corpus (SHA-256
`565f903273ab1f278c193bd0e749767f4215aee7f148f54004814326ba8be3e0`), a VPX conversion of bigus1's table (splash line
"Big Hurt Gottlieb 1995 / by bigus1") that the corpus maintainer annotates "Thalamus - seems ok". Its author, object names
and handlers differ from ninuzzu's script. Line numbers are the file's.

| Line | Text |
| --- | --- |
| 47-91 | `swDrop1 = 7`, `swLBumper = 10`, `swRBumper = 11`, `swLRubber = 12`, `swRRubber = 13`, `swTrough = 14`, `swDrop2 = 17`, `swShooterLane = 20`, `swRightUpKicker = 21`, `swHoleKicker = 22`, `swGlove= 23`, `swOuthole = 24`, `swDrop3 = 27`, `swLeftTop = 80`, `swRightTop = 81`, `swLeftOutLane = 85`, `swRigtOutLane = 86`, `swLeftScoreBoard = 87`, `swLeftRamp = 90`, `swRightRamp = 91`, `swLeftInlane = 95`, `swRightInlane = 96`, `swRightScoreBoard = 97`, `swHomeRun = 100`, `swScoop = 101`, `swLTarget = 105`, `swRightTopRollover = 106`, `swCaptiveBallRollover = 107`, `swLeftUpKicker = 110`, `swLeftBottomTarget = 115`, `swRightSideRollOver = 116`, `swGloveAllTheWay = 117` |
| 96-187 | `Set Lights(n) = Light<n>` for every lamp the ROM names except 1 and 94-97 |
| 195-225 | coil callbacks for 1-7, 12-14, 16-22 and 26-32, among them `SolCallback(16) = "Gate1.open = " 'TopRightPlungerGate` and `(17) = "Gate2.open = " 'TopBallGate` |
| 324-328 | `bsTrough.InitSw 24,0,0,14,0,0,0,0` · `bsTrough.Balls = 4` |
| 382-398 | `SolCallback(9)="SolDropT1"`, `(10)="SolDropT2"`, `(11)="SolDropT3"`, `(8)="SolDropTarget"` |
| 402-409 | `mGlove`: `.Sol1 = 25`, `.Length = 70`, `.Steps = 19`, `vpmMechOneSol + vpmMechReverse + vpmMechLinear` |
| 646-654 | `'Balpen` `Kicker26_Hit` feeds the ball on toward Kicker1, the hole of switch 21 |
| 661-666 | `'homerun top playfield` `TriggerHR_Hit` pulses 100 and adds the ball to `bsLKicker`, the stack of 110 |
| 676-867 | each playfield switch written under its own number; the glove walls pulse 23, the last handler 117 |
