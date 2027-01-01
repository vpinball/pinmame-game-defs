# Street Fighter II (VPin Workshop): controller bindings

Source: `Street Fighter II (Gottlieb 1993) VPW 1.1.vbs` in the pinned `sverrewl/vpxtable_scripts` corpus at revision
`0c036bb61b4b4e8c778c37559f6795df8cd1521e`, a 187,177-byte LF file, SHA-256
`d0f3ab2af7fcfaebaeb22ea2ebed88cca7f20524699a91a0cf02866d808c2a01`. The retained table embeds the same version (184,926 bytes, SHA-256
`ced68eba6a6e09e6c0664c2e77fe829308b225991240fcd6cd775ad10136893b`) with other white space, two other sound functions and
without `Table1_exit`; every line below is in both. Runs of white space are single spaces here, comment lines are left out, and the lines of a run
are joined with " · ".

## Controller, trough and car ball

| Line | Text |
| --- | --- |
| 116 | `Const cGameName = "sfight2" 'PinMAME ROM name` |
| 148 | `LoadVPM "03060000", "gts3.VBS", 3.10` |
| 118 | `Const UseSolenoids = 2 '1 = Normal Flippers, 2 = Fastflips` |
| 119 | `Const UseLamps = 1 '0 = Custom lamp handling, 1 = Built-in VPX handling (using light number in light timer)` |
| 417 | `vpmMapLights AllLamps` |
| 442 | `vpmNudge.TiltSwitch = 151` |
| 447-453 | `Set SFBall1 = sw31o.CreateSizedballWithMass(Ballsize/2,Ballmass)` · `Set SFBall2 = sw31a.CreateSizedballWithMass(Ballsize/2,Ballmass)` · `Set SFBall3 = sw31b.CreateSizedballWithMass(Ballsize/2,Ballmass)` · `Controller.Switch(31) = 1` · `Controller.Switch(21) = 1` · `gBOT = Array(SFBall1,SFBall2,SFBall3)` |
| 460-462 | `Set CarBall = KickerBottom.Createball` · `KickerBottom.kick 0, 0` · `KickerBottom.Enabled = False` |
| 470-471 | `GIState False 'False means GI is on` · `SolBG False` |

Switch 151 is no address of System 3. `vpmMapLights` of `core.vbs` assigns each light of the collection to the lamp in its timer interval.

## Keys: the lines that write a switch or move the flipper under the window

| Line | Text |
| --- | --- |
| 1043 | `Controller.Switch(82) = 1` |
| 1047 | `Controller.Switch(83) = 1` |
| 1049 | `If LowerFlipper Then` |
| 1051 | `RightFlipper1.RotateToEnd` |
| 1062 | `If keycode = RightMagnaSave Then Controller.Switch(5) = 1 'Tournament Mode` |
| 1072 | `If vpmKeyDown(keycode) Then Exit Sub` |
| 1079 | `Controller.Switch(82) = 0` |
| 1083 | `Controller.Switch(83) = 0` |
| 1084 | `RightFlipper1.RotatetoStart` |
| 1088 | `If Controller.Switch(22) = 1 Then` |
| 1097 | `If keycode = RightMagnaSave Then Controller.Switch(5) = 0` |
| 1102 | `If vpmKeyUp(keycode) Then Exit Sub` |

## Solenoid callbacks

