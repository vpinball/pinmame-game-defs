# Spy Hunter retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 85acd38ce5ebd6979562fd16af4f22ca975a46fc1deb8b5f728328a114428460. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs line 9

```vb
Const cGameName="spyhuntr",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SCoin="coin"
```

## script.vbs lines 17-62

```vb
SolCallBack(10)="bsSaucer.SolOut"
SolCallback(11)="dtL.SolDropUp Not"
SolCallback(12)="vpmFlasher Flasher12,"   'Bumper sound turned to flasher
SolCallback(14)="bsTrough.SolOut"
SolCallback(15)="vpmSolSound ""knocker"","
SolCallback(17)="SGToggle"
SolCallback(19)="vpmNudge.SolGameOn"

SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"

Sub SolLFlipper(Enabled)
     If Enabled Then
         PlaySound"fx_Flipperup":LeftFlipper.RotateToEnd:LeftFlipper1.RotateToEnd
     Else
         PlaySound "fx_Flipperdown":LeftFlipper.RotateToStart:LeftFlipper1.RotateToStart
     End If
  End Sub

Sub SolRFlipper(Enabled)
     If Enabled Then
         PlaySound"fx_Flipperup":RightFlipper.RotateToEnd:RightFlipper1.RotateToEnd
     Else
         PlaySound "fx_Flipperdown":RightFlipper.RotateToStart:RightFlipper1.RotateToStart
     End If
End Sub

'**********************************************************************************************************

'Solenoid Controlled toys
'**********************************************************************************************************
Sub SGToggle(Enabled) 'Routine to handle the gate light accurately - not in light matrix
vpmSolDiverter Flipper3,True,Enabled
If GateLight.State=LightStateOn Then
    GateLight.State=LightStateOff
    Else
    GateLight.State=LightStateOn
End If
End Sub

'Primitive Flipper Code
Sub FlipperTimer_Timer
    Primitive9.roty = Flipper3.currentangle +90
    FlipperT3LS1.roty = LeftFlipper1.currentangle + 90
    FlipperT3LS.roty = RightFlipper1.currentangle +90
End Sub
```

## script.vbs lines 93-110

```vb
    vpmNudge.TiltSwitch=15
    vpmNudge.Sensitivity=2
    vpmNudge.TiltObj=Array(Bumper1,LeftSlingshot,RightSlingshot)

    Set dtL=New cvpmDropTarget
    dtL.InitDrop Array(sw17,sw18,sw19,sw20),Array(17,18,19,20)
    dtL.InitSnd "DTDrop","DTReset"

    Set bsTrough=New cvpmBallStack
    bsTrough.InitNoTrough BallRelease,8,110,4
    bsTrough.InitExitSnd "ballrelease","solon"

    Set bsSaucer=New cvpmBallStack
    bsSaucer.InitSaucer Kicker2,5,200,5
    bsSaucer.InitExitSnd "popper","solon"

    Captive1.CreateBall
    Captive1.Kick 60,6
```

## script.vbs lines 117-185

