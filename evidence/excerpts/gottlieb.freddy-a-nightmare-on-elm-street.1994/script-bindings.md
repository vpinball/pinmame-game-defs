# Freddy: A Nightmare on Elm Street (JPJ, Team PP, HauntFreaks): controller bindings

Source: `Freddy A Nightmare On Elm Street (Gottlieb 1994) 1.1b JPJ - Team PP - Hauntfreaks Mod.vbs` in the pinned `sverrewl/vpxtable_scripts` corpus at
revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, a 64,764-byte file, SHA-256
`2d30cc6b87238f77724c3db45c28e3a1c2ad517822a34d0a3bbcd568e5cb19bf`. The retained table embeds the same version (SHA-256
`959095225bb5aaeb5a75c0d12d638147ea30fe25e59e5ba220113b9d395c5eaf`) with other white space and other sound functions; every line below that
reads or writes a controller address is in both. Runs of white space are single spaces here, comment lines are left out, and the lines of a run are joined with " · ".

## Controller, trough, saucers, drop targets and boiler door

| Line | Text |
| --- | --- |
| 56 | `LoadVPM "01560000", "gts3.VBS", 3.10` |
| 109 | `cGameName = "freddy"` |
| 131 | `.HandleMechanics = 0` |
| 152 | `vpmNudge.TiltSwitch = 14` |
| 187-195 | `Set bsTrough = New cvpmBallStack` · `With bsTrough` · `.InitSw 23,0,0,22,0,0,0,0` · `.InitKick BallRelease, 90, 8` · `.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)` · `.Balls = 3` · `End With` · `bsTrough.AddBall 0` |
| 204-211 | `Set bsFreddyHead = New cvpmBallStack` · `With bsFreddyHead` · `.InitSw 0,80,0,0,0,0,0,0` · `.InitKick sw80a, 130, 21` · `.KickForceVar = 5` · `.KickAngleVar = 5` · `.InitExitSnd SoundFX("Solenoid",DOFContactors), SoundFX("Solenoid",DOFContactors)` · `End With` |
| 214-219 | `Set bsVUKT = New cvpmBallStack` · `With bsVUKT` · `.InitSaucer sw21,21,190,10` · `.KickZ= 3` · `.InitExitSnd SoundFX("Solenoid",DOFContactors), SoundFX("Solenoid",DOFContactors)` · `End With` |
| 222-227 | `Set bsVUKB = New cvpmBallStack` · `With bsVUKB` · `.InitSaucer sw20,20,150,15` · `.KickZ= 99` · `.InitExitSnd SoundFX("Solenoid",DOFContactors), SoundFX("Solenoid",DOFContactors)` · `End With` |
| 231-235 | `Set DTBank = New cvpmDropTarget` · `With DTBank` · `.InitDrop Array(Array(sw17,sw17a),Array(sw27,sw27a),Array(sw37,sw37a)), Array(17,27,37)` · `.InitSnd SoundFX("DTC",DOFDropTargets),SoundFX("DTReset",DOFContactors)` · `End With` |
| 238-250 | `Set MechBoiler = new cvpmMech` · `With MechBoiler` · `.Sol1 = 24` · `.Mtype = vpmMechReverse + vpmMechOneSol 'vpmMechLinear +` · `.Length = 110` · `.Steps = 10` · `.Acc = 20` · `.Ret = 0` · `.AddSw 24, 1, 1` · `.AddSw 34, 9, 9` · `.Callback = GetRef("UpdateBoiler")` · `.Start` · `End With` |

`TiltSwitch = 14` is the left kicking target; the machine's tilt is -7. The machine has four balls, the script three.

## Keys: the lines that write a switch

| Line | Text |
| --- | --- |
| 387 | `If Keycode = StartGameKey then Controller.Switch(4) = 1:end If` |
| 413-418 | `If KeyCode = RightMagnaSave then` · `Controller.Switch(7) = 1` · `clawOn = 1` · `FClawL.rotatetoend` · `FClawR.rotatetoend` · `end if` |
| 425 | `If Keycode = StartGameKey then Controller.Switch(4) = 0` |
| 437-441 | `If KeyCode = RightMagnaSave then` · `Controller.Switch(7) = 0` · `clawOn = 0` · `Lightclaw.state = 0` · `FClawL.rotatetostart` |

## Solenoid callbacks

