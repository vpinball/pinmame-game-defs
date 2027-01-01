# Wipe Out (Premier 1993) VPX 1.1.0 (Edizzle and Kiwi): controller bindings

Source: `Wipe Out (Premier 1993) 1.1.0/Wipe Out (Premier 1993) 1.1.0.vbs` in the pinned `jsm174/vpx-standalone-scripts`
corpus at revision `15d112648a1b94b9f59eb8b3c335d57283653c50`: a 47,645-byte LF blob, SHA-256
`3c5939f32ee0ccba07ee50e32d737954d78accd2a0edf01c426a6afecd7d726b` (the local checkout materializes it with CRLF line ends
as SHA-256 `6425d07dfa7c960f5b4a0cd64a07167de6a427efcccef24511326bfd06de93e0`). The retained table embeds the same script
(CRLF, 49,192 bytes, SHA-256 `d7198561431baad2f01581fac13afdf02ef9d4f778c28d5e8de418e246551ed5`); the pinned one only
comments out two lines that set the visibility of `Trim` (261 and 269), so the line numbers are the same. The pinned
`sverrewl/vpxtable_scripts` corpus holds no Wipe Out script. Runs of white space are single spaces here and the lines of
a run are joined with " · ".

## Controller, trough and drop bank

| Line | Text |
| --- | --- |
| 38 | `cGameName= "wipeout"` |
| 124 | `LoadVPM "01210000","GTS3.VBS",3.10` |
| 132 | `Const UseSolenoids = 2` |
| 185 | `vpmNudge.TiltSwitch = 151` |
| 190-198 | `Set bsTrough = New cvpmBallStack` · `With bsTrough` · `.InitSw 24,0,0,34,0,0,0,0` · `.InitKick BallRelease, 63, 8` · `.InitEntrySnd "Drain", "Solenoid"` · `.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)` · `.Balls = 3` · `.Addball 0` · `End With` |
| 201-204 | `Set dtDrop = new cvpmDropTarget` · `With dtDrop` · `.InitDrop Array(sw7,sw17,sw27,sw37),Array(7,17,27,37)` · `' .Initsnd "target", "resetdrop"` |

Line 185 names switch 151, which System 3 does not publish. Line 196 puts three balls in the trough; the ROM's power-up
screen asks for four.

## Keys

| Line | Text |
| --- | --- |
| 349-351 | `Sub Table1_KeyDown(ByVal keycode)` · `If KeyCode = LeftFlipperKey Then Controller.Switch(81) = 1` · `If KeyCode = RightFlipperKey Then Controller.Switch(82) = 1` |
| 356 | `If vpmKeyDown(keycode) Then Exit Sub` |
| 368-370 | `Sub Table1_KeyUp(ByVal keycode)` · `If KeyCode = LeftFlipperKey Then Controller.Switch(81) = 0` · `If KeyCode = RightFlipperKey Then Controller.Switch(82) = 0` |
| 372 | `If vpmKeyUp(keycode) Then Exit Sub` |

## Flippers

| Line | Text |
| --- | --- |
| 387-388 | `SolCallback(sLRFlipper) = "SolRFlipper"` · `SolCallback(sLLFlipper) = "SolLFlipper"` |
| 390-398 | `Sub SolLFlipper(Enabled)` · `If Enabled Then` · `PlaySoundAtVol SoundFX("fx_flipper1",DOFFlippers), LeftFlipper, VolFlip` · `LeftFlipper.RotateToEnd` · `Else` · `PlaySoundAtVol SoundFX("fx_flipperdown",DOFFlippers), LeftFlipper, VolFlip` · `LeftFlipper.RotateToStart` · `End If` · `End Sub` |
| 400-408 | `Sub SolRFlipper(Enabled)` · `If Enabled Then` · `PlaySoundAtVol SoundFX("fx_flipper1",DOFFlippers), RightFlipper, VolFlip` · `RightFlipper.RotateToEnd` · `Else` · `PlaySoundAtVol SoundFX("fx_flipperdown",DOFFlippers), RightFlipper, VolFlip` · `RightFlipper.RotateToStart` · `End If` · `End Sub` |

