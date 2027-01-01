# The Lost World: Jurassic Park — Controller Bindings of the Table Script

Quoted from the embedded script of The Lost World Jurassic Park (Sega 1997) Bigus MOD 2.0.vpx (SHA-256 `d3e840a45f2ea18e050dbf69a06b8f82d724bd58d968859fc6506659b40d64b3`). Line
numbers are the file's own; blank lines are left out.

## Library, game and nudge

```text
  25: LoadVPM "01550000", "SEGA.vbs", 3.26
  26: Const UseSolenoids = True
  27: Const UseLamps     = False
  99: 		Controller.GameName = "jplstw22"
 108: 	Controller.HandleMechanics = 0
 109: 	Controller.DIP(0) = &H00 ' Set dipswitch to USA
 116: 	vpmNudge.TiltSwitch = 56
```

## Solenoids

```text
  37: SolCallback(1)="bsTrough.SolOut"
  38: SolCallback(2)="bsLaunch.SolOut"
  39: 'SolCallback(3)="dtDrop.solDropUp"
  40: SolCallback(4)="bsScoop.SolOut"
  41: 'SolCallback(5)=magnet
  42: 'SolCallback(6)=shaker motor
  43: SolCallBack(7) ="solSmagnet" 'snagger up magnet
  44: 'SolCallback(9)="vpmSolSound playsound(""Bumper""),"
  45: 'SolCallback(10)="vpmSolSound playsound(""Bumper""),"
  46: 'SolCallback(11)="vpmSolSound playsound(""Bumper""),"
  47: 'SolCallback(12)="vpmSolSound playsound(""Slingshot""),"
  48: 'SolCallback(13)="vpmSolSound playsound(""Slingshot""),"
  49: SolCallback(14)= "SolPFMagnet"
  50: SolCallback(sLLFlipper)="SolFlipper LeftFlipper,Nothing,"
  51: SolCallback(sLRFlipper)="SolFlipper RightFlipper,Nothing,"
  52: 'SolCallBack(17)="SetLamp 117,"		'Flash: In Egg
  53: SolCallBack(17)="EggFlash"		'Flash: In Egg
  54: SolCallback(18)="Solsnagger"
  55: SolCallback(19)="Solsnaggerrelay"
  56: SolCallBack(20) ="DTdrop.SolHit 1,"
  57: 'SolCallback(21)="SetLamp 121,"
  58: SolCallback(21)="SolEggout"
  59: SolCallBack(22)="SetLamp 122,"		'"L" Ramp
  60: SolCallBack(23)="SetLamp 123," 	'POPs
  61: SolCallBack(25)="SetLamp 101," 	'San Diego
  62: SolCallBack(26)="SetLamp 102," 	'LWR RT
  63: SolCallBack(27)="SetLamp 103," 	'MID RT
  64: SolCallBack(28)="SetLamp 104," 	'TOP RT
  65: SolCallBack(29)="SetLamp 105," 	'TOP LT
  66: SolCallBack(30)="SetLamp 106," 	'MID LT
  67: SolCallBack(31)="SetLamp 107," 	'LWR RT
  68: SolCallBack(32)="SetLamp 108," 	'"
  70: ' Flipper Subs
  71:   SolCallback(sLRFlipper) = "SolRFlipper"
  72:   SolCallback(sLLFlipper) = "SolLFlipper"
```

## Trough, launch, scoop, drop target, Snagger and magnets