| Line | Text |
| --- | --- |
| 466 | `SolCallback(1) = "" 'Top Bumper` |
| 467 | `SolCallback(2) = "" 'Bottom Bumper` |
| 468 | `SolCallback(3) = "" 'LeftSling` |
| 469 | `SolCallback(4) = "" 'RightSling` |
| 470 | `SolCallback(5) = "" 'LeftKicking Target` |
| 471 | `SolCallback(6) = "" 'RightKicking Target` |
| 472 | `SolCallback(7) = "SolKickBack"` |
| 473 | `SolCallback(8) = "SolClawSave"` |
| 474 | `SolCallback(9) = "solAutofire" '"SolAutoplung"` |
| 475 | `SolCallback(10) = "SolDivTop"` |
| 476 | `SolCallback(11) = "SolDivBot"` |
| 477 | `SolCallback(12) = "solTUK"` |
| 478 | `SolCallback(13) = "bsFreddyHead.SolOut"` |
| 479 | `SolCallback(14) = "bsVUKB.SolOut"` |
| 480 | `SolCallback(15) = "SolMouth"` |
| 481 | `SolCallback(16) = "ResetDrops" 'OK` |
| 482 | `SolCallback(17) = "SolLanes" 'SolLanes` |
| 483 | `SolCallback(18) = "Solflash18" 'ok flasher inlay près des flippers` |
| 484 | `SolCallback(19) = "Solflash19" 'ok flash 17 flasher près du glover` |
| 485 | `SolCallback(20) = "SolF24" ' 'ok flash 19 flasher haut gauche` |
| 486 | `SolCallback(21) = "SolFreddy" 'ok Freddy's Head` |
| 487 | `SolCallback(22) = "SolF22" 'ok Boiler - Four` |
| 488 | `SolCallback(23) = "SolHouse"` |
| 490 | `SolCallback(25) = "SolGloveFlipper"` |
| 491 | `SolCallback(27) = "Solrelease" ' old commented '"SolTicketDis"` |
| 492 | `SolCallback(28) = "bsTrough.SolOut"` |
| 493 | `SolCallback(29) = "bsTrough.SolIn"` |
| 494 | `SolCallback(30) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"` |
| 495 | `SolCallback(31) = "vpmNudge.SolGameOn"` |
| 497 | `SolCallback(32) ="solGOR"` |
| 499 | `SolCallback(sLRFlipper) = "SolRFlipper"` |
| 500 | `SolCallback(sLLFlipper) = "SolLFlipper"` |

Lines 489 and 501 are commented out: solenoid 24 drives the mechanism above.

## The callbacks' bodies

