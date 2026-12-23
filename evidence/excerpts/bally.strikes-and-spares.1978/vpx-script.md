# Strikes and Spares - the retained table's script

Quoted from `script.vbs` (820 lines), embedded in `Strikes and Spares (Bally 1978).vpx` (32assassin, version 1.1). Tabs are shown as four spaces and trailing blanks are dropped; nothing else is changed.

Lines 9-11, controller:

```
Const cGameName="stk_sprs",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"

LoadVPM "01560000", "bally.vbs", 3.26
```

Lines 27-54, solenoids and flippers:

```
SolCallback(2)      =  "vpmSolSound SoundFX(""Bell10"",DOFChimes),"
SolCallback(3)      =  "vpmSolSound SoundFX(""Bell100"",DOFChimes),"
SolCallback(4)      =  "vpmSolSound SoundFX(""Bell1000"",DOFChimes),"
SolCallback(5)    =  "vpmSolSound SoundFX(""Bell10000"",DOFChimes),"
SolCallback(6)    =  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(7)    =  "bsTrough.SolOut"
SolCallback(8)    =  "bsSaucer.SolOut"
SolCallback(19)   =  "vpmNudge.SolGameOn"

SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"

Sub SolLFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart
     End If
  End Sub

Sub SolRFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart
     End If
End Sub

```

Lines 92-106, tilt, outhole and saucer:

```
    vpmNudge.TiltSwitch = 7
    vpmNudge.Sensitivity = 2
    vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingShot)

    Set bsTrough = New cvpmBallStack
         bsTrough.InitSw 0,8,0,0,0,0,0,0
          bsTrough.InitKick BallRelease, 45, 8
          bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
         bsTrough.Balls = 1

    Set bsSaucer = New cvpmBallStack
          bsSaucer.InitSaucer sw32, 32, 160, 8
         bsSaucer.KickForceVar = 2
        bsSaucer.KickAngleVar = 2
          bsSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
```

Lines 132-140, outhole, saucer, rebounds and spinner. The table has no object named `sw13` or `sw14`, so those two handlers never run:

```
Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
Sub sw32_Hit:bsSaucer.AddBall 0 : playsound "popper_ball": End Sub

 'Scoring Rubber
Sub sw13_hit:vpmTimer.pulseSw 13 : playsound"flip_hit_3" : End Sub
Sub sw14_hit:vpmTimer.pulseSw 14 : playsound"flip_hit_3" : End Sub

'Spinners
Sub sw25_Spin:vpmTimer.PulseSw 25 : playsound"fx_spinner" : End Sub
```

Lines 143-178 set and clear one switch per rollover: `sw1`-`sw5`, `sw34`, `sw35` (lanes), `sw17`-`sw24`, `sw26`, `sw27` (pins), each `Controller.Switch(n) = 1` on `Hit` and `= 0` on `UnHit`.

Lines 181-191, stand-up targets and bumpers. `Bumper1` is the left bumper, `Bumper2` the right and `Bumper3` the bottom one, so the three bumper numbers are one step round from the manual's 39, 40 and 38:

```
Sub sw12_hit:vpmTimer.pulseSw 12 : End Sub
Sub sw28_hit:vpmTimer.pulseSw 28 : End Sub
Sub sw29_hit:vpmTimer.pulseSw 29 : End Sub
Sub sw30_hit:vpmTimer.pulseSw 30 : End Sub
Sub sw31_hit:vpmTimer.pulseSw 31 : End Sub
Sub sw33_hit:vpmTimer.pulseSw 33 : End Sub

'Bumpers
Sub Bumper1_Hit : vpmTimer.PulseSw(38) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper2_Hit : vpmTimer.PulseSw(39) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper3_Hit : vpmTimer.PulseSw(40) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
```

Lines 224-283 bind the lamps, `NFadeL n, ln` for every lamp from 1 to 63 except 16, 32 and 48. Commented out are 11, 13, 15, 27, 29, 31, 45, 47, 61 and 63, the ten back box lamps.

Lines 520 and 539, slingshots: `RightSlingShot_Slingshot` runs `vpmTimer.PulseSw 36` and `LeftSlingShot_Slingshot` runs `vpmTimer.PulseSw 37`.

Lines 482-506, the option-switch form "added by Inkochnito":

```
    Dim vpmDips : Set vpmDips = New cvpmDips
    With vpmDips
        .AddForm 700,400,"Strikes and spares - DIP switches"
        .AddFrame 2,0,190,"Maximum credits",&H00070000,Array("10 credits",&H00010000,"20 credits",&H00030000,"30 credits",&H00050000,"40 credits",&H00070000)'dip 17&18&19
        .AddFrame 2,79,190,"High game to date award",&H00000060,Array("no award",0,"1 credit",&H00000020,"2 credits",&H00000040,"3 credits",&H00000060)'dip 6&7
        .AddFrame 2,153,190,"Multiplier adjust",&H2000000,Array("2X, 3X, 5X, 5K, special",0,"2X, 3X, 5X, 5K && special, special",&H20000000)'dip 30
        .AddFrame 2,199,190,"Automatic strike center lane",&H40000000,Array("lite is alternates",0,"lite is on all the time",&H40000000)'dip 31
        .AddFrame 205,0,190,"Balls per game",32768,Array("3 balls",0,"5 balls",32768)'dip 16
        .AddFrame 205,46,190,"High score feature",&H00006000,Array("no award",0,"extra ball",&H00004000,"replay",&H00006000)'dip 14&15
        .AddFrame 205,107,190,"Extra ball lite return lane",&H00800000,Array("alternating",0,"both on",&H00800000)'dip 24
        .AddFrame 205,153,190,"Outlane special",&H80000000,Array("alternating",0,"both on",&h80000000)'dip 32
        .AddFrame 205,199,190,"Pin adjust",&H10000000,Array("all seperate",0,"1&&3, 2&&5, 8&&9 are tied",&H10000000)'dip 29
        .AddChk 2,250,120,Array("Match",&H00100000)'dip 21
        .AddChk 2,265,120,Array("Credits displayed",&H00080000)'dip 20
        .AddChk 2,280,120,Array("Melody option",&H00000080)'dip 8
        .AddChk 205,250,150,Array("Bonus multiplier memory",&H00200000)'dip 22
        .AddChk 205,265,150,Array("Start strike value at 5K",&H00400000)'dip 23
        .AddLabel 50,300,300,20,"After hitting OK, press F3 to reset game with new settings."
        .ViewDips
    End With
End Sub
Set vpmShowDips = GetRef("editDips")
```

The form's labels match the manual, except that its multiplier frame tests option S30's bit with the mask of S26 (`&H2000000`).