```text
 122: Set bsTrough = new cvpmBallStack
 123: 	bsTrough.InitSw 0,15,14,13,12,0,0,0
 124: 	bsTrough.InitKick BallRelease,40,6
 125: 	bsTrough.Balls = 4
 126: 	bsTrough.InitExitSnd playsound("Ballrel"),playsound("Solenoid")
 128: Set bsLaunch=New cvpmBallStack
 129: 	bsLaunch.InitSaucer Launch,16,0,33
 130: 	bsLaunch.InitExitSnd playsound("solenoid"),playsound("Solon")
 132: Set bsScoop = new cvpmBallStack
 133: 	bsScoop.InitSw 0,46,0,0,0,0,0,0
 134: 	bsScoop.InitKick Scoop, 200,15
 135: 	bsScoop.InitExitSnd playsound("scoopexit"),playsound("Solenoid")
 137: Set DTdrop=New cvpmDropTarget: With DTdrop
 138: 	DTdrop.InitDrop DTsw29, 29
 139: '	DTdrop.CreateEvents "DTdrop"
 140: End With
 141: 	Solcallback(3)="DTdrop.SolDropUp"
 143: Set Snagger=New cvpmMech
 144: 	Snagger.Sol1=18
 145: 	Snagger.Sol2=19
 146: 	Snagger.Length=420
 147: 	Snagger.MType= vpmMechOneSol+vpmMechReverse+vpmMechLinear
 148: 	Snagger.Steps=150
 149: 	Snagger.AddSw 35,0,0
 150: 	Snagger.AddSw 36,149,149
 151: 	Snagger.Callback=GetRef("UpdateSnagger")
 152: 	Snagger.Start
 155: Set mPFMagnet=New cvpmMagnet
 156: With mPFMagnet
 157: 	mPFMagnet.InitMagnet PFMagnet,20
 158: 	'mPFMagnet.Solenoid=14
 159: 	mPFMagnet.GrabCenter=true
 160: 	mPFMagnet.CreateEvents "mPFMagnet"
 161: End With
 163: Set mOrbitMagnet=New cvpmMagnet
 164: 	mOrbitMagnet.InitMagnet OrbitMagnet,70
 165: 	mOrbitMagnet.Solenoid=5
 166: 	mOrbitMagnet.GrabCenter=True
 167: 	mOrbitMagnet.CreateEvents "mOrbitMagnet"
```

## Launch button

```text
 175: Sub Table1_KeyDown(ByVal KeyCode)
 176:  	If vpmKeyDown(KeyCode) Then Exit Sub
 177: 	If KeyCode=PlungerKey Then Controller.Switch(53)=1
 178: End Sub
 180: Sub Table1_KeyUp(ByVal KeyCode)
 181: 	If vpmKeyUp(KeyCode) Then Exit Sub
 182: 	If KeyCode=PlungerKey Then Controller.Switch(53)=0
 183: End Sub
```

## Drain, launch, scoop, egg flash and magnets

```text
 192: Sub Drain_Hit:bsTrough.AddBall Me: playsound "drain":Me.TimerInterval=100:Me.TimerEnabled=True:End Sub
 193: Sub launch_Hit:bsLaunch.AddBall 0:launchlight.state = 2:End Sub
 194: Sub launch_unHit:launchlight.state = 0:End Sub
 195: Sub scoop_Hit: bsScoop.AddBall me End Sub
 197: Sub EggFlash(Enabled)
 198: 	If Enabled Then
 199: SetLamp 118, 1
 200: SetLamp 119, 1
 201: 		Else
 202: SetLamp 118, 0
 203: SetLamp 119, 0
 204: 	End If
 205: End Sub
 207: Sub SolPFMagnet(enabled)
 208:     If enabled Then
 209: 	mPFMagnet.MagnetOn = 1
 210: 	Else
 211: 	mPFMagnet.MagnetOn = 0
 212: End If
 213: End Sub
 215: Sub MagnetKicker_Hit: Me.destroyBall: vpmTimer.AddTimer 4000,"bsScoop.AddBall": End Sub
 216: Sub solSmagnet(Enabled)
 217: 	If Enabled Then
 218:     MagnetKicker.Enabled = 1
 219: 	PlaySound "fx_collide"
 220:     Else
 221:     MagnetKicker.Enabled = 0
 222:  End if
 223: End Sub
 225: Sub solsnagger(enabled)
 226: 	If enabled then
 227: 		snagger1=True
 228: Light024.state = 2
 229: 	Else
 230:  snagger1=False
 231: Light024.state = 0
 232: 	End if
 233: End Sub
 235: Sub solsnaggerrelay(enabled)
 236: 	If enabled then
 237: 		snagger2R = True
 238: 	Else snagger2R=False
 239: 	End if
 240: End Sub
```

## Movement of the Snagger's arm

```text
 246: Sub snagger1t_Timer()
 247: 	If snagger1 = True and snagger2R = False and arm.RotX >= 0 Then
 248: 		arm.rotX = arm.rotX - .5
 249: 	End if
 251: 	If arm.rotX <= 0 Then
 252: 		snagger2 = True
 253: 	End if
 255: 	If snagger1 = True and snagger2R = True and clawdown.rotX >= 0 Then
 256: 		arm.rotX = arm.rotX + .7
 257: 	End if
 259: 	If snagger1 = False and snagger2 = False and snagger2R = False and arm.rotX =< 0 Then
 260: 		arm.rotX = arm.rotX + .7
 261: 	End if
 263: End Sub
 265: Sub snagger2t_Timer()
 266: 	If snagger2 = True and snagger2R = False and clawdown.rotX >= -90 Then
 267: 		clawdown.rotX = clawdown.rotX - .5
 268: 	End if
 270: 	If snagger2 = True and snagger2R = True and clawdown.rotX <= 0 Then
 271: 		clawdown.rotX = clawdown.rotX + .5
 272: 	End if
 274: 	If snagger2 = True and snagger2R = True and clawdown.rotX >= 0 and arm.rotX <= 0 Then
 275: 		arm.rotX = arm.rotX + .7
 276: 	End if
 278: 	If clawdown.rotX = 0 Then
 279: 		snagger2 = False
 280: 	End if
 282: End Sub
```

