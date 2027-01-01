# Bone Busters Inc. newer table script

Source: `Bone Busters Inc. (Gottlieb 1989) 1.6-Private.vbs` of the pinned script corpus (Aubrel, 32Assassin and others, June 2021), by line number. Tabs are shown as four spaces.

Head:

```vb
   1  ' Bone Busters Inc. Gottlieb 1989
   2
   3  ' Script from the full rebuild for VPX by Aubrel (2021, June)
   4  ' Thanks to 32Assassin for sharing a beta version of this table that helped a lot for this rebuild
   5  ' (this present script has been improved using 32Assassin's beta table script as a base)
   6
   7  ' Aubrel - flasher solenoids fixed
   8  ' Aubrel - drain and release kickers fixed (kicker script taken from Big House: it works now :p )
   9  ' Aubrel - ballshooter fixed (now it should be fully working)
  10  ' Aubrel - input corrections and UseFlipButton option added
  11  ' Aubrel - auto plunger added for "Bonus Balls" time (most probably not accurate but it helps and avoids problems)
  12  ' Aubrel - drop target cheat added (it should help to fix the table)
  13  ' Aubrel - more function lights added (it should help to fix the table)
  14  ' Aubrel - Opera jackpot playfield insert lighting fixed (now accurate)
  15  ' Aubrel - sound and collision script improved
  16  ' Aubrel - tilt lighting fixed and improved (should be now accurate)
  17  ' Aubrel - LUTs selection added and LightsLevelUpdate code added
  18  ' Aubrel - LightsMod added to improve the lighting (not accurate when enabled)
  19  ' Aubrel - ExtraBall and Special inserts fixed (L21a and L22a)
  20  ' Outhere - some more DOF solenoid call outs
  21  ' Aubrel - DarkLevelUpdate added to improve the lighting
  22  ' apophis - added Fleep sounds pacakge. added nFozzy physics and flippers
  23  ' apophis - added other physics mods: flipper rubberizer, flipper coil rampup option, target bouncer
```

Solenoids:

```vb
 181  SolCallback(1)=  "Solenoid1"
 182  SolCallback(2)=  "Solenoid2"
 183  SolCallback(3)=  "Solenoid3"
 184  SolCallback(4)=  "SetLamp 104,"
 185  SolCallback(5)=  "Solenoid5"
 186  SolCallback(6)=  "Solenoid6"
 187  SolCallback(7)=  "SetLamp 107,"
 188  SolCallback(8)=  "SolKnocker"
 189  SolCallback(9)=  "SolTrough"
 190
 191  SolCallback(sLRFlipper) = "SolRFlipper"
 192  SolCallback(sLLFlipper) = "SolLFlipper"
 193
 194  ' Added By Outhere
 195  'DOF 108,2   5 Bank Reset (Drop Targets)
 196  'DOF 114,2   Left BallShooter
 197  'DOF 113,2   BallRelease
 198  'DOF 110,2   TopRightKicker
 199
 200
```

Upper right flipper:

```vb
 335  Sub FlipperTimer_Timer
 336    'FlipperRightUp Control
 337    If Controller.Switch(35)=True And Controller.Lamp(0)=True Then
 338      FlipperRightUp.RotateToEnd
 339      If RFUp=0 Then PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors),FlipperRightUp,VolumeDial
 340      RFUp = 1
 341    Else
 342      FlipperRightUp.RotateToStart
 343      If RFUp=1 Then PlaySoundAtVol SoundFX("fx_Flipperdown",DOFContactors),FlipperRightUp,VolumeDial
 344      RFUp = 0
 345    End If
 346    FlipperLeftGottlieb.objRotz = FlipperLeft.CurrentAngle-90
```

Solenoids under the relay S, relays and gates:

