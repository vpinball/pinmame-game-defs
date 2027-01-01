# High Roller Casino — Controller Bindings of the Table Script

Quoted from the embedded script of High Roller Casino (Stern 2001) 1.1.vpx (SHA-256 `33a2906eed28de23e95ca9cfe5c8cdebf12f517a62888013a875121cfc07aff7`). Line numbers are the file's own; blank lines are left out.

## Library and game

```text
  99: Const cGameName = "hirolcas"
 117: LoadVPM "02000000", "Sega.VBS", 3.43
 119: Const UseSolenoids = 2
 120: Const UseLamps = False
 121: Const UseSync = False
```

## Table setup

```text
 162:  	Set dtDrop=New cvpmDropTarget
 163: 	dtDrop.InitDrop Array(sw17,sw18,sw19,sw20),Array(17,18,19,20)
 165:    	Set bsTrough=New cvpmBallStack
 166:  	with bsTrough
 167: 		.InitSw 0,14,13,12,11,0,0,0
 168: 		.InitKick BallRelease,90,7
 169: 		bsTrough.InitExitSnd Soundfx("fx_ballrel",DOFContactors), Soundfx("fx_solenoid",DOFContactors)
 170: 		.Balls=4
 171:  	end with
 173: 	Set bsVLock=New cvpmVLock
 174: 	bsVLock.InitVLock Array(LockTr1,LockTr2,LockTr3),Array(LockKick1,LockKick2,LockKick3),Array(25,26,27)
 175: 	bsVLock.CreateEvents "bsVLock"
 179:      vpmNudge.TiltSwitch = 56
 184: 	Set mMagnet=New cvpmMagnet
 185: 	mMagnet.InitMagnet OrbitMagnet,100
 186: 	mMagnet.Solenoid=13
 187: 	mMagnet.GrabCenter=1
 188: '	mMagnet.CreateEvents "mMagnet"
 194: 	Set mSlotRamp=New cvpmMyMech
 195: 	' In VPX 10.7+ should use "vpmMechFourStepSol" which happens to be the same as setting both StepSol and TwoDirSol
 196: 	' mSlotRamp.MType=vpmMechFourStepSol+vpmMechStopEnd+vpmMechLinear+vpmMechFast
 197: 	mSlotRamp.MType=vpmMechStepSol+vpmMechTwoDirSol+vpmMechStopEnd+vpmMechLinear+vpmMechFast
 198: 	mSlotRamp.Sol1=26
 199: 	mSlotRamp.Length=300'150
 200: 	mSlotRamp.Steps=160
 201: 	mSlotRamp.AddSw 52,159,160
 202: 	mSlotRamp.AddSw 38,159,160
 203: 	mSlotRamp.Callback=GetRef("UpdateSlot")
 204: 	mSlotRamp.Start
```

## General illumination

```text
 283: Set GICallback = GetRef("GIUpdate")
 285: Sub GIUpdate(no, Enabled)
 286: 	If Enabled = 0 Then
 287: 		DOF 201, DOFOff
 288: 	Else
 289: 		DOF 201, DOFOn
 290: 	End if
 291: 	SetLamp 99, Enabled
 292: '	Dim light
 293: '	For each light in GI:light.State = Enabled: Next
 294: End Sub
```

## Roulette optos

```text
 371: Sub RouletteFloor_Timer
 386:     Select Case ( ((aNewPos + 333) MOD 360) \ 45 )
 387: 	Case 0:Controller.Switch(41)=1:Controller.Switch(42)=0:Controller.Switch(43)=0:Controller.Switch(44)=0'13
 388: 	Case 1:Controller.Switch(41)=1:Controller.Switch(42)=0:Controller.Switch(43)=0:Controller.Switch(44)=1'0
 389: 	Case 2:Controller.Switch(41)=0:Controller.Switch(42)=0:Controller.Switch(43)=0:Controller.Switch(44)=1'18
 390: 	Case 3:Controller.Switch(41)=0:Controller.Switch(42)=0:Controller.Switch(43)=1:Controller.Switch(44)=1'26
 391: 	Case 4:Controller.Switch(41)=0:Controller.Switch(42)=0:Controller.Switch(43)=1:Controller.Switch(44)=0'7
 392: 	Case 5:Controller.Switch(41)=0:Controller.Switch(42)=1:Controller.Switch(43)=1:Controller.Switch(44)=0'00
 393: 	Case 6:Controller.Switch(41)=0:Controller.Switch(42)=1:Controller.Switch(43)=0:Controller.Switch(44)=0'11
 394: 	Case 7:Controller.Switch(41)=1:Controller.Switch(42)=1:Controller.Switch(43)=0:Controller.Switch(44)=0'21
 395: 	End Select
```

