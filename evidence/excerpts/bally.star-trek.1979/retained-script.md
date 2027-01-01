# Star Trek retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 07bbe0ad0e3ce5d883764bf4068663bb2964ea6b982ed9d9a34849887365d6ac. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs lines 15-15

```vb
Const cGameName="startreb",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SFlipperOn="fx_Flipperup",SFlipperOff="fx_Flipperdown"
```

## script.vbs lines 43-82

```vb
        Controller.SolMask(0)=0
        vpmTimer.AddTimer 2000,"Controller.SolMask(0)=&Hffffffff'" 'ignore all solenoids - then add the timer to renable all the solenoids after 2 seconds
        Controller.Run
    If Err Then MsgBox Err.Description
    On Error Goto 0

    PinMAMETimer.Interval=PinMAMEInterval
    PinMAMETimer.Enabled=1


     ' Nudging
     vpmNudge.TiltSwitch = 7
     vpmNudge.Sensitivity = 1
     vpmNudge.TiltObj = Array(Bumper2, Bumper3, Bumper4, LeftSlingshot, RightSlingshot)

     ' Trough
     Set bsTrough = New cvpmBallStack
     With bsTrough
         .InitSw 0, 8, 0, 0, 0, 0, 0, 0
         .InitKick BallRelease, 90, 7
         .InitEntrySnd SoundFX("Solenoid",DOFContactors), SoundFX("Solenoid",DOFContactors)
         .InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
         .Balls = 1
     End With

     ' Drop targets
     set dtBank = new cvpmdroptarget
     With dtBank
         .initdrop array(sw1, sw2, sw3, sw4), array(1, 2, 3, 4)
         .initsnd SoundFX("droptarget",DOFContactors), SoundFX("resetdrop",DOFContactors)
     End With

     ' Saucer
     Set bsSaucer = New cvpmBallStack
     With bsSaucer
         .InitSaucer Kicker, 32, 201, 16
         .InitExitSnd SoundFX("HoleKick",DOFContactors),SoundFX("SolOn",DOFContactors)
         .KickAngleVar = 2
         .KickForceVar = 2
     End With
```

## script.vbs lines 116-118

```vb
Sub RightSlingShot_Slingshot
    PlaySound SoundFX("right_slingshot",DOFContactors), 0, 1, 0.05, 0.05
    vpmTimer.PulseSw 36
```

## script.vbs lines 136-138

```vb
Sub LeftSlingShot_Slingshot
    PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw 37
```

## script.vbs lines 232-311