| Line | Text |
| --- | --- |
| 525-541 | `Sub SolLFlipper(Enabled)` · `If enabled Then` · `If FGA = 1 then` · `PlaySoundAtVol SoundFX("LFlip",DOFFlippers), LeftFlipper, VolFlip:LeftFlipper.RotateToEnd` · `glove.RotateToEnd` · `else` · `PlaySoundAtVol SoundFX("LFlip",DOFFlippers), LeftFlipper, VolFlip:LeftFlipper.RotateToEnd` · `end if` · `else` · `LeftFlipper.RotateToStart` · `glove.RotateToStart` · `PlaySoundAtVol SoundFX("LFlipd",DOFFlippers), LeftFlipper, VolFlip` · `End If` · `End Sub` |
| 543-556 | `Sub SolRFlipper(Enabled)` · `If Enabled Then` · `PlaySoundAtVol SoundFX("RFlip",DOFFlippers), RightFlipper, VolFlip` · `RightFlipper.RotateToEnd` · `RightFlipper1.RotateToEnd` · `Else` · `RightFlipper.RotateToStart` · `RightFlipper1.RotateToStart` · `PlaySoundAtVol SoundFX("RFlipd",DOFFlippers), RightFlipper, VolFlip` · `End If` · `End Sub` |
| 569-575 | `Sub SolRelease(Enabled)` · `If Enabled Then` · `bsTrough.ExitSol_On` · `vpmCreateBall BallRelease` · `bsBallRelease.AddBall 0` · `End If` · `End Sub` |
| 582-594 | `Sub SolLanes(enabled)` · `if enabled then` · `FLaneL1.state = 1` · `FLaneL.state = 1` · `FLaneL12.state = 1` · `FLaneL2.state = 1` · `Else` · `FLaneL1.state = 0` · `FLaneL.state = 0` · `FLaneL12.state = 0` · `FLaneL2.state = 0` · `end if` · `End Sub` |
| 596-606 | `Sub Solflash18(Enabled)` · `if enabled then` · `f18.state = 1` · `f18a.state = 1` · `f18l.state = 1` · `Else` · `f18.state = 0` · `f18a.state = 0` · `f18l.state = 0` · `end if` · `End Sub` |
| 608-639 | `Sub Solflash19(Enabled)` · `if enabled then` · `FlashLevel2 = 1 : FlasherFlash2_Timer 'Flupper's command to flash` · `f17lint.state = 1` · `F17flashsecA.amount = 70` · `F17FlashsecA.intensityScale = 1` · `F17flashsecB.amount = 70` · `F17FlashsecB.intensityScale = 1` · `F17flashsecC.amount = 70` · `F17FlashsecC.intensityScale = 1` · `F17flashsecD.amount = 70` · `F17FlashsecD.intensityScale = 1` · `F17flashsecE.amount = 70` · `F17FlashsecE.intensityScale = 1` · `Else` · `FlashLevel2 = 0` · `f17lint.state = 0` · `F17flashsecA.amount = 0` · `F17FlashsecA.intensityScale = 0` · `F17flashsecB.amount = 0` · `F17FlashsecB.intensityScale = 0` · `F17flashsecC.amount = 0` · `F17FlashsecC.intensityScale = 0` · `F17flashsecD.amount = 0` · `F17FlashsecD.intensityScale = 0` · `F17flashsecE.amount = 0` · `F17FlashsecE.intensityScale = 0` · `end if` · `End Sub` |
| 641-667 | `Sub SolF24(Enabled)` · `if enabled then` · `FlashLevel1 = 1 : FlasherFlash1_Timer 'Flupper's command to flash` · `f19lint.state = 1` · `F19flashsecA.amount = 70` · `F19FlashsecA.intensityScale = 1` · `F19flashsecB.amount = 70` · `F19FlashsecB.intensityScale = 1` · `F19flashsecC.amount = 70` · `F19FlashsecC.intensityScale = 1` · `F19flashsecD.amount = 70` · `F19FlashsecD.intensityScale = 1` · `Else` · `FlashLevel1 = 0` · `f19lint.state = 0` · `F19flashsecA.amount = 0` · `F19FlashsecA.intensityScale = 0` · `F19flashsecB.amount = 0` · `F19FlashsecB.intensityScale = 0` · `F19flashsecC.amount = 0` · `F19FlashsecC.intensityScale = 0` · `F19flashsecD.amount = 0` · `F19FlashsecD.intensityScale = 0` · `end if` · `End Sub` |
| 669-680 | `Sub SolF22(Enabled)` · `if enabled then` · `Flash22.state = 1` · `Flash22b.state = 1` · `setlamp 122, 1` · `Else` · `Flash22.state = 0` · `Flash22b.state = 0` · `setlamp 122, 0` · `end if` · `End Sub` |
| 682-690 | `Sub SolHouse(enabled)` · `if enabled then` · `F25L.state = 1` · `F25L1.state = 1` · `Else` · `F25L.state = 0` · `F25L1.state = 0` · `end if` · `End Sub` |
| 692-702 | `Sub SolFreddy(enabled)` · `if enabled then` · `Flash21.state = 1` · `Flash21a.state = 1` · `Flash21b.state = 1` · `Else` · `Flash21.state = 0` · `Flash21a.state = 0` · `Flash21b.state = 0` · `end if` · `End Sub` |
| 705-712 | `Sub solGOR(aon)` · `FastFlips.TiltSol aOn` · `If aon = true then` · `GION` · `else` · `GIOFF` · `end if` · `End Sub` |
| 503-511 | `sub GION` · `if shad = 1 then shadow.visible = 1:end if` · `For each xx in GI:xx.state=1:next` · `l10.state = 1` · `l10In.state = 1` · `l11.state = 1` · `l11In.state = 1` · `SideOn` · `end Sub` |
| 742-748 | `Sub SolGloveFlipper(enabled)` · `If enabled then` · `FGA=1` · `Else` · `FGA=0` · `End If` · `End Sub` |
| 811-829 | `Sub SolClawSave(enabled)` · `if clawOn = 1 then` · `FclawR.enabled = 1` · `FclawL.enabled = 1` · `FClaw.rotatetoend` · `Lightclaw.state = 1` · `Flasherflash3.amount = 70` · `Flasherflash3.intensityScale = 1` · `PlaySoundAtVol SoundFX("claw",DOFContactors), FClaw, 1` · `end if` · `if clawOn = 0 then` · `FclawR.enabled = 0` · `FclawL.enabled = 0` · `FClaw.rotatetostart` · `Lightclaw.state = 0` · `Flasherflash3.amount = 0` · `Flasherflash3.intensityScale = 0` · `end if` · `End Sub` |
| 834-838 | `Sub solAutofire(Enabled)` · `If Enabled Then` · `PlungerIM.AutoFire` · `End If` · `End Sub` |
| 842-847 | `Sub SolKickBack(enabled)` · `If enabled then` · `kickback.Fire:PlaySoundAtVol SoundFX("Solenoid",DOFcontactors), kickback, VolKick` · `kickbackwall.TimerEnabled=1` · `End If` · `End Sub` |
| 862-870 | `Sub SolDivTop(enabled)` · `If Enabled then` · `TDClosed.IsDropped=1:TDOpen.IsDropped=0:TDIR=1` · `TDClosed.TimerEnabled=1` · `Else` · `TDClosed.IsDropped=0:TDOpen.IsDropped=1:TDIR=-1` · `TDClosed.TimerEnabled=1` · `End If` · `End Sub` |
| 888-896 | `Sub SolDivBot(enabled)` · `If Enabled then` · `RDOpen.IsDropped=0:RDClosed.IsDropped=1` · `RDClosed.TimerEnabled=1:BDIR=1` · `Else` · `RDOpen.IsDropped=1:RDClosed.IsDropped=0` · `RDClosed.TimerEnabled=1:BDIR=-1` · `End If` · `End Sub` |