| Line | Text |
| --- | --- |
| 1110 | `'SolCallback(1) = "" 'Pop bumper` |
| 1111 | `'SolCallback(2) = "" 'Left sling` |
| 1112 | `'SolCallback(3) = "" 'Right sling` |
| 1113 | `SolCallback(4) = "SolOutSw33"` |
| 1114 | `SolCallback(5) = "SolOutSw34"` |
| 1115 | `SolCallback(6) = "SolDiv1"` |
| 1116 | `SolCallback(7) = "SolDiv2"` |
| 1117 | `SolCallback(8) = "SolDiv3"` |
| 1118 | `SolCallback(9) = "SolDiv4"` |
| 1119 | `SolCallback(10) = "SolOutSw13"` |
| 1120 | `SolCallback(11) = "SolOutSw14"` |
| 1123 | `SolCallback(14) = "CarReset"` |
| 1125 | `SolModCallBack(15) = "Flasher15"` |
| 1126 | `SolModCallBack(16) = "Flasher16"` |
| 1127 | `SolModCallBack(17) = "Flasher17"` |
| 1128 | `SolModCallBack(18) = "Flasher18"` |
| 1129 | `SolModCallBack(19) = "Flasher19"` |
| 1130 | `SolModCallBack(20) = "Flasher20"` |
| 1131 | `SolModCallBack(21) = "Flasher21"` |
| 1132 | `SolModCallBack(22) = "Flasher22"` |
| 1133 | `SolModCallBack(23) = "Flasher23"` |
| 1135 | `'SolCallback(24) ' this is the underplayfield flipper` |
| 1136 | `SolCallback(25) = "SolSpinChunli"` |
| 1138 | `SolCallback(26) = "SolBG"` |
| 1139 | `SolCallback(27) = "vpmSolSound ""SolOn"","` |
| 1140 | `SolCallback(28) = "SolRelease"` |
| 1141 | `SolCallback(29) = "SolTrough"` |
| 1142 | `SolCallback(30) = "Knocker"` |
| 1143 | `SolCallback(31) = "GIState"` |
| 1144 | `'SolCallback(32) = "GameOn"` |
| 1290 | `SolCallback(sLRFlipper) = "SolRFlipper"` |
| 1291 | `SolCallback(sLLFlipper) = "SolLFlipper"` |
| 1292 | `SolCallback(sULFlipper) = "SolULFlipper"` |
| 1293 | `SolCallback(24) = "SolRFlipper1"` |

The text after an apostrophe is the script's own comment. 1-3 and 32 are commented out. `core.vbs` has sLRFlipper = 46, sLLFlipper = 48 and sULFlipper = 36.

## Trough, outhole and ball release

| Line | Text |
| --- | --- |
| 1243-1250 | `Sub sw31o_UnHit : UpdateTrough : End Sub` · `Sub sw31o_Hit : UpdateTrough : End Sub` · `Sub sw31a_UnHit : Controller.Switch(31) = 0 : UpdateTrough : End Sub` · `Sub sw31a_Hit : Controller.Switch(31) = 1 : UpdateTrough : End Sub` · `Sub sw31b_UnHit : Controller.Switch(21) = 0 : UpdateTrough : Checksw21: End Sub` · `Sub sw31b_Hit : UpdateTrough : End Sub` · `Sub sw21_UnHit : UpdateTrough : End Sub` · `Sub sw21_Hit : Controller.Switch(21) = 1 : UpdateTrough : RandomSoundDrain sw21 : End Sub` |
| 1252-1254 | `Sub Checksw21 'Hacky fix for trough issue` · `if sw21.BallCntOver > 0 Then Controller.Switch(21) = 1` · `End Sub` |
| 1261-1265 | `Sub UpdateTroughTimer_Timer` · `If sw31o.BallCntOver = 0 Then sw31a.kick 57, 10` · `If sw31a.BallCntOver = 0 Then sw31b.kick 57, 10` · `UpdateTroughTimer.Enabled = 0` · `End Sub` |
| 1269-1274 | `Sub SolTrough(enabled)` · `If enabled Then` · `sw21.kick 57, 20` · `SoundSaucerKick 1,sw21` · `End If` · `End Sub` |
| 1276-1281 | `Sub SolRelease(enabled)` · `If enabled Then` · `sw31o.kick 57, 10` · `RandomSoundBallRelease sw31o` · `End If` · `End Sub` |

## Plunger gates and ramp flaps