```vb
 369  Sub Solenoid1(Enabled)
 370    If Enabled Then
 371      If Controller.Lamp(13)=True Then 'S Relay Enabled
 372        SetLamp 100,1 'Top Right Lights 1
 373        SetLamp 101,1 'Top Right Lights 2
 374      Else
 375        SetLamp 100,0
 376        SetLamp 101,0
 377        bsRightKicker.ExitSol_On
 378      End If
 379    Else
 380      SetLamp 100,0
 381      SetLamp 101,0
 382    End If
 383  End Sub
 384
 385  Sub Solenoid2(Enabled)
 386    If Enabled Then
 387      If Controller.Lamp(13)=True Then 'S Relay Enabled
 388        SetLamp 102,1 'Right Side Light
 389      Else
 390        SetLamp 102,0
 391        bsCenterKicker.ExitSol_On
 392      End If
 393    Else
 394      SetLamp 102,0
 395    End If
 396  End Sub
 397
 398  Sub Solenoid3(Enabled)
 399    If Enabled Then
 400      If Controller.Lamp(13)=True Then 'S Relay Enabled
 401        SetLamp 103,1 'Top-Left Flipper Light
 402  '     BallShooter.fire : PlaySoundAt SoundFX("plunger",DOFContactors),BallShooter 'Doesn't work: datasheet is wrong? (Made only with L12)
 403      Else
 404        SetLamp 103,0
 405      End If
 406    Else
 407      SetLamp 103,0
 408    End If
 409  End Sub
 410
 411  Sub Solenoid5(Enabled)
 412    If Enabled Then
 413      If Controller.Lamp(13)=True Then 'S Relay Enabled
 414        SetLamp 105,1 'Center Rollover Lights
 415      Else
 416        SetLamp 105,0
 417        If Controller.switch(46)=True Then  'Up-Right Kicker
 418          SoundSaucerKick 1, Kicker46
 419          Kicker46.DestroyBall
 420          Set RaiseBall = Kicker46.CreateBall
 421          RaiseBallSW = True
 422          TopRightKickerTimer.Enabled = True
 423          Kicker46.Enabled = True
 424          Controller.switch(46) = False
 425        End If
 426      End If
 427    Else
 428      SetLamp 105,0
 429    End If
 430  End Sub
 431
 432  Sub Solenoid6(Enabled)
 433    If Enabled Then
 434      If Controller.Lamp(13)=True Then 'S Relay Enabled
 435        SetLamp 106,1 'Top-Left Spot Target and Center Ramp Lights
 436      Else
 437        SetLamp 106,0
 438        DTLow.DropSol_On '5 Bank Reset (Drop Targets)
 439        DOF 108,2 ' Added By Outhere
 440        dim xx
 441        If LightsMod=0 Then
 442          If Controller.Lamp(7)=True Then 'Opera Jackpot Lights On
 443            For each xx in BlinkInserts2:xx.State = 2: Next
 444          End If
 445        Else
 446          If Controller.Lamp(7)=True Or Controller.Lamp(0)=False Then 'Opera Jackpot Lights On (L0 is not accurate but gives better attract mode)
 447            For each xx in BlinkInserts2:xx.State = 2: Next
 448          End If
 449        End If
 450      End If
 451    Else
 452        SetLamp 106,0
 453    End If
 454  End Sub
 455
 456  Sub SolRelayA(Enabled) 'L14
 457    If Enabled Then
 458    Else
 459    End If
 460  End Sub
 461
 462  Sub SolRelayB(Enabled) 'L15
 463    If Enabled Then
 464    Else
 465    End If
 466  End Sub
 467
 468  Sub SolRelayC(Enabled) 'L18
 469    If Enabled Then
 470    Else
 471    End If
 472  End Sub
 473
 474  Sub SolRelayQ(Enabled)  'InGame (L0)
 475    dim xx
 476    If Enabled Then
 477      If LightsMod=1 Then 'needed only with LightsMod
 478        For each xx in BlinkInserts2:xx.State = 0: Next 'Opera Jackpot Lights Off
 479      End If
 480    Else
 481      For each xx in BlinkInserts2:xx.State = 0: Next 'Opera Jackpot Lights Off
 482    End If
 483  End Sub
 484
 485  Sub SolRelayS(Enabled)  'Solenoid Switch Function (L13)
 486    If Enabled Then
 487      L21.State=0
 488      L22.State=0
 489    Else
 490      L21a.State=0
 491      If Controller.Lamp(21)=True Then L21.State=1
 492      L22a.State=0
 493      If Controller.Lamp(22)=True Then L22.State=1
 494    End If
 495  End Sub
 496
 497  Sub SolRelayT(Enabled)  'Tilt / GI Switch Down (L1)
 498    If Enabled Then
 499      dim xx
 500      For each xx in GI:xx.State = 0: Next
 501      If LightsMod=0 Then
 502        DarkLevelUpdate 2
 503        For each xx in TubeLights:xx.State = 1: Next
 504      Else
 505        DarkLevelUpdate 3
 506        For each xx in TubeLights:xx.State = 2: Next 'blinking only with LightsMod
 507        For each xx in AlwaysOn:xx.State = 0: Next
 508      End If
 509      If Controller.Switch(43)=True Then PlungerAuto.Fire : SoundPlungerReleaseBall() 'it helps with Bonus Balls
 510    Else
 511      DarkLevelUpdate 0
 512      For each xx in GI:xx.State = 1: Next
 513      For each xx in TubeLights:xx.State = 0: Next
 514      If LightsMod=1 Then
 515        For each xx in AlwaysOn:xx.State = 1: Next
 516      End If
 517      PlaySound SoundFX("fx_relay",DOFContactors)
 518    End If
 519  End Sub
 520
 521  Sub SolBallRelease(Enabled) 'L2
 522    If Enabled Then
 523      If Controller.Switch(43)=True Then PlungerAuto.Fire : SoundPlungerReleaseBall() 'to fire the ball before adding an other one (used only with Bonus Balls)
 524      bsTrough.ExitSol_On
 525      DOF 113,2  ' Added By Outhere
 526    Else
 527    End If
 528  End Sub
 529
 530  Sub SolBallShooter(Enabled) ' L12
 531       If Enabled Then
 532      BallShooter.fire
 533      SoundBallShooterReleaseBall()
 534      DOF 114,2 ' Added By Outhere
 535      Else
 536      End If
 537  End Sub
 538
 539  Sub SolLeftBallGate(Enabled) 'L16
 540       If Enabled Then
 541          LeftBallGate.RotateToEnd : PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors),LeftBallGate,VolumeDial
 542       Else
 543          LeftBallGate.RotateToStart : PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors),LeftBallGate,VolumeDial
 544       End If
 545  End Sub
 546
 547
 548  Sub SolRightBallGate(Enabled) 'L17
 549       If Enabled Then
 550          RightBallGate.RotateToEnd : PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors),RightBallGate,VolumeDial
 551       Else
```