## Switch writers

| Line | Text |
| --- | --- |
| 416-425 | `Sub RightKicker(enabled)` · `If enabled Then` · `sw35.kick 0,30,1.56` · `Controller.Switch(35) = 0` · `' vpmTimer.AddTimer 2000, "sw35.enabled=1'"` · `PlaysoundAtVol SoundFX("scoopexit",DOFContactors), sw35, 1` · `VUKEject.Z = -53` · `sw35.TimerEnabled = 1` · `End If` · `End Sub` |
| 433-437 | `Sub sw35_hit` · `PlaySoundAtVol "fx_kicker_enter", sw35, 0.8` · `Controller.Switch(35) = 1` · `' sw35.enabled= 0` · `WireSwVUK.RotX = 0` |
| 440-443 | `Sub Drain_Hit()` · `Me.Destroyball:bsTrough.AddBall Me:PlaysoundAtVol "fx_drain", Drain, 1` · `BIP = BIP-1` · `End Sub` |
| 450-452 | `Sub Bumper1_Hit:vpmTimer.PulseSw 10:PlaySoundAtBallVol SoundFX("fx_bumper1",DOFContactors), VolBump:End Sub` · `Sub Bumper2_Hit:vpmTimer.PulseSw 12:PlaySoundAtBallVol SoundFX("fx_bumper2",DOFContactors), VolBump:End Sub` · `Sub Bumper3_Hit:vpmTimer.PulseSw 11:PlaySoundAtBallVol SoundFX("fx_bumper3",DOFContactors), VolBump:End Sub` |

The three slingshots pulse 13, 14 and 15, from the wall and from two flippers that serve as its ends:

| Line | Text |
| --- | --- |
| 463 | `vpmTimer.PulseSw 13` |
| 473-474 | `If Sling1.TransZ=0 And PinPlay=1 And parm > ThSling Then` · `SlingFSx1.RotateToEnd:SlingFSx2.RotateToEnd:vpmTimer.PulseSw 13:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling1, 1` |
| 480 | `SlingFSx1.RotateToEnd:SlingFSx2.RotateToEnd:vpmTimer.PulseSw 13:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling1, 1` |
| 496 | `vpmTimer.PulseSw 14` |
| 506-507 | `If Sling2.TransZ=0 And PinPlay=1 And parm > ThSling Then` · `SlingFDx1.RotateToEnd:SlingFDx2.RotateToEnd:vpmTimer.PulseSw 14:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling2, 1` |
| 513 | `SlingFDx1.RotateToEnd:SlingFDx2.RotateToEnd:vpmTimer.PulseSw 14:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling2, 1` |
| 528 | `vpmTimer.PulseSw 15` |
| 538 | `SlingFDx3.RotateToEnd:SlingFDx4.RotateToEnd:vpmTimer.PulseSw 15:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling3, 1` |
| 544 | `SlingFDx3.RotateToEnd:SlingFDx4.RotateToEnd:vpmTimer.PulseSw 15:PlaySoundAtVol SoundFX("SlingshotLeft",DOFContactors), sling3, 1` |

Targets, drop targets and rollovers:

| Line | Text |
| --- | --- |
| 561-564 | `Sub sw16_Hit:vpmTimer.PulseSw 16:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw26_Hit:vpmTimer.PulseSw 26:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw36_Hit:vpmTimer.PulseSw 36:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw105_Hit:vpmTimer.PulseSw 105:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` |
| 565-569 | `Sub sw115_Hit:vpmTimer.PulseSw 115:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw92_Hit:vpmTimer.PulseSw 92:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw93_Hit:vpmTimer.PulseSw 93:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw94_Hit:vpmTimer.PulseSw 94:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw95_Hit:vpmTimer.PulseSw 95:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` |
| 570-574 | `Sub sw23_Hit:Controller.Switch(23)=1:KickingTInsw23.RotY=8:PlaysoundAtVol SoundFX("metalhit_thin",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw23_Unhit:Controller.Switch(23)=0:KickingTInsw23.RotY=0:End Sub` · `Sub sw23_Timer:KickingTsw33.RotY=0:Me.TimerEnabled=0:End Sub` · `Sub sw33_Hit:vpmTimer.PulseSw 33:KickingTsw33.RotY=8:Me.TimerEnabled=1:PlaysoundAtVol SoundFX("target",DOFTargets), ActiveBall, VolTarg:End Sub` · `Sub sw33_Timer:KickingTsw33.RotY=0:Me.TimerEnabled=0:End Sub` |
| 581 | `Sub sw7_Dropped:dtDrop.Hit 1:GiL7T7.Visible=1:GiL8T7.Visible=1:End Sub` |
| 583 | `Sub sw17_Dropped:dtDrop.Hit 2:GiL7T17.Visible=1:GiL8T17.Visible=1:End Sub` |
| 585 | `Sub sw27_Dropped:dtDrop.Hit 3:GiL7T27.Visible=1:GiL8T27.Visible=1:End Sub` |
| 587 | `Sub sw37_Dropped:dtDrop.Hit 4:GiL7T37.Visible=1:GiL8T37.Visible=1:End Sub` |
| 593-604 | `Sub sw20_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(20)=1:Psw20.Z=118:End Sub` · `Sub sw20_unhit:Controller.Switch(20)=0:Psw20.Z=135:End Sub` · `Sub sw21_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(21)=1:Psw21.Z=118:End Sub` · `Sub sw21_unhit:Controller.Switch(21)=0:Psw21.Z=135:End Sub` · `Sub sw22_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(22)=1:Psw22.Z=118:End Sub` · `Sub sw22_unhit:Controller.Switch(22)=0:Psw22.Z=135:End Sub` · `Sub sw30_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(30)=1:Psw30.Z=118:End Sub` · `Sub sw30_unhit:Controller.Switch(30)=0:Psw30.Z=135:End Sub` · `Sub sw31_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(31)=1:Psw31.Z=118:End Sub` · `Sub sw31_unhit:Controller.Switch(31)=0:Psw31.Z=135:End Sub` · `Sub sw32_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(32)=1:Psw32.Z=118:End Sub` · `Sub sw32_unhit:Controller.Switch(32)=0:Psw32.Z=135:End Sub` |
| 606-610 | `Sub sw25_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(25)=1:Psw25.Z=-44:End Sub` · `Sub sw25_unhit:Controller.Switch(25)=0:Psw25.Z=-27:End Sub` · `Sub sw80_hit:PlaysoundAtVol "wireramp", ActiveBall, VolWire:Controller.Switch(80)=1:End Sub` · `Sub sw80_unhit:Controller.Switch(80)=0:End Sub` |
| 612-617 | `Sub sw85_hit:PlaysoundAtVol "gate", ActiveBall, 1:Controller.Switch(85)=1:End Sub` · `Sub sw85_unhit:Controller.Switch(85)=0:End Sub` · `Sub sw100_hit:Controller.Switch(100)=1:End Sub` · `Sub sw100_unhit:Controller.Switch(100)=0:End Sub` · `Sub sw102_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(102)=1:Psw102.Z=-44:End Sub` · `Sub sw102_unhit:Controller.Switch(102)=0:Psw102.Z=-27:End Sub` |
| 618-623 | `Sub sw112_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(112)=1:Psw112.Z=-44:End Sub` · `Sub sw112_unhit:Controller.Switch(112)=0:Psw112.Z=-27:End Sub` · `Sub sw113_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(113)=1:Psw113.Z=-44:End Sub` · `Sub sw113_unhit:Controller.Switch(113)=0:Psw113.Z=-27:End Sub` · `Sub sw103_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(103)=1:Psw103.Z=-44:End Sub` · `Sub sw103_unhit:Controller.Switch(103)=0:Psw103.Z=-27:End Sub` |
| 624-628 | `Sub sw104_hit:PlaysoundAtVol "rollover", ActiveBall, 1:Controller.Switch(104)=1:Psw104.Z=-44:Bisl = Bisl + 1:End Sub` · `Sub sw104_unhit:Controller.Switch(104)=0:Psw104.Z=-27:End Sub` · `Sub sw110_hit:Controller.Switch(110)=1:End Sub 'Starting Gate Opto` · `Sub sw110_unhit:Controller.Switch(110)=0:End Sub` |

