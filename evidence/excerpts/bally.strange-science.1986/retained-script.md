# Strange Science table script

Source: script.vbs of the retained table version 1.1.0 (agentEighty6), by line number.

| lines | content |
| --- | --- |
| 97 | `Const cGameName="strngsci"` |
| 114-128 | names of the solenoids: sMiddleJet=2, sLeftJet=3, sRightJet=4, sLSling=5, sRSling=6, sLeftPowerSaver=7, sRSaucer=9, sLowerBallStop=10, sRaiseBallStop=11, sOutKicker=12, sOutHole=14, sKnocker=15, sGiLights=17, sBackBoxLight=20, sEnable=19 |
| 149-166 | `SolPowerSaver`, `bsRSaucer.SolOut`, `LowBallStop`, `RaiseBallStop`, `TroughOut`, `HandleDrain`, knocker sound, `GILightControl`, `vpmNudge.SolGameOn`, `SolRFlipper`, `SolLFlipper` |
| 236 | `vpmNudge.TiltSwitch=15` |
| 246-250 | 33 to 37 start closed, a ball on each |
| 252 | `vpmMapLights AllLights` |
| 269-291 | LeftMagnaSave writes 5, RightMagnaSave writes 7 |
| 297-317 | the left callback moves LeftFlipper; the right one RightFlipper and RightFlipper1 |
| 351-360 | Trigger15 to Trigger19: 33 to 37 |
| 442-445 | RightOutlane 1, LeftOutlane 2 |
| 446-458 | Trigger002 pulses 4, AntiGravGate pulses 3 |
| 461-466 | Drain 8, Trigger6 12, Trigger7 13 |
| 470-480 | T17 to T22 pulse 17 to 22 |
| 485-488 | LeftInlane and RightInlane both 25 |
| 490-494 | Bumper1 26, Bumper2 27, Bumper3 28 |
| 497-498 | slingshots 29 and 30 |
| 502-503 | Kicker1 and Kicker1Outer, the saucer, 32 |
| 512-522 | Trigger1 to Trigger3 38 to 40, SW41 41, SW42 42 |
| 524 | SW45 pulses 45 |
| 526-528 | Trigger5, Trigger8, Trigger10 pulse 46, 47, 48 |
| 532-535 | Trigger14 pulses 44 |
| 538-540 | MetalRampTrigger1 pulses 43 |

Every binding agrees with the manual and with the ROM's names. The script uses output 17, the switch strobe, to turn its general illumination on; on the machine nothing switches that string. Output 18, the neon sign, has no callback and 20 is commented out.
