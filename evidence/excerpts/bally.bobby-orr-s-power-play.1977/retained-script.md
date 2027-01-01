# Power Play retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 153b5fbf4101cd0554ee750549aa38742a22acbc98a07729876675650d3f0f33. Trailing blanks are removed and tabs are printed as spaces. From line 2280 on the file repeats an older version of itself as comments.

## script.vbs lines 707-707

```vb
Const cGameName="pwerplab",UseSolenoids=2,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
```

## script.vbs lines 732-752

```vb
SolCallback(1)="SolPostDown"
SolCallback(2)="vpmSolSound SoundFX(""chime1"",DOFChimes),"
SolCallback(3)="vpmSolSound SoundFX(""chime2"",DOFChimes),"
SolCallback(4)="vpmSolSound SoundFX(""chime3"",DOFChimes),"
SolCallBack(5)="vpmSolSound SoundFX(""chime4"",DOFChimes),"
SolCallback(6)="vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(7)="bsTrough.SolOut"
SolCallBack(8)="solsaucer"
SolCallback(15)="SolRDropUp"
SolCallback(13)="SolLDropUp"
SolCallback(17)="SolPostUp"
'SolCallback(19)="vpmNudge.SolGameOn"
 SolCallback(19)="fSolGameOn"


Sub fSolGameOn(Enabled)

vpmNudge.SolGameOn(Enabled)
FastFlips.TiltSol(Enabled)

End Sub
```

## script.vbs lines 789-812

```vb
Sub SolPostUp(Enabled)
    If CenterPost_prim.TransZ=0 Then PlaySound SoundFX("centerpost",DOFContactors) End If
    If Enabled Then
        SetLamp 150, 1
        Post.IsDropped=0
        flipperleft_prim.image= "leftflipperON"
        flipperright_prim.image= "rightflipperON"
        centerpost_prim.image="pp_popupON"
        CenterPost_prim.TransZ = 24
    End If
End Sub

Sub SolPostDown(Enabled)
    If CenterPost_prim.TransZ=24 Then PlaySound SoundFX("centerpost",DOFContactors) End If
    If Enabled Then
        SetLamp 150, 0
        Post.IsDropped=1
        flipperleft_prim.image= "leftflipperOFF"
        flipperright_prim.image= "rightflipperOFF"
        centerpost_prim.image="pp_popupOFF"
        CenterPost_prim.Transz = 0
    End If
End Sub

```

## script.vbs lines 943-967

```vb
     vpmNudge.TiltSwitch = swTilt
     vpmNudge.Sensitivity = 1
     vpmNudge.TiltObj = Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)

     Set bsTrough = New cvpmBallStack
         bsTrough.InitSw 0, 8, 0, 0, 0, 0, 0, 0
         bsTrough.InitKick BallRelease, 80, 6
         bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
         bsTrough.Balls = 1

     Set bsSaucer2 = New cvpmBallStack
         bsSaucer2.InitSaucer kicker1, 32, 150, 8
         bsSaucer2.KickAngleVar = 3
         bsSaucer2.KickForceVar = 3
         bsSaucer2.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

     set dtbank1 = new cvpmdroptarget
         dtbank1.initdrop array(sw21, sw22, sw23, sw24), array(21, 22, 23, 24)
         dtbank1.initsnd  SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)

     set dtbank2 = new cvpmdroptarget
         dtbank2.initdrop array(sw20, sw19, sw18, sw17), array(20, 19, 18, 17)
         dtbank2.initsnd  SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)

         Post.IsDropped=1
```

## script.vbs lines 1431-1520