```vb
Sub sw23a_Hit
    vpmTimer.PulseSw 23
    'Rubber Animation
    RubberDrop.Visible = 0
    RubberDrop1.Visible = 1
    LDstep = 0
    sw23a.TimerEnabled = 1

End Sub
Sub sw23b_Hit:vpmTimer.PulseSw 23:End Sub
Sub sw23c_Hit:vpmTimer.PulseSw 23:End Sub
Sub sw23d_Hit
    vpmTimer.PulseSw 23
    'Rubber Animation
    RubberRight.Visible = 0
    RubberRightUpper.Visible = 1
    RUstep = 0
    sw23d.TimerEnabled = 1
End Sub

' Bumpers
Sub Bumper2_Hit:vpmTimer.PulseSw 39:PlaySound SoundFX("fx_bumper1",DOFContactors):End Sub
Sub Bumper3_Hit:vpmTimer.PulseSw 38:PlaySound SoundFX("fx_bumper2",DOFContactors):End Sub
Sub Bumper4_Hit:vpmTimer.PulseSw 40:PlaySound SoundFX("fx_bumper3",DOFContactors):End Sub

' Drain holes
Sub Drain_Hit()
    bsTrough.AddBall Me
    PlaySound "drain",0,1,0,0.25
End Sub

'Saucer
Sub Kicker_Hit:PlaySound "metalhit2":bsSaucer.AddBall 0:End Sub

' Rollovers
Sub sw35_Hit:Controller.Switch(35) = 1:PlaySound "sensor":PlaySound "outlane":End Sub
Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub

Sub sw20_Hit:Controller.Switch(20) = 1:PlaySound "sensor":End Sub
Sub sw20_UnHit:Controller.Switch(20) = 0:End Sub

Sub sw19_Hit:Controller.Switch(19) = 1:PlaySound "sensor":End Sub
Sub sw19_UnHit:Controller.Switch(19) = 0:End Sub

Sub sw34_Hit:Controller.Switch(34) = 1:PlaySound "sensor":PlaySound "outlane":End Sub
Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub

Sub sw5_Hit:Controller.Switch(5) = 1:PlaySound "sensor":End Sub
Sub sw5_UnHit:Controller.Switch(5) = 0:End Sub

Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound "sensor":End Sub
Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub

Sub sw25_Hit:Controller.Switch(25) = 1:PlaySound "sensor":End Sub
Sub sw25_UnHit:Controller.Switch(25) = 0:End Sub

Sub sw31_Hit:Controller.Switch(31) = 1:PlaySound "sensor":End Sub
Sub sw31_UnHit:Controller.Switch(31) = 0:End Sub

Sub sw30_Hit:Controller.Switch(30) = 1:PlaySound "sensor":End Sub
Sub sw30_UnHit:Controller.Switch(30) = 0:End Sub

Sub sw18_Hit:Controller.Switch(18) = 1:PlaySound "sensor":End Sub
Sub sw18_UnHit:Controller.Switch(18) = 0:End Sub

Sub sw22_Hit:Controller.Switch(22) = 1:PlaySound "sensor":End Sub
Sub sw22_UnHit:Controller.Switch(22) = 0:End Sub

' Droptargets
Sub sw1_Hit:dtbank.Hit 1:lightdt1.state = 1:End Sub
Sub sw2_Hit:dtbank.Hit 2:lightdt2.state = 1:lightdt5.state = 1:End Sub
Sub sw3_Hit:dtbank.Hit 3:lightdt3.state = 1:lightdt6.state = 1:End Sub
Sub sw4_Hit:dtbank.Hit 4:lightdt4.state = 1:End Sub

' Targets
Sub sw27_Hit:vpmTimer.PulseSw 27:PlaySound SoundFX("target",DOFContactors):End Sub
Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySound SoundFX("target",DOFContactors):End Sub
Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySound SoundFX("target",DOFContactors):End Sub
Sub sw21_Hit:vpmTimer.PulseSw 21:PlaySound SoundFX("target",DOFContactors):End Sub
Sub sw24_Hit:vpmTimer.PulseSw 24:PlaySound SoundFX("target",DOFContactors):End Sub
```

## script.vbs lines 325-358

```vb
 SolCallback(6) = "vpmSolSound ""knocker"","
 SolCallback(7) = "bsTrough.SolOut"
 SolCallBack(8) = "SolTopHole"
 SolCallback(14) = "SolRaiseDrop"
 SolCallback(19) = "vpmNudge.SolGameOn"

 Sub SolTopHole(Enabled)
     If Enabled Then
         bsSaucer.SolOut 1
         sw32a.IsDropped = 0
         sw32a.TimerEnabled = 1
     End If
 End Sub

 Sub sw32a_Timer:sw32a.IsDropped = 1:Me.TimerEnabled = 0:End Sub


 Sub SolRaiseDrop(enabled)
   If enabled Then
      dttimer.interval=500
      dttimer.enabled=True
   End if
 End Sub


 Sub dttimer_Timer()
   dttimer.enabled=False
   dtBank.DropSol_On
   lightdt1.state = 0
   lightdt2.state = 0
   lightdt3.state = 0
   lightdt4.state = 0
   lightdt5.state = 0
   lightdt6.state = 0
```

## script.vbs lines 366-383

```vb
 SolCallback(sLRFlipper) = "SolRFlipper"
 SolCallback(sLLFlipper) = "SolLFlipper"

 Sub SolLFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd:PlaySound "buzz", -1 , .06, -1
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart:StopSound "buzz"
     End If
  End Sub

 Sub SolRFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd:Playsound "buzz1", -1 , .05, 1
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart:StopSound "buzz1"
     End If
 End Sub
```

## script.vbs lines 406-426

