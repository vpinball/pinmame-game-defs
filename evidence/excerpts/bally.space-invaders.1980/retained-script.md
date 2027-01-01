# Space Invaders retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 5423d28081fad12c8e8707037bd7db0b7eefcd9d15027a57841efe80df4903db. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs lines 198-252

```vb
Const cGameName = "spaceinv" 'Standard rom (don't use)
Const cGameName2= "spaceinb"  '7 digit rom

Const UseSolenoids = 1
Const UseLamps = 0
Const UseGI = 0
Const UseSync = 0
Const HandleMech = 0

LoadVPM "01560000", "Bally.VBS", 3.26
'LoadVPM"01000100","BALLY.VBS",1.2



SolCallback(7) = "bsTrough.SolOut"
SolCallback(6) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(8) = "dtBank.SolDropUp"
SolCallback(9) = "dtSingle.SolDropUp"
SolCallBack(19) = "FastFlips.TiltSol" ' cFastFlips lib
 '****FlipperSubs replaced by cfastflips
'SolCallback(sLRFlipper) = "SolRFlipper"
'SolCallback(sLLFlipper) = "SolLFlipper"


Sub SolLFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors)
        LeftFlipper.RotateToEnd
        LeftFlipper1.RotateToEnd
        controller.switch(35) = 1
     Else
        if LeftFlipper.CurrentAngle = LeftFlipper.StartAngle then
         PlaySound SoundFX("fx_Flipperdown",DOFContactors)
        end if
        LeftFlipper.RotateToStart
        LeftFlipper1.RotateToStart
        controller.switch(35) = 0
     End If
  End Sub

Sub SolRFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors)
        RightFlipper.RotateToEnd
        RightFlipper1.RotateToEnd
        controller.switch(33) = 1
     Else
        if LeftFlipper.CurrentAngle = LeftFlipper.StartAngle then
         PlaySound SoundFX("fx_Flipperdown",DOFContactors)
        end if
        RightFlipper.RotateToStart
        RightFlipper1.RotateToStart
        controller.switch(33) = 0
     End If
End Sub
```

## script.vbs lines 368-411

```vb
        vpmNudge.TiltObj = Array(BumperCenter, BumperLeft, BumperRight, LeftSlingshot, RightSlingShot)


'**Trough

       Set bsTrough = New cvpmBallStack
       With bsTrough
           .InitSw 0,8,0,0,0,0,0,0
          .InitKick BallRelease, 90, 4
            .InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
            .InitEntrySnd SoundFX("Drain",DOFContactors), SoundFX("Solenoid",DOFContactors)
           .Balls = 1
       End With


    CapKicker.CreateBall
    CapKicker.Kick 0,0
    CapKicker.enabled = 0


 '**Targets
       set dtBank = new cvpmdroptarget
       With dtBank
           .InitDrop Array(sw1, sw2, sw3), Array(1, 2, 3)
           '.Initsnd "droptargetL", "resetdropL"
            .Initsnd SoundFX("droptargetL",DOFContactors),SoundFX("resetdropL",DOFContactors)
           '.CreateEvents "dtBank"
       End With



       set dtSingle = new cvpmdroptarget
       With dtSingle
           .InitDrop sw34, 34
           '.Initsnd "droptargetR", "resetdropR"
            .Initsnd SoundFX("droptargetR",DOFContactors),SoundFX("resetdropR",DOFContactors)
           '.CreateEvents "dtSingle"
       End With


 if 0 then
  '**Impulse Plunger
       Const IMPowerSetting = 55 ' Plunger Power
       Const IMTime = 0.6        ' Time in seconds for Full Plunge
```

## script.vbs lines 957-1189

