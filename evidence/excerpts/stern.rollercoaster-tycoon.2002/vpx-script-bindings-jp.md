# RollerCoaster Tycoon — Controller Bindings of the JPSalas Table

Quoted from the embedded `script.vbs` (SHA-256 `e80d1c1b4dc1a87db73c4b7ca521ecb8bba2dd565cc49ce668eb8901d8e91962`) of "Rollercoaster Tycoon (Stern 2002).vpx", JPSalas (table author), 32assassin (plastic ramps).
Line numbers count the extracted file's lines; blank lines are left out.

## Library and ROM

```text
  20: LoadVPM "01530000", "sega.vbs", 3.10
  22: Dim bsTrough, bsScoop, bsRocket, bsLock, dtSweeper, dtDrop, plungerIM, x, Chucky
  24: Const cGameName = "rctycn"
  26: Const UseSolenoids = 2
  27: Const UseLamps = 0
  28: Const UseGI = 0
  29: Const UseSync = 0 'set it to 1 if the table runs too fast
  30: Const HandleMech = 0
```

## Start values, nudge and mechanism handling

```text
  70:         .HandleMechanics = 0
```

```text
  79:         .Switch(36) = 1
  80:         .Switch(38) = 1
  81:     End With
  83:     ' Nudging
  84:     vpmNudge.TiltSwitch = 56
```

## Trough, lockup, scoop, rocket, drop targets and plunger

```text
  91:         .InitSw 0, 14, 13, 12, 11, 0, 0, 0
  92:         .InitKick BallRelease, 90, 4
  93:         .InitExitSnd SoundFX("fx_ballrel", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
  94:         .Balls = 4
  95:     End With
  97:     Set bsScoop = new cvpmBallStack
  98:     With bsScoop
  99:         .InitSw 0, 47, 0, 0, 0, 0, 0, 0
 100:         .InitKick swScoop, 202, 21
 101:         .InitExitSnd SoundFX("fx_popper", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
 102:     End With
 104:     Set bsRocket = new cvpmBallStack
 105:     With bsRocket
 106:         .InitSw 0, 52, 0, 0, 0, 0, 0, 0
 107:         .InitKick swRocket, 211, 4
 108:         .InitExitSnd SoundFX("fx_popper", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
 109:     End With
 111:     Set bsLock = new cvpmBallStack
 112:     With bsLock
 113:         .InitSw 0, 43, 42, 0, 0, 0, 0, 0
 114:         .InitKick swLock, 0, 48
 115:         .InitExitSnd SoundFX("fx_popper", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
 116:         .KickBalls = 2
 117:     End With
 119:     set dtDrop = new cvpmDropTarget
 120:     With dtDrop
 121:         .InitDrop Array(sw30, sw31, sw32), Array(30, 31, 32)
 122:         .initsnd SoundFX("", DOFDropTargets), SoundFX("fx_resetdrop", DOFContactors)
 123:         .CreateEvents "dtDrop"
 124:     End With
 126:     set dtSweeper = new cvpmDropTarget
 127:     With dtSweeper
 128:         .InitDrop sw39, 39
 129:         .initsnd SoundFX("", DOFDropTargets), SoundFX("fx_resetdrop", DOFContactors)
 130:         .CreateEvents "dtSweeper"
 131:     End With
 133:     ' Impulse Plunger - used as the autoplunger
 134:     Const IMPowerSetting = 65 ' Plunger Power
 135:     Const IMTime = 0.7        ' Time in seconds for Full Plunge
 136:     Set plungerIM = New cvpmImpulseP
 137:     With plungerIM
 138:         .InitImpulseP swPlunger, IMPowerSetting, IMTime
 139:         .Random 0.8
 140:         .switch 16
```

## General illumination

```text
 171: Set GICallback = GetRef("GIUpdate")
 173: Sub GIUpdate(no, Enabled)
 174:     For each x in aGiLights
 175:         x.State = ABS(Enabled)
 176:     Next
 177: End Sub
```

## Slingshots

```text
 212:     vpmTimer.PulseSw 59
```

```text
 230:     vpmTimer.PulseSw 62
```

## Switches

