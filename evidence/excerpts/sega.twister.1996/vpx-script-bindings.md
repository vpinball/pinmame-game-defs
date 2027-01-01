# Twister — Controller Bindings of the Table Script

Quoted from the embedded script of Twister (1996).vpx (SHA-256 `cb20ff753b5eedfd27890eb66c00573600d321a6cd7287d1c368aa9a79c5d55f`). Line numbers are the file's own; blank lines are left out.

## Library and game

```text
  22: Const cGameName="twst_405",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
  25: LoadVPM "01120100", "SEGA.VBS", 3.02
```

## Solenoids

```text
  68: SolCallBack(1) = "bsTrough2.SolOut"
  69: SolCallback(2) = "Auto_Plunger"
  70: SolCallback(3) = "DropTarget.SolDropUp"
  71: SolCallback(4) = "DropTarget.SolHit 1,"
  72: SolCallback(5) = "SolFan"'Fan Motor Relay
  73: SolCallback(6) = "SolSpinWheelsMotor"
  74: SolCallback(8) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
  75: SolCallBack(14)= "bsLock.SolOut"
  76: SolCallBack(17)= "bsTrough.SolOut"
  77: SolCallBack(22)= "SetLamp 122,"
  78: SolCallBack(23)= "SetLamp 123,"
  79: SolCallBack(25)= "SetLamp 125," 'F1
  80: SolCallBack(26)= "SetLamp 126," 'F2
  81: SolCallBack(27)= "SetLamp 127," 'F3
  82: SolCallBack(28)= "SetLamp 128," 'F4
  83: SolCallBack(29)= "SetLamp 129," 'F5
  84: SolCallBack(30)= "SetLamp 130," 'F6
  85: SolCallBack(31)= "SetLamp 131," 'F7
  86: SolCallBack(32)= "SetLamp 132," 'F8
  87: SolCallback(33)= "MagnetDiverter.MagnetOn="
  88: SolCallback(34)= "MagnaDisc.MagnetOn="
  91: SolCallback(sLRFlipper) = "SolRFlipper"
  92: SolCallback(sLLFlipper) = "SolLFlipper"
```

## Auto launch, fan and general illumination

```text
 115:     If Enabled Then
 116:         PlungerIM.AutoFire
 117:     End If
 118: End Sub
 120: Sub SolFan(Enabled)
 121: If enabled Then
 122: 		playsound SoundFX("Topper_Fan",DOFContactors)
 123: 	Else
 124: 		stopsound "Topper_Fan"
 125: 	end If
 126: End Sub
 128: set GICallback = GetRef("UpdateGI")
 129: Sub UpdateGI(no, Enabled)
 130: 	'	SetLamp 134, Enabled	'Backwall bulbs
 131: 	If Enabled Then
 132: 		dim xx
 133: 		For each xx in GI:xx.State = 1:	Next
 134:         PlaySound "fx_relay"
 135: 		DOF 101, DOFOn
 136: 	Else For each xx in GI:xx.State = 0: Next
 137:         PlaySound "fx_relay"
 138: 		DOF 101, DOFOff
 139: 	End If
 140: End Sub
```

## Tilt, trough, lock, drop target and magnets

```text
 212: 	PinMAMETimer.Enabled  = True
 213: 	vpmNudge.TiltSwitch=56
 214: 	vpmNudge.Sensitivity=2
 215: 	vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)
 217:     Set bsTrough=New cvpmBallStack
 218: 		bsTrough.InitSw 0,14,13,12,11,10,0,0
 219: 		bsTrough.InitKick BallRelease,100,3
 220: 		bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
 221: 		bsTrough.Balls=5
 223:     Set bsTrough2=New cvpmBallStack
 224: 		bsTrough2.InitSaucer BallRelease2,15,100,5
 226:     Set bsLock=New cvpmBallStack
 227: 		bsLock.InitSw 0,45,41,42,43,44,0,0
 228: 		bsLock.InitKick Kicker2,110,3
 229: 		bsLock.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
 231: 	set DropTarget=new cvpmDropTarget
 232: 		DropTarget.initdrop sw9,9
 233: 		DropTarget.InitSnd SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)
 235: 	Set TSPINA = New cvpmTurntable
 236: 		TSPINA.InitTurntable LeftSpinTrigger, 100
 237: 		TSPINA.SpinDown = 10
 238: 		TSPINA.CreateEvents "TSPINA"
 240: 	Set TSPINB = New cvpmTurntable
 241: 		TSPINB.InitTurntable MidSpinTrigger, 100
 242: 		TSPINB.SpinDown = 10
 243: 		TSPINB.CreateEvents "TSPINB"
 245: 	Set magnetdisco = New cvpmMagnet
 246: 		magnetdisco.InitMagnet iman, 2
 247: 		magnetdisco.Strength = 2
 248: 		magnetdisco.GrabCenter = False
 249: 		magnetdisco.MagnetOn = False
 250: 		magnetdisco.CreateEvents "magnetdisco"
 252: 	Set MagnaDisc=new cvpmMagnet
 253: 		MagnaDisc.initMagnet TrMagMag,18
 254: 		MagnaDisc.grabcenter=true
 256: 	Set MagnetDiverter=new cvpmMagnet
 257: 		MagnetDiverter.initMagnet TrMagDiv,20
```