```vb
Sub BumperLeft_Hit(): vpmTimer.PulseSwitch (40), 0, "" : PlaySound SoundFX("fx_bumper1",DOFContactors) : End Sub
Sub BumperCenter_Hit(): vpmTimer.PulseSwitch (38), 0, "" : PlaySound SoundFX("fx_bumper2",DOFContactors) : End Sub
Sub BumperRight_Hit(): vpmTimer.PulseSwitch (39), 0, "" : PlaySound SoundFX("fx_bumper3",DOFContactors) : End Sub



Sub Bumper1_Hit(): vpmTimer.PulseSwitch (5), 0, "" : PlaySound SoundFX("rubber_hit_1",DOFContactors) : End Sub
Sub Bumper2_Hit(): vpmTimer.PulseSwitch (5), 0, "" : PlaySound SoundFX("rubber_hit_2",DOFContactors) : End Sub
Sub Bumper3_Hit(): vpmTimer.PulseSwitch (5), 0, "" : PlaySound SoundFX("rubber_hit_3",DOFContactors) : End Sub
Sub Bumper4_Hit(): vpmTimer.PulseSwitch (5), 0, "" : PlaySound SoundFX("rubber_hit_1",DOFContactors) : End Sub


'Sub BumperCenter_Hit(): vpmTimer.PulseSwitch (38), 0, "" : PlaySound SoundFX("fx_bumper2",DOFContactors) : End Sub
'Sub BumperRight_Hit(): vpmTimer.PulseSwitch (39), 0, "" : PlaySound SoundFX("fx_bumper3",DOFContactors) : End Sub



'DROP TARGETS

Sub sw1_Dropped:dtBank.hit 1 :End Sub
Sub sw2_Dropped:dtBank.hit 2 :End Sub
Sub sw3_Dropped:dtBank.hit 3 :End Sub

Sub sw34_Dropped: dtSingle.hit 1 :End Sub


'TARGETS

Sub sw15_Hit:vpmTimer.PulseSw(15): playsound"target": End Sub
Sub sw17_Hit:vpmTimer.PulseSw(17): playsound"target": End Sub
Sub sw18_Hit:vpmTimer.PulseSw(18): playsound"target": End Sub
Sub sw19_Hit:vpmTimer.PulseSw(19): playsound"target": End Sub
Sub sw20_Hit:vpmTimer.PulseSw(20): playsound"target": End Sub
Sub sw21_Hit:vpmTimer.PulseSw(21): playsound"target": End Sub


' right trough
Sub Sw31_Hit:Controller.Switch(31) = 1: playsound"rollover":End Sub
Sub Sw31_Unhit:Controller.Switch(31) = 0:End Sub

'
Sub Sw22_Hit:Controller.Switch(22) = 1: playsound"rollover":End Sub
Sub Sw22_Unhit:Controller.Switch(22) = 0:End Sub
'
Sub Sw23_Hit:Controller.Switch(23) = 1: playsound"rollover":End Sub
Sub Sw23_Unhit:Controller.Switch(23) = 0:End Sub
'
Sub Sw24_Hit:Controller.Switch(24) = 1: playsound"rollover":End Sub
Sub Sw25_Unhit:Controller.Switch(24) = 0:End Sub



' left outer outlane drain
Sub Sw30_Hit:Controller.Switch(30) = 1: playsound"rollover":End Sub
Sub Sw30_Unhit:Controller.Switch(30) = 0:End Sub
' left center inlane
Sub Sw29_Hit:Controller.Switch(29) = 1: playsound"rollover":End Sub
Sub Sw29_Unhit:Controller.Switch(29) = 0:End Sub
' left inner inlane
Sub Sw28_Hit:Controller.Switch(28) = 1: playsound"rollover":End Sub
Sub Sw28_Unhit:Controller.Switch(28) = 0:End Sub



' right outer outlane drain
Sub Sw25_Hit:Controller.Switch(25) = 1: playsound"rollover":End Sub
Sub Sw25_Unhit:Controller.Switch(25) = 0:End Sub
' right center inlane
Sub Sw26_Hit:Controller.Switch(26) = 1: playsound"rollover":End Sub
Sub Sw26_Unhit:Controller.Switch(26) = 0:End Sub
' right inner inlane
Sub Sw27_Hit:Controller.Switch(27) = 1: playsound"rollover":End Sub
Sub Sw27_Unhit:Controller.Switch(27) = 0:End Sub

Dim nsw32: nsw32 =0
Dim nsw32h: nsw32h =0

Sub Sw32_Hit:

    if nsw32h=0 then
    nsw32=1
    elseif nsw32=1 then
    nsw32=0
    end if


    if nsw32h=1 then
    Controller.Switch(32) = 1
    Sw32.timerenabled = 1
    end If

playsound"rollover"
End Sub


Sub Sw32_Timer()

    if nsw32 = 5 then
    nsw32h =0
    nsw32 =0
    Me.timerenabled = 0
    Controller.Switch(32) = 0
    exit sub
    end If
nsw32 = nsw32 +1
End Sub


Sub Sw32a_Hit:

    if nsw32=0 then
    nsw32h=1
    elseif nsw32h=1 then
    nsw32h=0

    end if

    if nsw32=1 then
    Controller.Switch(32) = 1
    Sw32a.timerenabled = 1
    end If

playsound"rollover"
End Sub

Sub Sw32a_Timer()
    if nsw32h = 5 then
    nsw32h =0
    nsw32 =0
    Me.timerenabled = 0
    Controller.Switch(32) = 0
    exit sub
    end If
nsw32h = nsw32h +1
End Sub



' GATES

Sub Gate4_Hit()
gamestart = 1
end sub

' SPINNERS
Sub Sw4_Spin:vpmTimer.PulseSw(4) : playsound"fx_spinner" : End Sub

'Drain
Sub Drain_Hit()
gamestart = 0
bsTrough.addball me
PlaySound "drain",0,1,0,0.25
End Sub


'SLINGSHOTS

Sub LMidBankSlingShot_Slingshot
PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw (5)
end sub

Sub LUpSlingShot_Slingshot
PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw (5)
end sub


Sub LCenSlingShot_Slingshot
    PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw (5)
end sub


Sub RUpSlingShot_Slingshot
PlaySound SoundFX("right_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw (5)
end sub


Sub RCenSlingShot_Slingshot
    PlaySound SoundFX("right_slingshot",DOFContactors),0,1,-0.05,0.05
    vpmTimer.PulseSw (5)
end sub

'**********Sling Shot Animations
' Rstep and Lstep  are the variables that increment the animation
'****************
Dim RStep, Lstep

Sub RightSlingShot_Slingshot

    PlaySound SoundFX("right_slingshot",DOFContactors), 0, 1, 0.05, 0.05
    RSling.Visible = 0
    RSling1.Visible = 1
    sling1.TransZ = -20
    RStep = 0
    vpmTimer.PulseSw(36)
    RightSlingShot.TimerEnabled = 1
End Sub

Sub RightSlingShot_Timer
    Select Case RStep
        Case 3:RSLing1.Visible = 0:RSLing2.Visible = 1:sling1.TransZ = -10
        Case 4:RSLing2.Visible = 0:RSLing.Visible = 1:sling1.TransZ = 0:RightSlingShot.TimerEnabled = 0:
    End Select
    RStep = RStep + 1
End Sub

Sub LeftSlingShot_Slingshot

    PlaySound SoundFX("left_slingshot",DOFContactors),0,1,-0.05,0.05
    LSling.Visible = 0
    LSling1.Visible = 1
    sling2.TransZ = -20
    LStep = 0
    vpmTimer.PulseSw(37)
    LeftSlingShot.TimerEnabled = 1
End Sub

Sub LeftSlingShot_Timer
    Select Case LStep
        Case 3:LSLing1.Visible = 0:LSLing2.Visible = 1:sling2.TransZ = -10
        Case 4:LSLing2.Visible = 0:LSLing.Visible = 1:sling2.TransZ = 0:LeftSlingShot.TimerEnabled = 0:
    End Select
    LStep = LStep + 1
End Sub

'*****GI Lights On
dim xx

For each xx in GI:xx.State = 1: Next

```

