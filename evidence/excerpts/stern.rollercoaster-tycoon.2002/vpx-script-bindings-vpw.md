# RollerCoaster Tycoon — Controller Bindings of the VPW Table

Quoted from the embedded `script.vbs` (SHA-256 `68c08c19eb6f14f255207c28d0a60d05c8efd40d580889264ec517cc1e4a3d1d`) of "Rollercoaster Tycoon (Stern 2002) VPW v1.0.vpx", VPW team: Gedankekojote97, Apophis, Rawd (table authors).
Line numbers count the extracted file's lines; blank lines are left out.

## Start values, trough and nudge

```text
 292: Const cGameName = "rctycn"
 294: dim op: op = LoadValue(cGameName, "MODSOL") : If op <> "" Then ModSol = CInt(op) Else ModSol = 2
 295: If ModSol = 1 Then
 296: 	UseVPMModSol = false
 297: ElseIf ModSol = 2 Then
 298: 	UseVPMModSol = true
 299: End If
 302: Const UseSolenoids = 2
 303: Const UseLamps = 1
 304: Const UseGI = 0
 305: Const UseSync = 0 'set it to 1 if the table runs too fast
 306: Const HandleMech = 0
 308: ' Standard Sounds
 309: Const SSolenoidOn = "fx_Solenoidon"
 310: Const SSolenoidOff = "fx_Solenoidoff"
 311: Const SFlipperOn = ""
 312: Const SFlipperOff = ""
 313: Const SCoin = ""
 315: LoadVPM "01530000", "sega.vbs", 3.10
```

```text
 356:         .Switch(36) = 1
 357:         .Switch(38) = 1
 358:     End With
 360:     ' Nudging
 361:     vpmNudge.TiltSwitch = 56
 362:     vpmNudge.Sensitivity = 3
 363:     vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingshot)
 366: 	'Trough
 367: 	Set RCTBall1 = sw14.CreateSizedballWithMass(Ballsize/2,Ballmass)
 368: 	Set RCTBall2 = sw13.CreateSizedballWithMass(Ballsize/2,Ballmass)
 369: 	Set RCTBall3 = sw12.CreateSizedballWithMass(Ballsize/2,Ballmass)
 370: 	Set RCTBall4 = sw11.CreateSizedballWithMass(Ballsize/2,Ballmass)
 372: 	gBOT = Array(RCTBall1,RCTBall2,RCTBall3,RCTBall4)
 375: 	Controller.Switch(11) = 1
 376: 	Controller.Switch(12) = 1
 377: 	Controller.Switch(13) = 1
 378: 	Controller.Switch(14) = 1
```

## Lamps

```text
 395:     With plungerIM
 396:         .InitImpulseP swPlunger, IMPowerSetting, IMTime
 397:         .Random 0.3
 398:         .switch 16
 399:         .InitExitSnd SoundFX("Kickback_4", DOFContactors), SoundFX("Kickback_4", DOFContactors)
 400:         .CreateEvents "plungerIM"
 401:     End With
 403: 	vpmMapLights InsertLamps  		' Map all lamps to the corresponding ROM output using the value of TimerInterval of each light object
```

## Slingshots

```text
 684:     vpmTimer.PulseSw 59
```

```text
 712:     vpmTimer.PulseSw 62
```

## Switches