## Plunger lane, drain and lock entrance

```text
 276: 	Dim plungerIM
 277:     Const IMPowerSetting = 42 'Plunger Power
 278:     Const IMTime = 0.6        ' Time in seconds for Full Plunge
 279:     Set plungerIM = New cvpmImpulseP
 280:     With plungerIM
 281:         .InitImpulseP swplunger, IMPowerSetting, IMTime
 282:         .Random 0.3
 283:         .switch 16
 284:         .InitExitSnd  SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
 285:         .CreateEvents "plungerIM"
 286:     End With
 288: '**********************************************************************************************************
 290:  ' Drain hole and kickers
 291: Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
 292: Sub BallRelease2_Hit:bsTrough2.AddBall 0 : playsound "popper_ball": End Sub
 293: Sub Lock1_Hit:bsLock.AddBall Me : playsound "popper_ball": End Sub
 295: 'Drop Targets
 296:  Sub Sw9_Dropped:DropTarget.Hit 1 :End Sub
```

## Lanes, spinners and ramp

```text
 299: Sub sw16_Hit: : playsound"rollover" : End Sub
 300: 'Sub sw16_UnHit:Controller.Switch(16) = 0:End Sub
 301: Sub sw17_Hit:Controller.Switch(17) = 1 : playsound"rollover" : End Sub
 302: Sub sw17_UnHit:Controller.Switch(17) = 0:End Sub
 303: Sub sw18_Hit:Controller.Switch(18) = 1 : playsound"rollover" : End Sub
 304: Sub sw18_UnHit:Controller.Switch(18) = 0:End Sub
 305: Sub sw19_Hit:Controller.Switch(19) = 1 : playsound"rollover" : End Sub
 306: Sub sw19_UnHit:Controller.Switch(19) = 0:End Sub
 307: Sub sw21_Hit:Controller.Switch(21) = 1 : playsound"rollover" : End Sub
 308: Sub sw21_UnHit:Controller.Switch(21) = 0:End Sub
 309: Sub sw23_Hit:Controller.Switch(23) = 1 : playsound"rollover" : End Sub
 310: Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub
 311: Sub sw57_Hit:Controller.Switch(57) = 1 : playsound"rollover" : End Sub
 312: Sub sw57_UnHit:Controller.Switch(57) = 0:End Sub
 313: Sub sw58_Hit:Controller.Switch(58) = 1 : playsound"rollover" : End Sub
 314: Sub sw58_UnHit:Controller.Switch(58) = 0:End Sub
 315: Sub sw61_Hit:Controller.Switch(61) = 1 : playsound"rollover" : End Sub
 316: Sub sw61_UnHit:Controller.Switch(61) = 0:End Sub
 317: Sub sw62_Hit:Controller.Switch(62) = 1 : playsound"rollover" : End Sub
 318: Sub sw62_UnHit:Controller.Switch(62) = 0:End Sub
 320: 'Spinners
 321: Sub sw20_Spin:vpmTimer.PulseSw 20 : playsound"fx_spinner" : End Sub
 322: Sub sw22_Spin:vpmTimer.PulseSw 22 : playsound"fx_spinner" : End Sub
 324: 'Ramp Triggers sound by collection
 325: Sub sw24_Hit:vpmTimer.PulseSw 24:End Sub
 326: Sub sw40_Hit:vpmTimer.PulseSw 40:End Sub
```

## Targets