## script.vbs lines 1746-1818

```vb
NFadeL 1, L1
NFadeL 2, L2
NFadeL 3, L3
NFadeLm 4, L4
NFadeL 4, L4a
NFadeL 5, L5
NFadeL 6, L6
NFadeL 7, L7
NFadeL 8, L8
NFadeL 9, L9
NFadeL 10, L10
'NFadeL 11, L11
NFadeL 12, L12
'NFadeL 13, L13
NFadeL 14, L14
NFadeL 15, L15
'NFadeL 16, L16
NFadeL 17, L17
NFadeL 18, L18
NFadeL 19, L19
NFadeLm 20, L20
NFadeL 20, L20a
NFadeL 21, L21
NFadeL 22, L22
NFadeL 23, L23
NFadeL 24, L24
NFadeL 25, L25
NFadeL 26, L26
'NFadeL 27, L27
NFadeL 28, L28
'NFadeL 29, L29
NFadeL 30, L30
'NFadeL 31, L31
'NFadeL 32, L32
NFadeL 33, L33
NFadeL 34, L34
NFadeL 35, L35
NFadeLm 36, L36
NFadeL 36, L36a
NFadeL 37, L37
NFadeL 38, L38
NFadeL 39, L39
NFadeL 40, L40
NFadeL 41, L41
NFadeL 42, L42
NFadeL 43, L43
NFadeL 44, L44
'NFadeL 45, L45
NFadeL 46, L46
NFadeL 47, L47
'NFadeL 48, L48
NFadeL 49, L49
NFadeL 50, L50
NFadeL 51, L51
NFadeL 52, L52
NFadeL 53, L53
NFadeL 54, L54
NFadeL 55, L55
NFadeL 56, L56
NFadeL 57, L57
NFadeL 58, L58
'NFadeL 59, L59
NFadeL 60, L60
'NFadeL 61, L61
NFadeL 62, L62
NFadeL 63, L63
'NFadeL 64, L64
'NFadeL 65, L65
'NFadeL 66, L66
'NFadeL 67, L67
'NFadeL 68, L68
'NFadeL 69, L69
'NFadeL 70, L70
```