## Egg

```text
 292: Sub SolEggout(Enabled)
 293: 	If Enabled Then
 294: 		EggRot = True
 295: 	Else
 296: 		EggRot = False
 297: 	End if
 298: End Sub
 300: Dim EggRot:EggRot = False
 301: Sub vpmFastTimer_Timer()
 302: 	If EggRot = True and Pegg.RotX >= 40 then
 303: 		Pegg.RotX = Pegg.RotX - 3
 304: 		BabyTREX.Y = BabyTREX.Y + 1
 305: 	End If
 306: 	If EggRot = False and Pegg.RotX <= 90 then
 307: 		Pegg.RotX = Pegg.RotX + 3
 308: 	BabyTREX.Y = BabyTREX.Y - 1
 309: 	End If
 310: 	'If Pegg.RotX= 0 then EggRot = False
 311: End Sub
```

## Slingshots and bumpers

```text
 333:  Sub LeftSlingShot_Slingshot:vpmTimer.PulseSw 59:PlaySound "Slingshot"
 351:  Sub RightSlingShot_Slingshot:vpmTimer.PulseSw 62:PlaySound "Slingshot"
 371:       Sub Bumper1b_Hit:vpmTimer.pulseSW 49:PlaySound "bumper":bump1 = 1:Me.TimerEnabled = 1:End Sub
 385:       Sub Bumper2b_Hit:vpmTimer.pulseSW 50:PlaySound "bumper":bump2 = 1:Me.TimerEnabled = 1:End Sub
 399:       Sub Bumper3b_Hit:vpmTimer.pulseSW 51:PlaySound "bumper":bump3 = 1:Me.TimerEnabled = 1:End Sub
```

## Targets

```text
 634: sub sw09_hit():targetpos7=0:target7.Enabled=1: vpmtimer.PulseSw 9: Me.TimerEnabled = 1: end Sub
 635: Sub sw09_Timer:Me.TimerEnabled = 0:End Sub
 636: sub sw30_hit():targetpos1=0:target1.Enabled=1: vpmtimer.PulseSw 30: Me.TimerEnabled = 1:  end Sub
 637: Sub sw30_Timer:Me.TimerEnabled = 0: End Sub
 638: sub sw31_hit():targetpos2=0:target2.Enabled=1: vpmtimer.PulseSw 31: Me.TimerEnabled = 1:  end Sub
 639: Sub sw31_Timer:Me.TimerEnabled = 0: End Sub
 640: sub sw32_hit():targetpos3=0:target3.Enabled=1: vpmtimer.PulseSw 32: Me.TimerEnabled = 1:  end Sub
 641: Sub sw32_Timer:Me.TimerEnabled = 0: End Sub
 642: sub sw38_hit():targetpos4=0:target4.Enabled=1: vpmtimer.PulseSw 38: Me.TimerEnabled = 1:  end Sub
 643: Sub sw38_Timer:Me.TimerEnabled = 0: End Sub
 644: sub sw39_hit():targetpos5=0:target5.Enabled=1: vpmtimer.PulseSw 39: Me.TimerEnabled = 1:  end Sub
 645: Sub sw39_Timer:Me.TimerEnabled = 0: End Sub
 646: sub sw40_hit():targetpos6=0:target6.Enabled=1: vpmtimer.PulseSw 40: Me.TimerEnabled = 1:  end Sub
 647: Sub sw40_Timer:Me.TimerEnabled = 0: End Sub
 648: sub sw41_hit():targetpos8=0:target8.Enabled=1: vpmtimer.PulseSw 41:Me.TimerEnabled = 1: end Sub
 649: Sub sw41_Timer:Me.TimerEnabled = 0:End Sub
 650: sub sw42_hit():targetpos9=0:target9.Enabled=1: vpmtimer.PulseSw 42:Me.TimerEnabled = 1: end Sub
 651: Sub sw42_Timer:Me.TimerEnabled = 0:End Sub
 652: sub sw43_hit():targetpos10=0:target10.Enabled=1: vpmtimer.PulseSw 43:Me.TimerEnabled = 1: end Sub
 653: Sub sw43_Timer:Me.TimerEnabled = 0:End Sub
 654: sub sw44_hit():targetpos11=0:target11.Enabled=1: vpmtimer.PulseSw 44:Me.TimerEnabled = 1: end Sub
 655: Sub sw44_Timer:Me.TimerEnabled = 0:End Sub
 656: sub sw45_hit()
 657: If mPFMagnet.MagnetOn = 1 Then
 658: targetpos12=0:target12.Enabled=1:Me.TimerEnabled = 1
 659: Else
 660: targetpos12=0:target12.Enabled=1: vpmtimer.PulseSw 45:Me.TimerEnabled = 1
 661: End If
 662: End Sub
 663: Sub sw45_Timer:Me.TimerEnabled = 0:End Sub
```