```text
 738: Sub Bumper1_Hit:vpmTimer.PulseSw 51:RandomSoundBumperBottom Bumper1:End Sub
 739: Sub Bumper2_Hit:vpmTimer.PulseSw 49:RandomSoundBumperTop Bumper2:End Sub
 740: Sub Bumper3_Hit:vpmTimer.PulseSw 50:RandomSoundBumperMiddle Bumper3:End Sub
 744: ' Rollovers
 745: Sub sw57_Hit:Controller.Switch(57) = 1:End Sub
 746: Sub sw57_UnHit:Controller.Switch(57) = 0:End Sub
 748: Sub sw58_Hit:Controller.Switch(58) = 1:End Sub
 749: Sub sw58_UnHit:Controller.Switch(58) = 0:End Sub
 751: Sub sw61_Hit:Controller.Switch(61) = 1:End Sub
 752: Sub sw61_UnHit:Controller.Switch(61) = 0:End Sub
 754: Sub sw60_Hit:Controller.Switch(60) = 1:End Sub
 755: Sub sw60_UnHit:Controller.Switch(60) = 0:End Sub
 757: Sub sw21_Hit:Controller.Switch(21) = 1:End Sub
 758: Sub sw21_UnHit:Controller.Switch(21) = 0:End Sub
 760: Sub sw25_Hit:Controller.Switch(25) = 1:End Sub
 761: Sub sw25_UnHit:Controller.Switch(25) = 0:End Sub
 763: Sub sw26_Hit:Controller.Switch(26) = 1:End Sub
 764: Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub
 766: Sub sw27_Hit:Controller.Switch(27) = 1:End Sub
 767: Sub sw27_UnHit:Controller.Switch(27) = 0:End Sub
 769: Sub sw37_Hit:Controller.Switch(37) = 1:End Sub
 770: Sub sw37_UnHit:Controller.Switch(37) = 0:End Sub
 772: Sub sw24_Hit:Controller.Switch(24) = 1:End Sub
 773: Sub sw24_UnHit:Controller.Switch(24) = 0:End Sub
 775: Sub sw33_Hit:Controller.Switch(33) = 1:End Sub
 776: Sub sw33_UnHit:Controller.Switch(33) = 0:End Sub
 778: Sub sw34_Hit:Controller.Switch(34) = 1:End Sub
 779: Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
 781: Sub sw35_Hit:Controller.Switch(35) = 1:End Sub
 782: Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub
 784: Sub sw23_Hit:Controller.Switch(23) = 1:End Sub
 785: Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub
 787: Sub sw38_Hit:Controller.Switch(38) = 1:End Sub
 788: Sub sw38_UnHit:Controller.Switch(38) = 0:End Sub
 790: Sub sw48_Hit:Controller.Switch(48) = 1:End Sub
 791: Sub sw48_UnHit:Controller.Switch(48) = 0:End Sub
 793: Sub sw42_Hit:Controller.Switch(42) = 1:End Sub
 794: Sub sw42_UnHit:Controller.Switch(42) = 0:End Sub
 797: '//////////////////////////////////////////////////////////////////////
 799: 'Targets
 800: Sub sw17_Hit:STHit 17:End Sub
 801: Sub sw18_Hit:STHit 18:End Sub
 802: Sub sw19_Hit:STHit 19:End Sub
 803: Sub sw22_Hit:STHit 22:End Sub
 804: Sub sw28_Hit:STHit 28:End Sub
 805: Sub sw29_Hit:STHit 29:End Sub
 806: Sub sw40_Hit:STHit 40:End Sub
 807: Sub sw44_Hit:STHit 44:End Sub
 808: Sub sw45_Hit:STHit 45:End Sub
 809: Sub sw46_Hit:STHit 46:End Sub
```

## Solenoid callbacks