## Solenoid callbacks

| Line | Text |
| --- | --- |
| 631-638 | `'Solenoids ' 1 - Left Pop Bumper` · `'********* ' 2 - Top Pop Bumper` · `' 3 - Bottom Pop Bumper` · `' 4 - Left Sling` · `' 5 - Right Sling` · `' SolCallback(6) = "Top Sling" ' 6 - Top Sling` · `SolCallback(7) = "skiliftgate" ' 7 - Ski Lift Gate` · `' SolCallback(7) = "vpmSolDiverter Flipper1,True,"` |
| 639-644 | `SolCallback(8) = "LSlalom" ' 8 - Left Slalom` · `SolCallback(9) = "RSlalom" ' 9 - Right Slalom` · `SolCallback(10) = "RightKicker" '10 - UpKicker` · `SolCallback(11) = "dtDropSDUp" '11 - 4 Bank Reset` · `'12 - Not Used` · `SolCallback(13) = "startgate" '13 - Starting Gate Plunger` |
| 645-649 | `SolCallback(14) = "SetLamp 154," '14 - Top Bumper Flash` · `SolCallback(15) = "SetLamp 155," '15 - Center Bumper Flash` · `SolCallback(16) = "SetLamp 156," '16 - Bottom Bumper Flash` · `SolCallback(17) = "Setlamp 157," '17 - Left Bottom Flash` · `SolCallback(18) = "SetLamp 158," '18 - Left Center Flash` |
| 650-655 | `SolCallback(19) = "SetLamp 159," '19 - Left Top Flash` · `SolCallback(20) = "SetLamp 160," '20 - Right Top` · `SolCallback(21) = "SetLamp 161," '21 - Right Center Flash` · `SolCallback(22) = "SetLamp 162," '22 - Right Bottom Flash` · `SolCallback(23) = "SetLamp 163," '23 - Lightbox (3)` · `SolCallback(24) = "SetLamp 164," '24 - LightBox (3)` |
| 656-662 | `SolCallback(25) = "SkiLiftMotor" '25 - Ski Lift Motor Relay` · `SolCallback(26) = "LightBox" '26 - LightBox Relay (A)` · `SolCallback(28) = "bsTrough.SolOut" '28 - Ball Release` · `SolCallback(29) = "bsTrough.SolIn" '29 - Outhole` · `SolCallback(30) = "vpmSolSound ""Knocker""," '30 - Knocker` · `SolCallback(31) = "TiltRelay" '31 - Tilt` · `Solcallback(32) = "SolRun" '32 - Game Over Relay` |

The comments on lines 631-633 swap the names of the top, left and bottom pop bumpers; the ROM names 1 top, 2 center
and 3 bottom.

