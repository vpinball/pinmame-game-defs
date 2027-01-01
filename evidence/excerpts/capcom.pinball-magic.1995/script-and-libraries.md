# Table script and VPinMAME library

`Pinball Magic (Capcom 1995).vpx`, version 2.0.8 by unclewilly and rothbauerw; its script credits DJRobX and randr as well. The script was extracted with vpxtool as `script.vbs` (SHA-256
`a972c985dc3d8c0a231d2d1ac5db2c4e34a2c004c672613134bffbd2c920314e`). Lines are quoted with their numbers, blank lines and trailing blanks dropped.

## ROM, library and start

```vbs
55: Const cGameName = "pmv112"
```

```vbs
80: LoadVPM "01560000", "capcom.VBS", 3.26
```

```vbs
108: 	WandDiv.IsDropped=1:WandDiv1.IsDropped=0
109: 	StageDiverter3.isDropped=1
110: 	Kickback.PullBack
112:     '************  Trough	**************************
113: 	Set eyeBall1 = Slot1.CreateSizedballWithMass (Ballsize/2,Ballmass)
114: 	Set eyeBall2 = Slot2.CreateSizedballWithMass (Ballsize/2,Ballmass)
115: 	Set eyeBall3 = Slot3.CreateSizedballWithMass (Ballsize/2,Ballmass)
116: 	'Slot4.CreateSizedballWithMass Ballsize/2,Ballmass
117: 	Controller.Switch(74) = 1
118: 	Controller.Switch(75) = 1
119: 	Controller.Switch(76) = 1
```

## Solenoid callbacks

```vbs
264: SolCallback(1)="SolTrunk"
265: SolCallback(2)="SolGenie"
266: SolCallback(5)="SolKB"
267: SolCallback(6)="SolTroughOut"
268: SolCallback(7)="SolTroughIn"
269: SolCallBack(8)="vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
271: SolCallback(11)="SolStageDoors"
272: SolCallback(12)="SolStageKicker"
273: SolCallback(13)="SolStageDiverter"
274: SolCallback(14)="SolWandDiverter"
275: SolCallback(17)="SolWand"
276: SolCallback(18)="SolElevator"
277: SolCallback(19)="DropReset"
278: SolCallback(20)="SolMag"
280: SolCallback(26)="SetLamp 176,"
281: SolCallback(27)="SetLamp 177,"
282: SolCallback(28)="SetLamp 178,"
283: SolCallback(29)="SetLamp 179,"
284: SolCallback(30)="SetLamp 180,"
285: SolCallback(31)="SetLamp 181,"
286: SolCallback(32)="SetLamp 182,"
```

```vbs
294: 'SolCallback(sLRFlipper) = "SolRFlipper"
295: 'SolCallback(sLLFlipper) = "SolLFlipper"
```

## Trunk, bottle and wand

```vbs
413: Sub SolTrunk(enabled)
414: 	If enabled Then
415: 		TrunkDoorP.TransY = -100
416: 		TrunkDoor.IsDropped = 1
417: 		TrunkDoor.TimerEnabled = 1
418: 		PlaySoundAt SoundFX("solenoid",DOFContactors), TrunkDoorP
419: 	Else
421: 	End If
422: End Sub
```

```vbs
464: WandPos = 42:WandDir = -1
```

```vbs
469: Sub SolWand(enabled)
470: If Enabled Then
471: 	DOF 101, DOFOn
472: 	WandT.Enabled = 1
473: Else
474: 	WandT.enabled = 0
475: end if
476: End Sub
```

```vbs
478: Sub WandT_Timer
479: 	if wandcount = 0 then
480: 		PlaysoundAt SoundFX("Motor",DOFGear), HandP
481: 	end If
482: 	wandcount = wandcount + 1
483: 	If wandcount = 10 then wandcount = 0
484: 	WandPos = WandPos + (WandDir * 0.1)
485: 	If WandPos > 42 then WandPos = 42:WandDir = -1
486: 	If WandPos < -22 then WandPos = -22:WandDir = 1
487: 	If WandPos >38 then
488: 		Controller.Switch(67)=1
489: 		CriticDiv.IsDropped = 1
490: 		TrunkDiv.IsDropped = 0
491: 	Else
492: 		DOF 101, DOFOff
493: 		Controller.Switch(67)=0
494: 	end If
495: 	If WandPos < -18 then
496: 		Controller.Switch(68)=1
497: 		CriticDiv.IsDropped = 0
498: 		TrunkDiv.IsDropped = 1
499: 	Else
500: 		DOF 101, DOFOff
501: 		Controller.Switch(68)=0
502: 	end If
503: 	If WandPos > -18 and wandPos < 38 Then
504: 		CriticDiv.IsDropped = 0
505: 		TrunkDiv.IsDropped = 0
506: 	end If
507: 	HandP.ObjRotZ = WandPos
508: 	WandP.ObjRotZ = WandPos
509: 	WandR.ObjRotZ = WandPos
510: End Sub
```

