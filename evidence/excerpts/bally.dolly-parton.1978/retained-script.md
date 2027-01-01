# Dolly Parton retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 f512ba55097ec44dcaa387df77d094af71ff3c47485790044acc69a907d2d7fd. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs lines 19-24

```vb
Const cGameName = "dollyptb"

Const UseSolenoids = 1
Const UseLamps = 0
Const UseGI = 0
Const UseSync = 1
```

## script.vbs lines 68-95

```vb
    ' Nudging
    vpmNudge.TiltSwitch = swTilt
    vpmNudge.Sensitivity = 3
    vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingshot, Sling1, Sling2, Sling3, Sling4, Sling5)

    ' Trough
    Set bsTrough = New cvpmBallStack
    With bsTrough
        .InitSw 0, 8, 0, 0, 0, 0, 0, 0
        .InitKick BallRelease, 80, 6
        .InitExitSnd "fx_ballrel", "fx_Solenoid"
        .Balls = 1
    End With

    ' Top Eject Hole
    Set bsTP = New cvpmBallStack
    With bsTP
        .InitSaucer sw24, 24, 220, 12
        .InitExitSnd SoundFX("fx_kicker", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
        .KickForceVar = 3
        .KickAngleVar = 3
    End With

    ' Drop targets
    set dtbank1 = new cvpmdroptarget
    With dtbank1
        .initdrop array(sw1, sw2, sw3, sw4), array(1, 2, 3, 4)
        .initsnd SoundFX("fx_droptarget", DOFDropTargets), SoundFX("fx_resetdrop", DOFContactors)
```

## script.vbs lines 130-136

```vb
Sub LeftSlingShot_Slingshot
    PlaySound SoundFX("fx_slingshot", DOFContactors), 0, 1, -0.05, 0.05
    LeftSling4.Visible = 1
    Lemk.RotX = 26
    LStep = 0
    vpmTimer.PulseSw 37
    LeftSlingShot.TimerEnabled = 1
```

## script.vbs lines 148-154

```vb
Sub RightSlingShot_Slingshot
    PlaySound SoundFX("fx_slingshot", DOFContactors), 0, 1, 0.05, 0.05
    RightSling4.Visible = 1
    Remk.RotX = 26
    RStep = 0
    vpmTimer.PulseSw 36
    RightSlingShot.TimerEnabled = 1
```

## script.vbs lines 166-217

```vb
Sub Sling1_Hit:vpmTimer.PulseSw 34:End Sub
Sub Sling2_Hit:vpmTimer.PulseSw 34:End Sub
Sub Sling3_Hit:vpmTimer.PulseSw 34:End Sub
Sub Sling4_Hit:vpmTimer.PulseSw 34:End Sub
Sub Sling5_Hit:vpmTimer.PulseSw 34:End Sub
Sub Sling6_Hit:vpmTimer.PulseSw 34:End Sub

' Bumpers
Sub Bumper1_Hit:vpmTimer.PulseSw 40:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.15, 0.15:End Sub
Sub Bumper2_Hit:vpmTimer.PulseSw 39:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.15, 0.15:End Sub
Sub Bumper3_Hit:vpmTimer.PulseSw 38:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.15, 0.15:End Sub

' Drain holes
Sub Drain_Hit:Playsound "fx_drain":bsTrough.AddBall Me:End Sub
'Sub Drain_Hit:Me.Destroyball:End Sub 'debug

' Rollovers
Sub sw23_Hit:Controller.Switch(23) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub

Sub sw22_Hit:Controller.Switch(22) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw22_UnHit:Controller.Switch(22) = 0:End Sub

Sub sw21_Hit:Controller.Switch(21) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw21_UnHit:Controller.Switch(21) = 0:End Sub

Sub sw20_Hit:Controller.Switch(20) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw20_UnHit:Controller.Switch(20) = 0:End Sub

Sub sw35_Hit:Controller.Switch(35) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub

'Spinner
Sub Spinner_Spin():vpmTimer.PulseSw 17:PlaySound "fx_spinner":End Sub

' Droptargets
Sub sw1_Hit:dtbank1.Hit 1:End Sub
Sub sw2_Hit:dtbank1.Hit 2:End Sub
Sub sw3_Hit:dtbank1.Hit 3:End Sub
Sub sw4_Hit:dtbank1.Hit 4:End Sub

' Targets
Sub sw19_Hit:vpmTimer.PulseSw 19:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw30_Hit:vpmTimer.PulseSw 30:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw31_Hit:vpmTimer.PulseSw 31:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw32_Hit:vpmTimer.PulseSw 32:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub
Sub sw5_Hit:vpmTimer.PulseSw 5:PlaySound SoundFX("fx_target", DOFTargets), 0, 1, pan(ActiveBall):End Sub

' Saucer
Sub sw24_Hit:PlaySound "fx_kicker_enter":bsTP.AddBall Me:End Sub
```

## script.vbs lines 223-235

```vb
SolCallback(6) = "vpmSolSound ""fx_knocker"","
SolCallback(7) = "bsTrough.SolOut"
SolCallback(13) = "SolTopHole"
SolCallback(15) = "dtbank1.SolDropUp"
SolCallback(19) = "vpmNudge.SolGameOn"

Sub SolTopHole(Enabled)
    If Enabled Then
        bsTP.SolOut 1
        sw24Metal.IsDropped = 0
        sw24metal.TimerEnabled = 1
    End If
End Sub
```

## script.vbs lines 243-244

```vb
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 428-474

```vb
Sub UpdateLamps
    NFadeL 1, l1
    NFadeL 2, l2
    NFadeL 3, l3
    'NFadeL 4, l4
    NFadeL 5, l5
    NFadeL 6, l6
    NFadeL 7, l7
    NFadeL 8, l8
    NFadeL 9, l9
    'NFadeL 10, l10
    NFadeL 11, l11
    NFadeL 12, l12
    NFadeL 17, l17
    NFadeL 18, l18
    NFadeL 19, l19
    NFadeL 20, l20
    NFadeL 21, l21
    NFadeL 22, l22
    NFadeL 23, l23
    NFadeL 24, l24
    NFadeL 25, l25
    NFadeL 28, l28
    NFadeL 33, l33
    NFadeL 34, l34
    NFadeL 35, l35
    NFadeL 36, l36
    NFadeL 37, l37
    NFadeL 38, l38
    NFadeL 39, l39
    NFadeL 40, l40
    NFadeL 41, l41
    NFadeL 42, l42
    'NFadeL 43, l43
    NFadeL 44, l44
    NFadeL 49, l49
    NFadeL 50, l50
    'NFadeL 51, l51
    NFadeL 52, l52
    NFadeL 53, l53
    NFadeL 54, l54
    NFadeL 55, l55
    NFadeL 56, l56
    'NFadeL 57, l57
    NFadeL 58, l58
    NFadeL 59, l59

```