| Line | Text |
| --- | --- |
| 1389-1399 | `Sub SolDiv1(enabled)` · `Dim BP` · `SoundSaucerKick 0, BM_Diverter1` · `if enabled then` · `Diverter1.isdropped = 1` · `Diverter1F.RotateToEnd` · `else` · `Diverter1.isdropped = 0` · `Diverter1F.RotateToStart` · `End if` · `End Sub` |
| 1401-1410 | `Sub SolDiv2(enabled)` · `SoundSaucerKick 0, BM_Diverter2` · `if enabled then` · `Diverter2.isdropped = 1` · `Diverter2F.RotateToEnd` · `else` · `Diverter2.isdropped = 0` · `Diverter2F.RotateToStart` · `End if` · `End Sub` |
| 1412-1425 | `Sub SolDiv3(enabled)` · `SoundSaucerKick 0, BM_LRamp_` · `if enabled then` · `LRDown = False` · `LRampF.RotateToEnd` · `LeftRampDown.Collidable = False` · `LeftRampUp.Collidable = True` · `else` · `LRDown = True` · `LRampF.RotateToStart` · `LeftRampDown.Collidable = True` · `LeftRampUp.Collidable = False` · `End if` · `End Sub` |
| 1427-1440 | `Sub SolDiv4(enabled)` · `SoundSaucerKick 0, BM_RRamp` · `if enabled then` · `RRDown = False` · `RRampF.RotateToEnd` · `RightRampDown.Collidable = False` · `RightRampUp.Collidable = True` · `else` · `RRDown = True` · `RRampF.RotateToStart` · `RightRampDown.Collidable = True` · `RightRampUp.Collidable = False` · `End if` · `End Sub` |
| 1445-1449 | `Sub TriggerWD1_Hit` · `WireDiverter1.IsDropped = True` · `WireDiverter2.IsDropped = False` · `WDiverterF.RotateToEnd` · `End Sub` |
| 1451-1457 | `Sub TriggerWD1_UnHit` · `If Activeball.vely > 0 Then` · `WireDiverter1.IsDropped = False` · `WireDiverter2.IsDropped = True` · `WDiverterF.RotateToStart` · `End If` · `End Sub` |
| 1459-1463 | `Sub TriggerWD2_Unhit` · `WireDiverter1.IsDropped = False` · `WireDiverter2.IsDropped = True` · `WDiverterF.RotateToStart` · `End Sub` |

The last three are the wire gate at the rear right that the balls turn; no controller address moves it.

## Spinning flipper, flipper under the window and car

| Line | Text |
| --- | --- |
| 1497-1505 | `Sub SolSpinChunli(Enabled)` · `ChunliDelta = 0.64` · `SpinChunli = Enabled` · `If Enabled=True Then` · `PlaySoundAtLevelStaticLoop "motor", VolumeDial*0.05, BM_SpinFlip1` · `Else` · `StopSound "motor"` · `End If` · `End Sub` |
| 1507-1520 | `Sub UpdateChunli` · `If ChunliDelta > 0.01 Then` · `If SpinChunli = True Then` · `ChunliDelta = 0.64 'Spin rate based on measurements from videos` · `Else` · `ChunliDelta = ChunliDelta - FrameTime*0.64/1300 'Deceleration` · `If ChunliDelta < 0.01 Then ChunliDelta = 0` · `End If` · `ChunliAngle = ChunliAngle + ChunliDelta*FrameTime` · `If SpinningFlipper.startangle >= 360 Then ChunliAngle = ChunliAngle - 360` · `SpinningFlipper.startangle = ChunliAngle` · `DrawChunli ChunliAngle` · `End If` · `End Sub` |
| 1357-1360 | `Sub SolRFlipper1(Enabled) 'Car flipper` · `LowerFlipper = Enabled` · `UpdateCar.Enabled = Enabled` · `End Sub` |
| 1567-1568 | `Const LenBall2Car = 75 'primitive y size of 100, origin in center` · `Const CrunchDist = 110 'total crunch distance` |
| 1590-1614 | `Sub UpdateCar_Timer` · `dim dx, dy, deltay, dCrunch, ynew, vy, F` · `dx = CarP.x - CarBall.x` · `dy = CarP.y - CarBall.y + LenBall2Car` · `vy = cor.ballvely(CarBall.ID)` · `If dy >= 0 And vy < 0 Then 'collision` · `RandomSoundMetal2 CarBall` · `dCrunch = yCarInit - CarP.y` · `F = kCrunch*dCrunch` · `deltay = max(-vy*mCrunch - F, 0)` · `CarP.y = CarP.y - deltay` · `AnimateCar` · `CarBall.y = CarP.y + LenBall2Car` · `CarBall.vely = -CORCrunch*vy` · `dyCrunch = -vy*0.1` · `CrunchBounce.Enabled = True` · `If deltay>0 And dCrunch<CrunchDist Then vpmTimer.PulseSw 15` · `If dCrunch>=CrunchDist Then` · `vpmTimer.PulseSw 81` · `F01.state = 2: F01.TimerInterval = 2000: F01.TimerEnabled = 1` · `debug.print "Car Crunch Win"` · `End If` · `End If` · `End Sub` |
| 1629-1634 | `Sub CarReset(enabled)` · `If enabled Then` · `bCarReset = True` · `SoundSaucerKick 0,CarP` · `End If` · `End Sub` |
| 1636-1646 | `Sub UpdateCarReset` · `If Not bCarReset Then Exit Sub` · `CarP.y = CarP.y + vy_reset*FrameTime` · `If CarP.y >= yCarInit Then` · `CarP.y = yCarInit` · `bCarReset = False` · `dyCrunch = 10` · `CrunchBounce.Enabled = True` · `End If` · `AnimateCar` · `End Sub` |