## Switch writers outside those objects

| Line | Text |
| --- | --- |
| 917-921 | `Sub Drain_Hit():PlaySoundAtVol "Drain", Drain, 1` · `ballinplay = ballinplay - 1` · `bsTrough.AddBall Me:` · `End Sub` |
| 923 | `Sub sw21_Hit():PlaySoundAtVol "kicker_enter",ActiveBall, VolKick:Set aBall=ActiveBall:aZpos=90:bsVUKT.AddBall 0:End Sub` |
| 924 | `Sub sw20_Hit():PlaySoundAtVol "kicker_enter",ActiveBall, VolKick:bsVUKB.AddBall 0:End Sub` |
| 925 | `Sub SubwayEnter_Hit():PlaySoundAtVol "Drain",ActiveBall,1:SubwayEnter.Destroyball:BIT=BIT+1:Me.TimerEnabled=1:End Sub` |
| 926-931 | `Sub SubwayEnter_Timer()` · `vpmTimer.PulseSw 100` · `subwayExit.CreateBall:subwayExit.Kick 135, 2` · `BIT=BIT-1` · `If BIT=0 then SubwayEnter.TimerEnabled=0` · `End Sub` |
| 932 | `Sub sw80_Hit():sw80.destroyball:bsFreddyHead.AddBall me:sw80a.Kick 130, 10:End Sub` |
| 1003 | `vpmTimer.PulseSw 10` |
| 1020 | `vpmTimer.PulseSw 11` |
| 947 | `vpmTimer.PulseSw 13:RStep = 0:RightSlingShot.TimerEnabled = 1` |
| 968 | `vpmTimer.PulseSw 12:LStep = 0:LeftSlingShot.TimerEnabled = 1` |
| 1125 | `vpmTimer.PulseSw 14` |
| 1107 | `vpmTimer.PulseSw 15` |
| 1089 | `vpmTimer.PulseSw 16` |
| 1061 | `Sub sw92_Hit:Controller.Switch(92) = 1:PlaySoundAtVol "rollover", ActiveBall, VolRol:End Sub` |
| 1062 | `Sub sw92_UnHit:Controller.Switch(92) = 0:End Sub` |
| 1064 | `Sub sw93_Hit:Controller.Switch(93) = 1:PlaySoundAtVol "rollover", ActiveBall, VolRol:End Sub` |
| 1065 | `Sub sw93_UnHit:Controller.Switch(93) = 0:End Sub` |
| 1067 | `Sub sw102_Hit:Controller.Switch(102) = 1:PlaySoundAtVol "rollover", ActiveBall, VolRol:End Sub` |
| 1068 | `Sub sw102_UnHit:Controller.Switch(102) = 0:End Sub` |
| 1070 | `Sub sw103_Hit:Controller.Switch(103) = 1:PlaySoundAtVol "rollover", ActiveBall, VolRol:End Sub` |
| 1071 | `Sub sw103_UnHit:Controller.Switch(103) = 0:End Sub` |
| 1073 | `Sub sw90_Hit:Controller.Switch(90) = 1:End Sub` |
| 1074 | `Sub sw90_UnHit:Controller.Switch(90) = 0:End Sub` |
| 1076 | `Sub sw25_Hit:Controller.Switch(25) = 1:BallinPlunger = 1:PRefresh.state =1:End Sub` |
| 1077 | `Sub sw25_UnHit:Controller.Switch(25) = 0:BallinPlunger = 0:PRefresh.state =0:End Sub` |
| 1141 | `Sub sw26_Hit:vpmTimer.PulseSw 26:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` |
| 1146 | `Sub sw96_Hit:vpmTimer.PulseSw 96:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg` |
| 1149 | `Sub sw106_Hit:vpmTimer.PulseSw 106:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg` |
| 1152 | `Sub sw97_Hit:vpmTimer.PulseSw 97:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg` |
| 1155 | `Sub sw107_Hit:vpmTimer.PulseSw 107:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg` |
| 1173 | `Sub boilerdoor_Hit(idx):vpmTimer.PulseSw 110:PlaySoundAtVol SoundFX("target",DOFShaker),Primitive87,1:End Sub` |
| 1178 | `Sub SW94_hit():sw94p.transx = -10:Me.TimerEnabled = 1:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:vpmTimer.PulseSw 94:End Sub` |
| 1181 | `Sub SW95_hit():sw95p.transx = -10:Me.TimerEnabled = 1:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:vpmTimer.PulseSw 95:End Sub` |
| 1184 | `Sub SW104_hit():sw104p.transx = -10:Me.TimerEnabled = 1:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:vpmTimer.PulseSw 104:End Sub` |
| 1187 | `Sub SW105_hit():sw105p.transx = -10:Me.TimerEnabled = 1:PlaySoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:vpmTimer.PulseSw 105:End Sub` |
| 1204 | `Sub sw17_Hit:DTBank.Hit 1:sw17Dir = 0:sw17a.TimerEnabled = 1:sw1727.isdropped = 1:End Sub` |
| 1205 | `Sub sw27_Hit:DTBank.Hit 2:sw27Dir = 0:sw27a.TimerEnabled = 1:sw1727.isdropped = 1:sw2737.isdropped = 1:End Sub` |
| 1206 | `Sub sw37_Hit:DTBank.Hit 3:sw37Dir = 0:sw37a.TimerEnabled = 1:sw2737.isdropped = 1:End Sub` |

