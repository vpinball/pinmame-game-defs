# Six Million Dollar Man retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 19fc04b4acd2c1088fbc860d89ac9ce578c259840f78fb5d214be3a7c1d81efb. Trailing blanks are removed and tabs are printed as spaces. The slingshot subs of lines 318 and 319 are defined once more at 622 and 647; VBScript runs the later definition.

## script.vbs lines 17-17

```vb
Const cGameName="smmanc",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SFlipperOn="fx_Flipperup",SFlipperOff="fx_Flipperdown"
```

## script.vbs lines 26-38

```vb
SolCallback(1)=  "SolPostDown"
SolCallback(6)=  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(7)=  "bsTrough.SolOut"
SolCallBack(8)=  "bsSaucer.SolOut"
SolCallback(13)= "SolPostUp"
SolCallback(15)= "SolRaiseDrop"     ' added pause so reset can wait for ball to clear
SolCallback(17)= "vpmSolDiverter OutGate, SoundFX(""gate"",DOFContactors), Not"
SolCallback(19)= "vpmNudge.SolGameOn"

 'Fantasy Bumper Lights
SolCallback(9)=  "vpmFlasher array(Flasher1,Flasher2),"
SolCallback(10)= "vpmFlasher array(Flasher3,Flasher4),"
SolCallback(11)= "vpmFlasher array(Flasher5,Flasher6),"
```

## script.vbs lines 41-42

```vb
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 62-95

```vb
Sub SolRaiseDrop(enabled)
   If enabled Then
     ' msgbox "Reset Targets"
      TargetResetT.interval=500
      TargetResetT.enabled=True
   End if
End Sub

Sub TargetResetT_Timer()
  TargetResetT.enabled=False
  dtR.DropSol_On
End Sub


Sub SolPostUp(Enabled)
    If Enabled Then
        PostUp.IsDropped=False
        CenterPost.Transz = 23
        Playsound SoundFX("Centerpost_Up",DOFContactors)
        Light53a.visible=1
        Light53.visible=0
    End If
End Sub


Sub SolPostDown(Enabled)
    If Enabled Then
        PostUp.IsDropped=True
        CenterPost.Transz = 0
        Playsound SoundFX("Centerpost_Down",DOFContactors)
        Light53a.visible=0
        Light53.visible=1
    End If
End Sub
```

## script.vbs lines 97-99

```vb
Sub FlipperTimer_Timer()
Primitiveflipper.RotY = OutGate.Currentangle
End Sub
```

## script.vbs lines 134-136

```vb
      vpmNudge.TiltSwitch = 7
      vpmNudge.Sensitivity = 5
      vpmNudge.TiltObj = Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingShot)
```

## script.vbs lines 138-154

```vb
    '**Trough
    Set bsTrough = New cvpmBallStack
    bsTrough.InitSw 0,8,0,0,0,0,0,0
    bsTrough.InitKick BallRelease, 45, 8
    bsTrough.InitExitSnd SoundFX("BallRelease",DOFContactors),"solenoid"
    bsTrough.Balls = 1

    '**Saucer
    Set bsSaucer = New cvpmBallStack
    bsSaucer.InitSaucer sw32, 32, 180, 5
    bsSaucer.KickForceVar = 2
    bsSaucer.KickAngleVar = 2
    bsSaucer.InitExitSnd SoundFX("popper",DOFContactors),"solon"

    Set dtR=New cvpmDropTarget
        dtR.InitDrop Array(sw1,sw2,sw3,sw4,sw5),Array(1,2,3,4,5)
        dtR.InitSnd SoundFX("DTDrop",DOFContactors),"DTReset"
```

## script.vbs lines 318-323

```vb
Sub LeftSlingshot_Slingshot:vpmTimer.PulseSw 36:End Sub
Sub RightSlingshot_Slingshot:vpmTimer.PulseSw 37:End Sub

