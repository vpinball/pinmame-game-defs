# Silverball Mania retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 14e03f5b4155affd94e67ce46dc967407c7741e8adf2235eb78b0743cade3777. Trailing blanks are removed and tabs are printed as spaces. The splash text "Pharaoh (Williams)" is a leftover of the table's template; the game name is slbmania.

## script.vbs lines 868-875

```vb

'Solenoid Call backs
'**********************************************************************************************************
 SolCallback(6)     = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
 SolCallback(7)     = "bsTrough.SolOut"
 SolCallback(13)    = "UpKicker"
 SolCallback(14)    = "KickAndDown"

```

## script.vbs lines 894-918

```vb

'fantasy bumper flashers
 SolCallback(8) ="vpmFlasher array(Flasher8,Flasher8a),"
 SolCallback(9) ="vpmFlasher array(Flasher9,Flasher9a),"
 SolCallback(10)="vpmFlasher array(Flasher10,Flasher10a),"
'**********************************************************************************************************

'Solenoid Controlled toys
'**********************************************************************************************************
 dim NewlySet : NewlySet = False
 Sub KickAndDown(enabled)
    If enabled Then
        If NewlySet = True Then : KickIM.AutoFire : End If
        KickPost.IsDropped = True
        NewlySet = False
    End If
 End Sub

 Sub UpKicker(enabled)
    If enabled Then
        KickPost.IsDropped = False
        NewlySet = True
    End If
 End Sub

```

## script.vbs lines 969-984

```vb
    Set bsTrough = New cvpmBallStack
    bsTrough.Initsw 0,8,0,0,0,0,0,0
    bsTrough.InitKick BallRelease, 55, 4
    bsTrough.InitExitSnd SoundFX("BallRelease",DOFContactors),SoundFX("solenoid",DOFContactors)
    bsTrough.Balls = 1

    Set KickIM = New cvpmImpulseP
    KickIM.InitImpulseP KickIt, 30, 0
    KickIM.Random 1
    KickIM.Switch 1
    KickIM.InitExitSnd SoundFX("BallRelease",DOFContactors),SoundFX("solenoid",DOFContactors)
    KickIM.CreateEvents "KickIM"


    LedsTimer.enabled = 0

```

## script.vbs lines 1408-1530