```vb
Sub Table1_KeyDown(ByVal KeyCode)
    If KeyCode=RightFlipperKey Then Controller.Switch(12)=1
    If KeyDownHandler(keycode) Then Exit Sub
    If keycode = PlungerKey Then Plunger.Pullback:playsound"plungerpull"
End Sub

Sub Table1_KeyUp(ByVal KeyCode)
    If KeyCode=RightFlipperKey Then Controller.Switch(12)=0
    If KeyUpHandler(keycode) Then Exit Sub
    If keycode = PlungerKey Then Plunger.Fire:PlaySound"plunger"
End Sub

'**********************************************************************************************************

'Drain and Kicker
Sub Drain_Hit:playsound"drain":bsTrough.addball me:End Sub
Sub Kicker2_Hit:bsSaucer.AddBall 0:End Sub

'Bumpers
Sub Bumper1_Hit:vpmTimer.PulseSw 14 : playsound"fx_bumper1": End Sub

'Drop Targets
 Sub sw17_Hit:dtL.Hit 1 :End Sub
 Sub sw18_Hit:dtL.Hit 2 :End Sub
 Sub sw19_Hit:dtL.Hit 3 :End Sub
 Sub sw20_Hit:dtL.Hit 4 :End Sub

'Stand up targets
Sub Sw21_Hit:vpmTimer.PulseSw 21:End Sub
Sub Sw22_Hit:vpmTimer.PulseSw 22:End Sub
Sub Sw23_Hit:vpmTimer.PulseSw 23:End Sub
Sub Sw24_Hit:vpmTimer.PulseSw 24:End Sub

Sub Sw26_Hit:vpmTimer.PulseSw 26:End Sub
Sub Sw27_Hit:vpmTimer.PulseSw 27:End Sub

Sub Sw28_Hit:vpmTimer.PulseSw 28:End Sub
Sub Sw29_Hit:vpmTimer.PulseSw 29:End Sub
Sub Sw30_Hit:vpmTimer.PulseSw 30:End Sub

Sub sw31_Hit:vpmTimer.PulseSw 21:End Sub
Sub sw32_Hit:vpmTimer.PulseSw 32:End Sub

Sub sw37_Hit:vpmTimer.PulseSw 37:End Sub

'Spinner
Sub Spinner1_Spin:vpmTimer.PulseSw 7 : playsound"fx_spinner" : End Sub

'Wire Tirggers
Sub SW25_Hit:Controller.Switch(25)=1 : playsound"rollover" : End Sub
Sub SW25_unHit:Controller.Switch(25)=0:End Sub
Sub SW25a_Hit:Controller.Switch(25)=1 : playsound"rollover" : End Sub
Sub SW25a_unHit:Controller.Switch(25)=0:End Sub
Sub SW33_Hit:Controller.Switch(33)=1 : playsound"rollover" : End Sub
Sub SW33_unHit:Controller.Switch(33)=0:End Sub


'Weapon Triggers
Sub sw2_Hit:vpmTimer.PulseSw 2 : playsound"rollover" : End Sub
Sub sw3_Hit:vpmTimer.PulseSw 3 : playsound"rollover" : End Sub
Sub sw4_Hit:vpmTimer.PulseSw 4 : playsound"rollover" : End Sub

Sub sw38_Hit:vpmTimer.PulseSw 38 : playsound"rollover" : End Sub
Sub sw39_Hit:vpmTimer.PulseSw 39 : playsound"rollover" : End Sub
Sub sw40_Hit:vpmTimer.PulseSw 40 : playsound"rollover" : End Sub

Sub sw34_Hit:vpmTimer.PulseSw 34 : playsound"rollover" : End Sub
Sub sw35_Hit:vpmTimer.PulseSw 35 : playsound"rollover" : End Sub
Sub sw36_Hit:vpmTimer.PulseSw 36 : playsound"rollover" : End Sub
```

## script.vbs lines 190-265

```vb
Set Lights(1)= Light1
Set Lights(2)= Light2
Set Lights(3)= Light3
Set Lights(4)= Light4
Set Lights(5)= Light5
Set Lights(6)= Light6
Set Lights(7)= Light7
Set Lights(8)= Light8
Set Lights(9)= Light9
Set Lights(10)= Light10
Set Lights(11)= Light11
Set Lights(12)= Light12
Set Lights(14)= Light14
Set Lights(15)= Light15
Set Lights(16)= Light16
Set Lights(17)= Light17
Set Lights(18)= Light18
Set Lights(19)= Light19
Set Lights(20)= Light20
Set Lights(21)= Light21
Set Lights(22)= Light22
Set Lights(23)= Light23
Set Lights(24)= Light24
Set Lights(25)= Light25
Set Lights(26)= Light26
Set Lights(28)= Light28
Set Lights(30)= Light30
Set Lights(31)= Light31
Set Lights(32)= Light32
Set Lights(33)= Light33
Set Lights(34)= Light34
Set Lights(35)= Light35
Set Lights(36)= Light36
Set Lights(37)= Light37
Set Lights(38)= Light38
Set Lights(39)= Light39
Set Lights(40)= Light40
Set Lights(41)= Light41
Set Lights(42)= Light42
Set Lights(43)= Light43
Set Lights(44)= Light44
Set Lights(46)= Light46
Set Lights(47)= Light47
Set Lights(49)= Light49
Set Lights(50)= Light50
Set Lights(51)= Light51
Set Lights(52)= Light52
Set Lights(53)= Light53
Set Lights(54)= Light54
Set Lights(55)= Light55
Set Lights(56)= Light56
Set Lights(57)= Light57
Set Lights(59)= Light59
Set Lights(60)= Light60
Set Lights(62)= Light62
Set Lights(63)= Light63
Set Lights(65)= Light65
Set Lights(66)= Light66
Set Lights(67)= Light67
Set Lights(81)= Light81
Set Lights(82)= Light82
Set Lights(83)= Light83
Set Lights(97)= Light97
Set Lights(98)= Light98
Set Lights(99)= Light99

Set Lights(113)= Light113
Set Lights(114)= Light114
Set Lights(115)= Light115

'BackGlass Lights
'Set Lights(13)= Light13
'Set Lights(27)= Light27
'Set Lights(29)= Light29
'Set Lights(45)= Light45
'Set Lights(61)= Light61
```

## script.vbs lines 371-381

```vb
dim xx

For each xx in GI:xx.State = 1: Next

'**********Sling Shot Animations
' Rstep and Lstep  are the variables that increment the animation
'****************
Dim RStep, Lstep

Sub RightSlingShot_Slingshot
    vpmTimer.PulseSw 1
```

## script.vbs lines 398-399

```vb
Sub LeftSlingShot_Slingshot
    vpmTimer.PulseSw 13
```