## Holes and upkickers

| Line | Text |
| --- | --- |
| 1859 | `Sub sw13_Hit: Controller.Switch(13) = 1: End Sub` |
| 1860 | `Sub sw13_UnHit: Controller.Switch(13) = 0: End Sub` |
| 1862 | `Sub sw14_Hit: Controller.Switch(14) = 1: End Sub` |
| 1863 | `Sub sw14_UnHit: Controller.Switch(14) = 0: End Sub` |
| 1865-1869 | `Sub sw33_Hit` · `Controller.Switch(33) = 1` · `WireRampOff` · `if activeball.velz < -6 then SoundScoopFall` · `End Sub` |
| 1870 | `Sub sw33_UnHit: Controller.Switch(33) = 0: End Sub` |
| 1872-1876 | `Sub sw34_Hit` · `Controller.Switch(34) = 1` · `WireRampOff` · `if activeball.velz < -6 then SoundScoopFall` · `End Sub` |
| 1877 | `Sub sw34_UnHit: Controller.Switch(34) = 0: End Sub` |
| 1879 | `Sub sw100_Hit: vpmTimer.PulseSw 100: End Sub` |
| 1882-1887 | `Sub SolOutSw13(Enabled)` · `If Enabled Then` · `sw13.kick 200,14` · `SoundScoopKick` · `End If` · `End Sub` |
| 1889-1894 | `Sub SolOutSw14(Enabled)` · `If Enabled Then` · `sw14.kick 200,14` · `SoundScoopKick` · `End If` · `End Sub` |
| 1896-1901 | `Sub SolOutSw33(Enabled)` · `If Enabled Then` · `sw33.kickz 0,40,90,30` · `SoundScoopKick` · `End If` · `End Sub` |
| 1903-1908 | `Sub SolOutSw34(Enabled)` · `If Enabled Then` · `sw34.kickz 0,40,90,30` · `SoundScoopKick` · `End If` · `End Sub` |

## Bumper, slingshots, rollovers, optos and targets