```text
 329: Sub sw26_Hit:vpmTimer.PulseSw 26:End Sub
 330: Sub sw27_Hit:vpmTimer.PulseSw 27:End Sub
 331: Sub sw30_Hit:vpmTimer.PulseSw 30:End Sub
 332: Sub sw31_Hit:vpmTimer.PulseSw 31:End Sub
 334: 'Mini Targets
 335: Sub sw28_Hit:vpmTimer.PulseSw 28:End Sub
 336: Sub sw29_Hit:vpmTimer.PulseSw 29:End Sub
 350: Sub sw33_Hit:vpmTimer.PulseSw 33:psw33a.RotX = -7:Me.TimerEnabled = 1:End Sub
 352: Sub sw34_Hit:vpmTimer.PulseSw 34:psw34a.RotX = -7:Me.TimerEnabled = 1:End Sub
 354: Sub sw35_Hit:vpmTimer.PulseSw 35:psw35a.RotX = -7:Me.TimerEnabled = 1:End Sub
 357: Sub sw36_Hit:vpmTimer.PulseSw 36:psw36a.RotX = -1:Me.TimerEnabled = 1:End Sub
 362: Sub sw37_Hit:vpmTimer.PulseSw 37:psw37a.RotX = -10:Me.TimerEnabled = 1:End Sub
 364: Sub sw38_Hit:vpmTimer.PulseSw 38:psw38a.RotX = -7:Me.TimerEnabled = 1:End Sub
 366: Sub sw39_Hit:vpmTimer.PulseSw 39:psw39a.RotX = -7:Me.TimerEnabled = 1:End Sub
```

## Bumpers and slingshots

```text
 376: Sub Bumper1_Hit : vpmTimer.PulseSw(49) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
 377: Sub Bumper2_Hit : vpmTimer.PulseSw(50) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
 378: Sub Bumper3_Hit : vpmTimer.PulseSw(51) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
 759: Sub RightSlingShot_Slingshot
 760: 	vpmTimer.PulseSw 60
 777: Sub LeftSlingShot_Slingshot
 778: 	vpmTimer.PulseSw 59
```

## Disc motor

```text
 383: Sub SolSpinWheelsMotor(enabled)
 384: 	If enabled Then
 385: 		if magnetdiscoprendido=0 Then
 386: 			timermagnet.interval = 800
 387: 			timermagnet.Enabled = True
 388: 			EnableMagnet
 389: 		end If
 390: 		TSPINB.MotorOn = True
 391: 		TSPINA.MotorOn = True
 392: 		TSPINB.Speed = 50
 393: 		TSPINA.Speed = -50
 394: 		SpinnerStep = 10
 395: 		SpinnerMotorOff = False
 396: 		SpinnerTimer.Interval = 10
 397: 		SpinnerTimer.enabled = True
 398: 	Else
 399: 		SpinnerMotorOff = True
 400: 	end If
 401: End Sub
 403: Sub SpinnerTimer_Timer()
 404: 	If Not(SpinnerMotorOff) Then
 405: 		spina.ObjRotZ  = ss
 406: 		spinb.ObjRotZ  = ss
 407: 		ss = ss + SpinnerStep
 408: 	Else
 409: 		if SpinnerStep < 0 Then
 410: 				DisableMagnet
 411: 			SpinnerTimer.enabled = False
 412: 			TSPINA.MotorOn = False
 413: 			TSPINA.speed = 0
 414: 			TSPINB.MotorOn = False
 415: 			TSPINB.Speed = 0
 416: 		Else
 417: 		'slow the rate of spin by decreasing rotation step
 418: 			SpinnerStep = SpinnerStep - 0.05
 419: 			spina.ObjRotZ  = ss
 420: 			spinb.ObjRotZ  = ss
 421: 			ss = ss + SpinnerStep
 422: 		End If
 423: 	End If
 424: End Sub
```

## Disc magnet and diverter magnet

```text
 448: Sub TrMagMag_Hit
 449: 	Controller.Switch(25)=1
 450: 	MagnaDisc.AddBall ActiveBall
 451: 	MagnaDisc.AttractBall ActiveBall
 452: End Sub
 454: Sub TrMagMag_unHit
 455: 	'PlaySound "fx_caebola"
 456: 	Controller.Switch(25)=0
 457: 	MagnaDisc.RemoveBall ActiveBall
 458: End Sub
 461: 'Pose la balle au dessus du centre du disque, technique de Destruk
 462: Dim MyBall
 463: sub RampHelper_hit
 464: 	PlaySound "ballhit"
 465: 	Set MyBall=ActiveBall
 466: 	MyBall.X=393
 467: 	MyBall.Y=1000
 468: 	MyBall.Z=25
 469: 	MyBall.VelY=1
 470: 	MyBall.VelX=1
 471: 	UpdateGi 1,1
 472: end sub
 474: 'MAGNET : DIVERTER (AT THE TOP OF THE PF)
 475: Sub TrMagDiv_Hit
 476: 	Controller.Switch(32)=1
 477: 	MagnetDiverter.AddBall ActiveBall
 478: 	MagnetDiverter.AttractBall ActiveBall
 479: End Sub
 481: Sub TrMagDiv_unHit
 482: 	Controller.Switch(32)=0
 483: 	MagnetDiverter.RemoveBall ActiveBall
 484: End Sub
```