## Slingshots

```text
 447: Sub sw59_Slingshot
 448: 	vpmTimer.PulseSw 59
 464: Sub sw62_Slingshot
 465: 	vpmTimer.PulseSw 62:PlaySoundAt SoundFX("fx_slingshot", DOFContactors), sw61
 482: Sub sw47_Slingshot
 483: 	vpmTimer.PulseSw 47:PlaySoundAt SoundFX("fx_slingshot", DOFContactors), L130a
 501: Sub sw48_Slingshot
 502: 	vpmTimer.PulseSw 48:PlaySoundAt SoundFX("fx_slingshot", DOFContactors), LockKick3
```

## Solenoids

```text
 527: SolCallback(1) = 	"vpmTimer.PulseSw 15:bsTrough.SolOut"
 528: SolCallback(2) =    "SolRequestAutoPlunger"
 529: SolCallback(3)		= "SolDropReset"
 530: SolCallback(5)		= "SetLamp 105,"  ' Slot Arm
 531: SolCallback(7)      = "SolRouletteMotor"
 532: SolCallback(8)		= "SetLamp 108,"
 533: SolCallback(14)	    = "PlaySoundAt SoundFX(""fx_plastichit"",DOFContactors), sw39:SetLamp 114,"
 534: SolCallback(13)     = "debug.print ""magnet"" '"
 535: 'SolCallBack(17)		= "vpmSolSound ""sling"","
 536: 'SolCallBack(18)		= "vpmSolSound ""sling"","
 537: 'SolCallBack(19)		= "vpmSolSound ""sling"","
 538: 'SolCallBack(20)		= "vpmSolSound ""sling"","
 539: SolCallBack(21) 	= "SetLamp 121,"
 540: SolCallBack(22)		= "SolPopEntry"
 541: SolCallBack(23)		= "SolLockRelease"
 542: SolCallback(24)	= "SolKnocker"
 543: SolCallBack(25)		=  "SolLockDiverter"
 544: SolCallback(26)     = "SetLamp 126,"
 545: SolCallBack(30) 	= "SetLamp 130,"
 546: SolCallBack(31)	    = "SetLamp 131,"
 547: SolCallBack(32)  	= "SetLamp 132,"
 549: SolCallback(sLRFlipper) = "SolRFlipper"
 550: SolCallback(sLLFlipper) = "SolLFlipper"
 573: Sub SolRouletteMotor(Enabled)
 574: 	SetLamp 107,Enabled
 575: 	RouletteFloor.TimerEnabled = Enabled
 576: End Sub
 587: Sub SolSlotArm(Lvl)
 588: 	SlotArm.RotZ = 90- ( 90 * Lvl)
 589: End Sub
 591: Sub SolRampDiverter(Lvl)
 592: 	CenterDiverter.RotZ = 26 * Lvl
 593: 	if Lvl > .5 then
 594: 		RampCenterLeft.Collidable = False
 595: 		RampCenterRight.Collidable = True
 596: 	Else
 597: 		RampCenterLeft.Collidable = True
 598: 		RampCenterRight.Collidable = False
 599: 	End if
 600: End Sub
 602: Sub SolPopEntry(Enabled)
 603: 	SetLamp 122, Enabled
 604: 	PopEntryPost.IsDropped=Enabled
 605: 	if Enabled then
 606: 		PlaySoundAt "fx_solenoid", sw32
 607: 	Else
 608: 		PlaySoundAt "fx_solenoidoff", sw32
 609: 	End if
 610: End Sub
 616: Sub SolLockDiverter(Enabled)
 617: 	if Enabled then
 618: 		PlaySoundAt SoundFX("fx_solenoid",DOFContactors), l33
 619: 	Else
 620: 		PlaySoundAt SoundFX("fx_solenoidoff",DOFContactors), l33
 621: 	End if
 622: 	DiverterWall.IsDropped = not Enabled
 623: End Sub
 625: Sub SolLFlipper(Enabled)
 626:     If Enabled Then
 627:         PlaySound SoundFX("fx_flipperup",DOFContactors), 0, 1, -0.1, 0.25
 628:         LeftFlipper.RotateToEnd
 629:     Else
 630:         PlaySound SoundFX("fx_flipperdown",DOFContactors), 0, 1, -0.1, 0.25
 631:         LeftFlipper.RotateToStart
 632:     End If
 633: End Sub
 635: Sub SolRFlipper(Enabled)
 636:     If Enabled Then
 637:         PlaySound SoundFX("fx_flipperup",DOFContactors), 0, 1, 0.1, 0.25
 638:         RightFlipper.RotateToEnd
 639:    Else
 640:         PlaySound SoundFX("fx_flipperdown",DOFContactors), 0, 1, 0.1, 0.25
 641:         RightFlipper.RotateToStart
 642:     End If
 643: End Sub
 645: Sub SolKnocker(Enabled)
 646: 	If Enabled Then PlaySound SoundFX("Knocker",DOFKnocker)
 647: End Sub
 649: Sub SolDropReset(Enabled)
 650: 	If Enabled Then
 651: 		dtDrop.DropSol_On
 652: 		PlaySoundAt SoundFX("fx_resetdrop",DOFContactors), L15g
 653: 		Controller.Switch(21)=0
 654: 		Controller.Switch(22)=0
 655: 		Controller.Switch(23)=0
 656: 	End If
 657: End Sub
 659: Sub SolLockRelease(Enabled)
 660: 	SetLamp 123, Enabled
 661: 	if Enabled Then
 662: 		PlaySoundAt SoundFX("fx_solenoid",DOFContactors), LockKick1
 663: 		bsVLock.SolExit Enabled
 664: 	Else
 665: 		bsVLock.SolExit False
 666: 	End if
 667: End sub
```