## Lanes, gates, ramps, drop target and spinners

```text
 667: Sub Trigger3_hit: PlaySound "gate":End Sub
 669: Sub trigger17_hit:Playsound "sensor":Controller.Switch(17)=1:End Sub
 670: Sub trigger17_unhit:Controller.Switch(17)=0:End Sub
 671: Sub trigger18_hit:Controller.Switch(18)=1:End Sub
 672: Sub trigger18_unhit:Controller.Switch(18)=0:End Sub
 673: Sub trigger19_hit:Controller.Switch(19)=1:End Sub
 674: Sub trigger19_unhit:Controller.Switch(19)=0:End Sub
 675: Sub trigger20_hit:Controller.Switch(20)=1:End Sub
 676: Sub trigger20_unhit:Controller.Switch(20)=0:End Sub
 677: Sub trigger21_hit:PlaySound "gate":Controller.Switch(21)=1:End Sub
 678: Sub trigger21_unhit:Controller.Switch(21)=0:End Sub
 679: Sub trigger22_hit:Controller.Switch(22)=1:End Sub
 680: Sub trigger22_unhit:Controller.Switch(22)=0:End Sub
 681: Sub trigger23_hit:PlaySound "gate":Controller.Switch(23)=1:End Sub
 682: Sub trigger23_unhit:Controller.Switch(23)=0:End Sub
 683: Sub trigger24_hit:PlaySound "gate":Controller.Switch(24)=1: End Sub
 684: Sub trigger24_unhit:Controller.Switch(24)=0: End Sub
 686: Sub DTsw29_hit:DTdrop.Hit 1:Me.TimerEnabled = 1:Playsound playsound("Dtarget"):End Sub
 687: Sub DTsw29_Timer:Me.TimerEnabled = 0:Playsound playsound("Dtarget"): End Sub
 689: Sub LeftSpinner_Spin:PlaySound "metalhit_thin":vpmTimer.PulseSwitch(33),0,"" end sub
 690: Sub RightSpinner_Spin:PlaySound "metalhit_thin":vpmTimer.PulseSwitch(34),0,"" end sub
 692: Sub trigger37_hit:Controller.Switch(37)=1:PlaySound "gate":End Sub
 693: Sub trigger37_unhit:Controller.Switch(37)=0:End Sub
 696: Sub scoop_Hit:bsscoop.AddBall Me:playsound "scoopenter":End Sub
 699: Sub trigger47_hit:Playsound "sensor":Controller.Switch(47)=1:End Sub
 700: Sub trigger47_unhit:Controller.Switch(47)=0:End Sub
 701: Sub trigger48_hit:Playsound "sensor":Controller.Switch(48)=1:End Sub
 702: Sub trigger48_unhit:Controller.Switch(48)=0:End Sub
 703: Sub trigger57_hit:Playsound "sensor":Controller.Switch(57)=1:End Sub
 704: Sub trigger57_unhit:Controller.Switch(57)=0:End Sub
 705: Sub trigger58_hit:Playsound "sensor":Controller.Switch(58)=1:End Sub
 706: Sub trigger58_unhit:Controller.Switch(58)=0:End Sub
 707: Sub trigger60_hit:Playsound "sensor":Controller.Switch(60)=1:End Sub
 708: Sub trigger60_unhit:Controller.Switch(60)=0:End Sub
 709: Sub trigger61_hit:Playsound "sensor":Controller.Switch(61)=1:End Sub
 710: Sub trigger61_unhit:Controller.Switch(61)=0:End Sub
```

## General illumination