```text
 244: Sub Bumper1_Hit:vpmTimer.PulseSw 51:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, -0.05:End Sub
 245: Sub Bumper2_Hit:vpmTimer.PulseSw 49:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, -0.03:End Sub
 246: Sub Bumper3_Hit:vpmTimer.PulseSw 50:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, -0.05:End Sub
 248: ' Drain
 249: Sub Drain_Hit:PlaySound "fx_drain":bsTrough.AddBall Me:End Sub
 251: ' Rollovers
 252: Sub sw57_Hit:Controller.Switch(57) = 1:PlaySoundAtBall "fx_sensor":End Sub
 253: Sub sw57_UnHit:Controller.Switch(57) = 0:End Sub
 255: Sub sw58_Hit:Controller.Switch(58) = 1:PlaySoundAtBall "fx_sensor":End Sub
 256: Sub sw58_UnHit:Controller.Switch(58) = 0:End Sub
 258: Sub sw61_Hit:Controller.Switch(61) = 1:PlaySoundAtBall "fx_sensor":End Sub
 259: Sub sw61_UnHit:Controller.Switch(61) = 0:End Sub
 261: Sub sw60_Hit:Controller.Switch(60) = 1:PlaySoundAtBall "fx_sensor":End Sub
 262: Sub sw60_UnHit:Controller.Switch(60) = 0:End Sub
 264: Sub sw21_Hit:Controller.Switch(21) = 1:PlaySoundAtBall "fx_sensor":End Sub
 265: Sub sw21_UnHit:Controller.Switch(21) = 0:End Sub
 267: Sub sw25_Hit:Controller.Switch(25) = 1:PlaySoundAtBall "fx_sensor":End Sub
 268: Sub sw25_UnHit:Controller.Switch(25) = 0:End Sub
 270: Sub sw26_Hit:Controller.Switch(26) = 1:PlaySoundAtBall "fx_sensor":End Sub
 271: Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub
 273: Sub sw27_Hit:Controller.Switch(27) = 1:PlaySoundAtBall "fx_sensor":End Sub
 274: Sub sw27_UnHit:Controller.Switch(27) = 0:End Sub
 276: Sub sw37_Hit:Controller.Switch(37) = 1:PlaySoundAtBall "fx_sensor":End Sub
 277: Sub sw37_UnHit:Controller.Switch(37) = 0:End Sub
 279: Sub sw24_Hit:Controller.Switch(24) = 1:PlaySoundAtBall "fx_sensor":End Sub
 280: Sub sw24_UnHit:Controller.Switch(24) = 0:End Sub
 282: Sub sw33_Hit:Controller.Switch(33) = 1:PlaySoundAtBall "fx_sensor":End Sub
 283: Sub sw33_UnHit:Controller.Switch(33) = 0:End Sub
 285: Sub sw34_Hit:Controller.Switch(34) = 1:PlaySoundAtBall "fx_sensor":End Sub
 286: Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
 288: Sub sw35_Hit:Controller.Switch(35) = 1:PlaySoundAtBall "fx_sensor":End Sub
 289: Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub
 291: Sub sw38_Hit:Controller.Switch(38) = 1:PlaySoundAtBall "fx_sensor":End Sub
 292: Sub sw38_UnHit:Controller.Switch(38) = 0:End Sub
 294: Sub sw23_Hit:Controller.Switch(23) = 1:PlaySoundAtBall "fx_sensor":End Sub
 295: Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub
 297: ' Droptargets (only sound)
 299: Sub sw30_Hit:PlaySoundAt SoundFX("fx_droptarget", DOFDropTargets), sw30:End Sub
 300: Sub sw31_Hit:PlaySoundAt SoundFX("fx_droptarget", DOFDropTargets), sw31:End Sub
 301: Sub sw32_Hit:PlaySoundAt SoundFX("fx_droptarget", DOFDropTargets), sw32:End Sub
 302: Sub sw39_Hit:PlaySoundAt SoundFX("fx_droptarget", DOFDropTargets), sw39:End Sub
 304: 'Targets
 305: Sub sw17_Hit:vpmTimer.PulseSw 17:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw17:End Sub
 306: Sub sw18_Hit:vpmTimer.PulseSw 18:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw18:End Sub
 307: Sub sw19_Hit:vpmTimer.PulseSw 19:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw19:End Sub
 308: Sub sw22_Hit:vpmTimer.PulseSw 22:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw22:End Sub
 309: Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw28:End Sub
 310: Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw29:End Sub
 311: Sub sw40_Hit:vpmTimer.PulseSw 40:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw40:End Sub
 312: Sub sw45_Hit:vpmTimer.PulseSw 45:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw45:End Sub
 313: Sub sw46_Hit:vpmTimer.PulseSw 46:PlaySoundAt SoundFX("fx_target", DOFDropTargets), sw46:End Sub
 315: ' Skillshot, Scoop, Rocket and Lock
 317: Sub swSkill_Hit:PlaySoundAt "fx_kicker_enter", swSkill:Me.DestroyBall:vpmTimer.PulseSwitch(48), 100, "AddMap":End Sub
 318: Sub AddMap(swNo):bsScoop.AddBall 0:End Sub
```

