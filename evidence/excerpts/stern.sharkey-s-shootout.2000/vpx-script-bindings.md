# Sharkey's Shootout — Table Script Controller Bindings

Quoted from the embedded `script.vbs` (SHA-256 `d9be8e8f1c29ebe5cedada2946681ba7851086d49be8f63b029167f31e712a45`) of
"Sharkey's Shootout (Stern 2000) 1.2.vpx" by freneticamnesic. Line numbers count the extracted file's lines; blank lines
are left out.

## Known gaps noted by the author

```text
   1: 'UnderTrough=43 needs to be added <?>
   2: 'UnderTrough switch drops a target when hit - no idea where switch goes
   3: 'Lamp 24=Bottom Up Post (UK)
```

## Solenoid callbacks

```text
 102: 	If KeyCode=LeftMagnaSave Then Controller.Switch(1)=1 'Aux Solenoid 1 left post save
 103: 	If KeyCode=RightMagnaSave Then Controller.Switch(8)=1 'Aux Solenoid 3 right post save
 111: 	If KeyCode=LeftMagnaSave Then Controller.Switch(1)=0
 112: 	If KeyCode=RightMagnaSave Then Controller.Switch(8)=0
 120: SolCallBack(1)      = "SolTrough"
 121: SolCallBack(2)		= "SolAutofire"
 122: SolCallback(3)		= "bsVUK.SolOut"
 123: SolCallback(4)		= "dtSingle.SolHit 1,"
 124: SolCallback(5)		= "dtDrop.SolDropUp"
 125: SolCallback(6)		= "dtSingle.SolDropUp"
 126: 'SolCallback(7)		= "SetFlash 107," '107 108 121 122 123 132
 127: SolCallback(7)      = "Multi107"
 128: SolCallback(8)		= "SolFlasher"
 129: 'SolCallback(9)		= "vpmSolSound ""jet3"","
 130: 'SolCallback(10)		= "vpmSolSound ""jet3"","
 131: 'SolCallback(11)		= "vpmSolSound ""jet3"","
 132: 'SolCallBack(12)	= 'Top Orbit Magnet
 133: 'SolCallBack(13)	= 'Mystery Magnet
 134: SolCallBack(17)		= "vpmSolSound ""sling"","
 135: SolCallBack(18)		= "vpmSolSound ""sling"","
 136: SolCallBack(19) 	= "LoopPost.IsDropped=Not"
 137: 'SolCallBack(20)	= 'Motor Driver Relay Board
 138: 'SolCallBack(21)	= "SetFlash 121,"
 139: SolCallback(21) = "Multi121"
 140: SolCallBack(22)	= "SetLamp 122," 'pf insert
 141: SolCallBack(23)	= "SolFlasherB"
 142: 'SolCallBack(23)	= "sol23flasher"
 143: 'SolCallBack(24)	= 'Optional Coin Meter
 144: SolCallBack(25)		= "dtDrop.SolHit 1,"
 145: SolCallBack(26)		= "dtDrop.SolHit 2,"
 146: SolCallBack(27)		= "dtDrop.SolHit 3,"
 147: SolCallBack(28)		= "dtDrop.SolHit 4,"
 148: SolCallBack(29)		= "dtDrop.SolHit 5,"
 149: SolCallBack(30)		= "dtDrop.SolHit 6,"
 150: SolCallBack(31)		= "dtDrop.SolHit 7,"
 151: SolCallback(32)	= "SolFlasherC" 'pf insert
 152: 'SolCallback(sLRFlipper)="vpmSolFlipper RightFlipper,Nothing,"
 153: 'SolCallback(sLLFlipper)="vpmSolFlipper LeftFlipper,Flipper1,"
 154: SolCallback(sLRFlipper)="SolRFlipper"
 155: SolCallback(sLLFlipper)="SolLFlipper"
 156: SolCallback(33)="LeftPost.IsDropped=Not"
 157: SolCallback(34)="Post.IsDropped=Not"
 158: SolCallback(35)="RightPost.IsDropped=Not"
 162: Sub SolTrough(Enabled)
 163: 	If Enabled Then
 164: 		bsTrough.ExitSol_On
 165: 		vpmTimer.PulseSw 15
 166: 	End If
 167: End Sub
 169: Sub Multi107(Enabled)
 170: 	If Enabled Then
 171: 		SetFlash 107, 1
 172: 		l107a.State = 1
 173: 		l107b.state = 1
 174: 	Else
 175: 		SetFlash 107, 0
 176: 		l107a.State = 0
 177: 		l107b.state = 0
 178: 	End If
 179: End Sub
 181: Sub Multi121(Enabled)
 182: 	If Enabled Then
 183: 		SetFlash 121, 1
 184: 		l121.State = 1
 185: 	Else
 186: 		SetFlash 121, 0
 187: 		l121.State = 0
 188: 	End If
 189: End Sub
 191: Sub SolFlasher(Enabled)
 192: 	If Enabled Then
 193: 		SetLamp 108, 1
 194: 		SetLamp 118, 1
 195: 	Else
 196: 		SetLamp 108, 0
 197: 		SetLamp 118, 0
 198: 	End If
 199: End Sub
 201: Sub SolFlasherB(Enabled)
 202: 	If Enabled Then
 203: 		mball1.state = 1
 204: 		mball2.state = 1
 205: 	Else
 206: 		mball1.state = 0
 207: 		mball2.state = 0
 208: 	End If
 209: End Sub
 211: Sub SolFlasherC(Enabled)
 212: 	If Enabled Then
 213: 		SetLamp 132, 1
 214: 	Else
 215: 		SetLamp 132, 0
 216: 	End If
 217: End Sub
```

