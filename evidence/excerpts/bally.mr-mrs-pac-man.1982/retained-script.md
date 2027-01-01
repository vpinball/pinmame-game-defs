# Mr. & Mrs. Pac-Man retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 b6952648c5519114d1a8ae0eccd6cf5b63af8b2999313f466956d4e445f432a1. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs line 9

```vb
Const cGameName="m_mpac",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
```

## script.vbs lines 29-49

```vb
SolCallback(1)=     "bsSaucer.SolOut"  'Left Kick
SolCallback(2)=     "bsSaucer.SolOutAlt" 'Right Kick
SolCallback(3)=     "bsSaucer2.SolOut"
SolCallback(6)=     "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(7)=     "bsTrough.SolOut"
SolCallback(8)=     "dtL.SolUnHit 1,"
SolCallback(13)=    "dtL.SolDropUp"
SolCallback(14)=    "dtR.SolDropUp"
SolCallback(15)=    "dtC.SolDropUp"
SolCallback(17)=    "SolDiv"
SolCallback(19)=    "vpmNudge.SolGameOn"
SolCallback(33)=    "dtL.SolUnHit 2,"
SolCallback(34)=    "dtL.SolUnHit 3,"
SolCallback(35)=    "dtL.SolUnHit 4,"
SolCallback(36)=    "dtR.SolUnHit 1,"
SolCallback(37)=    "dtR.SolUnHit 2,"
SolCallback(38)=    "dtR.SolUnHit 3,"
SolCallback(39)=    "dtR.SolUnHit 4,"

SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 71-81

```vb
Sub SolDiv(Enabled)
     If Enabled Then
        PlaySound SoundFX("fx_Flipperup",DOFContactors):
        LeftGate.RotateToEnd
        LeftGatePrim.rotY = 43
     Else
        PlaySound SoundFX("fx_Flipperdown",DOFContactors):
        LeftGate.RotateToStart
        LeftGatePrim.rotY = 0
     End If
End Sub
```

## script.vbs lines 113-142

```vb
    vpmNudge.TiltSwitch=15
    vpmNudge.Sensitivity=2
    vpmNudge.TiltObj=Array(Bumper1,Bumper2,LeftSlingshot,RightSlingshot)

    Set bsTrough=new cvpmBallStack
        bsTrough.InitSw 0,5,0,0,0,0,0,0
        bsTrough.InitKick BallRelease,90,5
        bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
        bsTrough.Balls=1

    Set bsSaucer=New cvpmBallStack
        bsSaucer.InitSaucer sw7,7,45,10
        bsSaucer.InitAltKick 260,10
        bsSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

    Set bsSaucer2=New cvpmBallStack
        bsSaucer2.InitSaucer sw8,8,178,5
        bsSaucer2.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

    Set dtL=New cvpmDropTarget
        dtL.InitDrop Array(sw1,sw2,sw3,sw4),Array(1,2,3,4)
        dtL.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)

    Set dtC=New cvpmDropTarget
        dtC.InitDrop Array(sw22,sw23,sw24),Array(22,23,24)
        dtC.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)

    Set dtR=New cvpmDropTarget
        dtR.InitDrop Array(sw25,sw26,sw27,sw28),Array(25,26,27,28)
        dtR.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)
```

## script.vbs lines 156-243

```vb
Sub Table1_KeyDown(ByVal KeyCode)
    If KeyDownHandler(keycode) Then Exit Sub
    If keycode = PlungerKey Then Plunger.Pullback:playsound"plungerpull"
    If KeyCode=LeftFlipperKey Then Controller.Switch(33)=1
    If KeyCode=RightFlipperKey Then Controller.Switch(37)=1
End Sub

Sub Table1_KeyUp(ByVal KeyCode)
    If KeyUpHandler(keycode) Then Exit Sub
    If keycode = PlungerKey Then Plunger.Fire:PlaySound"plunger"
    If KeyCode=LeftFlipperKey Then Controller.Switch(33)=0
    If KeyCode=RightFlipperKey Then Controller.Switch(37)=0
End Sub

'**********************************************************************************************************

 ' Drain hole and kickers
Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
Sub sw7_Hit:bsSaucer.AddBall 0 : playsound "popper_ball": End Sub
Sub sw8_Hit:bsSaucer2.AddBall 0 : playsound "popper_ball": End Sub

