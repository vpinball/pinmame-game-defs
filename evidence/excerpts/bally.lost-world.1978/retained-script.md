# Lost World retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 284687d7bbf85fd58ac0b0248344ad449c0ca3c0e3743e86ed44528b7b5cadfe. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs lines 17-28

```vb
LoadVPM "01550000", "Bally.vbs", 3.26

Dim bsTrough, bsLSaucer, bsRSaucer, cbR
Dim x

Const cGameName = "lostwrld"

Const UseSolenoids = 1
Const UseLamps = 0
Const UseGI = 0
Const UseSync = 0
Const HandleMech = 0
```

## script.vbs lines 71-112

```vb
    ' Nudging
    vpmNudge.TiltSwitch = 7
    vpmNudge.Sensitivity = 1
    vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingshot)

    ' Trough
    Set bsTrough = New cvpmBallStack
    With bsTrough
        .InitSw 0, 8, 0, 0, 0, 0, 0, 0
        .InitKick BallRelease, 80, 6
        .InitEntrySnd "fx_Solenoid", "fx_Solenoid"
        .InitExitSnd "fx_ballrel", "fx_Solenoid"
        .Balls = 1
    End With

    ' Captive right ball
    Set cbR = New cvpmCaptiveBall
    With cbR
        .InitCaptive cbRtrigger, cbRwall, cbRkicker, 0
        .Start
        .ForceTrans = .99
        .MinForce = 3.8
    '.CreateEvents "cbR"
    End With

    ' Left Saucer
    Set bsLSaucer = New cvpmBallStack
    With bsLSaucer
        .InitSaucer sw23, 23, 145, 20
        .InitExitSnd SoundFX("fx_kicker", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
        .KickAngleVar = 2
        .KickForceVar = 2
    End With

    ' Right Saucer
    Set bsRSaucer = New cvpmBallStack
    With bsRSaucer
        .InitSaucer sw24, 24, 215, 20
        .InitExitSnd SoundFX("fx_kicker", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
        .KickAngleVar = 2
        .KickForceVar = 2
    End With
```

## script.vbs lines 154-154

```vb
    vpmTimer.PulseSw 37
```

## script.vbs lines 173-173

```vb
    RightSlingShot.TimerEnabled = 1
```

## script.vbs lines 185-255

```vb
Sub r2a_Hit:vpmTimer.PulseSw 2:End Sub
Sub r2b_Hit:vpmTimer.PulseSw 2:End Sub
Sub r1a_Hit:vpmTimer.PulseSw 1:End Sub
Sub r1b_Hit:vpmTimer.PulseSw 1:End Sub

' Bumpers
Sub Bumper1_Hit:vpmTimer.PulseSw 40:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, -0.05, 0.15:End Sub
Sub Bumper2_Hit:vpmTimer.PulseSw 39:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0, 0.15:End Sub
Sub Bumper3_Hit:vpmTimer.PulseSw 38:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.05, 0.15:End Sub

' Drain holes
Sub Drain_Hit:PlaySound "fx_drain":bsTrough.AddBall Me:End Sub

'Saucer
Sub sw23_Hit:PlaySound "fx_kicker_enter", 0, 1, -0.01:bsLSaucer.AddBall 0:End Sub
Sub sw24_Hit:PlaySound "fx_kicker_enter", 0, 1, 0.01:bsRSaucer.AddBall 0:End Sub

' Rollovers
Sub sw4_Hit:Controller.Switch(4) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw4_UnHit:Controller.Switch(4) = 0:End Sub

Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub

Sub sw25_Hit:Controller.Switch(25) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw25_UnHit:Controller.Switch(25) = 0:End Sub

Sub sw3_Hit:Controller.Switch(3) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw3_UnHit:Controller.Switch(3) = 0:End Sub

Sub sw32_Hit:Controller.Switch(32) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw32_UnHit:Controller.Switch(32) = 0:End Sub

Sub sw31_Hit:Controller.Switch(31) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
Sub sw31_UnHit:Controller.Switch(31) = 0:End Sub

Sub sw5b_Hit:Controller.Switch(5) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):SetLamp 65, 1:End Sub
Sub sw5b_UnHit:Controller.Switch(5) = 0:SetLamp 65, 0:End Sub

' Targets

Sub sw22_Hit:vpmTimer.PulseSw 22:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

Sub sw27_Hit:vpmTimer.PulseSw 27:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

Sub sw30_Hit:vpmTimer.PulseSw 30:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

Sub sw5_Hit:vpmTimer.PulseSw 5:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub

' Captive Ball
Sub cbRtrigger_Hit:cbR.TrigHit ActiveBall:End Sub
Sub cbRtrigger_UnHit:cbR.TrigHit 0:End Sub
Sub cbRwall_Hit:PlaySound "fx_collide", 0, 1, pan(ActiveBall):cbR.BallHit ActiveBall:End Sub
Sub cbRkicker_Hit:cbR.BallReturn Me:End Sub

'Spinner
Sub sw17_Spin:vpmTimer.PulseSw 17:PlaySound "spinner", 0, 1, -0.01:End Sub

'*********
'Solenoids
'*********

SolCallback(6) = "vpmSolSound ""fx_knocker"","
SolCallback(7) = "bsTrough.SolOut"
SolCallBack(8) = "SolLeftHole"
SolCallback(13) = "SolRightHole"
SolCallback(19) = "vpmNudge.SolGameOn"
```

## script.vbs lines 281-282

```vb
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 344-412

```vb
Sub UpdateLamps()
    NFadeL 1, l1
    NFadeL 2, l2
    NFadeL 3, l3
    NFadeL 4, l4
    NFadeL 5, l5
    NFadeL 7, l7
    NFadeL 8, l8
    NFadeL 9, l9
    NFadeLm 10, bumper1a
    NFadeLm 10, bumper1b
    NFadeLm 10, bumper2a
    NFadeL 10, bumper2b
    NFadeL 12, l12
    NFadeL 17, l17
    NFadeL 18, l18
    NFadeL 19, l19
    NFadeL 20, l20
    NFadeL 22, l22
    NFadeL 23, l23
    NFadeL 24, l24
    NFadeL 25, l25
    NFadeLm 26, bumper3a
    NFadeL 26, bumper3b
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
    NFadeL 43, l43
    NFadeL 44, l44
    NFadeL 49, l49
    NFadeL 50, l50
    NFadeL 52, l52
    NFadeL 53, l53
    NFadeL 54, l54
    NFadeL 55, l55
    NFadeL 57, l57
    NFadeL 58, l58
    NFadeL 59, l59
    NFadeL 60, l60
    NFadeL 65, ltop

    ' backdrop lights
    If VarHidden Then
        NFadeT 11, l11, "SAME PLAYER SHOOTS AGAIN"
        NFadeT 13, l13, "BALL IN PLAY"
        NFadeT 14, l14, "1"
        NFadeL 15, l15
        NFadeT 27, l27, "MATCH"
        NFadeT 29, l29, "HI SCORE TO DATE"
        NFadeT 45, l45, "GAME OVER"
        NFadeT 30, l30, "2"
        NFadeL 31, l31
        NFadeT 46, l46, "3"
        NFadeL 47, l47
        NFadeT 61, l61, "TILT"
        NFadeT 62, l62, "4"
        NFadeL 63, l63
    End If
'not used
' 6, 16, 21, 32, 48, 51, 56
End Sub
```