Trough and messenger ball:

```vb
 598    Set bsTrough=New cvpmBallStack
 599
 600      bsTrough.InitSw 56,0,0,55,0,0,0,0
 601      bsTrough.initkick Kicker55,75,5
 602      'bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
 603      bsTrough.Balls=3
 604      bsTrough.addball 0
 605
 606    Set bsCenterKicker=New cvpmBallStack
 607      bsCenterKicker.InitSaucer Kicker26,26,220,11
 608      'bsCenterKicker.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
 609       bsCenterKicker.KickForceVar = 3
 610       bsCenterKicker.KickAngleVar = 3
 611
 612    Set bsRightKicker=New cvpmBallStack
 613      bsRightKicker.InitSaucer Kicker36,36,180,5
 614      'bsRightKicker.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
 615       bsRightKicker.KickForceVar = 3
 616       bsRightKicker.KickAngleVar = 3
 617
 618
 619    Set DTLow=New cvpmDropTarget
 620      DTLow.InitDrop Array(DropTarget00,DropTarget10,DropTarget20,DropTarget30,DropTarget40),Array(0,10,20,30,40)
 621      DTLow.InitSnd SoundFX("dtdrop",DOFDropTargets), SoundFX("dtreset",DOFDropTargets)
 622
 623    captiveball.CreateBall
 624    captiveball.Kick 0,1
 625
 626    'to enable GI from start
 627    For each xxx in GI:xxx.State = 1: Next
 628    DarkLevelUpdate 0
 629
 630    For each xxx in AlwaysOn : xxx.State=1 : Next
 631    For each xxx in BlinkInserts : xxx.State=2 : Next
 632    If LightsMod=1 Then
 633      For each xxx in BlinkInserts2 : xxx.State=2 : Next
 634    End If
```