## Lamps and flash lamps

```text
 519:     Dim chgLamp, num, chg, ii
 520:     chgLamp = Controller.ChangedLamps
 521:     If Not IsEmpty(chgLamp) Then
 522:         For ii = 0 To UBound(chgLamp)
 523:             LampState(chgLamp(ii, 0) ) = chgLamp(ii, 1)       'keep the real state in an array
 524:             FadingLevel(chgLamp(ii, 0) ) = chgLamp(ii, 1) + 4 'actual fading step
 526:         Next
 532:     NFadeL 1, l1
 533:     NFadeL 2, l2
 534:     NFadeL 3, l3
 535:     NFadeL 4, l4
 536:     NFadeL 5, l5
 537:     NFadeL 6, l6
 538:     NFadeL 9, l9
 539:     Flash 17, l17b 'Dorthy LED
 540:     Flash 18, l18b 'Dorthy LED
 541:     Flash 19, l19b 'Dorthy LED
 542:     Flash 20, l20b 'Dorthy LED
 543:     Flash 21, l21b 'Dorthy LED
 544: 	NFadeL 22, l22
 545: 	NFadeL 23, l23
 546: 	NFadeL 24, l24
 547: 	NFadeL 25, l25
 548: 	NFadeL 26, l26
 549: 	NFadeL 27, l27
 550: 	NFadeL 28, l28
 551: 	NFadeL 29, l29
 552:     NFadeL 30, l30
 553:     NFadeL 31, l31
 554: 	NFadeL 32, l32
 555: 	NFadeL 33, l33
 556: 	NFadeL 34, l34
 557: 	NFadeL 35, l35
 558: 	NFadeL 36, l36
 559: 	NFadeL 37, l37
 560: 	NFadeL 38, l38
 561: 	NFadeL 39, l39
 562:     NFadeL 40, l40
 563:     NFadeL 41, l41
 564: 	NFadeL 42, l42
 565: 	NFadeL 43, l43
 566: 	NFadeL 44, l44
 567: 	NFadeL 45, l45
 568: 	NFadeL 46, l46
 569: 	NFadeL 47, l47
 570: 	NFadeL 48, l48
 571: 	NFadeL 49, l49
 572: 	NFadeL 50, L50
 573: 	NFadeL 51, L51
 574: 	NFadeLm 57, l57a
 575: 	NFadeL 57, l57 'Bumper
 576: 	NFadeLm 58, l58a
 577: 	NFadeL 58, l58 'Bumper
 578: 	NFadeLm 59, l59a
 579: 	NFadeL 59, l59 'Bumper
 580: 	NFadeL 60, L60
 581:     NFadeL 61, l61
 582: 	NFadeL 62, l62
 583: 	NFadeL 63, l63
 584: 	NFadeL 64, l64
 585: 	NFadeL 65, l65
 586: 	NFadeL 66, l66
 587: 	NFadeL 67, l67
 588: 	NFadeL 68, l68
 589: 	NFadeL 69, l69
 590:     NFadeL 70, l70
 591:     NFadeL 71, l71
 592: 	NFadeL 72, l72
 595: 'Solenoid Controlled Lights
 597: NFadeLm 122, S122a 'Dome
 598: NFadeL 122, S122b 'Dome
 600: NFadeLm 123, S123a 'Dome
 601: NFadeL 123, S123a1
 603: NFadeLm 125, S125a
 604: NFadeLm 125, F125b1
 605: NFadeLm 125, F125b2
 606: NFadeL 125, S125b
 608: NFadeLm 126, S126a 'Dome
 609: NFadeL 126, S126b
 611: NFadeLm 127, S127a
 612: NFadeL 127, S127b
 614: NFadeLm 128, S128a
 615: NFadeLm 128, S128b
 616: NFadeLm 128, S128a1
 617: NFadeLm 128, S128b1
 618: NFadeLm 128, S128c1
 619: NFadeL 128, S128c
 621: NFadeLm 129, S129 'Dome
 622: NFadeLm 129, S129b 'Dome
 623: NFadeL 129, S129a
 626: 'Flashm 130, Flasher130
 627: NFadeLm 130, S130a 'Dome
 628: NFadeLm 130, S130a1
 629: NFadeL 130, S130b
 633: NFadeLm 131, S131a 'Dome
 634: NFadeL 131, S131a1 'Dome
 636: NFadeLm 132, S132a 'Dome
 637: NFadeL 132, S132a1 'Dome
```
