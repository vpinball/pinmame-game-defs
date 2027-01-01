# Known-working script - the Jokerz controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "Jokerz! (Williams 1988) VPW V1.3.1.vpx", SHA-256 8150592298992ce8e97b4bf035c45b061a6d850f0a2245efb14328934e51305c`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
61: Const cGameName = "jokrz_l6"
62: Const UseVPMModSol = 2
63: Const UseSolenoids = 2
64: Const UseLamps = 0
65: Const UseGI = 0
66: Const UseSync = 0
67: Const HandleMech = 0
68: Const SSolenoidOn = ""
...
72: LoadVPM "03060000", "S11.VBS", 3.26
...
173:
174: 	Controller.Switch(11) = 1
175: 	Controller.Switch(12) = 1
176: 	Controller.Switch(13) = 1
...
179:     vpmNudge.TiltSwitch = swTilt
180:     vpmNudge.Sensitivity = 5
181:     vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingshot)
...
186: 		Set mWheel = new cvpmMyMech
187: 		With mWheel
188: 			.Length = 200
189: 			.Steps = 360
190: 			.mType = vpmMechStepSol + vpmMechCircle + vpmMechLinear + vpmMechFast
191: 			.Sol1 = 14
192: 			.Sol2 = 13
193: 			.Addsw 59, 0, 180
194: 			.Callback = GetRef("UpdateWheel")
195: 			.Start
196: 		End With
197: 	Else
198: 		Set mWheel = new cvpmMech
199: 		With mWheel
200: 			.Length = 180
201: 			if DesktopMode then
202: 				.Steps = 32
203: 			Else
204: 				.Steps = 16
205: 			end if
206: 			.mType = vpmMechStepSol + vpmMechCircle + vpmMechLinear + vpmMechFast
207: 			.Sol1 = 14
208: 			.Sol2 = 13
209: 			.Addsw 59, 0, 10
210: 			.Callback = GetRef("UpdateWheel")
211: 			.Start
212: 		End With
213: 	End If
214:
...
222:     Set bsLEject = new cvpmSaucer
223:     With bsLEject
224:         .InitKicker Sw44, 44, 20, 26, 0
225: 		.InitSounds "Saucer_Enter_2", SoundFX("LeftEject",DOFContactors), SoundFX("LeftEject",DOFContactors)
226:         .CreateEvents "bsLEject", Sw44
227:     End With
...
316: Sub sw47_Hit
317:     set KickerBall47 = activeball
318: 	Controller.Switch(47) = 1
319:     SoundSaucerLock
320: End Sub
321:
322: Sub bsREject(Enable)
323:     If Enable then
324: 		If Controller.Switch(47) <> 0 Then
325: 			KickBall KickerBall47, 300, 40, 50, 60
326: 			SoundSaucerKick 1, sw47
327: 			Controller.Switch(47) = 0
328: '			g01_rightpost.z=40
329: '			g01_rightpost_off.z=40
330: '			RVUKAnim.Enabled = True
331: 		End If
332: 	End If
...
372: 	If vpmKeyDown(keycode) Then Exit Sub
...
395: 	If vpmKeyUp(keycode) Then Exit Sub
...
403: SolCallback(2) = "SolRelease"
404: SolCallback(3) = "SolBLDropTgt"
405: SolCallback(4) = "SolBRDropTgt"
406: SolCallback(5) = "bsLEject.SolOut"
407: SolCallback(6) = "SolTLDropTgt"
408: SolCallback(7) = "SolBLKicker"
409: SolCallback(8) = "vpmSolSound SoundFX(""Knocker_1"",DOFKnocker),"
410: SolModCallback(10) = "SolGi"
411: 'SolCallback(16) = "bsREject.SolOut"
412: SolCallback(16) = "bsREject"
413: SolCallback(15) = "SolRamp"
414:
415: ' Flashers
416: SolModCallback(9) = "FlashSol109"		'F09 Main Flasher x2 f09 central ramp
417:
418: If desktopmode and vrroom > 0 then	'"Wheel Flashers" (Backbox)
419: 	SolModCallback(11) = "FlashSol111"
420: 	else
421: 	SolModCallback(11) = "SetModLamp 111,"
422: End If
423:
424: SolModCallback(22) = "SetModLamp 122,"	'"Lifter Ramp Flashers"
425: SolModCallback(25) = "Flashsol125" 	'"SetLamp 125,"	'Back Wall "JO"
426: SolModCallback(26) = "Flashsol126" 	'"SetLamp 126,"	'Back Wall "KE"
427: SolModCallback(27) = "Flashsol127" 	'"SetLamp 127,"	'Back Wall "RZ"
428: SolModCallback(28) = "Flashsol128" 	'"SetLamp 128,"	'Back Wall "!"
429: SolModCallback(29) = "FlashSol129"		'F29 "Double Scores Flashers"
430: SolModCallback(30) = "FlashSol130"		'Main Flasher Top Left
431: SolModCallback(31) = "FlashSol131"		'Main Flasher Left
432: SolModCallback(32) = "FlashSol132"		'Main Flasher Right
...
438: dim gilvl:gilvl = 0				'this will be updated in giupdates sub and will hold the current fading level of the GI
439: Sub SolGi(level)
440: 	For each x in BGGI:x.opacity = level*95 + 5: Next
...
452: 	SetModLamp 0,level
...
454: End Sub
...
456: Sub SolBLKicker(Enabled)
457:     If Enabled Then
458: 		SoundSaucerKick 1, sw46
459:         Controller.Switch(46) = 0
460:         Controller.Switch(45) = 0
461:         sw46.Kick 40, 50 + RND(1) * 5
462:         sw45.TimerEnabled = 1
463:     End If
464: End Sub
...
478: Dim RampPos, RampDir, RampIdx, LastRampIdx, RampDelayCnt
479: Const RampEndstopDelay = 100
480:
481: ' This is called from table1_Init
482: Sub InitCenterRamp
483: 	Controller.Switch(16) = 1
484: 	RampPos = 0
485: 	RampIdx = -1
...
488: 	dim x : for each x in CenterRamp : x.collidable = false : Next
489: 	'vpmTimer.AddTimer 3000, "LowerRamp '"
490: End Sub
...
502: Sub RiseRamp
503: 	Controller.Switch(16) = 0
504: 	RampDir = 1
505: End Sub
506:
507: Sub LowerRamp
508: 	Controller.Switch(15) = 0
509: 	RampDir = -1
510: End Sub
511:
512: Sub RampIsUp
513:     Controller.Switch(15) = 1
514: 	RampPos = 100
515: 	RampDelayCnt = RampDelayCnt + 1
516: 	If RampDelayCnt > RampEndstopDelay Then LowerRamp
517: End Sub
518:
519: Sub RampIsDown
520: 	Controller.Switch(16) = 1
521: 	RampPos = 0
522: 	RampDelayCnt = RampDelayCnt + 1
523: 	If RampDelayCnt > RampEndstopDelay Then RiseRamp
...
526: Sub RampTimer_Timer
527:     RampPos = RampPos + RampDir
528:     If RampPos >= 100 Then
529: 		RampIsUp
530:     ElseIf RampPos =< 0 Then
531: 		RampIsDown
532: 	Else
533: 		RampDelayCnt = 0
534: 	End If
535: 	'update visible ramp
536: 	Drawbridge_on.objrotx = -1 - RampPos / 4.47
537: 	Drawbridge_off.objrotx = -1 - RampPos / 4.47
538: 	Drawbridge_on_flash.objrotx = -1 - RampPos / 4.47
539: 	G02_DrawbridgeProt_On.objrotx = -1 - RampPos / 4.47
540: 	G02_DrawbridgeProt_Off.objrotx = -1 - RampPos / 4.47
...
557: SolCallback(sLRFlipper) = "SolRFlipper"
558: SolCallback(sLLFlipper) = "SolLFlipper"
...
602: Sub sw11_Hit():Controller.Switch(11) = 1:UpdateTrough:End Sub
603: Sub sw11_UnHit():Controller.Switch(11) = 0:UpdateTrough:End Sub
604: Sub sw12_Hit():Controller.Switch(12) = 1:UpdateTrough:End Sub
605: Sub sw12_UnHit():Controller.Switch(12) = 0:UpdateTrough:End Sub
606: Sub sw13_Hit():Controller.Switch(13) = 1:UpdateTrough:End Sub
607: Sub sw13_UnHit():Controller.Switch(13) = 0:UpdateTrough:End Sub
...
615: 	If sw11.BallCntOver = 0 Then sw12.kick 60, 9
616: 	If sw12.BallCntOver = 0 Then sw13.kick 60, 9
617: 	Me.Enabled = 0
618: End Sub
619:
620: '******************************************************
...
624: Sub Drain_Hit()
625: 	RandomSoundDrain drain
626: 	UpdateTrough
627: 	vpmTimer.PulseSw 10
628: 	vpmTimer.AddTimer 500, "Drain.kick 60, 20'"
629: End Sub
630:
631: Sub SolRelease(enabled)
632: 	If enabled Then
633: '		vpmTimer.PulseSw 15
634: 		sw11.kick 60, 9
635: 		RandomSoundBallRelease sw11
636: 	End If
637: End Sub
...
648: Sub sw45_Hit():Controller.Switch(45) = 1:sw46.Enabled = True:End Sub
649: Sub sw45_Timer:sw45.TimerEnabled = 0:sw45.Kick 40, 26 + RND(1) * 5:End Sub
650:
651: Sub sw46_Hit():Controller.Switch(46) = 1:sw46.Enabled = False:End Sub
...
662: 	vpmTimer.PulseSw(64)
...
682: 	vpmTimer.PulseSw(63)
...
700: Sub sw53_Hit():vpmtimer.pulsesw 53:End Sub
701: Sub sw56_Hit():vpmtimer.pulsesw 56:End Sub
...
706: Sub Bumper1_Hit : vpmTimer.PulseSw(60) : RandomSoundBumperTop(Bumper1) :bump1 = 1:Me.TimerEnabled = 1:End Sub
...
716: Sub Bumper2_Hit : vpmTimer.PulseSw(61) : RandomSoundBumperMiddle(Bumper2) :bump2 = 1:Me.TimerEnabled = 1:End Sub
...
726: Sub Bumper3_Hit : vpmTimer.PulseSw(62) : RandomSoundBumperBottom(Bumper3) :bump3 = 1:Me.TimerEnabled = 1:End Sub
...
737: Sub sw14_Hit():Controller.Switch(14) = 1:End Sub
738: Sub sw14_UnHit():Controller.Switch(14) = 0:End Sub
...
740: Sub sw20_Hit():Controller.Switch(20) = 1:End Sub
741: Sub sw20_UnHit():Controller.Switch(20) = 0:End Sub
742:
743: Sub sw21_Hit():Controller.Switch(21) = 1:End Sub
744: Sub sw21_UnHit():Controller.Switch(21) = 0:End Sub
745:
746: Sub sw22_Hit():Controller.Switch(22) = 1:End Sub
747: Sub sw22_UnHit():Controller.Switch(22) = 0:End Sub
748:
749: Sub sw23_Hit():Controller.Switch(23) = 1:End Sub
750: Sub sw23_UnHit():Controller.Switch(23) = 0:End Sub
...
753: Sub sw17_Hit():Controller.Switch(17) = 1:End Sub
754: Sub sw17_UnHit():Controller.Switch(17) = 0:End Sub
755:
756: Sub sw18_Hit():Controller.Switch(18) = 1:End Sub
757: Sub sw18_UnHit():Controller.Switch(18) = 0:End Sub
758:
759: Sub sw19_Hit():Controller.Switch(19) = 1:End Sub
760: Sub sw19_UnHit():Controller.Switch(19) = 0:End Sub
761:
762: Sub sw28_Hit():Controller.Switch(28) = 1:End Sub
763: Sub sw28_UnHit():Controller.Switch(28) = 0:End Sub
764:
765: Sub sw29_Hit():Controller.Switch(29) = 1:End Sub
766: Sub sw29_UnHit():Controller.Switch(29) = 0:End Sub
767:
768: Sub sw30_Hit():Controller.Switch(30) = 1:End Sub
769: Sub sw30_UnHit():Controller.Switch(30) = 0:End Sub
770:
771: Sub sw31_Hit():Controller.Switch(31) = 1:End Sub
772: Sub sw31_UnHit():Controller.Switch(31) = 0:End Sub
773:
774: Sub sw32_Hit():Controller.Switch(32) = 1:End Sub
775: Sub sw32_UnHit():Controller.Switch(32) = 0:End Sub
...
778: Sub sw49_Hit():Controller.Switch(49) = 1: sw49p.TransY = -15 :End Sub
779: Sub sw49_UnHit():Controller.Switch(49) = 0: sw49p.TransY = 0 :End Sub
780:
781: Sub sw50_Hit():Controller.Switch(50) = 1: sw50p.TransY = -15 :End Sub
782: Sub sw50_UnHit():Controller.Switch(50) = 0: sw50p.TransY = 0 :End Sub
...
788: Sub Sw25_Hit:DTHit 25:TargetBouncer Activeball, 1.5:End Sub
789: Sub Sw26_Hit:DTHit 26:TargetBouncer Activeball, 1.5:End Sub
790: Sub Sw27_Hit:DTHit 27:TargetBouncer Activeball, 1.5:End Sub
791:
792: Sub Sw36_Hit:DTHit 36:TargetBouncer Activeball, 1.5:End Sub
793: Sub Sw37_Hit:DTHit 37:TargetBouncer Activeball, 1.5:End Sub
794: Sub Sw38_Hit:DTHit 38:TargetBouncer Activeball, 1.5:End Sub
795:
796: Sub Sw41_Hit:DTHit 41:TargetBouncer Activeball, 1.5:End Sub
797: Sub Sw42_Hit:DTHit 42:TargetBouncer Activeball, 1.5:End Sub
798: Sub Sw43_Hit:DTHit 43:TargetBouncer Activeball, 1.5:End Sub
...
829: Sub sw24_Hit:vpmTimer.PulseSw 24:End Sub
830: Sub sw52_Hit: vpmTimer.PulseSw 52: End Sub
...
834: Sub sw48_Spin():vpmTimer.pulsesw 48:End Sub
```