'Drop Targets
Sub sw1_Dropped:dtL.Hit 1:End Sub
Sub sw2_Dropped:dtL.Hit 2:End Sub
Sub sw3_Dropped:dtL.Hit 3:End Sub
Sub sw4_Dropped:dtL.Hit 4:End Sub

Sub sw22_Dropped:dtC.Hit 1:End Sub
Sub sw23_Dropped:dtC.Hit 2:End Sub
Sub sw24_Dropped:dtC.Hit 3:End Sub

Sub sw25_Dropped:dtR.Hit 1:End Sub
Sub sw26_Dropped:dtR.Hit 2:End Sub
Sub sw27_Dropped:dtR.Hit 3:End Sub
Sub sw28_Dropped:dtR.Hit 4:End Sub

'Wire Triggers
Sub sw12_Hit:Controller.Switch(12)=1 : playsound"rollover" : End Sub
Sub sw12_unHit:Controller.Switch(12)=0:End Sub
Sub sw12a_Hit:Controller.Switch(12)=1 : playsound"rollover" : End Sub
Sub sw12a_unHit:Controller.Switch(12)=0:End Sub
Sub sw13_Hit:Controller.Switch(13)=1 : playsound"rollover" : End Sub
Sub sw13_unHit:Controller.Switch(13)=0:End Sub
Sub sw14_Hit:Controller.Switch(14)=1 : playsound"rollover" : End Sub
Sub sw14_unHit:Controller.Switch(14)=0:End Sub

'Bumpers
Sub Bumper1_Hit : vpmTimer.PulseSw(17) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper2_Hit : vpmTimer.PulseSw(18) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub

'Star Trigger
Sub sw21_Hit:Controller.Switch(21)=1 : playsound"rollover" : End Sub
Sub sw21_unHit:Controller.Switch(21)=0:End Sub

'Scoring Rubbers
Sub sw29a_Hit:vpmTimer.PulseSw 29 : playsound"flip_hit_3" : End Sub
Sub sw29b_Hit:vpmTimer.PulseSw 29 : playsound"flip_hit_3" : End Sub
Sub sw29c_Hit:vpmTimer.PulseSw 29 : playsound"flip_hit_3" : End Sub

'Gate switches
Sub sw30a_Hit:vpmTimer.PulseSw 30:End Sub
Sub sw30b_Hit:vpmTimer.PulseSw 30:End Sub

'Stand Up Targets
Sub S34_Hit:vpmTimer.PulseSw 34:End Sub
Sub S35_Hit:vpmTimer.PulseSw 35:End Sub
Sub S36_Hit:vpmTimer.PulseSw 36:End Sub

Sub S38_Hit:vpmTimer.PulseSw 38:End Sub
Sub S39_Hit:vpmTimer.PulseSw 39:End Sub
Sub S40_Hit:vpmTimer.PulseSw 40:End Sub


Set Motorcallback=Getref("UpdateSolenoids")
Sub UpdateSolenoids
    Dim Changed,Count,funcName,ii,sel,solNo
    Changed=Controller.ChangedSolenoids
    If Not IsEmpty(Changed) Then
        sel=Controller.Lamp(87)
        Count=UBound(Changed,1)
        For ii=0 To Count
            solNo=Changed(ii,CHGNO)
            If SolNo>=9 And SolNo<=15 And sel Then solNo=solNo+24 '9->33 etc
            funcName=SolCallback(solNo)
            If funcName<>"" Then Execute funcName&" CBool("&Changed(ii,CHGSTATE)&")"
        Next
    End If