```vbs
512: Sub SolMag(enabled)
513: 	If enabled Then
514: 		Ramp19.Collidable = True
515: 	Else
516: 		Ramp19.Collidable = False
517: 	End If
518: End Sub
```

## Diverters, stage and elevator

```vbs
522: Sub SolStageDiverter(enabled)
523: 	If enabled then
524: 		PlaySoundAt SoundFX("solenoid",DOFContactors), Stagein
525: 		StageDiverter.IsDropped = 1
526: 		StageDiverter3.IsDropped = 0
527: 	Else
528: 		PlaySoundAt SoundFX("solenoid",DOFContactors), Stagein
529: 		StageDiverter.IsDropped = 0
530: 		StageDiverter3.IsDropped = 1
531: 	end if
532: End Sub
```

```vbs
534: Sub SolWandDiverter(enabled)
535: 	If enabled then
536: 		PlaySoundAt SoundFX("solenoid",DOFContactors), sw51a
537: 		WandDiv.IsDropped=0:WandDiv1.IsDropped=1
538: 	Else
539: 		PlaySoundAt SoundFX("solenoid",DOFContactors), sw51a
540: 		WandDiv.IsDropped=1:WandDiv1.IsDropped=0
541: 	End If
542: End Sub
```

```vbs
549: Sub Stagein_Hit()
550: 	PlaySoundAt "kicker_enter_center", stagein
551: 	controller.Switch(60) = 1
552: End Sub
```

```vbs
561: Sub Elevator_Hit()
562: 	PlaySoundAt "kicker_enter_center", stagein
563: 	Set MyBall=ActiveBall
564: 	Controller.Switch(57)=1
565: 	ElActive = 1
566: End Sub
```

```vbs
581: Sub solElevator(enabled)
582: 	If Enabled Then
583: 		DOF 102, DOFOn
584: 		EMotor.Enabled = 1
585: 	Else
586: 		DOF 102, DOFOff
587: 		EMotor.Enabled = 0
588: 		If Epos > 250 then
589: 			If ElActive = 1 then
590: 				MyBall.Z=258
591: 				MyBall.X=785
592: 				Elactive = 0
593: 				elevator.kick 90, 5
594: 				controller.Switch(57)=false
595: 				ActivateFlippers
596: 			End If
597: 		End If
598: 	end If
599: end Sub
```

```vbs
601: Sub Emotor_Timer()
602: 	PlaysoundAt SoundFX("Motor",DOFGear), Stagein
603: 	Dim ElDelt
604: 	If Epos > 289.9 then
605: 		ElDelt = 0.5
606: 	Else
607: 		ElDelt = 2.5
608: 	End If
610: 	If EDown = 0 Then
611: 		Epos = Epos + ElDelt
612: 		LBall.Z = EPos
613: 		'LBall.visible = true
614: 		el.z = EPos/2
615: 		If EPos > 299 then
616: 			EDown = 1
617: 			'emotor.enabled = false
618: 		End If
619: 	else
620: 		Epos = Epos - ElDelt
621: 		LBall.Z = EPos
622: 		'LBall.visible = False
623: 		el.z = EPos/2
624: 		If Epos < 116 Then
625: 			EDown = 0
626: 			'emotor.enabled = false
627: 		End If
628: 	end if
629: 	if Epos < 125 then
630: 		Controller.Switch(59) = 0
631: 		Controller.Switch(58) = 1
632: 	elseif EPos > 298 then
633: 		Controller.Switch(59) = 1
634: 		Controller.Switch(58) = 0
635: 	else
636: 		Controller.Switch(59) = 1
637: 		Controller.Switch(58) = 1
638: 	end if
639: End Sub
```

## Slingshots and bumper

```vbs
764: Sub RightSlingShot_Slingshot
765: 	vpmTimer.PulseSw 22
```