```text
 992: SolCallBack(1) = "SolRelease"
 993: SolCallBack(2) = "Auto_Plunger"
 994: SolCallback(3) = "BallLock"
 995: SolCallback(4) = "SolDTSweeperUp"
 996: SolCallback(5) = "SolDTSweeperDown"
 997: SolCallback(6) = "SolDTDropDown"
 998: SolCallback(7) = "Rocket"
 999: SolCallback(8) = "KioskScoop"
1000: SolCallback(12) = "SolDTDropUp"
1001: SolCallback(19) = "SolGhost"
1002: SolCallback(20) = "SolPost"
1003: SolCallback(25) = "SolLock"
1004: SolCallback(26) = "SolDiverterRight" 'Right Ramp Diverter
1005: SolCallBack(28) = "DummyAnim"    'Dummy
1007: Sub Auto_Plunger(Enabled)
1008:     If Enabled Then
1009: 		PlaySoundAtVol SoundFX("z_Autoplunger", DOFContactors), Plunger, 0.15
1010: 		PlungerIM.AutoFire
1011:     End If
1012: End Sub
1014: Sub SolGhost(Enabled)
1015:     If Enabled Then
1016: 		'debug.print "SolGhost true: GhostTarget.open  = 0"
1017:         GhostTarget.open  = 0
1018: 		'GhostTarget_Animate
1019:         Controller.Switch(36) = 1
1020:     PlaySoundAtVol SoundFX("z_Ghost_Release", DOFContactors), GhostTarget, 0.1
1021:     End if
1022: End Sub
1024: Sub SolPost(Enabled)
1025: 	Dim BL
1026: 	If Enabled Then
1027: 		Post.IsDropped = False
1028: 		For Each BL in Post_BL : BL.TransZ = 0: Next
1029: 	Else
1030: 		Post.IsDropped = True
1031: 		For Each BL in Post_BL : BL.TransZ = -54: Next
1032: 	End If
1033: End Sub
1035: Sub SolLock(Enabled)
1036:     PlaySoundAtVol SoundFX("z_Left_Ramp_Diverter", DOFContactors), Diverter_left, 0.1
1037:     If Enabled Then
1038:         Diverter_left.Open = 0
1039:     Else
1040:         Diverter_left.Open = 1
1041:     End If
1042: End Sub
1044: Sub SolDiverterRight(Enabled)
1045:     PlaySoundAtVol SoundFX("z_Right_Ramp_Diverter", DOFContactors), Diverter_right, 0.1
1046:     If Enabled Then
1047:         Diverter_right.Open = 0
1048:     Else
1049:         Diverter_right.Open = 1
1050:     End If
1051: End Sub
1053: Sub sw36_Hit
1054: 	if GhostTarget.open = 0 and activeball.vely < 0 Then
1055: 		'debug.print "sw36_Hit: GhostTarget.open  = 1"
1056: 		GhostTarget.open  = 1
1057: 		'GhostTarget_Animate
1058: 		Controller.Switch(36) = 0
1059: 		PlaySoundAtBall SoundFX("Drop_Target_Down_3", DOFDropTargets)
1060: 	end if
1061: End Sub
```

## Flashers

```text
1128: 	SolModCallback(21) = "FlashMod121" 'Lockup 121
1129: 	SolModCallback(22) = "FlashMod122" 'Shooter 122
1130: 	SolModCallback(23) = "FlashMod123" 'Kiosk 123
1131: 	SolModCallback(27) = "FlashMod127" 'Bumpers 127
1132: 	SolModCallback(29) = "FlashMod129" 'Sign Right 129
1133: 	SolModCallback(30) = "FlashMod130" 'Sign Middle 130
1134: 	SolModCallback(31) = "FlashMod131" 'Sign Left 131
1135: 	SolModCallback(32) = "FlashMod132" 'Middle Left 132
1136: Else
1137: 	SolCallback(21) = "Flash121" 'Lockup 121
1138: 	SolCallback(22) = "Flash122" 'Shooter 122
1139: 	SolCallback(23) = "Flash123" 'Kiosk 123
1140: 	SolCallback(27) = "Flash127" 'Bumpers 127
1141: 	SolCallback(29) = "Flash129" 'Sign Right 129
1142: 	SolCallback(30) = "Flash130" 'Sign Middle 130
1143: 	SolCallback(31) = "Flash131" 'Sign Left 131
1144: 	SolCallback(32) = "Flash132" 'Middle Left 132
```

## General illumination