'Spinner
Sub Spinner2_Spin():vpmTimer.pulsesw 20 : playsound"fx_spinner" : End Sub ' bug
Sub Spinner1_Spin():vpmTimer.pulsesw 21 : playsound"fx_spinner" : End Sub
```

## script.vbs lines 326-326

```vb
Sub Bumper1_Hit:vpmTimer.pulsesw 38 : playsound SoundFX("fx_bumper1",DOFContactors):StopSound"BM25":PlaySound"BM25": End Sub
```

## script.vbs lines 339-339

```vb
Sub Bumper2_Hit:vpmTimer.pulsesw 39 : playsound SoundFX("fx_bumper2",DOFContactors):StopSound"BM25":PlaySound"BM25": End Sub
```

## script.vbs lines 352-352

```vb
Sub Bumper3_Hit:vpmTimer.pulsesw 40 : playsound SoundFX("fx_bumper3",DOFContactors):StopSound"BM25":PlaySound"BM25": End Sub
```

## script.vbs lines 407-408

```vb
 Sub Sw4_Hit:dtR.Hit 4 :PlaySound"BM20":End Sub
 Sub Sw5_Hit:dtR.Hit 5 :PlaySound"BM20":End Sub
```

## script.vbs lines 411-438

```vb
Sub sw22_Hit:vpmTimer.PulseSw 22:PlaySound"BM20":End Sub
Sub sw23_Hit:vpmTimer.PulseSw 23:PlaySound"BM20":End Sub
Sub sw24_Hit:vpmTimer.PulseSw 24:PlaySound"BM20":End Sub
Sub sw27_Hit:vpmTimer.PulseSw 27:PlaySound"BM20":End Sub
Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySound"BM20":End Sub
Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySound"BM20":End Sub

'Trigger Wires
Sub sw14_Hit:Controller.Switch(14) = 1:PlaySound "rollover":PlaySound "BM00":End Sub
Sub sw14_UnHit:Controller.Switch(14) = 0:End Sub
Sub sw15_Hit:Controller.Switch(15) = 1:PlaySound "rollover":PlaySound "BM00":End Sub
Sub sw15_UnHit:Controller.Switch(15) = 0:End Sub
Sub sw35a_Hit:Controller.Switch(35) = 1:PlaySound "rollover":PlaySound "BM00":DOF 101, 1:End Sub
Sub sw35a_UnHit:Controller.Switch(35) = 0:DOF 101, 0:End Sub
Sub sw35b_Hit:Controller.Switch(35) = 1:PlaySound "rollover":PlaySound "BM00":DOF 102, 1:End Sub
Sub sw35b_UnHit:Controller.Switch(35) = 0:DOF 102, 0:End Sub
Sub sw17_Hit:Controller.Switch(17) = 1:PlaySound "rollover":PlaySound "BM00":End Sub
Sub sw17_UnHit:Controller.Switch(17) = 0:End Sub
Sub sw18_Hit:Controller.Switch(18) = 1:PlaySound "rollover":PlaySound "BM00":End Sub
Sub sw18_UnHit:Controller.Switch(18) = 0:End Sub

'Star Triggers
Sub sw25a_Hit:Controller.Switch(25) = 1:PlaySound "rollover":End Sub
Sub sw25a_UnHit:Controller.Switch(25) = 0:End Sub
Sub sw25b_Hit:Controller.Switch(25) = 1:PlaySound "rollover":End Sub
Sub sw25b_UnHit:Controller.Switch(25) = 0:End Sub
Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound "rollover":End Sub
Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub
```

## script.vbs lines 441-496

```vb
Set Lights(1)=Light1
Set Lights(2)=Light2
Set Lights(3)=Light3
Lights(4)=array(Light4,Light4a)
Lights(5)=array(Light5,Light5a)
Set Lights(6)=Light6
Set Lights(7)=Light7
Set Lights(8)=Light8
Set Lights(9)=Light9
Lights(10)=array(Light10,Light10a)
Set Lights(11)=Light11
Set Lights(12)=Light12
Set Lights(17)=Light17
Set Lights(18)=Light18
Set Lights(19)=Light19
Lights(20)=array(Light20,Light20a)
Set Lights(22)=Light22
Set Lights(23)=Light23
Set Lights(24)=Light24
Set Lights(25)=Light25
Lights(26)=array(Light26,Light26a)
'Lights(27)=array(Light27,Light27a)
Set Lights(28)=Light28
Set Lights(33)=Light33
Set Lights(34)=Light34
Set Lights(35)=Light35
Lights(36)=array(Light36,Light36a)
Set Lights(37)=Light37
Set Lights(38)=Light38
Set Lights(39)=Light39
Set Lights(40)=Light40
Lights(42)=array(Light42,Light42a)
Set Lights(44)=Light44
Set Lights(49)=Light49
Set Lights(50)=Light50
Set Lights(51)=Light51
Lights(52)=array(Light52,Light52a)
Lights(53)=array(Light53,Light53a) ' bug was 52
Set Lights(54)=Light54
Set Lights(55)=Light55
Set Lights(56)=Light56
Set Lights(57)=Light57
Set Lights(58)=Light58
Set Lights(59)=Light59