```vb
Sub Drain_Hit:bsTrough.addball me : playsound"drain" : DOF 103, DOFPulse : End Sub
Sub kicker1_Hit:playsound"fx_balldrop":bsSaucer2.AddBall 0:End Sub

 ' Droptargets
 Sub sw20_Dropped:dtbank2.Hit 1
     R1DA.state=1
End Sub

 Sub sw19_Dropped:dtbank2.Hit 2
     R1DB.state=1
End Sub

 Sub sw18_Dropped:dtbank2.Hit 3
     R1DC.state=1:L1DC.state=1
End Sub

 Sub sw17_Dropped:dtbank2.Hit 4
End Sub

 Sub sw21_Dropped:dtbank1.Hit 1
End Sub

 Sub sw22_Dropped:dtbank1.Hit 2
    L1DC.state=1
End Sub

 Sub sw23_Dropped:dtbank1.Hit 3
    L1DB.state=1
End Sub

 Sub sw24_Dropped:dtbank1.Hit 4
    L1DA.state=1
End Sub

Sub SolLDropUp(enabled)
    dim xx
    if enabled then
        dtBank1.SolDropUp enabled
        For each xx in DTLeftLights: xx.state=0:Next
    end if
End Sub

Sub SolRDropUp(enabled)
    dim xx
    if enabled then
        dtBank2.SolDropUp enabled
        For each xx in DTRightLights: xx.state=0:Next
    end if
End Sub

'Rollovers
 Sub sw25a_Hit:Controller.Switch(25) = 1 : playsound"rollover" : End Sub
 Sub sw25a_UnHit:Controller.Switch(25) = 0:End Sub
 Sub sw25b_Hit:Controller.Switch(25) = 1 : playsound"rollover" : End Sub
 Sub sw25b_UnHit:Controller.Switch(25) = 0:End Sub
 Sub sw26_Hit:Controller.Switch(26) = 1 : playsound"rollover" : End Sub
 Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub
 Sub sw28_Hit:Controller.Switch(28) = 1 : playsound"rollover" : End Sub
 Sub sw28_UnHit:Controller.Switch(28) = 0:End Sub
 Sub sw5_Hit:Controller.Switch(5) = 1 : playsound"rollover" : End Sub
 Sub sw5_UnHit:Controller.Switch(5) = 0:End Sub
 Sub sw35_Hit:Controller.Switch(35) = 1 : playsound"rollover" : End Sub
 Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub
 Sub sw30_Hit:Controller.Switch(30) = 1 : playsound"rollover" : End Sub
 Sub sw30_UnHit:Controller.Switch(30) = 0:End Sub
 Sub sw4_Hit:Controller.Switch(4) = 1 : playsound"rollover" : End Sub
 Sub sw4_UnHit:Controller.Switch(4) = 0:End Sub
 Sub sw34_Hit:Controller.Switch(34) = 1 : playsound"rollover" : End Sub
 Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
 Sub sw29_Hit:Controller.Switch(29) = 1 : playsound"rollover" : End Sub
 Sub sw29_UnHit:Controller.Switch(29) = 0:End Sub
 Sub sw32b_Hit:Controller.Switch(33) = 1 : playsound"rollover" : End Sub
 Sub sw32b_UnHit:Controller.Switch(33) = 0:End Sub
 Sub sw27_Hit:Controller.Switch(27) = 1 : playsound"rollover" : End Sub
 Sub sw27_UnHit:Controller.Switch(27) = 0:End Sub
 Sub sw28_Hit:Controller.Switch(28) = 1 : playsound"rollover" : End Sub
 Sub sw28_UnHit:Controller.Switch(28) = 0:End Sub
 Sub sw1a_Hit:Controller.Switch(1) = 1 : playsound"rollover" : DOF 101, DOFOn : End Sub
 Sub sw1a_UnHit:Controller.Switch(1) = 0: DOF 101, DOFOff : End Sub
 Sub sw1b_Hit:Controller.Switch(1) = 1 : playsound"rollover" : DOF 102, DOFOn : End Sub
 Sub sw1b_UnHit:Controller.Switch(1) = 0: DOF 102, DOFOff : End Sub

'Bumpers
Sub Bumper1_Hit : vpmTimer.PulseSw(38) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper2_Hit : vpmTimer.PulseSw(40) : playsound SoundFX("fx_bumper2",DOFContactors): End Sub
Sub Bumper3_Hit : vpmTimer.PulseSw(39) : playsound SoundFX("fx_bumper3",DOFContactors): End Sub

'Stand Up Targets
Sub sw32_Hit:vpmTimer.PulseSw (33):playsound SoundFX("target",DOFTargets):End Sub
Sub sw2_Hit:vpmTimer.PulseSw (2):playsound SoundFX("target",DOFTargets):End Sub
```

## script.vbs lines 1552-1625

```vb
     NFadeLm 1, l1
     NFadeL 1, l1a
     NFadeLm 2, l2
     NFadeL 2, l2a
     NFadeLm 3, l3
     NFadeL 3, l3a
     NFadeLm 4, l4
     NFadeL 4, l4a
     NFadeLm 5, l5
     NFadeL 5, l5a
     NFadeLm 6, l6
     NFadeL 6, l6a
     NFadeLm 7, l7
     NFadeL 7, l7a
     NFadeLm 8, l8
     NFadeL 8, l8a
     NFadeLm 11, l11
     NFadeL 11, l11a
     NFadeLm 12, l12
     NFadeLm 12, l12a
     NFadeLm 12, l12c
     NFadeLm 12, l12d
     NFadeLm 17, l17
     NFadeL 17, l17a
     NFadeLm 18, l18
     NFadeL 18, l18a
     NFadeLm 19, l19
     NFadeL 19, l19a
     NFadeLm 20, l20
     NFadeL 20, l20a
     NFadeLm 21, l21
     NFadeL 21, l21a
     NFadeLm 23, l23
     NFadeL 23, l23a
     NFadeLm 25, l25
     NFadeL 25, l25a
     NFadeLm 28, l28
     NFadeLm 28, l28a
     NFadeLm 28, l28c
     NFadeLm 28, l28d
     NFadeLm 33, l33
     NFadeL 33, l33a
     NFadeLm 34, l34
     NFadeL 34, l34a
     NFadeLm 35, l35
     NFadeL 35, l35a
     NFadeLm 37, l37
     NFadeL 37, l37a
     NFadeLm 39, l39
     NFadeL 39, l39a
     NFadeLm 41, l41
     NFadeL 41, l41a
     NFadeLm 42, l42
     NFadeLm 42, l42a
     NFadeLm 42, L42b
     NFadeLm 42, L42c
     NFadeLm 44, l44
     NFadeL 44, l44a
     NFadeLm 49, l49
     NFadeL 49, l49a
     NFadeLm 52, l52
     NFadeL 52, l52a
     NFadeLm 53, l53
     NFadeL 53, l53a
     NFadeLm 55, l55
     NFadeL 55, l55a
     NFadeLm 57, l57
     NFadeL 57, l57a
     NFadeLm 58, l58
     NFadeL 58, l58a
     NFadeL 59, l59 'Apron credit
     NFadeLm 60, l60
     NFadeL 60, l60a
     NFadeLm 150, l150
```

## script.vbs lines 1763-1764

```vb
Sub RightSlingShot_Slingshot
    vpmtimer.pulsesw 36
```

## script.vbs lines 1781-1782

```vb
Sub LeftSlingShot_Slingshot
    vpmtimer.pulsesw 37
```

## script.vbs lines 1859-1861

```vb
Sub sw3a_Hit
    DOF 105, DOFPulse
    vpmTimer.PulseSw 3
```

## script.vbs lines 1876-1878

```vb
Sub sw3b_Slingshot
    DOF 106, DOFPulse
    vpmTimer.PulseSw 3
```