```text
1269: Set GICallback = GetRef("GIUpdate")
1271: Sub GIUpdate(no, Enabled)
1272:     If Enabled Then
1273:         GiOn
1274: 		Sound_GI_Relay 1 , RelaySound
1275:     Else
1276:         GiOff
1277: 		Sound_GI_Relay 0 , RelaySound
1278:     End If
1279: End Sub
1281: Sub GiOn
1282:     Dim bulb
1283:     For each bulb in aGiLights
1284:         bulb.State = 1
1285:     Next
1286: 	gilvl = 1
1287: 	if VRRoom > 0 then PinCab_Backglass.image = "Backglass_On"
1288: End Sub
1290: Sub GiOff
1291:     Dim bulb
1292:     For each bulb in aGiLights
```

## Drop target handlers

```text
1302: '//////////////////////////////////////////////////////////////////////
1303: '  Drop Target Controls
1304: '//////////////////////////////////////////////////////////////////////
1306: Sub SolDTDropUp(Enabled)
1307: 	If Enabled Then
1308: 		DTRaise 30
1309: 		DTRaise 31
1310: 		DTRaise 32
1311: 		RandomSoundDropTargetReset sw31_BM_Lit_Room
1312: 	End If
1313: End Sub
1315: Sub SolDTDropDown(Enabled)
1316: 	If Enabled Then
1317: 		DTDrop 31
1318: 	End If
1319: End Sub
1321: Sub SolDTSweeperUp(Enabled)
1322: 	If Enabled Then
1323: 		DTRaise 39
1324: 		RandomSoundDropTargetReset sw39_BM_Lit_Room
1325: 	End If
1326: End Sub
1328: Sub SolDTSweeperDown(Enabled)
1329: 	If Enabled Then
1330: 		Dt39Kick.RotateToEnd
1331: 		Dt39Kick.Enabled = True
1332: 		DTDrop 39
1333: 	Else
1334: 		Dt39Kick.RotateToStart
1335: 		Dt39Kick.Enabled = False
1336: 	End If
1337: End Sub
```

## Flippers

```text
1360: SolCallback(sLRFlipper) = "SolRFlipper"
1361: SolCallback(sLLFlipper) = "SolLFlipper"
1362: SolCallback(sURFlipper) = "SolURFlipper"
1363: SolCallback(sULFlipper) = "SolULFlipper"
```

## Drop target switches

```text
3620: 			controller.Switch(Switchid) = 1
```

```text
3676: 		controller.Switch(Switchid) = 0
```

```text
3916: 		vpmTimer.PulseSw switch
```

## Ball release, rocket and scoop

