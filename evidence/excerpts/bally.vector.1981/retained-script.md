# Vector retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 2d148913b876425d90a0c2a6c7b4a109703a5cada4501bcc797943570239fa4e. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs line 9

```vb
Const cGameName="vector",UseSolenoids=0,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
```

## script.vbs lines 28-51

```vb
SolCallback(1)              = "dtU.SolDropUp"                               ' Top Bank       Target Reset    (1)
SolCallback(2)              = "dtL.SolDropUp"                               ' Bot Bank Low   Target Reset    (7)
SolCallback(4)              = "dtLL.SolDropUp"                              ' Top Bank Upper Target Reset    (6)
SolCallback(3)              = "DoSaucerL"                               ' Saucer (Lower Left)       Release
SolCallback(5)              = "DoSaucerR"                               ' Saucer (Lower Right)      Release
SolCallback(6)              = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"                ' Knocker     (4)
SolCallback(7)              = "bsTrough.SolOut"                         ' Outhole Kicker (5)  (Ball Release)
SolCallback(9)              = "DoUpperSaucer3Up"                        ' Saucer (2nd Floor Top)    Release
SolCallback(10)             = "DoUpperSaucer3Down"                      ' Saucer (2nd Floor Top)    Release
SolCallback(11)             = "DoUpperSaucer2"                          ' Saucer (2nd Floor Mid)    Release
SolCallback(12)             = "DoUpperSaucer1"                          ' Saucer (2nd Floor Bottom) Release
SolCallback(18)             = ""                                        ' Coin Box (lockout) ()
SolCallback(19)             = "RelayAC"                                 ' K1 Relay (Flipper Enable)()

' These are reassigned in the Solenoid Timer Handler via Lamp 63 as a Selection Switch in VPM
SolCallback(31)             = "Drop1"                                   ' Lower Top Drop Target Down 1
SolCallback(32)             = "Drop2"                                   ' Lower Top Drop Target Down 2
SolCallback(33)             = "Drop3"                                   ' Lower Top Drop Target Down 3
SolCallback(34)             = "Drop4"                                   ' Lower Bot Drop Target Down 1
SolCallback(35)             = "Drop5"                                   ' Lower Bot Drop Target Down 2
SolCallback(36)             = "Drop6"                                   ' Lower Bot Drop Target Down 3

SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 97-113

```vb
        sel = Controller.Lamp(63)
        Count = UBound(Changed, 1)
        For ii = 0 To Count
            solNo = Changed(ii, CHGNO)
            If SolNo >= 7 And SolNo <= 12 And sel Then solNo = solNo +24
            funcName = SolCallback(solNo)
            If funcName <> "" Then Execute funcName & " CBool(" & Changed(ii, CHGSTATE) &")"
        Next
    End If
End Sub

 'Handle Solenoid Events
Sub SolTimer_Timer()
    Dim ChgSol, tmp, ii, CBoard, solnum
    ChgSol  = Controller.ChangedSolenoids
    If Not IsEmpty(ChgSol) Then
    CBoard = Controller.Lamp(63)