| Line | Text |
| --- | --- |
| 1919 | `Sub Bumper1_Hit(): RandomSoundBumperTop Bumper1: vpmTimer.PulseSw 10: End Sub` |
| 1695 | `vpmTimer.PulseSw(11) 'Sling Switch Number` |
| 1669 | `vpmTimer.PulseSw(12) 'Sling Switch Number` |
| 1923 | `Sub sw22_Hit:Controller.Switch(22) = 1:End Sub` |
| 1924 | `Sub sw22_UnHit:Controller.Switch(22) = 0:End Sub` |
| 1926 | `Sub sw32_Hit:Controller.Switch(32) = 1:End Sub` |
| 1927 | `Sub sw32_UnHit:Controller.Switch(32) = 0:End Sub` |
| 1929 | `Sub sw80_Hit:Controller.Switch(80) = 1: WireRampOff: WireRampOn True: End Sub` |
| 1930 | `Sub sw80_UnHit:Controller.Switch(80) = 0:End Sub` |
| 1932 | `Sub sw90_Hit:Controller.Switch(90) = 1: WireRampOn True: End Sub` |
| 1933 | `Sub sw90_UnHit:Controller.Switch(90) = 0:End Sub` |
| 1935 | `Sub sw91_Hit:Controller.Switch(91) = 1: WireRampOn False: End Sub` |
| 1936 | `Sub sw91_UnHit:Controller.Switch(91) = 0:End Sub` |
| 1938 | `Sub sw95_Hit:Controller.Switch(95) = 1:End Sub` |
| 1939 | `Sub sw95_UnHit:Controller.Switch(95) = 0:End Sub` |
| 1941 | `Sub sw96_Hit:Controller.Switch(96) = 1:End Sub` |
| 1942 | `Sub sw96_UnHit:Controller.Switch(96) = 0:End Sub` |
| 1944 | `Sub sw101_Hit:Controller.Switch(101) = 1: WireRampOn False: End Sub` |
| 1945 | `Sub sw101_UnHit:Controller.Switch(101) = 0:End Sub` |
| 1947 | `Sub sw105_Hit:Controller.Switch(105) = 1:End Sub` |
| 1948 | `Sub sw105_UnHit:Controller.Switch(105) = 0:End Sub` |
| 1950 | `Sub sw106_Hit:Controller.Switch(106) = 1:End Sub` |
| 1951 | `Sub sw106_UnHit:Controller.Switch(106) = 0:End Sub` |
| 1953 | `Sub sw110_Hit:Controller.Switch(110) = 1:End Sub` |
| 1954 | `Sub sw110_UnHit:Controller.Switch(110) = 0: WireRampOff: End Sub` |
| 1956 | `Sub sw111_Hit:Controller.Switch(111) = 1:End Sub` |
| 1957 | `Sub sw111_UnHit:Controller.Switch(111) = 0:End Sub` |
| 1959 | `Sub sw114_Hit:Controller.Switch(114) = 1:End Sub` |
| 1960 | `Sub sw114_UnHit:Controller.Switch(114) = 0:End Sub` |
| 1962 | `Sub sw115_Hit:Controller.Switch(115) = 1:End Sub` |
| 1963 | `Sub sw115_UnHit:Controller.Switch(115) = 0:End Sub` |
| 1965 | `Sub sw116_Hit:Controller.Switch(116) = 1:End Sub` |
| 1966 | `Sub sw116_UnHit:Controller.Switch(116) = 0:End Sub` |
| 1972 | `Sub sw92_Hit:STHit 92:End Sub` |
| 1973 | `Sub sw93_Hit:STHit 93:End Sub` |
| 1974 | `Sub sw94_Hit:STHit 94:End Sub` |
| 1975 | `Sub sw102_Hit:STHit 102:End Sub` |
| 1976 | `Sub sw103_Hit:STHit 103:End Sub` |
| 1977 | `Sub sw104_Hit:STHit 104:End Sub` |
| 1978 | `Sub sw112_Hit:STHit 112:End Sub` |
| 1979 | `Sub sw113_Hit:STHit 113:End Sub` |
| 1982-1986 | `Sub sw20_Hit` · `vpmTimer.PulseSw 30 'Switches 20 and 30 need to be swapped. Need to confirm -FIXME` · `sw20.TimerEnabled = True` · `Dim BP: For each BP in BP_sw20: BP.transy = -8: Next` · `End Sub` |
| 1993-1997 | `Sub sw30_Hit` · `vpmTimer.PulseSw 20 'Switches 20 and 30 need to be swapped. Need to confirm -FIXME` · `sw30.TimerEnabled = True` · `Dim BP: For each BP in BP_sw30: BP.transy = -8: Next` · `End Sub` |

The bracelet targets send each other's number: see the notes of switches 20 and 30.

## White inserts

| Line | Text |
| --- | --- |
| 4126-4137 | `Sub l17a_animate: l17.state = l17a.state^nIns : End Sub` · `Sub l22a_animate: l22.state = l22a.state^nIns : End Sub` · `Sub l23a_animate: l23.state = l23a.state^nIns : End Sub` · `Sub l26a_animate: l26.state = l26a.state^nIns : End Sub` · `Sub l27a_animate: l27.state = l27a.state^nIns : End Sub` · `Sub l34a_animate: l34.state = l34a.state^nIns : End Sub` · `Sub l37a_animate: l37.state = l37a.state^nIns : End Sub` · `Sub l42a_animate: l42.state = l42a.state^nIns : End Sub` · `Sub l45a_animate: l45.state = l45a.state^nIns : End Sub` · `Sub l47a_animate: l47.state = l47a.state^nIns : End Sub` · `Sub l52a_animate: l52.state = l52a.state^nIns : End Sub` · `Sub l53a_animate: l53.state = l53a.state^nIns : End Sub` |

Each of these twelve lamps has two lights at one place; the collection holds the one with the a.

## G.I. and backglass