## Switches

```text
 680: Sub sw9_Hit:PlaySoundAtBall SoundFX("fx_target",DOFTargets):vpmTimer.PulseSw 9:End Sub
 682: Sub sw10_Hit:PlaySoundAtBall SoundFX("fx_target",DOFTargets):vpmTimer.PulseSw 10:End Sub
 684: Sub sw16_Hit
 685: 	Controller.Switch(16)=1:
 686:     if AutoQA=false Then Exit Sub
 687: 	vpmtimer.addtimer 100,"Table1_KeyDown(PlungerKey) '"
 688:     vpmtimer.addtimer 1000+RND(400),"Table1_KeyUp(PlungerKey) '"
 689: End Sub
 691: Sub sw16_unHit:Controller.Switch(16)=0:End Sub
 693: Sub sw17_Hit:dtDrop.Hit 1:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 694: Sub sw18_Hit:dtDrop.Hit 2:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 695: Sub sw19_Hit:dtDrop.Hit 3:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 696: Sub sw20_Hit:dtDrop.Hit 4:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 698: Sub sw21_Hit:vpmTimer.PulseSw 21:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 699: Sub sw22_Hit:vpmTimer.PulseSw 22:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 700: Sub sw23_Hit:vpmTimer.PulseSw 23:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 702: Sub Spinner_Spin:vpmTimer.PulseSw 24:PlaySoundAt "fx_spinner", Spinner:End Sub
 704: Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 706: Sub sw29_Hit:vpmTimer.PulseSw 29:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 708: Sub sw30_Hit:vpmTimer.PulseSw 30:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 710: Sub sw31_Hit:vpmTimer.PulseSw 31:PlaySoundAtBall SoundFX("fx_target",DOFTargets):End Sub
 712: Sub sw32_Hit:Controller.Switch(32)=1:End Sub
 713: Sub sw32_unHit:Controller.Switch(32)=0:End Sub
 715: Sub SlotBack_Hit:vpmTimer.PulseSw 33: End Sub				'
 716: Sub SlotBlock_Hit:vpmTimer.PulseSw 34:PlaySoundAtBall "fx_metalhit2": End Sub
 717: Sub SlotLegsP_Hit:PlaySoundAtBall "fx_metalhit2": End Sub
 719: Sub sw35_Hit
 720: 	Controller.Switch(35)=1
 721: 	if ActiveBall.VelZ < -1 then PlaySoundAtBall "fx_balldrop"
 722: End Sub
 724: Sub sw35_unHit:Controller.Switch(35)=0:End Sub
 726: Sub sw36_Hit:vpmTimer.PulseSw 36:End Sub				'36
 727: Sub sw37_Hit:Controller.Switch(37)=1:End Sub				'37 Center Left RampEnter
 728: Sub sw37_unHit:Controller.Switch(37)=0:End Sub
 729: Sub sw39_Hit:Controller.Switch(39)=1:End Sub				'39 Left Orbit Gate
 730: Sub sw39_unHit:Controller.Switch(39)=0:End Sub
 731: Sub sw40_Hit:vpmTimer.pulseSw 40:End Sub				'40 Left Ramp Exit
 732: Sub Bumper1_Hit:vpmTimer.PulseSw 49:PlaySoundAtBumper SoundFX("fx_bumper1", DOFContactors), Bumper1:End Sub
 733: Sub Bumper2_Hit:vpmTimer.PulseSw 50:PlaySoundAtBumper SoundFX("fx_bumper2", DOFContactors), Bumper2:End Sub
 734: Sub Bumper3_Hit:vpmTimer.PulseSw 51:PlaySoundAtBumper SoundFX("fx_bumper3", DOFContactors), Bumper3:End Sub
 735: Sub sw53_Hit:vpmTimer.PulseSw 53:End Sub				'53 Roulette Spin
 737: 'Outlane_Inlane
 738: Sub sw60_Hit: PlaySoundAtBall "fx_sensor": Controller.Switch(60)=1:End Sub
 739: Sub sw60_UnHit: Controller.Switch(60)=0:End Sub
 740: Sub sw61_Hit:	Controller.Switch(61) = 1:	PlaySoundAtBall "fx_sensor":End Sub
 741: Sub sw61_UnHit:	Controller.Switch(61) = 0: End Sub
 742: Sub sw57_Hit:  Controller.Switch(57) = 1: 	PlaySoundAtBall "fx_sensor": End Sub
 743: Sub sw57_UnHit: Controller.Switch(57) = 0: End Sub
 744: Sub sw58_Hit: Controller.Switch(58) = 1: 	PlaySoundAtBall "fx_sensor": End Sub
 745: Sub sw58_UnHit:	Controller.Switch(58) = 0: End Sub
 747: Sub sw45_Hit:	Controller.Switch(45) = 1: PlaySoundAtBall "fx_sensor": End Sub
 748: Sub sw45_UnHit: Controller.Switch(45) = 0: End Sub
 750: Sub sw46_Hit(): debug.print "sw46": vpmTimer.PulseSw 46: PlaySoundAtBall "fx_sensor":End Sub
```