## Slingshots and bumpers

```text
 233:  Sub LeftSlingShot_Slingshot
 234: 	Leftsling = True
 235: 	Controller.Switch(26) = 1
 253:  Sub LeftSlingShot_Timer:Me.TimerEnabled = 0:Controller.Switch(26) = 0:End Sub
 255:  Sub RightSlingShot_Slingshot
 256: 	Rightsling = True
 257: 	Controller.Switch(27) = 1
 275:  Sub RightSlingShot_Timer:Me.TimerEnabled = 0:Controller.Switch(27) = 0:End Sub
 290:       Sub Bumper1_Hit:vpmTimer.PulseSw 49:PlaySound "bumper1":bump1 = 1:Me.TimerEnabled = 1:End Sub
 292:       Sub Bumper2_Hit:vpmTimer.PulseSw 49:PlaySound "bumper1":bump2 = 1:Me.TimerEnabled = 1:End Sub
 294:       Sub Bumper3_Hit:vpmTimer.PulseSw 51:PlaySound "bumper1":bump3 = 1:Me.TimerEnabled = 1:End Sub
```

## Setup

```text
 338:     Const IMTime = 0.6
 339:     Set plungerIM = New cvpmImpulseP
 340:     With plungerIM
 341:         .InitImpulseP swPlunger, IMPowerSetting, IMTime
 342:         .Random 0.3
 343:         .InitExitSnd "plunger2", "plunger"
 344:         .CreateEvents "plungerIM"
 345:     End With
 349: 'Dim LStep, Rstep
 351: Sub table1_Init
 352: LeftPost.IsDropped=1
 353: RightPost.IsDropped=1
 355: LoopPost.IsDropped=1
 371: 	vpmNudge.TiltSwitch=56
 372: 	vpmNudge.Sensitivity=5
 373: 	vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)
 377: 	Set Mag=New cvpmMagnet
 378: 	Mag.InitMagnet MyMag,40
 379: 	Mag.CreateEvents "Mag"
 380: 	Mag.GrabCenter=True
 381: 	Mag.Solenoid=13
 383: 	Set OMag=New cvpmMagnet
 384: 	OMag.InitMagnet OrbitMag,25
 385: 	OMag.CreateEvents "OMag"
 386: 	OMag.GrabCenter=False
 387: 	OMag.Solenoid=12
 389:     Set bsTrough = New cvpmBallStack
 390: 	bsTrough.InitSw 0,14,13,12,11,10,0,0
 391: 	bsTrough.InitKick BallRelease,90,3
 392: 	bsTrough.InitEntrySnd "Solenoid", "Solenoid"
 393: 	bsTrough.InitExitSnd "BallRel", "Solenoid"
 394: 	bsTrough.Balls=4
 401:     Set bsVUK = New cvpmBallStack
 402:     With bsVUK
 403:         .InitSw 0, 44, 0, 0, 0, 0, 0, 0
 404:         .InitKick Kicker3, 271, 12
 405:         .KickZ = 0.4
 406:         .InitExitSnd "scoopexit", "scoopexit"
 407: 		.InitAddSnd "scoopenter"
 408:         '.KickForceVar = 2
 409:         .KickAngleVar = 2
 410:         .KickBalls = 1
 411:     End With
 413: 	set dtDrop=new cvpmDropTarget
 414: 	dtDrop.InitDrop Array(B1,B2,B3,B4,B5,B6,B7),Array(17,18,19,20,21,22,23)
 415: 	dtDrop.InitSnd "flapclos","flapopen"
 417: 	set dtSingle=new cvpmDropTarget
 418: 	dtSingle.InitDrop W8,24
 419: 	dtSingle.InitSnd "flapclos","flapopen"
 421: 	set mMystery=new cvpmMech
 422: 	mMystery.MType=vpmMechOneSol+vpmMechCircle+vpmMechLinear
 423: 	mMystery.Sol1=20
 424: 	mMystery.Length=120
 425: 	mMystery.Steps=8
 426: 	mMystery.Callback=GetRef("UpdateMystery")
 427: 	mMystery.Start
 429: 'Plunger1.PullBack
 430: Controller.Switch(9)=1 'playfield glass
 431: Controller.Switch(10)=1 'lockdown
 433: 	If GIOnDuringAttractMode = 1 Then GI_AllOn
 435: End Sub
```