## Solenoid callbacks and handlers

```text
 347: SolCallBack(1) = "SolRelease"
 348: SolCallBack(2) = "Auto_Plunger"
 349: SolCallback(3) = "bsLock.SolOut"
 350: SolCallback(4) = "dtSweeper.SolDropUp"
 351: SolCallback(5) = "dtSweeper.SolHit 1,"
 352: SolCallback(6) = "dtDrop.SolHit 2,"
 353: SolCallback(7) = "bsRocket.SolOut"
 354: SolCallback(8) = "bsScoop.SolOut"
 355: SolCallback(12) = "dtDrop.SolDropUp"
 356: SolCallback(19) = "SolGhost"
 357: SolCallback(20) = "Post.IsDropped= Not"
 358: SolCallback(25) = "SolLock"
 359: SolCallback(26) = "SolDiverterRight" 'Right Ramp Diverter
 361: 'flashers
 362: SolCallback(21) = "SetLamp 121," 'Lockup
 363: SolCallback(22) = "SetLamp 122," 'Shooter
 364: SolCallback(23) = "SetLamp 123," 'Kiosk
 365: SolCallBack(27) = "SetLamp 127," 'Bumpers
 366: SolCallBack(28) = "DummyAnim"    'Dummy
 367: SolCallBack(29) = "SetLamp 129," 'Sign Right
 368: SolCallBack(30) = "SetLamp 130," 'Sign Middle
 369: SolCallBack(31) = "SetLamp 131," 'Sign Left
 370: SolCallBack(32) = "SetLamp 132," 'Middle Left
 371: ' SolCallback(xx) = "vpmNudge.SolGameOn"
```

```text
 373: Sub SolRelease(Enabled)
 374:     If Enabled And bsTrough.Balls > 0 Then
 375:         vpmTimer.PulseSw 15
 376:         bsTrough.ExitSol_On
 377:     End If
 378: End Sub
 380: Sub Auto_Plunger(Enabled)
 381:     If Enabled Then
 382:         PlungerIM.AutoFire
 383:     End If
 384: End Sub
 386: Sub SolGhost(Enabled)
 387:     If Enabled Then
 388:         Controller.Switch(36) = 1
 389:         PlaySound SoundFX("fx_resetdrop",DOFContactors)
 390:         sw36.IsDropped = 0
 391:     End if
 392: End Sub
 394: Sub SolLock(Enabled)
 395:     If Enabled Then
 396:         Diverter_left.Open = 0
 397:     Else
 398:         Diverter_left.Open = 1
 399:     End If
 400: End Sub
 402: Sub SolDiverterRight(Enabled)
 403:     If Enabled Then
 404:         Diverter_right.Open = 0
 405:     Else
 406:         Diverter_right.Open = 1
 407:     End If
 408: End Sub
 410: Sub sw36_Hit:PlaySoundAtBall SoundFX("fx_Droptarget",DOFDropTargets):Me.IsDropped = 1:Controller.Switch(36) = 0:End Sub
```

## Flippers