'Backglass Lights
'Set Lights(14)=Light14 'player 1
'Set Lights(15)=Light15 'player 5
'Set Lights(29)=Light29 'high score
'Set Lights(30)=Light30 'player 2
'Set Lights(31)=Light31 'player 6
'Set Lights(41)=Light41 'ballinplay
'Set Lights(45)=Light45 'game over
'Set Lights(46)=Light46 'player 3
'Set Lights(61)=Light61 'tilt
'Set Lights(62)=Light62 'player 4
```

## script.vbs lines 585-605

```vb
Sub editDips
    Dim vpmDips : Set vpmDips = New cvpmDips
    With vpmDips
        .AddForm 700,400,"The Six Million Dollar Man - DIP switches"
        .AddChk 7,10,180,Array("Match feature",&H00100000)'dip 21
        .AddChk 205,10,115,Array("Credits display",&H00080000)'dip 20
        .AddFrame 2,30,190,"Maximum credits",&H00070000,Array("10 credits",&H00010000,"15 credits",&H00020000,"25 credits",&H00040000,"40 credits",&H00070000)'dip 17&18&19
        .AddFrame 2,106,190,"Sound features",&H80000080,Array("chime effects",&H80000000,"chime and tunes",0,"noise",&H00000080,"noises and tunes",&H80000080)'dip 8&32
        .AddFrame 2,184,190,"High score feature",&H00006000,Array("no award",0,"extra ball",&H00004000,"replay",&H00006000)'dip 14&15
        .AddFrame 2,248,190,"50,000 special",&H10000000,Array("3X on 1 ball = special",0,"2X on 1 ball = special",&H10000000)'dip 29
        .AddFrame 205,30,190,"High score to date",&H00000060,Array("no award",0,"1 credit",&H00000020,"2 credits",&H00000040,"3 credits",&H00000060)'dip 6&7
        .AddFrame 205,106,190,"Balls per game", 32768,Array("3 balls",0,"5 balls", 32768)'dip 16
        .AddFrame 205,152,190,"Outlane special",&H00200000,Array("alternates from side to side",0,"both lanes lite for special",&H00200000)'dip 22
        .AddFrame 205,200,190,"Saucer adjustment",&H00400000,Array ("saucer starts at 3,000",0,"saucer starts at 5,000",&H00400000)'dip 23
        .AddFrame 205,248,190,"Upper and lower O target",&H00800000,Array("are not tied",0,"are tied together",&H00800000)'dip 24
        'dip 30&31 not used
        .AddLabel 50,310,300,20,"After hitting OK, press F3 to reset game with new settings."
        .ViewDips
    End With
End Sub
Set vpmShowDips = GetRef("editDips")
```

## script.vbs lines 622-624

```vb
Sub RightSlingShot_Slingshot
    PlaySound SoundFX("right_slingshot",DOFContactors), 0, 1, 0.05, 0.05
            Dim x
```

## script.vbs lines 631-631

```vb
    vpmTimer.PulseSw 36
```

## script.vbs lines 647-648

```vb
Sub LeftSlingShot_Slingshot
    PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
```

## script.vbs lines 656-656

```vb
    vpmTimer.PulseSw 37
```