| Line | Text |
| --- | --- |
| 664-668 | `Sub LightBox(Enabled)` · `Dim GIoffon` · `GIoffon = ABS(ABS(Enabled) -1)` · `SetLamp 166, GIoffon` · `End Sub` |
| 674-682 | `Sub skiliftgate(Enabled)` · `If Enabled Then` · `GateF1.RotateToEnd` · `PlaySoundAt SoundFX("solenoid",DOFContactors), GateF1` · `Else` · `GateF1.RotateToStart` · `PlaySoundAt SoundFX("solenoid",DOFContactors), GateF1` · `End If` · `End Sub` |
| 692-699 | `Sub startgate(Enabled)` · `If Enabled Then` · `BL2.Isdropped = 1` · `PlaySoundAtVol SoundFX("solenoid",DOFContactors), sw110, 1` · `Else` · `BL2.Isdropped = 0` · `End If` · `End Sub` |
| 705-727 | `Sub SkiLiftMotor(Enabled)` · `If Enabled Then` · `SLTimer.Enabled = 1` · `SLTimer.Interval = 42` · `If Enabled And bsteps1 <> 0 And bsteps1 < 106 Then` · `KSLIn1.TimerEnabled = 1` · `End If` · `If Enabled And bsteps2 <> 0 And bsteps2 < 106 Then` · `KSLIn2.TimerEnabled = 1` · `End If` · `If Enabled And bsteps3 <> 0 And bsteps3 < 106 Then` · `KSLIn3.TimerEnabled = 1` · `End If` · `Else` · `KSLIn1.Enabled = 0` · `KSLIn2.Enabled = 0` · `KSLIn3.Enabled = 0` · `SLTimer.Enabled = 0` · `KSLIn1.TimerEnabled = 0` · `KSLIn2.TimerEnabled = 0` · `KSLIn3.TimerEnabled = 0` · `End If` · `End Sub` |

`LSlalom` (lines 869-915) and `RSlalom` (lines 917-963) each act only when switched on. The first sets `RotZ=-8` on the
slalom's twelve primitives and its six bulb covers, turns `FlipperSxS` and `FlipperDxS` to their end, makes the rubbers
`BRubberSX1-11` solid and `BRubberDX1-11` not; the second sets `RotZ=-7`, turns both flippers back and swaps the rubbers.

| Line | Text |
| --- | --- |
| 994-1001 | `Sub TiltRelay(enabled)` · `If Enabled Then` · `UpdateGI 0, 1` · `Playsound "rollover"` · `Else` · `UpdateGI 0, 8` · `End If` · `End Sub` |
| 1003-1013 | `Sub SolRun(Enabled)` · `vpmNudge.SolGameOn Enabled` · `If Enabled Then` · `PinPlay=1` · `Else` · `PinPlay=0` · `SlingFSx1.RotateToStart:SlingFSx2.RotateToStart` · `SlingFDx1.RotateToStart:SlingFDx2.RotateToStart` · `SlingFDx3.RotateToStart:SlingFDx4.RotateToStart` · `End If` · `End Sub` |
| 1310-1322 | `Sub UpdateGI(no, step)` · `Dim xx` · `If step = 0 then exit sub 'only values from 1 to 8 are visible and reliable. 0 is not reliable and 7 & 8 are the same so...` · `gistep = (step-1) / 7` · `'Select Case no` · `' Case 0` · `For each xx in GI:xx.IntensityScale = gistep:next 'Playfield` · `' change the intensity of the flasher depending on the gi to compensate for the gi lights being off` · `For xx = 0 to 200` · `FlashMax(xx) = 6 - gistep * 3 ' the maximum value of the flashers` · `Next` · `End Sub` |

## Lamps (`UpdateLamps`, lines 1073-1217)

