# Evel Knievel - the retained table's script

Quoted from `script.vbs` (605 lines), embedded in `Evel Knievel (Bally 1977) HF 32A v4.0.1.vpx`. Tabs are shown as four spaces and trailing blanks are dropped; nothing else is changed.

Lines 9 and 11, controller:

```
Const cGameName = "evelknie",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SCoin="coin"

LoadVPM"01000100","BALLY.VBS",1.2
```

Lines 28-39, solenoids and flippers:

```
SolCallback(2)    =  "vpmSolSound SoundFX(""Bell10"",DOFChimes),"
SolCallback(3)    =  "vpmSolSound SoundFX(""Bell100"",DOFChimes),"
SolCallback(4)    =  "vpmSolSound SoundFX(""Bell1000"",DOFChimes),"
SolCallback(5)    =  "vpmSolSound SoundFX(""Bell10000"",DOFChimes),"
SolCallback(6)    =  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(7)    =  "bsTrough.SolOut"
SolCallback(8)    =  "bsSaucer.SolOut"
SolCallback(13)   =  "dtR.SolDropUp"
SolCallback(19)   =  "vpmNudge.SolGameOn"

SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

Line 63 switches the whole `GI` collection on once, at table start; no controller output changes it:

```
For each xx in GI:xx.State = 1: Next
```

Lines 95-109, tilt, outhole, saucer and drop targets. `SW1` is the frontmost target object and `SW5` the rearmost (`vpx-table.md`), the reverse of the manual's Figure V, which prints 01 at the rear bar and 05 at the front one:

```
    vpmNudge.TiltSwitch = 7
    vpmNudge.Sensitivity = 1
    vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, Bumper4, Bumper5, LeftSlingshot, RightSlingshot)

    Set bsTrough=New cvpmBallStack
        bsTrough.InitNoTrough BallRelease,8,70,8
        bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)

    Set bsSaucer=New cvpmBallStack
        bsSaucer.InitSaucer SW29,29,180,8
        bsSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
        bsSaucer.KickAngleVar=10

    Set dtR=New cvpmDropTarget
        dtR.InitDrop Array(SW1,SW2,SW3,SW4,SW5),Array(1,2,3,4,5)
```

Lines 132-173, switches:

```
Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
Sub SW29_Hit:bsSaucer.AddBall 0 : playsound "popper_ball": End Sub

 ' Droptargets
Sub SW1_Dropped:dtR.Hit 1:End Sub
Sub SW2_Dropped:dtR.Hit 2:End Sub
Sub SW3_Dropped:dtR.Hit 3:End Sub
Sub SW4_Dropped:dtR.Hit 4:End Sub
Sub SW5_Dropped:dtR.Hit 5:End Sub

'Bumpers
Sub Bumper1_Hit : vpmTimer.PulseSw(40) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper2_Hit : vpmTimer.PulseSw(39) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper3_Hit : vpmTimer.PulseSw(38) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
Sub Bumper4_Hit : vpmTimer.PulseSw(25) : DOF 101, DOFPulse : End Sub
Sub Bumper5_Hit : vpmTimer.PulseSw(25) : DOF 102, DOFPulse : End Sub

 ' Rollovers
Sub SW20_Hit:Controller.Switch(20)=1 : playsound"rollover" : End Sub
Sub SW20_unHit:Controller.Switch(20)=0:End Sub
Sub SW21_Hit:Controller.Switch(21)=1 : playsound"rollover" : End Sub
Sub SW21_unHit:Controller.Switch(21)=0:End Sub
Sub SW23_Hit:Controller.Switch(23)=1 : playsound"rollover" : End Sub
Sub SW23_unHit:Controller.Switch(23)=0:End Sub
Sub SW24_Hit:Controller.Switch(24)=1 : playsound"rollover" : End Sub
Sub SW24_unHit:Controller.Switch(24)=0:End Sub
Sub SW32A_Hit:Controller.Switch(32)=1 : playsound"rollover" : DOF 105, DOFOn : End Sub
Sub SW32A_unHit:Controller.Switch(32)=0: DOF 105, DOFOff : End Sub
Sub SW32B_Hit:Controller.Switch(32)=1 : playsound"rollover" : DOF 106, DOFOn : End Sub
Sub SW32B_unHit:Controller.Switch(32)=0: DOF 106, DOFOff : End Sub

 ' Stand Up Targets
Sub SW17_Hit:vpmTimer.PulseSw 17:End Sub
Sub SW18_Hit:vpmTimer.PulseSw 18:End Sub
Sub SW19_Hit:vpmTimer.PulseSw 19:End Sub
Sub SW22_Hit:vpmTimer.PulseSw 22:End Sub
Sub SW26A_Hit:vpmTimer.PulseSw 26:DOF 103, DOFPulse:End Sub
Sub SW26B_Hit:vpmTimer.PulseSw 26:DOF 104, DOFPulse:End Sub