## Lamps

```text
1066: 	'Lamp Assignments
1067: 	dim lightobj
1068: 	For each lightobj in TableLights
1069: 		' Asumptions: Light is named "Lxxy" where x is the lamp number, and y is optionally a,b,c for multiple on the same id
1070: 		dim arr, id, lname
1071: 		lname = mid(lightobj.Name,2)
1072: 		if not IsNumeric(Right(lname, 1)) then lname = Left(lname, len(lname)-1)
1073: 		id = cInt(lname)
1074: 	    if TypeName(FadeLights.Obj(id)) = "NullFadingObject" then
1075: 			arr = array(lightobj)
1076: 		Else
1077: 			arr = FadeLights.Obj(id)
1078: 			ReDim Preserve arr(UBound(arr) + 1)
1079: 			set arr(UBound(arr)) = lightobj
1080: 		end if
1081: 		FadeLights.Obj(id) = arr
1082: 	next
1106: 	FadeLights.Callback(99) = "GIAdjust"
1107: 	FadeLights.Obj(99) = GiArr
1109:     if DesktopMode Then
1110: 		For each lightobj in BGLights
1111: 			lightobj.state = 1
1112: 			Set FadeLights.Obj(lightobj.TimerInterval) = lightobj
1113: 		next
1114: 	end if
1120: 	FadeLights.Callback(105) = "SolSlotArm"
1146: 	'MiniDMD setup
1147: 	For Each led in MiniDMD
1148: 		Set MiniDMDMap(CInt(Mid(led.name, 2))-1, (asc("g") - asc(led.name)))= led
1149: 	next
```

## Lamp and display updates

```text
1157: Sub LampTimer_Timer()
1158:     Dim chgLamp, num, chg, ii
1159: 	chgLamp = Controller.ChangedLamps
1160: 	If Not IsEmpty(chgLamp) Then
1161: 		For ii = 0 To UBound(chgLamp)
1162: 			 SetLamp ChgLamp(ii,0), ChgLamp(ii,1)
1163: 		Next
1164: 	End If
1166: 	Dim ChgLED,jj,stat,obj
1167: 	ChgLED=Controller.ChangedLEDs(&H00000000, &Hffffffff)
1168: 	If Not IsEmpty(ChgLED) Then
1169: 		For ii = 0 To UBound(chgLED)
1170: 			num = chgLED(ii, 0) : chg = chgLED(ii, 1) : stat = chgLED(ii, 2)
1171: 			for jj = 0 to 7
1172: 				If chg And 1 Then
1173: 					if Stat and 1 then
1174: 						MiniDMDMap(num, jj).Material = "DMDOn"
1175: 						MiniDMDMap(num, jj).BlendDisableLighting = 1
1176: 					Else
1177: 						MiniDMDMap(num, jj).Material = "DMDOff"
1178: 						MiniDMDMap(num, jj).BlendDisableLighting = 0
1179: 					end if
1180: 				end if
1181: 				chg = chg\4:stat = stat\4
1182: 			Next
1183: 		Next
1184: 	End If
```