```vb
 Sub editDips
     Dim vpmDips:Set vpmDips = New cvpmDips
     With vpmDips
         .AddForm 320, 258, "Star Trek - DIP switch settings"
         .AddChk 214, 218, 95, Array("Match feature", &H00100000)
         .AddChk 214, 234, 95, Array("Credits display", &H00080000)
         .AddFrame 2, 5, 88, "HyperSpace lane", &H00200000, Array("Start at 2K", 0, "Start at 4K", &H200000)
         .AddFrame 2, 55, 88, "BALLY value", &H10000000, Array("Start at 10K", 0, "Start at 25K", &H10000000)
         .AddFrame 2, 105, 88, "BALLY Special", &H00400000, Array("Each time", &H400000, "Only once", 0)
         .AddFrame 2, 155, 88, "Center target", &H00800000, Array("Always lit", &H800000, "Alternating", 0)
         .AddFrame 2, 205, 88, "Outlanes", &H20000000, Array("Both lit", &H20000000, "Alternating", 0)
         .AddFrame 105, 5, 88, "Balls per game", &H0F009F1F, Array("3 balls", &H01000A04, "5 balls", &H01008A04)
         .AddFrame 105, 53, 88, "Play mode", &H00006000, Array("Replay", &H6000, "Extra Ball", &H4000, "Novelty", 0, "Unknown", &H2000)
         .AddFrame 105, 129, 88, "Sound settings", &H80000080, Array("Few", 0, "More", &H80, "Most", &H80000000, "Full", &H80000080)
         .AddFrame 105, 205, 88, "Return lanes", &H40000000, Array("Both lit", &H40000000, "Alternating", 0)
         .AddFrame 208, 5, 93, "High game to date", &H00000060, Array("No award", 0, "1 credit", &H20, "2 credits", &H40, "3 credits", &H60)
         .AddFrame 208, 83, 93, "Max. credits", &H00070000, Array("5 credits", 0, "10 credits", &H10000, "15 credits", &H20000, "20 credits", &H30000, "25 credits", &H40000, "30 credits", &H50000, "35 credits", &H60000, "40 credits", &H70000)
         .ViewDips
     End With
 End Sub
 Set vpmShowDips = GetRef("editDips")
```

## script.vbs lines 431-435

```vb
dim xx

For each xx in GI:xx.State = 1: Next
For each xx in GI_low:xx.State = 1: Next
For each xx in GI_Other:xx.State = 1: Next
```

## script.vbs lines 441-501

```vb
Set Lights(1) = l1
Set Lights(2) = l2
Set Lights(3) = l3
Set Lights(5) = l5
Set Lights(6) = l6
Set Lights(7) = l7
Set Lights(8) = l8
Set Lights(9) = l9
Set Lights(10) = l10
Set Lights(11) = l11
Set Lights(12) = l12
Set Lights(13) = l13 'Ball in Play
Set Lights(14) = l14
Set Lights(15) = l15 'Player 1
Set Lights(17) = l17
Set Lights(18) = l18
Set Lights(19) = l19
Lights(20)=Array(l20,l20b)
Set Lights(21) = l21
Set Lights(22) = l22
Set Lights(23) = l23
Set Lights(24) = l24
Set Lights(25) = l25
Set Lights(26) = l26
Set Lights(27) = l27 'Match
Set Lights(28) = l28
Set Lights(29) = l29 'High Score to Date
Set Lights(30) = l30
Set Lights(31) = l31 'Player 2
Set Lights(33) = l33
Set Lights(34) = l34
Set Lights(35) = l35
Lights(36)= Array(l36,l36b)
Set Lights(37) = l37
Set Lights(38) = l38
Set Lights(39) = l39
Set Lights(40) = l40
Set Lights(41) = l41
Set Lights(42) = l42
Set Lights(43) = l43 'SAME PLAYER SHOOTS AGAIN
Set Lights(44) = l44
Set Lights(45) = l45 'GAME OVER
Set Lights(46) = l46
Set Lights(47) = l47 'Player 3
Set Lights(49) = l49
Set Lights(50) = l50
Set Lights(52) = l52
Set Lights(53) = l53
Set Lights(54) = l54
Set Lights(55) = l55
Set Lights(56) = l56
Set Lights(57) = l57
Set Lights(58) = l58
Set Lights(59) = l59 'coin light
Set Lights(60) = l60
Set Lights(61) = l61 'TILT
Set Lights(62) = l62
Set Lights(63) = l63 'Player 4
'Lights(65) = Array(bumperlight1,bumperlight1a)  'Bumper L
'Lights(66) = Array(bumperlight2,bumperlight2a)  'Bumper R
'Lights(67) = Array(bumperlight3,bumperlight3a)  'Bumper C
```

## script.vbs lines 837-844

```vb
 Sub UpdateTextBoxes()
     NFadeT 13, l13, "BALL IN PLAY"
     NFadeT 27, l27, "MATCH"
     NFadeT 29, l29, "HIGH SCORE TO DATE"
     NFadeT 43, l43, "SAME PLAYER SHOOTS AGAIN"
     NFadeT 45, l45, "GAME OVER"
     NFadeT 61, l61, "TILT"
 End Sub
```
