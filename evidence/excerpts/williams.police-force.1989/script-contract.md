# Known-working script - the Police Force controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "Police Force (Williams 1989) VPW v1.0.vpx", SHA-256 98379aab6ac63beb5ad5c93185af05e948801ae9875d6360bc4431e2f9d2295a`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
64: Const cGameName = "Polic_L4"
...
86: LoadVPM "01550000", "S11.vbs", 3.26
...
183:     vpmNudge.TiltSwitch = swTilt
184:     vpmNudge.Sensitivity = 2
185:     vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingShot)
...
188: 	Set PFBall1 = sw12.CreateSizedballWithMass(Ballsize/2,Ballmass)
189: 	Set PFBall2 = sw11.CreateSizedballWithMass(Ballsize/2,Ballmass)
190:
191: 	Controller.Switch(12) = 1
192: 	Controller.Switch(11) = 1
...
194: 	vpmMapLights InsertLamps  		' Map all lamps to the corresponding ROM output using the value of TimerInterval of each light object
...
308: SolCallback(1) = "SolTrough"
309: SolCallback(2) = "SaucerTL"
310: SolCallback(3) = "SolBallDiverter"
311: SolCallback(4) = "dtRightBank"
312: SolCallback(5) = "SaucerRight"
313: SolCallback(6) = "dtLeftBank"
314: SolCallback(7) = "SolKnocker"
315: SolCallback(8) = "SaucerTR"
316: 'SolCallback(10)= "SolGIBlink"
317: SolCallback(11)= "SolBGGIBlink"	'BG GI Dimming
318: SolCallback(23)= "SolGI"
319: SolCallback(15)= "SolCar"
320: 'SolCallback(16)= "SolRelay"
321: SolCallback(22)= "SolRelease"
322:
323: If UseVPMModSol Then
324: 	SolModCallback(9) ="FlashMod109"	'Top Right PF Lamp Under Ramp		f109
325: 	SolModCallback(10)="SolModGIBlink"	'GI Dimming
326: 	SolModCallback(13)="FlashMod113"	'Firing Range Insert (Skill Shot)	f113
327: 	SolModCallback(14)="FlashMod114"	'Top Cop Inserts x2					f114 / f114a
328: 	SolModCallback(25)="FlashMod125"	'1c Bottom Left Shark Dome			f125
329: 	SolModCallback(26)="FlashMod126"	'2c Top Left Croc Dome				f126
330: 	SolModCallback(27)="FlashMod127"	'3c Center Rat Dome					f127
331: 	SolModCallback(28)="FlashMod128"	'4c Bottom Right Weasel PF Lamp		f128
332: 	SolModCallback(29)="FlashMod129"	'5c Jackpot Insert/Scope Billboard	f129 / f129a
333: 	SolModCallback(30)="FlashMod130"	'6c Million Flasher	Insert			f130
334: 	SolModCallback(31)="FlashMod131"	'Left Dome (Backbox Topper?)		f131
335: 	SolModCallback(32)="FlashMod132"	'Right Dome (Backbox Topper?)		f132
336: Else
337: 	SolCallback(9) ="Flash109"			'Top Right PF Lamp Under Ramp		f109
...
349: End IF
...
357: Sub SolGI(enabled)
358: 	If DebugGI Then debug.print " SolGI  "&enabled
359: 	If enabled Then
360: 		GiON
361: 	Else
362: 		GiOFF
363: 	End If
...
403: Sub SolKnocker(Enabled)
404: 	If enabled Then
405: 		KnockerSolenoid
406: 	End If
407: End Sub
...
413: ica_Diverter.RotateToStart
414: ica_Diverter.UserValue = 0
415: Sub SolBallDiverter(Enabled)
416: 	If Enabled Then
417: 		If ica_Diverter.UserValue = 0 Then
418:  			Controller.Switch(36)=0
419:  			ica_Diverter.RotateToEnd
420: 			ica_Diverter.UserValue = 1
421: 			diverter_wall.IsDropped = 0
422:  		Else
423:  			Controller.Switch(36)=1
424:  			ica_Diverter.RotateToStart
425: 			ica_Diverter.UserValue = 0
426: 			diverter_wall.IsDropped = 1
427: 		End If
428:  	End If
429: End Sub
...
451: Sub SolCar(Enabled) 'Motor
452: 	CarMoves.Enabled=Enabled
453: 	If Enabled Then
...
458: 	'debug.print "Solcar " & Enabled
...
462: Dim CarLocation: CarLocation = 0
463: Dim CarDirection: CarDirection = 1
464: Controller.Switch(31)=1
...
470: Const CarTime = 3000 'msec
471: CarMoves.Interval = CarStep/CarDistance * CarTime
472: Sub CarMoves_Timer
473:
474: 	CarLocation = CarLocation + (CarStep * CarDirection)
475:
476: 	If CarLocation <= 0 Then	'If car at back of ramp
477: 		CarLocation = 0
478: 		If CarBallActive = 1 Then CarBall1.Z = Carball1.Z + 25
479: 		If CarBallActive = 2 Then CarBall2.Z = Carball2.Z + 25
...
486:
487: 	If CarLocation <= 10 Then			' If car near back of ramp
488: 		Controller.Switch(31)=1
489:
490: 	Elseif CarLocation >= CarDistance - 10 Then	'If CAR is at bottom of ramp, release any locked balls
491: 		Controller.Switch(32)=1
492:
493: 		'Animated ball 1 approach.  Kick ball once at end of ramp
494: 		If CarBallActive > 0 Then
495: 			CarBallActive = CarBallActive - 1
496: 			CarKicker.Kick 180, 1
497: 		End If
498:
499: 		If CarBallActive > 0 Then
500: 			CarBallActive = CarBallActive - 1
501: 			CarKicker2.Kick 180, 1
502: 		End If
...
521: 	Else 							' If car in the middle of the ramp
522: 		Controller.Switch(31) = 0
523: 		Controller.Switch(32) = 0
524: 	End If
...
805:     If vpmKeyDown(keycode) Then Exit Sub
...
828:     If vpmKeyUp(keycode) Then Exit Sub
...
838: Sub Bumper1_Hit(): vpmTimer.Pulsesw 60 : RandomSoundBumperTop Bumper1: End Sub
839: Sub Bumper2_Hit(): vpmTimer.Pulsesw 61 : RandomSoundBumperMiddle Bumper2: End Sub
840: Sub Bumper3_Hit(): vpmTimer.Pulsesw 62 : RandomSoundBumperBottom Bumper3: End Sub
...
843: Sub sw14_Hit() : Controller.Switch(14)=1 : BallInPlungerLane = 1 : End Sub
844: Sub sw14_Unhit() : 	Controller.Switch(14)=0 : BallInPlungerLane = 0 : End Sub
...
846: Sub sw49_Hit() : Controller.Switch(49)=1 : End Sub 	'Inlanes/Outlanes
847: Sub sw49_UnHit() : Controller.Switch(49)=0: End Sub
848: Sub sw50_Hit() : Controller.Switch(50)=1 : End Sub
849: Sub sw50_UnHit() : Controller.Switch(50)=0: End Sub
850: Sub sw51_Hit() : Controller.Switch(51)=1 : End Sub
851: Sub sw51_UnHit() : Controller.Switch(51)=0: End Sub
852: Sub sw52_Hit() : Controller.Switch(52)=1 : End Sub
853: Sub sw52_UnHit() : Controller.Switch(52)=0: End Sub
...
855: Sub sw54_Hit() : Controller.Switch(54)=1 : End Sub 'Toplanes
856: Sub sw54_UnHit() : Controller.Switch(54)=0: End Sub
857: Sub sw55_Hit() : Controller.Switch(55)=1 : End Sub
858: Sub sw55_UnHit() : Controller.Switch(55)=0: End Sub
859: Sub sw56_Hit() : Controller.Switch(56)=1 : End Sub
860: Sub sw56_UnHit() : Controller.Switch(56)=0: End Sub
...
863: Sub sw34_Hit(): vpmTimer.Pulsesw 34 : End Sub
864: Sub sw45_Hit(): vpmTimer.Pulsesw 45 : End Sub
865: Sub sw46_Hit(): vpmTimer.Pulsesw 46 : End Sub
...
868: Sub sw37_Hit() : vpmTimer.Pulsesw 37 : End Sub
869: Sub sw38_Hit() : vpmTimer.Pulsesw 38 : End Sub
...
872: Sub sw41_Spin(): vpmTimer.Pulsesw 41 : End Sub
...
883: Sub sw17_Hit
884: 	STHit 17
885: End Sub
...
891: Sub sw18_Hit
892: 	STHit 18
893: End Sub
...
899: Sub sw19_Hit
900: 	STHit 19
901: End Sub
...
907: Sub sw35_Hit
908: 	STHit 35
909: End Sub
...
920: Sub sw20_Hit
921: 	DTHit 20
922: End Sub
...
924: Sub sw21_Hit
925: 	DTHit 21
926: End Sub
...
928: Sub sw22_Hit
929: 	DTHit 22
930: End Sub
...
932: Sub sw25_Hit
933: 	DTHit 25
934: End Sub
...
936: Sub sw26_Hit
937: 	DTHit 26
938: End Sub
...
940: Sub sw27_Hit
941: 	DTHit 27
942: End Sub
...
944: Sub dtRightBank(enabled)
945: '	Dim xx
946: 	If enabled Then
947: 		RandomSoundDropTargetReset BM_TargetR2
948: 		DTRaise 20
949: 		DTRaise 21
950: 		DTRaise 22
...
957: Sub dtLeftBank(enabled)
958: '	Dim xx
959: 	If enabled Then
960: 		RandomSoundDropTargetReset BM_TargetL2
961: 		DTRaise 25
962: 		DTRaise 26
963: 		DTRaise 27
...
1086: Sub sw12_Hit   : Controller.Switch(12) = 1 : UpdateTrough : End Sub
1087: Sub sw12_UnHit : Controller.Switch(12) = 0 : UpdateTrough : End Sub
1088: Sub sw11_Hit   : Controller.Switch(11) = 1 : UpdateTrough : End Sub
1089: Sub sw11_UnHit : Controller.Switch(11) = 0 : UpdateTrough : End Sub
1090: Sub sw10_Hit   : Controller.Switch(10) = 1 : UpdateTrough : End Sub
1091: Sub sw10_UnHit : Controller.Switch(10) = 0 : UpdateTrough : End Sub
...
1093: Sub UpdateTrough
1094: 	UpdateTroughTimer.Interval = 100
1095: 	UpdateTroughTimer.Enabled = 1
1096: End Sub
1097:
1098: Sub UpdateTroughTimer_Timer
1099: 	If sw12.BallCntOver = 0 Then sw11.kick 57, 20
1100: 	Me.Enabled = 0
1101: End Sub
...
1108: Sub SolTrough(enabled)
1109: 	If enabled Then
1110: 		sw10.kick 57, 20
1111: 		RandomSoundDrain sw10
1112: 	End If
1113: End Sub
1114:
1115: Sub SolRelease(enabled)
1116: 	If enabled Then
1117: 		sw12.kick 90, 10
1118: 		Controller.Switch(14) = 0
1119: 		RandomSoundBallRelease sw12
1120: 	End If
1121: End Sub
...
1138: Sub sw15_Hit()
1139: 	set KickerBall15 = activeball
1140: 	Controller.Switch(15) = 1
1141: 	SoundSaucerLock
1142: End Sub
1143:
1144: Sub SaucerTR(Enable)
1145: 	If Enable then
1146: 		If Controller.Switch(15) <> 0 Then
1147: 			KickBall KickerBall15, 280, 15.5, 5, 15
1148: 			SoundSaucerKick 1, sw15
1149: 			Controller.Switch(15) = 0
1150: 		End If
1151: 	End If
1152: End Sub
...
1155: Sub sw23_hit()
1156: 	set KickerBall23 = activeball
1157: 	Controller.Switch(23) = True
1158: 	SoundSaucerLock
1159: End sub
1160:
1161: Sub SaucerRight(enabled)
1162: 	If enabled then
1163: 		If Controller.Switch(23) <> 0 Then
1164: 			KickBall KickerBall23, 279+2*rnd, 12.5+2*rnd, 5, 30
1165: 			SoundSaucerKick 1, sw23
1166: 			Controller.Switch(23) = 0
1167: 		End If
1168: 	End If
1169: End Sub
...
1172: Sub sw24_hit()
1173: 	set KickerBall24 = activeball
1174: 	Controller.Switch(24) = True
1175: 	SoundSaucerLock
1176: End sub
1177:
1178: Sub SaucerTL(enabled)
1179: 	If enabled then
1180: 		If Controller.Switch(24) <> 0 Then
1181: 			KickBall KickerBall24, 65, 10, 5, 35
1182: 			SoundSaucerKick 1, sw24
1183: 			Controller.Switch(24) = 0
1184: 		End If
1185: 	End If
1186: End Sub
...
1194: Sub RightSlingShot_Slingshot
1195: 	RS.VelocityCorrect(Activeball)
1196: 	vpmtimer.pulsesw(63)
...
1222: Sub LeftSlingShot_Slingshot
1223: 	LS.VelocityCorrect(Activeball)
1224: 	vpmtimer.pulsesw(64)
...
1254: SolCallback(sLRFlipper)     = "SolRFlipper"
1255: SolCallback(sLLFlipper)     = "SolLFlipper"
```