```text
4300: Dim LED(46)
4302: LED(0) = Array(dmx85, dmx64, dmx43, dmx22, dmx1)
4303: LED(1) = Array(dmx86, dmx65, dmx44, dmx23, dmx2)
4304: LED(2) = Array(dmx87, dmx66, dmx45, dmx24, dmx3)
4305: LED(3) = Array(dmx88, dmx67, dmx46, dmx25, dmx4)
4306: LED(4) = Array(dmx89, dmx68, dmx47, dmx26, dmx5)
4307: LED(5) = Array(dmx90, dmx69, dmx48, dmx27, dmx6)
4308: LED(6) = Array(dmx91, dmx70, dmx49, dmx28, dmx7)
4309: LED(7) = Array(dmx92, dmx71, dmx50, dmx29, dmx8)
4310: LED(8) = Array(dmx93, dmx72, dmx51, dmx30, dmx9)
4311: LED(9) = Array(dmx94, dmx73, dmx52, dmx31, dmx10)
4312: LED(10) = Array(dmx95, dmx74, dmx53, dmx32, dmx11)
4313: LED(11) = Array(dmx96, dmx75, dmx54, dmx33, dmx12)
4314: LED(12) = Array(dmx97, dmx76, dmx55, dmx34, dmx13)
4315: LED(13) = Array(dmx98, dmx77, dmx56, dmx35, dmx14)
4316: LED(14) = Array(dmx99, dmx78, dmx57, dmx36, dmx15)
4317: LED(15) = Array(dmx100, dmx79, dmx58, dmx37, dmx16)
4318: LED(16) = Array(dmx101, dmx80, dmx59, dmx38, dmx17)
4319: LED(17) = Array(dmx102, dmx81, dmx60, dmx39, dmx18)
4320: LED(18) = Array(dmx103, dmx82, dmx61, dmx40, dmx19)
4321: LED(19) = Array(dmx104, dmx83, dmx62, dmx41, dmx20)
4322: LED(20) = Array(dmx105, dmx84, dmx63, dmx42, dmx21)
4325: Sub UpdateLeds
4326: 	Dim ChgLED,ii,num,chg,stat,obj
4327: 	ChgLED=Controller.ChangedLEDs(&H00000000, &Hffffffff)
4328: 	If Not IsEmpty(ChgLED) Then
4329: 		For ii = 0 To UBound(chgLED)
4330: 			num = chgLED(ii, 0) : chg = chgLED(ii, 1) : stat = chgLED(ii, 2)
4331: 				For Each obj In LED(num)
4332: 					If chg And 1 Then obj.state = stat And 1
4333: 					chg = chg\4:stat = stat\4
4334: 				Next
4335: 		Next
4336: 	End If
4337: End Sub
4341: '******************************************************
4342: '	ZDRN: Drain, Trough, and Ball Release
4343: '******************************************************
4345: '********************* TROUGH *************************
4347: Sub sw11_Hit   : Controller.Switch(11) = 1 : UpdateTrough : End Sub
4348: Sub sw11_UnHit : Controller.Switch(11) = 0 : UpdateTrough : End Sub
4349: Sub sw12_Hit   : Controller.Switch(12) = 1 : UpdateTrough : End Sub
4350: Sub sw12_UnHit : Controller.Switch(12) = 0 : UpdateTrough : End Sub
4351: Sub sw13_Hit   : Controller.Switch(13) = 1 : UpdateTrough : End Sub
4352: Sub sw13_UnHit : Controller.Switch(13) = 0 : UpdateTrough : End Sub
4353: Sub sw14_Hit   : Controller.Switch(14) = 1 : UpdateTrough : End Sub
4354: Sub sw14_UnHit : Controller.Switch(14) = 0 : UpdateTrough : End Sub
4355: Sub Drain_Hit  : UpdateTrough : RandomSoundDrain Drain : End Sub
4357: Sub UpdateTrough
4358: 	UpdateTroughTimer.Interval = 100
4359: 	UpdateTroughTimer.Enabled = 1
4360: End Sub
4362: Sub UpdateTroughTimer_Timer
4363: 	If sw14.BallCntOver = 0 Then sw13.kick 57, 10
4364: 	If sw13.BallCntOver = 0 Then sw12.kick 57, 10
4365: 	If sw12.BallCntOver = 0 Then sw11.kick 57, 10
4366: 	If sw11.BallCntOver = 0 Then Drain.kick 57, 10
4367: 	UpdateTroughTimer.Enabled = 0
4368: End Sub
4371: '*****************  DRAIN & RELEASE  ******************
4373: Sub SolRelease(enabled)
4374: 	If enabled Then
4375: 		sw14.kick 57, 10
4376: 		Controller.Switch(15) = 1
4377: 		sw14.Timerenabled = True
4378: 		RandomSoundBallRelease sw14
4379: 	End If
4380: End Sub
4382: Sub sw14_Timer
4383: 	sw14.Timerenabled = False
4384: 	Controller.Switch(15) = 0
```

## Lockup