```

## script.vbs lines 165-222

```vb
    Set bsTrough = New cvpmBallStack
        bsTrough.Initsw 0,3,2,1,0,0,0,0
        bsTrough.InitKick BallRelease,90,25
        bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
        bsTrough.Balls = 3
        bsTrough.IsTrough = True

    ' Saucer (Bottom Left)
    Set bsSaucerL = New cvpmBallStack
        bsSaucerL.InitSaucer SaucerL,swLeftBottomSaucer,78,16

        bsSaucerL.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

     ' Saucer Magnet Left
    Set SLMagnet = New cvpmMagnet
        SLMagnet.InitMagnet SaucerLeftMagnet, 9
        SLMagnet.GrabCenter = 0
        SLMagnet.MagnetOn = 1
        SLMagnet.CreateEvents "SLMagnet"

    ' Saucer (Bottom Right)
    Set bsSaucerR = New cvpmBallStack
        bsSaucerR.InitSaucer SaucerR,swRightBottomSaucer,-87,16
        bsSaucerR.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

     ' Saucer Magnet Right
    Set SRMagnet = New cvpmMagnet
        SRMagnet.InitMagnet SaucerRightMagnet, 9
        SRMagnet.GrabCenter = 0
        SRMagnet.MagnetOn = 1
        SRMagnet.CreateEvents "SRMagnet"

    ' Saucer (2nd Floor Bottom)
    Set bsSaucer1 = New cvpmBallStack
        bsSaucer1.InitSaucer Saucer1,swUpperSaucer1,178,1.30
        bsSaucer1.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

    ' Saucer (2nd Floor Middle)
    Set bsSaucer2 = New cvpmBallStack
        bsSaucer2.InitSaucer Saucer2,swUpperSaucer2,180,4
        bsSaucer2.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

    ' Saucer (2nd Floor Top)
    Set bsSaucer3 = New cvpmBallStack
        bsSaucer3.InitSaucer Saucer3,swUpperSaucer3,340,18
        bsSaucer3.InitAltKick 160,10
        bsSaucer3.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

    Set dtL=New cvpmDropTarget
        dtL.InitDrop Array(sw26,sw27,sw28),Array(swLowerDropTargetRight,swLowerDropTargetMiddle,swLowerDropTargetLeft)
        dtL.InitSnd SoundFX("DTDrop1",DOFContactors),SoundFX("DTReset",DOFContactors)

    Set dtLL=New cvpmDropTarget
        dtLL.InitDrop Array(sw29,sw30,sw31),Array(swUpperDropTargetRight,swUpperDropTargetMiddle,swUpperDropTargetLeft)
        dtLL.InitSnd SoundFX("DTDropFAKE",DOFContactors),SoundFX("DTReset1",DOFContactors)

    Set dtU=New cvpmDropTarget
        dtU.InitDrop Array(sw46,sw47,sw48),Array(swTopDropTargetZ,swTopDropTargetY,swTopDropTargetX)
```

## script.vbs lines 334-361

```vb
Sub sw14_Hit()        : vpmTimer.PulseSw(swVectorScanGate) :PlaySound "GateWire", 0, Vol(ActiveBall), AudioPan(sw14), 0, Pitch(ActiveBall), 1, 0, AudioFade(sw14): End Sub