End Sub
```

## script.vbs lines 246-345

```vb
Sub UpdateLamps
    Dim ii,Lamp1,Lamp2,Lamp3,stat1,stat2,chgLamp
    ChgLamp=Controller.ChangedLamps
    If IsEmpty(ChgLamp) Then Exit Sub
    On Error Resume Next
    For ii=0 To UBound(ChgLamp)
        Lights(ChgLamp(ii,CHGNO)).State=ChgLamp(ii,CHGSTATE)
    Next
    On Error Goto 0
    For ii=0 To UBound(ChgLamp)
        If IsObject(Matrix(ChgLamp(ii,CHGNO))) Then
            lamp1=chgLamp(ii,CHGNO) And 63:stat1=Controller.Lamp(lamp1)
            lamp2=lamp1+64:stat2=Controller.Lamp(lamp2)
            lamp3=lamp2+8
            If stat1 Then
                If stat2 Then
                    Matrix(lamp2).State=0:Matrix(lamp1).State=0:Matrix(lamp3).State=1
                Else
                    Matrix(lamp3).State=0:Matrix(lamp2).State=0:Matrix(lamp1).State=1
                End If
            Else
                If stat2 Then
                    Matrix(lamp3).State=0:Matrix(lamp1).State=0:Matrix(lamp2).State=1
                Else
                    Matrix(lamp3).State=0:Matrix(lamp2).State=0:Matrix(lamp1).State=1:Matrix(lamp1).State=0
                End If
            End If
        End If
    Next
    L8a.State=L8.State
    L9a.State=L9.State
    L10a.State=L10.State
    L25a.State=L25.State
    L41a.State=L41.State
    L42a.State=L42.State
    L57a.State=L57.State
    L71a.State=L71.State

End Sub


'-------------------------------------
' Map lights into array
'-------------------------------------
Dim Matrix(128)

' Matrix Yellow
Set Matrix(1)=L1
Set Matrix(2)=L2
Set Matrix(3)=L3
Set Matrix(4)=L4
Set Matrix(5)=L5
Set Matrix(6)=L6
Set Matrix(17)=L17
Set Matrix(18)=L18
Set Matrix(19)=L19
Set Matrix(20)=L20
Set Matrix(21)=L21
Set Matrix(22)=L22
Set Matrix(33)=L33
Set Matrix(34)=L34
Set Matrix(35)=L35
Set Matrix(36)=L36
Set Matrix(37)=L37
Set Matrix(38)=L38
Set Matrix(49)=L49
Set Matrix(50)=L50
Set Matrix(51)=L51
Set Matrix(52)=L52
Set Matrix(53)=L53
Set Matrix(54)=L54
Set Matrix(55)=L55

' Matrix Red
Set Matrix(65)=L65
Set Matrix(66)=L66
Set Matrix(67)=L67
Set Matrix(68)=L68
Set Matrix(69)=L69
Set Matrix(70)=L70
Set Matrix(81)=L81
Set Matrix(82)=L82
Set Matrix(83)=L83
Set Matrix(84)=L84
Set Matrix(85)=L85
Set Matrix(86)=L86
Set Matrix(97)=L97
Set Matrix(98)=L98
Set Matrix(99)=L99
Set Matrix(100)=L100
Set Matrix(101)=L101
Set Matrix(102)=L102
Set Matrix(113)=L113
Set Matrix(114)=L114
Set Matrix(115)=L115
Set Matrix(116)=L116
Set Matrix(117)=L117
Set Matrix(118)=L118
Set Matrix(119)=L119

```

## script.vbs lines 373-410

```vb
'PF lights
Set Lights(7)=L7
Set Lights(8)=L8
Set Lights(9)=L9
Set Lights(10)=L10
'Set Lights(11)=L11'Shoot Again
Set Lights(12)=L12
'Set Lights(13)=L13'Ball In Play
Set Lights(14)=L14
Set Lights(15)=L15
Set Lights(23)=L23
Set Lights(24)=L24
Set Lights(25)=L25
Set Lights(26)=L26
'Set Lights(27)=L27'Match
Set Lights(28)=L28
'Set Lights(29)=L29'High Score
Set Lights(30)=L30
Set Lights(31)=L31
Set Lights(39)=L39
Set Lights(40)=L40
Set Lights(41)=L41
Set Lights(42)=L42
Set Lights(43)=L43
Set Lights(44)=L44
'Set Lights(45)=L45'Game Over
Set Lights(46)=L46
Set Lights(47)=L47
Set Lights(56)=L56
Set Lights(57)=L57
Set Lights(58)=L58
Set Lights(59)=L59' Apron Credit
Set Lights(60)=L60
'Set Lights(61)=L61'Tilt
Set Lights(62)=L62
Set Lights(63)=L63
Set Lights(71)=L71
Set Lights(103)=L103
```