```text
4411:     Controller.Switch(47) = 1
4412: End Sub
4414: Sub sw47_UnHit
4415:     Controller.Switch(47) = 0
4416: End Sub
4418: Sub KioskScoop(Enable)
4419:     If Enable then
4420: 		If Controller.Switch(47) <> 0 Then
4421:             KickBall KickerBall47, 20, 92, 0, 0
4422:     PlaySoundAtVol SoundFX("z_Scoop", DOFContactors), sw47, 0.15
4423: 		End If
4424: 	End If
4425: End Sub
4427: '************************************************************
4428: '	Ball Lock
4429: '************************************************************
4431: Sub sw43_Hit
4432:     set KickerBall43 = activeball
4433:     Controller.Switch(43) = 1
4434: End Sub
4436: Sub sw43_UnHit
4437:     Controller.Switch(43) = 0
4438: End Sub
4440: Sub BallLock(Enable)
4441:     If Enable then
4442: 		If Controller.Switch(43) <> 0 Then
4443:             KickBall KickerBall43, 0, 50, 0, 0
4444: 			PlaySoundAtVol SoundFX("z_Autoplunger", DOFContactors), sw43, 0.15
4445: 		End If
4446: 	End If
4447: End Sub
4449: '************************************************************
4450: '	Rocket
4451: '************************************************************
4453: Sub sw52_Hit
4454:     PlaySoundAtVol SoundFX("z_Rocket_1", DOFContactors), sw52, 0.15
4455:     set KickerBall52 = activeball
4456:     Controller.Switch(52) = 1
4457: End Sub
4459: Sub sw52_UnHit
4460:     Controller.Switch(52) = 0
```

## Scrambled Eggs wheel

```text
4563: 		vpmTimer.PulseSw 20
4564: 		discLastPos = 1 ': debug.print "discLastPos = " & discLastPos
4565: 	ElseIf 30 < discPosition And discPosition <= 60 and discLastPos <> 2 Then
4566: 		vpmTimer.PulseSw 20
4567: 		discLastPos = 2 ': debug.print "discLastPos = " & discLastPos
4568: 	ElseIf 60 < discPosition And discPosition <= 90 and discLastPos <> 3 Then
4569: 		vpmTimer.PulseSw 20
4570: 		discLastPos = 3 ': debug.print "discLastPos = " & discLastPos
4571: 	ElseIf 90 < discPosition And discPosition <= 120 and discLastPos <> 4 Then
4572: 		vpmTimer.PulseSw 20
4573: 		discLastPos = 4 ': debug.print "discLastPos = " & discLastPos
4574: 	ElseIf 120 < discPosition And discPosition <= 150 and discLastPos <> 5 Then
4575: 		vpmTimer.PulseSw 20
4576: 		discLastPos = 5 ': debug.print "discLastPos = " & discLastPos
4577: 	ElseIf 150 < discPosition And discPosition <= 180 and discLastPos <> 6 Then
4578: 		vpmTimer.PulseSw 20
4579: 		discLastPos = 6 ': debug.print "discLastPos = " & discLastPos
4580: 	ElseIf 180 < discPosition And discPosition <= 210 and discLastPos <> 7 Then
4581: 		vpmTimer.PulseSw 20
4582: 		discLastPos = 7 ': debug.print "discLastPos = " & discLastPos
4583: 	ElseIf 210 < discPosition And discPosition <= 240 and discLastPos <> 8 Then
4584: 		vpmTimer.PulseSw 20
4585: 		discLastPos = 8 ': debug.print "discLastPos = " & discLastPos
4586: 	ElseIf 240 < discPosition And discPosition <= 270 and discLastPos <> 9 Then
4587: 		vpmTimer.PulseSw 20
4588: 		discLastPos = 9 ': debug.print "discLastPos = " & discLastPos
4589: 	ElseIf 270 < discPosition And discPosition <= 300 and discLastPos <> 10 Then
4590: 		vpmTimer.PulseSw 20
4591: 		discLastPos = 10 ': debug.print "discLastPos = " & discLastPos
4592: 	ElseIf 300 < discPosition And discPosition <= 330 and discLastPos <> 11 Then
4593: 		vpmTimer.PulseSw 20
4594: 		discLastPos = 11 ': debug.print "discLastPos = " & discLastPos
4595: 	ElseIf 330 < discPosition And discPosition <= 360 and discLastPos <> 12 Then
4596: 		vpmTimer.PulseSw 20
4597: 		discLastPos = 12 ': debug.print "discLastPos = " & discLastPos
```