```text
 427: SolCallback(sLRFlipper) = "SolRFlipper"
 428: SolCallback(sLLFlipper) = "SolLFlipper"
 430: Sub SolLFlipper(Enabled)
 431:     If Enabled Then
 432:         PlaySoundAt SoundFX("fx_flipperup", DOFFlippers), LeftFlipper
 433:         LeftFlipper.RotateToEnd
 434:         LeftFlipper1.RotateToEnd
 435:     Else
 436:         PlaySoundAt SoundFX("fx_flipperdown", DOFFlippers), LeftFlipper
 437:         LeftFlipper.RotateToStart
 438:         LeftFlipper1.RotateToStart
 439:     End If
 440: End Sub
 442: Sub SolRFlipper(Enabled)
 443:     If Enabled Then
 444:         PlaySoundAt SoundFX("fx_flipperup", DOFFlippers), RightFlipper
 445:         RightFlipper.RotateToEnd
 446:         RightFlipper1.RotateToEnd
 447:     Else
 448:         PlaySoundAt SoundFX("fx_flipperdown", DOFFlippers), RightFlipper
 449:         RightFlipper.RotateToStart
 450:         RightFlipper1.RotateToStart
 451:     End If
 452: End Sub
```

## Lamps

```text
 646:     Lamp 1, li1
 647:     Lamp 2, li2
 648:     Lamp 3, li3
 649:     Lamp 4, li4
 650:     Lamp 5, li5
 651:     Lamp 6, li6
 652:     Lamp 7, li7
 653:     Lamp 8, li8
 654:     Lamp 9, li9
 655:     Lamp 10, li10
 656:     Lamp 11, li11
 657:     Lamp 12, li12
 658:     Lamp 13, li13
 659:     Lamp 14, li14
 660:     Lamp 15, li15
 661:     Lamp 16, li16
 662:     Lamp 17, li17
 663:     Lamp 18, li18
 664:     Lamp 19, li19
 665:     Lamp 20, li20
 666:     Lamp 21, li21
 667:     Lamp 22, li22
 668:     Lamp 23, li23
 669:     Lamp 24, li24
 670:     Lamp 25, li25
 671:     Lamp 26, li26
 672:     Lamp 27, li27
 673:     Lamp 28, li28
 674:     Lamp 29, li29
 675:     Lamp 30, li30
 676:     Lamp 31, li31
 677:     Lamp 32, li32
 678:     Lamp 33, li33
 679:     Lamp 34, li34
 680:     Lamp 35, li35
 681:     Lamp 36, li36
 682:     Lamp 37, li37
 683:     Lamp 38, li38
 684:     Lamp 39, li39
 685:     Lamp 40, li40
 686:     Lamp 41, li41
 687:     Lamp 42, li42
 688:     Lamp 43, li43
 689:     Lamp 44, li44
 690:     Lamp 45, li45
 691:     Lamp 46, li46
 692:     Lamp 47, li47
 693:     Flash 48, li48
 694:     Lamp 49, li49
 695:     Lamp 50, li50
 696:     Lamp 51, li51
 697:     Lamp 52, li52
 698:     Lamp 53, li53
 699:     Lamp 54, li54
 700:     Lamp 55, li55
 701:     Lamp 56, li56
 702:     Lamp 57, li57
 703:     Lamp 58, li58
 704:     Lamp 59, li59
 705:     Lamp 60, li60
 706:     Lamp 61, li61
 707:     Lamp 62, li62
 708:     Lamp 63, li63
 709:     Lamp 64, li64
 710:     Flash 65, li65
 711:     Flash 66, li66
 712:     Flash 67, li67
 713:     Flash 68, li68
 714:     Flash 69, li69
 715:     Lamp 70, li70
 716:     Lamp 71, li71
 717:     Lamp 72, li72
 718:     Flash 73, li73
 719:     Flash 74, li74
 720:     Flash 75, li75
 721:     Flash 76, li76
 722:     Flash 77, li77
 723:     Lampm 78, li78a
 724:     Lampm 78, li78c
 725:     Lampm 78, li78
 726:     Flash 78, li78b
 727:     Lamp 79, li79
 728:     Lamp 80, li80
 730:     'Flashers
 731:     Lampm 121, f21a
 732:     Flash 121, f21
 733:     Lampm 122, f22a
 734:     Flash 122, f22
 735:     Lamp 123, f23
 736:     Flash 127, f27
 737:     Flash 129, f29
 738:     Flash 130, f30
 739:     Flash 131, f31
 740:     Lamp 132, f32
```