```vb
Sub Drain_Hit:playsound"drain":bsTrough.addball me:End Sub

'Wire Triggers
Sub sw3_Hit:Controller.Switch(3)=1 : playsound"rollover" : End Sub
Sub sw3_unHit:Controller.Switch(3)=0:End Sub
Sub sw4_Hit:Controller.Switch(4)=1 : playsound"rollover" : End Sub
Sub sw4_unHit:Controller.Switch(4)=0:End Sub
Sub sw5_Hit:Controller.Switch(5)=1 : playsound"rollover" : End Sub
Sub sw5_unHit:Controller.Switch(5)=0:End Sub
Sub sw26_Hit:Controller.Switch(26)=1 : playsound"rollover" : End Sub
Sub sw26_unHit:Controller.Switch(26)=0:End Sub
Sub sw27_Hit:Controller.Switch(27)=1 : playsound"rollover" : End Sub
Sub sw27_unHit:Controller.Switch(27)=0:End Sub
Sub sw29_Hit:Controller.Switch(29)=1 : playsound"rollover" : End Sub
Sub sw29_unHit:Controller.Switch(29)=0:End Sub
Sub sw30_Hit:Controller.Switch(30)=1 : playsound"rollover" : End Sub
Sub sw30_unHit:Controller.Switch(30)=0:End Sub

'Star Triggers
Sub sw2_Hit:Controller.Switch(2)=1 : playsound"rollover" : End Sub
Sub sw2_unHit:Controller.Switch(2)=0:End Sub
Sub sw2a_Hit:Controller.Switch(2)=1 : playsound"rollover" : End Sub
Sub sw2a_unHit:Controller.Switch(2)=0:End Sub

'scoring rubbers
Sub sw34e_Hit():vpmtimer.pulsesw 34 : playsound SoundFX("slingshot",DOFContactors): End Sub
Sub sw34f_Hit():vpmtimer.pulsesw 34 : playsound SoundFX("slingshot",DOFContactors): End Sub
Sub sw34g_Hit():vpmtimer.pulsesw 34 : playsound SoundFX("slingshot",DOFContactors): End Sub
Sub sw34h_Hit():vpmtimer.pulsesw 34 : playsound SoundFX("slingshot",DOFContactors): End Sub

'Spinners
Sub Spinner_Spin:vpmTimer.PulseSw 25 : playsound"fx_spinner" : End Sub
Sub Spinner1_Spin:vpmTimer.PulseSw 33 : playsound"fx_spinner" : End Sub

'Stand Up Targets
Sub sw17_Hit():vpmtimer.pulsesw 17: End Sub
Sub sw18_Hit():vpmtimer.PulseSw 18: End Sub
Sub sw19_Hit():vpmtimer.PulseSw 19: End Sub
Sub sw20_Hit():vpmtimer.PulseSw 20: End Sub
Sub sw21_Hit():vpmtimer.PulseSw 21: End Sub
Sub sw22_Hit():vpmtimer.PulseSw 22: End Sub
Sub sw23_Hit():vpmtimer.PulseSw 23: End Sub
Sub sw24_Hit():vpmtimer.PulseSw 24: End Sub
Sub sw28_Hit():vpmtimer.PulseSw 28: End Sub
Sub sw31_Hit():vpmtimer.PulseSw 31: End Sub
Sub sw32_Hit():vpmtimer.PulseSw 32: End Sub


'Bumpers
Sub Bumper1_Hit:vpmTimer.PulseSw(38) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper2_Hit:vpmTimer.PulseSw(39) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper3_Hit:vpmTimer.PulseSw(40) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub

Sub sw34a_Hit:vpmtimer.pulsesw(34) : End Sub
Sub sw34b_Hit:vpmtimer.pulsesw(34) : End Sub
Sub sw34c_Hit:vpmtimer.pulsesw(34) : End Sub
Sub sw34d_Hit:vpmtimer.pulsesw(34) : End Sub



Set Lights(1)=Light1
Set Lights(2)=Light2
Set Lights(3)=Light3
Set Lights(4)=Light4
Set Lights(5)=Light5
Set Lights(6)=Light6
Set Lights(7)=Light7
Set Lights(8)=Light8
Set Lights(9)=Light9
Set Lights(10)=Light10
Set Lights(11)=Light11
Set Lights(17)=Light17
Set Lights(18)=Light18
Set Lights(19)=Light19
Set Lights(20)=Light20
Set Lights(21)=Light21
Set Lights(22)=Light22
Set Lights(23)=Light23
Set Lights(24)=Light24
Lights(25)=array(Light25,Light25a)
Set Lights(26)=Light26
Set Lights(33)=Light33
Set Lights(34)=Light34
Set Lights(35)=Light35
Set Lights(36)=Light36
Set Lights(37)=Light37
Set Lights(38)=Light38
Set Lights(39)=Light39
Set Lights(40)=Light40
Set Lights(41)=Light41
Set Lights(42)=Light42
Set Lights(43)=Light43
Set Lights(44)=Light44
Set Lights(49)=Light49
Set Lights(50)=Light50
Set Lights(51)=Light51
Lights(52)=array(Light52,Light52a)
Set Lights(53)=Light53
Set Lights(54)=Light54
Set Lights(55)=Light55
Set Lights(56)=Light56
Lights(57)=array(Light57,Light57a)
Set Lights(58)=Light58
Set Lights(59)=Light59
Set Lights(60)=Light60
'Backglass
'Set Lights(11)=    ' Shoot Again
'Set Lights(13)=    ' Ball In Play
'Set Lights(27)=    ' Match
'Set Lights(29)=    ' High Score To Date
'Set Lights(45)=    ' Game Over
'Set Lights(61)=    ' Tilt
 'Silverball on Backglass
'Set Lights(14)=    ' "S"
'Set Lights(30)=    ' "I"
'Set Lights(46)=    ' "L"
'Set Lights(62)=    ' "V"
'Set Lights(15)=    ' "E"
'Set Lights(31)=    ' "R"
'Set Lights(47)=    ' "B"
'Set Lights(63)=    ' "A"
'Set Lights(12)=    ' "L"
'Set Lights(28)=    ' "L"
```

## script.vbs lines 1733-1736

```vb

Sub RightSlingShot_Slingshot
    vpmTimer.PulseSw 36
    PlaySound SoundFX("left_slingshot",DOFContactors), 0, 1, 0.05, 0.05
```

## script.vbs lines 1751-1754

```vb

Sub LeftSlingShot_Slingshot
    vpmTimer.PulseSw 37
    PlaySound SoundFX("right_slingshot",DOFContactors),0,1,-0.05,0.05
```