| Line | Text |
| --- | --- |
| 1073 | `Sub UpdateLamps` |
| 1075 | `NFadeL 0, l0` |
| 1077-1084 | `NFadeLm 11, l11` · `Flash 11, f11` · `NFadeL 12, l12` · `NFadeL 13, l13` · `NFadeL 14, l14` · `NFadeL 15, l15` · `NFadeL 16, l16` · `NFadeL 17, l17` |
| 1086-1090 | `NFadeL 23, l23` · `NFadeL 24, l24` · `NFadeL 25, l25` · `NFadeL 26, l26` · `NFadeL 27, l27` |
| 1092-1096 | `NFadeL 33, l33` · `NFadeL 34, l34` · `NFadeL 35, l35` · `NFadeL 36, l36` · `NFadeL 37, l37` |
| 1098-1103 | `FadeObj 42, l42P, "bulbcover1_greenOn", "bulbcover1_greenA", "bulbcover1_greenB", "bulbcover1_green"` · `FadeObj 43, l43p, "bulbcover1_blueOn", "bulbcover1_blueA", "bulbcover1_blueB", "bulbcover1_blue"` · `FadeObj 44, l44p, "bulbcover1_yellowOn", "bulbcover1_yellowA", "bulbcover1_yellowB", "bulbcover1_yellow"` · `NFadeL 45, l45` · `NFadeL 46, l46` · `NFadeL 47, l47` |
| 1105-1108 | `NFadeL 54, l54` · `NFadeL 55, l55` · `NFadeL 56, l56` · `NFadeL 57, l57` |
| 1110-1114 | `NFadeL 63, l63` · `NFadeL 64, l64` · `NFadeL 65, l65` · `NFadeL 66, l66` · `NFadeL 67, l67` |
| 1116-1121 | `FadeObj 72, l72P, "bulbcover1_greenOn", "bulbcover1_greenA", "bulbcover1_greenB", "bulbcover1_green"` · `FadeObj 73, l73p, "bulbcover1_blueOn", "bulbcover1_blueA", "bulbcover1_blueB", "bulbcover1_blue"` · `FadeObj 74, l74p, "bulbcover1_yellowOn", "bulbcover1_yellowA", "bulbcover1_yellowB", "bulbcover1_yellow"` · `NFadeL 75, l75` · `NFadeL 76, l76` · `NFadeL 77, l77` |
| 1123-1126 | `NFadeL 80, l80` · `NFadeL 81, l81` · `NFadeL 82, l82` · `NFadeL 83, l83` |
| 1128-1130 | `NFadeL 85, l85` · `NFadeL 86, l86` · `NFadeL 87, l87` |
| 1133-1140 | `NFadeL 90, l90` · `NFadeL 91, l91` · `NFadeL 92, l92` · `NFadeL 93, l93` · `NFadeL 94, l94` · `NFadeL 95, l95` · `NFadeL 96, l96` · `NFadeL 97, l97` |
| 1142-1149 | `NFadeL 100, l100` · `NFadeL 101, l101` · `NFadeL 102, l102` · `NFadeL 103, l103` · `NFadeL 104, l104` · `NFadeL 105, l105` · `NFadeL 106, l106` · `NFadeL 107, l107` |
| 1151-1163 | `Flash 154, f114` · `NFadeL 155, l115` · `NFadeL 156, l116` · `NFadeL 157, l117` · `NFadeLm 158, l118` · `Flash 158, f118` · `NFadeLm 159, l119` · `Flash 159, f119` · `NFadeLm 160, l120` · `Flash 160, f120` · `NFadeLm 161, l121` · `Flash 161, f121` · `NFadeL 162, L122` |

Lamp 1 is bound to nothing.

Backbox sprites:

| Line | Text |
| --- | --- |
| 1167-1169 | `Flashm 163, f123` · `Flashm 163, f123a` · `Flash 163, f123b` |
| 1171-1173 | `Flashm 164, f124` · `Flashm 164, f124a` · `Flash 164, f124b` |
| 1175-1182 | `Flashm 166, fbb1` · `Flashm 166, fbb2` · `Flashm 166, fbb3` · `Flashm 166, fbb4` · `Flashm 166, fbb5` · `Flashm 166, fbb6` · `Flashm 166, fbb7` · `Flashm 166, fbb8` |

Lines 1175-1215 bind `fbb1` to `fbb41` to lamp 166 in the same way, which `LightBox` sets to the inverse of output 26.