Lamp outputs:

```vb
 984       If chgLamp(ii,0) = 0 Then SolRelayQ chgLamp(ii,1) 'InGame Q Relay
 985       If chgLamp(ii,0) = 1 Then SolRelayT chgLamp(ii,1) 'Tilt T Relay
 986       If chgLamp(ii,0) = 2 Then SolBallRelease chgLamp(ii,1)
 987         'If chgLamp(ii,0) = 4 Then SolSound16 chgLamp(ii,1) 'Sound 16?
 988       If chgLamp(ii,0) = 12 Then SolBallShooter chgLamp(ii,1)
 989       If chgLamp(ii,0) = 13 Then SolRelayS chgLamp(ii,1) 'Switching S Relay
 990       'If chgLamp(ii,0) = 14 Then SolRelayA chgLamp(ii,1) 'Playboard Aux Lamp A Relay
 991       If chgLamp(ii,0) = 15 Then SolRelayB chgLamp(ii,1) 'Lightbox Aux Lamp B Relay  aka sequentitial light show
 992       If chgLamp(ii,0) = 16 Then SolLeftBallGate chgLamp(ii,1)
 993       If chgLamp(ii,0) = 17 Then SolRightBallGate chgLamp(ii,1)
 994       'If chgLamp(ii,0) = 18 Then SolRelayC chgLamp(ii,1) 'Skull Motor C Relay
 995       'If chgLamp(ii,0) = 19 Then Topper chgLamp(ii,1) ' Skull Jaw Relay
 996          Next
 997      End If
 998      UpdateLamps
 999  End Sub
1000
1001
1002  Sub UpdateLamps()
1003    NFadeL 3, L3
1004    NFadeL 5, L5
1005    NFadeL 6, L6
1006    NFadeL 7, L7
1007    NFadeL 8, L8
1008    NFadeL 9, L9
1009    NFadeL 10, L10
1010    NFadeL 11, L11
1011    NFadeL 20, L20
1012    If Controller.Lamp(13)=True Then 'S Relay enabled
1013      NFadeL 21, L21a
1014    Else
1015      NFadeL 21, L21
1016    End If
1017    If Controller.Lamp(13)=True Then 'S Relay enabled
1018      NFadeL 22, L22a
1019    Else
1020      NFadeL 22, L22
1021    End If
```

Solenoids 4 and 7, shown on test lamps only:

```vb
1074    If TestLamps=1 Then
1075      NFadeL  0, L0
1076      NFadeL  1, L1
1077      NFadeL  2, L2
1078      NFadeL  4, L4
1079      NFadeL  12, L12
1080      NFadeL  13, L13
1081      NFadeL  14, L14
1082      NFadeL  15, L15
1083      NFadeL  16, L16
1084      NFadeL  17, L17
1085      NFadeL  18, L18
1086      NFadeL  19, L19
1087      NFadeL  104, Sol4
1088      NFadeL  107, Sol7
1089      NFadeL  109, Sol9
1090    End If
```