## Mystery Ball positions and switch handlers

```text
 454: Sub UpdateMystery(aNewPos,aSpeed,aLastPos)
 455: Select Case aNewPos
 456: 	Case 0:Controller.Switch(33)=1:Controller.Switch(34)=0:Controller.Switch(35)=0:Controller.Switch(36)=0'Hurry Up
 457: 	Case 1:Controller.Switch(33)=1:Controller.Switch(34)=1:Controller.Switch(35)=0:Controller.Switch(36)=0'Myst Mil's
 458: 	Case 2:Controller.Switch(33)=0:Controller.Switch(34)=1:Controller.Switch(35)=0:Controller.Switch(36)=0'Prize Money
 459: 	Case 3:Controller.Switch(33)=0:Controller.Switch(34)=1:Controller.Switch(35)=1:Controller.Switch(36)=0'Jackpot
 460: 	Case 4:Controller.Switch(33)=0:Controller.Switch(34)=0:Controller.Switch(35)=1:Controller.Switch(36)=0'Mystery
 461: 	Case 5:Controller.Switch(33)=0:Controller.Switch(34)=0:Controller.Switch(35)=1:Controller.Switch(36)=1'Multiball
 462: 	Case 6:Controller.Switch(33)=0:Controller.Switch(34)=0:Controller.Switch(35)=0:Controller.Switch(36)=1'Extra Ball
 463: 	Case 7:Controller.Switch(33)=1:Controller.Switch(34)=0:Controller.Switch(35)=0:Controller.Switch(36)=1'Post Save
 464: End Select
 502: Sub sw43_Hit
 503:     sw43.DestroyBall
 504: 	bsVUK.AddBall Me
 505: End Sub
 519: Sub sw16_Hit:Controller.Switch(16)=1:End Sub				'16
 520: Sub sw16_unHit:Controller.Switch(16)=0:End Sub
 521: Sub B1_Hit:dtDrop.Hit 1:End Sub									'17
 522: Sub B2_Hit:dtDrop.Hit 2:End Sub									'18
 523: Sub B3_Hit:dtDrop.Hit 3:End Sub									'19
 524: Sub B4_Hit:dtDrop.Hit 4:End Sub									'20
 525: Sub B5_Hit:dtDrop.Hit 5:End Sub									'21
 526: Sub B6_Hit:dtDrop.Hit 6:End Sub									'22
 527: Sub B7_Hit:dtDrop.Hit 7:End Sub									'23
 528: Sub W8_Hit:dtSingle.Hit 1:End Sub								'24
 529: Sub W1_Hit:vpmTimer.PulseSw 25:End Sub							'25
 530: Sub W2_Hit:vpmTimer.PulseSw 26:End Sub							'26
 531: Sub W3_Hit:vpmTimer.PulseSw 27:End Sub							'27
 532: Sub W4_Hit:vpmTimer.PulseSw 28:End Sub							'28
 533: Sub W5_Hit:vpmTimer.PulseSw 29:End Sub							'29
 534: Sub W6_Hit:vpmTimer.PulseSw 30:End Sub							'30
 535: Sub LL_Hit:Controller.Switch(31)=1:End Sub						'31
 536: Sub LL_unHit:Controller.Switch(31)=0:End Sub
 537: Sub Trigger2_Hit:Controller.Switch(32)=1:End Sub				'32
 538: Sub Trigger2_unHit:Controller.Switch(32)=0:End Sub
 539: Sub LLoop_Spin:vpmTimer.PulseSw 38:End Sub					'38
 540: Sub Trigger7_Hit:Controller.Switch(39)=1:End Sub				'39
 541: Sub Trigger7_unHit:Controller.Switch(39)=0:End Sub
 542: Sub Trigger3_Hit:Controller.Switch(40)=1:End Sub				'40
 543: Sub Trigger3_unHit:Controller.Switch(40)=0:End Sub
 544: Sub Trigger4_Hit:Controller.Switch(41)=1:End Sub				'41
 545: Sub Trigger4_unHit:Controller.Switch(41)=0:End Sub
 546: Sub Trigger5_Hit:Controller.Switch(42)=1:End Sub				'42
 547: Sub Trigger5_unHit:Controller.Switch(42)=0:End Sub
 548: Sub Trigger8_Hit:Controller.Switch(43)=1:End Sub				'43
 549: Sub Trigger8_unHit:Controller.Switch(43)=0:End Sub
 550: 'Sub Kicker3_Hit:bsVUK.AddBall 0:End Sub							'44 SuperVUK
 551: Sub Trigger1_Hit:Controller.Switch(45)=1:End Sub				'45
 552: Sub Trigger1_unHit:Controller.Switch(45)=0:End Sub
 553: Sub trigLaneA_Hit:Controller.Switch(46)=1:End Sub				'46
 554: Sub trigLaneA_unHit:Controller.Switch(46)=0:End Sub
 555: Sub trigLaneB_Hit:Controller.Switch(47)=1:End Sub				'47
 556: Sub trigLaneB_unHit:Controller.Switch(47)=0:End Sub
 557: Sub TrigLaneC_Hit:Controller.Switch(48)=1:End Sub				'48
 558: Sub TrigLaneC_unHit:Controller.Switch(48)=0:End Sub
 559: 'Sub Bumper1_Hit:vpmTimer.PulseSw 49:Playsound "bumper1":End Sub						'49
 560: 'Sub Bumper2_Hit:vpmTimer.PulseSw 50:Playsound "bumper1":End Sub						'50
 561: 'Sub Bumper3_Hit:vpmTimer.PulseSw 51:Playsound "bumper1":End Sub						'51
 562: Sub CTARGET_Hit:vpmTimer.PulseSw 53:End Sub						'53
 563: 'Sub LeftSlingshot_Slingshot:vpmTimer.PulseSw 59:End Sub			'59
 564: Sub LeftOutlane_Hit:Controller.Switch(57)=1:End Sub				'57
 565: Sub LeftOutlane_unHit:Controller.Switch(57)=0:End Sub
 566: Sub LeftInlane_Hit:Controller.Switch(58)=1:End Sub				'58
 567: Sub LeftInlane_unHit:Controller.Switch(58)=0:End Sub
 568: Sub RightOutlane_Hit:Controller.Switch(60)=1:End Sub			'60
 569: Sub RightOutlane_unHit:Controller.Switch(60)=0:End Sub
 570: Sub RightInlane_Hit:Controller.Switch(61)=1:End Sub				'61
 571: Sub RightInlane_unHit:Controller.Switch(61)=0:End Sub
 572: 'Sub RightSlingshot_Slingshot:vpmTimer.PulseSw 62:End Sub		'62
```

## Lamp calls

```text
 639: 		NFadeLm 1, l1b
 640: 		NFadeL 1, l1a
 641: 		NFadeLm 2, l2b
 642: 		NFadeL 2, l2a
 643: 		NFadeLm 3, l3b
 644: 		NFadeL 3, l3a
 645: 		NFadeLm 4, l4b
 646: 		NFadeL 4, l4a
 647: 		NFadeLm 5, l5b
 648: 		NFadeL 5, l5a
 649: 		NFadeLm 6, l6b
 650: 		NFadeL 6, l6a
 651: 		NFadeL 7, l7
 652: 		NFadeL 8, l8
 653: 		NFadeL 9, l9
 654: 		NFadeL 10, l10
 655: 		NFadeL 11, l11
 667: 		NFadeL 23, l23
 668: '		NFadeL 24, l24
 669: 		NFadeL 25, l25
 711: 		NFadeL 67, l67
 712: '		NFadeL 68, l68
 713: '		NFadeL 69, l69
```

Lines 651 to 711 call `NFadeL n, ln` for lamps 7 to 67 with only 24 commented out.