| Line | Text |
| --- | --- |
| 4087-4096 | `Sub GIState(Enabled)` · `If Enabled=False Then` · `gilvl = 1` · `Sound_Flash_Relay 1 , GiRelay` · `Else` · `gilvl = 0` · `Sound_Flash_Relay 0 , GiRelay` · `End If` · `Dim bulb: For Each bulb in GI: bulb.State = gilvl: Next` · `End Sub` |
| 4099-4107 | `Sub SolBG(Enabled)` · `If Enabled=False Then` · `gibg.state = 1` · `Sound_Gi_Relay 1 , BackglassRelay` · `Else` · `gibg.state = 0` · `Sound_Gi_Relay 0 , BackglassRelay` · `End If` · `End Sub` |

The collection `GI` holds gi01-gi14.

## Flashers

| Line | Text |
| --- | --- |
| 1152-1155 | `Sub Flasher15(pwm)` · `If DebugFlashers then debug.print "Flasher15 "&pwm` · `f15.state = pwm` · `End Sub` |
| 1160-1163 | `Sub Flasher16(pwm)` · `If DebugFlashers then debug.print "Flasher16 "&pwm` · `f16.state = pwm` · `End Sub` |
| 1168-1171 | `Sub Flasher17(pwm)` · `If DebugFlashers then debug.print "Flasher17 "&pwm` · `f17.state = pwm` · `End Sub` |
| 1176-1179 | `Sub Flasher18(pwm)` · `If DebugFlashers then debug.print "Flasher18 "&pwm` · `f18.state = pwm` · `End Sub` |
| 1184-1187 | `Sub Flasher19(pwm)` · `If DebugFlashers then debug.print "Flasher19 "&pwm` · `f19.state = pwm` · `End Sub` |
| 1192-1195 | `Sub Flasher20(pwm)` · `If DebugFlashers then debug.print "Flasher20 "&pwm` · `f20.state = pwm` · `End Sub` |
| 1200-1203 | `Sub Flasher21(pwm)` · `If DebugFlashers then debug.print "Flasher21 "&pwm` · `f21.state = pwm` · `End Sub` |
| 1208-1211 | `Sub Flasher22(pwm)` · `If DebugFlashers then debug.print "Flasher22 "&pwm` · `f22.state = pwm` · `End Sub` |
| 1216-1219 | `Sub Flasher23(pwm)` · `If DebugFlashers then debug.print "Flasher23 "&pwm` · `f23.state = pwm` · `End Sub` |

## Lamps

The lights of the collection `AllLamps` by their timer interval, which is the lamp number (from the retained extraction, not from the script).

| Lamp | Lights |
| --- | --- |
| 0 | `l0` |
| 1 | `L1` |
| 2 | `l02` |
| 3 | `l03` |
| 4 | `l04` |
| 5 | `l05` |
| 6 | `L06` |
| 7 | `l07` |
| 10 | `l10` |
| 11 | `l11` |
| 12 | `l12` |
| 13 | `l13` |
| 14 | `l14` |
| 15 | `l15` |
| 16 | `l16` |
| 17 | `l17a` |
| 20 | `l20` |
| 21 | `l21` |
| 22 | `l22a` |
| 23 | `l23a` |
| 24 | `l24` |
| 25 | `l25` |
| 26 | `l26a` |
| 27 | `l27a` |
| 30 | `l30` |
| 31 | `l31` |
| 32 | `l32` |
| 33 | `l33` |
| 34 | `l34a` |
| 35 | `l35` |
| 36 | `l36` |
| 37 | `l37a` |
| 40 | `l40` |
| 41 | `l41` |
| 42 | `l42a` |
| 43 | `l43` |
| 44 | `l44` |
| 45 | `l45a` |
| 46 | `l46` |
| 47 | `l47a` |
| 50 | `l50` |
| 51 | `l51` |
| 52 | `l52a` |
| 53 | `l53a` |
| 54 | `l54` |
| 55 | `l55` |
| 56 | `l56` |
| 57 | `L57` |
| 60 | `l60` |
| 61 | `L61` |
| 62 | `L62` |
| 63 | `L63` |
| 64 | `L64` |
| 65 | `L65` |
| 66 | `L66` |
| 67 | `L67` |
| 120 | `L120` |
| 121 | `L121` |
| 122 | `L122` |
| 123 | `L123` |
| 124 | `L124` |
| 125 | `L125` |
| 126 | `L126` |
| 127 | `L127` |