```vbs
783: Sub RightSlingShot1_Slingshot
784: 	vpmTimer.PulseSw 46
```

```vbs
802: Sub LeftSlingShot_Slingshot
803: 	vpmTimer.PulseSw 19
```

```vbs
835: Sub Bumper1b_Hit()
836: 	vpmTimer.PulseSw 69
```

## Stage sign and flashers

The objects of the stage sign are named one way and bound another; the red dome L179P is lit by solenoid 28.

```vbs
1321: 	BlendObjm 115, l114p
1322:     NFadeObjm 115, L114P, "TopFlasherWhiteA", "TopFlasherWhite"
1323: 	Flash 	115, L114
1324: 	BlendObjm 117, l115p
1325: 	NFadeObjm 117, L115P, "bulbcover1_blueOn", "bulbcover1_blue"
1326: 	Flash 	117, L115f
1327: 	BlendObjm 116, l116p
1328: 	NFadeObjm 116, L116P, "bulbcover1_yellowOn", "bulbcover1_yellow"
1329: 	Flash 	116, L116f
1330: 	BlendObjm 114, l117p
1331: 	NFadeObjm 114, L117P, "bulbcover1_redOn", "bulbcover1_red"
1332: 	Flash 	114, L117f
1333: 	FadeObj 118, HandP, "hanwithringOn", "hanwithringA", "hanwithringB", "hanwithring"
1334: 	NFadeLm 176, L176
1335: 	Flash 	176, L176f
1336: 	NFadeLm 177, L13
1337: 	Flash 	177, L177f
1338: 	Blend2Objm 178, l178p
1339: 	NFadeMatm 178, L178p, "flasheron", "flasheroff"
1340: 	NFadeObjm 178, L178P, "dome_green_on", "dome_green_off"
1341: 	NFadeLm 178, L178L
1342: 	Flashm 	178, L178f2
1343: 	Blend2Objm 178, l179p
1344: 	NFadeMatm 178, L179p, "flasheron", "flasheroff"
1345: 	NFadeObjm 178, L179P, "dome_red_on", "dome_red_off"
1346: 	NFadeLm 178, L179L
1347: 	Flash 	178, L179f
1348: 	NFadeLm 179, L179s2
1349: 	NFadeL 179, L179s1
1351: 	NFadeL 180, l180a
1353:     NFadeLm 181, l181
1354:     NFadeLm 181, F181a
1355: 	Blend2Objm 181, F181
1356:     FadeObj 181, F181, "FlasherTestOn", "FlasherTestA", "FlasherTestB", "FlasherTest"
1357: 	NFadeLm 182, L182
1358: 	Flash 	182, L182fa
```

## `Capcom.vbs` (SHA-256 `03323ded224c5e67b0f7703978529889339e1fd7f73ebdd15002a4a6b794a95e`)

```vbs
20: Const swCoin1       = 01
21: Const swCoin2       = 02
22: Const swCoin3       = 03
23: Const swCoin4       = 04
24: Const swDiagnostic  = 08
25: Const swStartButton = 07
26: Const swTilt        = 10
27: Const swSlamTilt    = 09
28: Const swBuyIn       = 11
30: Const swLRFlip      = 82
31: Const swLLFlip      = 84
32: Const swURFlip      = 81
33: Const swULFlip      = 83
35: Const GameOnSolenoid = 51
65: 				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
68: 					If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = True
71: 				.Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True
74: 					If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = True
76: 			Case StagedLeftFlipperKey vpmFlips.FlipUL True : If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = True
77: 			Case StagedRightFlipperKey vpmFlips.FlipUR True : If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = True
82: 			Case StartGameKey    .Switch(swStartButton) = True
83: 			Case keySelfTest     .Switch(swDiagnostic)  = NOT .Switch(swDiagnostic)
84: 			Case keySlamDoorHit  .Switch(swSlamTilt)    = True
97: 				.Switch(swLLFlip) = False : vpmKeyUp = False : vpmFlips.FlipL False
100: 					If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = False
103: 				.Switch(swLRFlip) = False : vpmKeyUp = False : vpmFlips.FlipR False
106: 					If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = False
108: 			Case StagedLeftFlipperKey vpmFlips.FlipUL False : If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = False
109: 			Case StagedRightFlipperKey vpmFlips.FlipUR False : If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = False
110: 			Case StartGameKey    .Switch(swStartButton) = False
111: 			Case keySlamDoorHit  .Switch(swSlamTilt)    = False
```