```text
 714: Set GiCallback2 = GetRef("UpdateGI")
 715: Dim xxx
 716: Sub UpdateGI(nr,step)
 717: 				For each xxx in GILights:xxx.IntensityScale = 0.1 * step:next
 718: 		If Step>=7 Then Table1.ColorGradeImage = "ColorGrade_8":Else Table1.ColorGradeImage = "ColorGrade_" & (step+3):End If
 719:         		For each xxx in GILights:xxx.state=step:Next
 720: End Sub
```

## Lamps and flash lamps

```text
 739: Sub LampTimer_Timer()
 740:     Dim chgLamp, num, chg, ii
 741:     chgLamp = Controller.ChangedLamps
 742:     If Not IsEmpty(chgLamp) Then
 743:         For ii = 0 To UBound(chgLamp)
 744:             LampState(chgLamp(ii, 0) ) = chgLamp(ii, 1)       'keep the real state in an array
 745:             FadingLevel(chgLamp(ii, 0) ) = chgLamp(ii, 1) + 4 'actual fading step
 746:         Next
 747:     End If
 748:     UpdateLamps
 749: End Sub
 751: Sub UpdateLamps
 752: 	NFadeL 1, Light1
 753: 	NFadeL 2, Light2
 754: 	NFadeL 3, Light3
 755: 	NFadeL 4, Light4
 756: 	NFadeL 5, Light5
 757: 	NFadeL 6, Light6
 758: 	NFadeL 7, Light7
 759: 	NFadeL 8, Light8
 760: 	NFadeL 9, Light9
 761: 	NFadeL 10, Light10
 762: 	NFadeL 11, Light11
 763: 	NFadeL 12, Light12
 764: 	NFadeL 13, Light13
 765: 	NFadeL 14, Light14
 766: 	NFadeL 15, Light15
 767: 	NFadeL 16, Light16
 768: 	NFadeL 17, Light17
 769: 	NFadeL 18, Light18
 770: 	NFadeL 19, Light19
 771: 	NFadeL 20, Light20
 772: 	NFadeL 21, Light21
 773: 	NFadeL 22, Light22
 774: 	NFadeL 23, Light23
 775: 	NFadeL 24, Light24
 776:     NFadeL 25, Light25
 777:     NFadeL 26, Light26
 778:     NFadeL 27, Light27
 779:     NFadeL 28, Light28
 780: 	NFadeL 29, Light29
 781:     NFadeL 30, Light30
 782:     NFadeL 31, Light31
 783:     NFadeL 32, Light32
 784:     NFadeL 33, Light33
 785:     NFadeL 34, Light34
 786:     NFadeL 35, Light35
 787:     NFadeL 36, Light36
 788:     NFadeL 37, Light37
 789: 	NFadeL 38, Light38
 790:     NFadeL 39, Light39
 791:     NFadeL 40, Light40
 792:     'NFadeL 41, Light41
 793:     NFadeL 42, Light42
 794:     NFadeL 43, Light43
 795:     NFadeL 44, Light44
 796:     NFadeL 45, Light45
 797:     NFadeL 46, Light46
 798:     NFadeL 47, Light47
 799: 	'NFadeL 48, Light48
 800:     NFadeLm 49, Light49
 801:     NFadeL 49, Light49a
 802:     NFadeLm 50, Light50
 803:     NFadeL 50, Light50a
 804:     NFadeLm 51, Light51
 805:     NFadeL 51, Light51a
 806:     NFadeL 54, Light54
 807:     NFadeL 56, Light56	'Smart Missile/ Launch Button
 809:     NFadeLm 103, L103a
 810:     NFadeLm 103, L103b
 811:     NFadeLm 103, L103c
 812:     NFadeL 103, L103
 813:     NFadeLm 106, L106a
 814:     NFadeLm 106, L106b
 815:     NFadeLm 106, L106c
 816:     NFadeL 106, L106
 817: 	NFadeLm 123, F123a
 818: 	NFadeLm 123, F123b
 819: 	NFadeL 123, F123
 820:     NFadeL 101, F101
 821: 	NFadeL 102, F102
 822: 	NFadeL 104, F104
 823: 	NFadeL 105, F105
 824: 	NFadeL 107, F107
 825: 	NFadeL 108, F108
 826: '	Flash 117, F117
 827: 	NFadeL 122, F122
 828: '	Flash 121, F123
 829: 	FadeDisableLighting 118, BabyTREX, 1
 830: 	FadeDisableLighting 119, BackEgg, 1
 831: End Sub
```