'Wire Triggers
Sub sw12_Hit()        : controller.switch (swShooterLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw12_unHit()      : controller.switch (swShooterLane)=0:End Sub
Sub sw13_Hit()        : controller.switch (swTopRightLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw13_unHit()      : controller.switch (swTopRightLane)=0:End Sub
Sub sw33_Hit()        : controller.switch (swRightOutLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw33_unHit()      : controller.switch (swRightOutLane)=0:End Sub
Sub sw34_Hit()        : controller.switch (swRightReturnLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw34_unHit()      : controller.switch (swRightReturnLane)=0:End Sub
Sub sw35_Hit()        : controller.switch (swLeftOutLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw35_unHit()      : controller.switch (swLeftOutLane)=0:End Sub
Sub sw36_Hit()        : controller.switch (swLeftReturnLane)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw36_unHit()      : controller.switch (swLeftReturnLane)=0:End Sub

'Star Triggers
Sub sw37_Hit()        : controller.switch (swAdvanceBonusRollOver)=1 : PlaySoundAtBall "Sensor" : End Sub
Sub sw37_unHit()      : controller.switch (swAdvanceBonusRollOver)=0:End Sub

'Bumpers
Sub Bumper1_Hit : vpmTimer.PulseSw(swBumper) : PlaySoundAt SoundFX("bumper1",DOFContactors), Bumper1: End Sub

 'Stand Up Targets
 Sub sw21_Hit : vpmTimer.PulseSw(swTargetE) : End Sub
 Sub sw22_Hit : vpmTimer.PulseSw(swTargetP): End Sub
 Sub sw23_Hit : vpmTimer.PulseSw(swTargetY) : End Sub
 Sub sw24_Hit : vpmTimer.PulseSw(swTargetH) : End Sub
```

## script.vbs lines 429-543

```vb
NFadeL 2, L2
NFadeL 3, L3
NFadeL 4, L4
NFadeL 6, L6
NFadeL 7, L7
NFadeL 8, L8
NFadeL 9, L9
NFadeL 10, L10
NFadeLm 12, L12a                ' Pop Bumper Plastic
NFadeLm 12, L12b
NFadeLm 12, L12c
NFadeL 14, L14
NFadeL 15, L15
NFadeL 18, L18
NFadeL 19, L19
NFadeL 20, L20
NFadeL 21, L21
NFadeL 22, L22
NFadeL 23, L23
NFadeL 24, L24
NFadeL 25, L25
NFadeL 26, L26
NFadeL 28, L28
NFadeL 30, L30
NFadeL 31, L31
NFadeLm 33, L33a1
NFadeLm 33, L33b1
NFadeLm 33, L33c1
NFadeLm 33, L33a2
NFadeLm 33, L33b2
NFadeLm 33, L33c2
NFadeLm 33, L33a3
NFadeLm 33, L33b3
NFadeLm 33, L33c3
NFadeLm 33, L33a4
NFadeLm 33, L33b4
NFadeLm 33, L33c4
NFadeLm 33, L33a5
NFadeLm 33, L33b5
NFadeLm 33, L33c5
NFadeLm 33, L33a6
NFadeLm 33, L33b6
NFadeLm 33, L33a7
NFadeLm 33, L33c7
NFadeL 34, L34
NFadeL 35, L35
NFadeL 36, L36
NFadeL 37, L37
NFadeL 38, L38
NFadeL 39, L39
NFadeL 40, L40
NFadeL 41, L41
NFadeL 42, L42
NFadeL 43, L43
NFadeL 44, L44
NFadeL 46, L46
NFadeL 47, L47
NFadeLm 49, L49rot
NFadeLm 49, L49a1   'UPPER PF GI???????????????
NFadeLm 49, L49b1
NFadeLm 49, L49c1
NFadeLm 49, L49a2
NFadeLm 49, L49b2
NFadeLm 49, L49c2
Flash 49, L49f2
NFadeLm 49, L49a3
NFadeLm 49, L49b3
NFadeLm 49, L49c3
Flash 49, L49f3
NFadeLm 49, L49a4
NFadeLm 49, L49b4
NFadeLm 49, L49c4
NFadeLm 49, L49a5
NFadeLm 49, L49c5
'NFadeObjm 49, l49g, "Plastics2B_off", "Plastics2B_off"
NFadeLm 49, L49a6
NFadeLm 49, L49c6
NFadeL 50, L50
NFadeL 51, L51
NFadeL 52, L52
NFadeL 53, L53
NFadeL 54, L54
NFadeL 55, L55
NFadeL 56, L56
NFadeL 57, L57
NFadeL 58, L58
NFadeL 59, L59
NFadeL 60, L60
NFadeL 62, L62
NFadeLm 65, l65
NFadeLm 65, l65a
NFadeLm 65, l65b
Flash 65, F65
NFadeLm 66, L66
NFadeLm 66, l66a
Flash 66, L66f
NFadeLm 67, L67
NFadeLm 67, l67a
NFadeLm 67, l67b
Flash 67, F67
NFadeLm 81, l81
NFadeLm 81, l81a
NFadeLm 81, l81b
Flash 81, F81
NFadeLm 82, L82
NFadeLm 82, l82b
Flash 82, L82f
NFadeL 83, L83              ' Plunger Flasher
NFadeLm 97, l97
NFadeLm 97, l97a
NFadeLm 97, l97b
Flash 97, F97
NFadeLm 98, L98
NFadeLm 98, l98a
NFadeLm 98, l98b
```

## script.vbs lines 930-962

```vb
Const swBallStack1                  = 1
Const swBallStack2                  = 2
Const swOuthole                     = 3
Const swRightBottomSaucer           = 4
Const swLeftBottomSaucer            = 5
Const swShooterLane                 = 12
Const swTopRightLane                = 13
Const swVectorScanGate              = 14
Const swTiltMe                      = 15
Const swUpperSaucer1                = 17
Const swUpperSaucer2                = 18
Const swUpperSaucer3                = 19
Const swTargetE                     = 21
Const swTargetP                     = 22
Const swTargetY                     = 23
Const swTargetH                     = 24
Const swLowerDropTargetRight        = 26
Const swLowerDropTargetMiddle       = 27
Const swLowerDropTargetLeft         = 28
Const swUpperDropTargetRight        = 29
Const swUpperDropTargetMiddle       = 30
Const swUpperDropTargetLeft         = 31
Const swRightOutLane                = 33
Const swRightReturnLane             = 34
Const swLeftOutLane                 = 35
Const swLeftReturnLane              = 36
Const swAdvanceBonusRollOver        = 37
Const swSlingRight                  = 38
Const swSlingLeft                   = 39
Const swBumper                      = 40
Const swTopDropTargetZ              = 46
Const swTopDropTargetY              = 47
Const swTopDropTargetX              = 48
```