'Spinners
Sub sw30_Spin:vpmTimer.PulseSw 30 : playsound"fx_spinner" : End Sub
Sub sw31_Spin:vpmTimer.PulseSw 31 : playsound"fx_spinner" : End Sub
```

Lines 179-228, lamps. The commented lines are the back box lamps:

```
Set Lights(1)=l1
Set Lights(2)=l2
Set Lights(3)=l3
Lights(4)=array(l4,l4a)
Lights(5)=array(l5,L5A)
Set Lights(7)=l7
Set Lights(8)=l8
Set Lights(9)=l9
Set Lights(10)=l10
Set Lights(17)=l17
Set Lights(18)=l18
Set Lights(19)=l19
Lights(20)=array(l20,L20A)
Set Lights(22)=l22
Set Lights(23)=l23
Set Lights(25)=l25
Set Lights(26)=l26
Set Lights(33)=l33
Set Lights(34)=l34
Lights(36)=array(l36,L36a)
Set Lights(37)=l37 'Bumper 3 Light
Set Lights(38)=l38
Set Lights(39)=l39
Set Lights(40)=l40
Set Lights(41)=l41
Set Lights(42)=l42
Set Lights(43)=l43
Set Lights(49)=l49
Set Lights(50)=l50
Set Lights(51)=l51
Lights(52)=array(l52,L52A)
Lights(53)=array(l53,L53a) 'Bumper 1 and Bumper 2 Light
Set Lights(54)=l54
Set Lights(55)=l55
Set Lights(56)=l56
Set Lights(57)=l57
Set Lights(59)=l59

'backglass
'Set Lights(11)=Light11 'Extra Ball
'Set Lights(15)=Light15 'Player 1
'Set Lights(31)=Light31 'Player 2
'Set Lights(47)=Light47 'Player 3
'Set Lights(63)=Light63 'Player 4
'Set Lights(13)=Light13 'Ball in Play
'Set Lights(27)=Light27 'Match
'Set Lights(29)=Light29 'High Score
'Set Lights(43)=Light43 'Same Player Shoot Again
'Set Lights(45)=Light45 'game over
'Set Lights(61)=Light61 'tilt
```

Lines 338 and 356, slingshots: `RightSlingShot_Slingshot` runs `vpmTimer.PulseSw 36` and `LeftSlingShot_Slingshot` runs `vpmTimer.PulseSw 37`.

Lines 305-320, the option-switch form "added by Inkochnito":

```
    With vpmDips
        .AddForm 700,400,"Evel Knievel - DIP switches"
        .AddFrame 2,2,190,"Maximum credits",&H00070000,Array("5 credits",0,"10 credits",&H00010000,"15 credits",&H00020000,"20 credits",&H00030000,"25 credits",&H00040000,"30 credits",&H00050000,"35 credits",&H00060000,"40 credits",&H00070000)'dip 17&18&19
        .AddFrame 2,134,190,"High game to date award",&H00006000,Array("no award",0,"1 credit",&H00002000,"2 credits",&H00004000,"3 credits",&H00006000)'dip 14&15
        .AddFrame 2,211,190,"High score feature",&H00000020,Array("extra ball",0,"replay",&H00000020)'dip 6
        .AddFrame 2,258,190,"Balls per game", 32768,Array("3 balls",0,"5 balls", 32768)'dip 16
        .AddFrame 2,306,190,"CYCLE outlane special",&H00800000,Array("alternating from side to side",0,"both outlanes lit",&H00800000)'dip 24
        .AddFrame 205,2,190,"Completing SUPER award",&H03000000,Array("no award",0,"extra ball",&H01000000,"1 replay",&H02000000,"2 replays",&H03000000)'dip 25&26
        .AddFrame 205,78,190,"Outlane special award",&HC0000000,Array("no award",0,"extra ball",&H40000000,"replay",&H80000000,"replay and extra ball",&HC0000000)'dip 31&32
        .AddFrame 205,154,190,"Drop targets 2nd time down",&H0C000000,Array("no award",0,"5,000 points",&H04000000,"5,000 points, extra ball",&H08000000,"extra ball",&H0C000000)'dip 27&28
        .AddFrame 205,230,190,"Drop targets 3rd time down",&H30000000,Array("no award",0,"5,000 points",&H10000000,"extra ball",&H20000000,"replay",&H30000000)'dip 29&30
        .AddChk 205,310,120,Array("Match feature",&H00100000)'dip 21
        .AddChk 205,325,120,Array("Credits display",&H00080000)'dip 20
        .AddChk 205,340,120,Array("Melody option",&H00000080)'dip 8
        .AddLabel 50,370,300,20,"After hitting OK, press F3 to reset game with new settings."
        .ViewDips
```

The form's labels match the manual's option tables. It leaves out the coin options (S1-S5, S9-S13, S22, S23) and S7.