The seven lines from 1003 to 1089 stand in `Bumper1_Hit`, `Bumper2_Hit`, `RightSlingShot_Slingshot`, `LeftSlingShot_Slingshot`, `SW14_Slingshot`, `SW15_Slingshot` and `SW16_Slingshot`, in this order.

## Lamps

| Line | Text |
| --- | --- |
| 1439 | `FadeL 0, l0, l0a` |
| 1442 | `FadeLm 3, Amp1` |
| 1443 | `FadeAR 3, Ampoule01, "AmpRougeOff", "AmpRougeOnb", "AmpRougeOna", "AmpRougeOn"` |
| 1444 | `FadeLm 4, Amp2` |
| 1445 | `FadeAR 4, Ampoule02, "AmpVertOff", "AmpVertOnb", "AmpVertOna", "AmpVertOn"` |
| 1446 | `FadeLm 5, Amp3` |
| 1447 | `FadeAR 5, Ampoule03, "AmpVertOff", "AmpVertOnb", "AmpVertOna", "AmpVertOn"` |
| 1448 | `FadeLm 6, Amp4` |
| 1449 | `FadeAR 6, Ampoule04, "AmpVertOff", "AmpVertOnb", "AmpVertOna", "AmpVertOn"` |
| 1450 | `FadeLm 7, Amp5` |
| 1451 | `FadeAR 7, Ampoule05, "AmpVertOff", "AmpVertOnb", "AmpVertOna", "AmpVertOn"` |
| 1452 | `FadeL 10, l10, l10In` |
| 1453 | `FadeL 11, l11, l11In` |
| 1471 | `FadeL 13, l13, l13a` |
| 1472 | `FadeL 14, l14, l14a` |
| 1473 | `FadeL 15, l15, l15a` |
| 1474 | `FadeL 16, l16, l16a` |
| 1475 | `FadeL 17, l17, l17a` |
| 1479 | `FadeL 23, l23, l23a` |
| 1480 | `FadeL 24, l24, l24a` |
| 1481 | `FadeL 25, l25, l25a` |
| 1482 | `FadeL 26, l26, l26a` |
| 1483 | `FadeL 27, l27, l27a` |
| 1485 | `FadeL 30, l30, l30a` |
| 1486 | `FadeL 31, l31, l31a` |
| 1487 | `FadeL 32, l32, l32a` |
| 1488 | `FadeL 33, l33, l33a` |
| 1489 | `FadeL 34, l34, l34a` |
| 1490 | `FadeL 35, l35, l35a` |
| 1491 | `FadeL 36, l36, l36a` |
| 1492 | `FadeL 37, l37, l37a` |
| 1494 | `FadeL 40, l40, l40a` |
| 1495 | `FadeL 41, l41, l41a` |
| 1496 | `FadeL 42, l42, l42a` |
| 1497 | `FadeL 43, l43, l43a` |
| 1499 | `FadeL 45, l45, l45a` |
| 1500 | `FadeL 46, l46, l46a` |
| 1501 | `FadeL 47, l47, l47a` |
| 1503 | `FadeL 50, l50, l50a` |
| 1504 | `FadeL 51, l51, l51a` |
| 1505 | `FadeL 52, l52, l52a` |
| 1506 | `FadeL 53, l53, l53a` |
| 1507 | `FadeL 54, l54, l54a` |
| 1508 | `FadeL 55, l55, l55a` |
| 1509 | `FadeL 56, l56, l56a` |
| 1510 | `FadeL 57, l57, l57a` |
| 1512 | `FadeL 60, l60, l60a` |
| 1513 | `FadeL 61, l61, l61a` |
| 1514 | `FadeL 62, l62, l62a` |
| 1515 | `FadeL 63, l63, l63a` |
| 1517 | `FadeL 65, l65, l65a'` |
| 1518 | `FadeL 66, l66, l66a` |
| 1519 | `FadeL 67, l67, l67a` |
| 1521 | `FadeL 70, l70, l70a` |
| 1522 | `FadeL 71, l71, l71a` |
| 1523 | `FadeL 72, l72, l72a` |
| 1524 | `FadeLL 73, l73, l73a, l73ref` |
| 1525 | `FadeLL 74, l74, l74a, l74ref` |
| 1526 | `FadeL 75, l75, l75a'` |
| 1527 | `FadeL 76, l76, l76a` |
| 1528 | `FadeL 77, l77, l77a` |
| 1530 | `FadeL 85, l85, l85a'` |
| 1531 | `FadeL 86, l86, l86a` |
| 1532 | `FadeL 87, l87, l87a` |
| 1534 | `FadeLL 91, l91, l91a, l91p` |
| 1535 | `FadeLL 92, l92, l92a, l92p` |
| 1536 | `FadeLL 93, l93, l93a, l93p` |
| 1537 | `FadeLL 94, l94, l94a, l94p` |
| 1538 | `FadeLL 95, l95, l95a, l95p` |
| 1539 | `FadeLL 96, l96, l96a, l96p` |
| 1540 | `FadeLm 97, l97p2` |
| 1541 | `FadeLm 97, l97p3` |
| 1542 | `FadeLm 97, l97p4` |
| 1543 | `FadeLm 97, l97p5` |
| 1544 | `FadeLm 97, l97p6` |
| 1545 | `FadeLL 97, l97, l97a, l97p1` |
| 1548 | `NfadeL 103, l103` |
| 1549 | `NfadeL 104, l104` |
| 1550 | `NfadeL 105, l105` |
| 1551 | `NfadeL 106, l106` |
| 1552 | `NfadeL 107, l107` |
| 1553 | `NfadeL 113, l113` |
| 1554 | `NfadeL 114, l114` |
| 1555 | `NfadeL 115, l115` |
| 1556 | `NfadeL 116, l116` |
| 1557 | `NfadeL 117, l117` |
| 1559 | `NfadeL 103, l103d` |
| 1560 | `NfadeL 104, l104d` |
| 1561 | `NfadeL 105, l105d` |
| 1562 | `NfadeL 106, l106d` |
| 1563 | `NfadeL 107, l107d` |
| 1564 | `NfadeL 113, l113d` |
| 1565 | `NfadeL 114, l114d` |
| 1566 | `NfadeL 115, l115d` |
| 1567 | `NfadeL 116, l116d` |
| 1568 | `NfadeL 117, l117d` |
| 1570 | `FadeL 119, f18,f18a` |
