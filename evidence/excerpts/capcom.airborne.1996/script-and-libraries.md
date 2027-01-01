# Table script and VPinMAME libraries

`01 RC 4 Airborne (Capcom 1996).vpx` by robbo43 and DCrosby; its script, extracted with vpxtool as `script.vbs` (SHA-256
`60c0649e48503928995c84de00a9cb7023d61cec11466d32d2ec4facd9fc8eab`). Lines are quoted with their numbers, blank lines and trailing blanks dropped.

## Library and callbacks

```vbs
45: LoadVPM "01560000", "capcom.VBS", 3.26
```

```vbs
51: SolCallback(1)="bsTrough.SolIn"
52: SolCallback(2)="bsTrough.SolOut"
53: SolCallback(3)="vpmSolSound ""Knocker"","
54: SolCallback(4)="" 'sling
55: SolCallback(5)="" 'sling
56: SolCallback(6)="bsBottomSaucer.SolOut"
57: SolCallback(7)="SolLockDoor"
58: SolCallback(8)="bsLeftSaucer.SolOut"
59: SolCallback(11)="dtSHOW"
60: SolCallback(12)="BallSaveGate"
61: SolCallback(13)="" 'Bumper
62: SolCallback(14)="" 'Bumper
63: SolCallback(15)="" 'Bumper
64: SolCallback(16)="dtAIR"
65: SolCallback(17)="SolLDiverter"
66: SolCallback(19)="EnableRamp"
67: SolCallback(29)="SolBackKicker"
68: SolCallback(30)="bsVLock.SolExit"
69: SolCallback(31)="SolRDiverter"
70: SolCallback(32)="bsRightSaucer.SolOut"
71: SolCallback(sLRFlipper) = "SolRFlipper"
72: SolCallback(sLLFlipper) = "SolLFlipper"
73: SolCallback(51)="GameOn"
```

```vbs
344: SolCallback(20)= "SetLamp 170," 'Left Ramp Flasher (Playfield) And Backbox Flasher 1
345: SolCallback(26)= "SetLamp 176," 'Right Rear Flasher (Playfield) And Backbox 8
346: SolCallback(27)= "SetLamp 178," 'Left Back Flasher Playfield ONLY
```

## Diverters, back kicker, save gate, lock door and left ramp

```vbs
114: 		Sub SolRDiverter(Enabled)
115: 			If Enabled Then
116: 				RightDiverter.IsDropped=1
117: 				RightDiverter2.IsDropped=0
118: 				'RightDiverter.TimerEnabled=0
119: 				'RightDiverter.TimerEnabled=1
120: 			End If
121: 		End Sub
```

```vbs
191: 		Sub SolLDiverter(Enabled)
192: 			If Enabled Then
193: 				LeftDiverter.RotateToEnd
194: 				LeftDiverter.TimerEnabled=0
195: 				LeftDiverter.TimerEnabled=1
196: 			End If
197: 		End Sub
199: 		Sub LeftDiverter_Timer
200: 			LeftDiverter.TimerEnabled=0
201: 			LeftDiverter.RotateToStart
202: 		End Sub
```

```vbs
204: 		Sub Trigger11_Hit:Controller.Switch(64)=1:End Sub
205: 		Sub Trigger11_unHit:Controller.Switch(64)=0:End Sub
```

```vbs
209: 		Sub SolBackKicker(Enabled)
210: 			ModifyBall.Enabled=1
211: 			BKTTimer.Enabled=1
212: 		End Sub
```

```vbs
221: 	'Ball Save Gate - Gate is open based on Ball Save light
222: 		Sub BallSaveGate(Enabled)
223: 			If Enabled Then
224: 				Flipper1.RotateToEnd
225: 				SaveTimer.Enabled=0
226: 				SaveTimer.Enabled=1 'in case machine activates solenoid during ball search, enable the close timer
227: 			End If
228: 		End Sub
229: 		Sub Trigger22_Hit:Flipper1.RotateToStart:SaveTimer.Enabled=0:End Sub
230: 		Sub SaveTimer_Timer:Flipper1.RotateToStart:SaveTimer.Enabled=0:End Sub
```

```vbs
233: 		Sub SolLockDoor(Enabled)
234: 			If Enabled Then	LockDoor.IsDropped=1
235: 		End Sub
237: 		Sub LeftOutlane_Hit
238: 			If ActiveBall.VelY<0 Then LockDoor.IsDropped=0
239: 			Controller.Switch(36)=1
240: 			PlaySound "Sensor"
241: 		End Sub
243: 		Sub LeftOutlane_unHit:Controller.Switch(36)=0:End Sub
```

```vbs
249: 		Sub EnableRamp(Enabled)
250: 			If Enabled AND rampstate=0 Then
251: 				RRampDir = 1
252: 				UpdateRamp.Enabled = True
253: 				rampstate=1
254: 			End If
255: 		End Sub
```

```vbs
281: 		Sub UpdateMultipleLamps
282: 			RD=Controller.Lamp(48)
283: 			If RD<>ORD Then
284: 				ORD=RD
285: 				If RD Then
286: 					If undertheramp=0 AND rampstate=1 then
287: 					RRampDir = -1
288: 					RampTimer.Enabled = True
289: 					End If
290: 				End If
291: 			End If
293: 			SA=Controller.Lamp(72)
294: 			If SA<>OSA Then
295: 				SaveTimer.Enabled=0
296: 				SaveTimer.Enabled=1
297: 			OSA=SA
298: 			End If
299: 		End Sub
301: 		Sub UnderRamp_Hit
302: 			If ActiveBall.Vely>0 Then
303: 				'PlaySound "popper"
304: 				RRampDir = 1
305: 				UpdateRamp.Enabled = True
306: 				undertheramp = 1
307: 				rampstate = 1
308: 			End If
309: 			If ActiveBall.Vely<0 Then
310: 				undertheramp = 0
311: 			End If
312: 		End Sub
313: 		Sub underrampexit_Hit
314: 			If ActiveBall.Vely>0 Then
315: 				If rampstate=1 Then
316: 					RampTimer.Enabled = 1
317: 				End If
318: 			End If
319: 			If ActiveBall.Vely<0 Then
320: 				undertheramp = 1
321: 			End If
322: 		End Sub
324: 		Sub RampTimer_Timer '****NOTE: Kicker2_Hit also calls the RampTimer to drop the ramp if the top right lock is hit ***
325: 			undertheramp = 0
326: 			RRampDir = -1
327: 			UpdateRamp.Enabled = True
328: 			rampstate=0
329: 			RampTimer.Enabled = 0
330: 		End Sub
```

## Game name, tilt and ball stacks

```vbs
359: 			.GameName="abv106"
```

```vbs
370: 	vpmNudge.TiltSwitch=10
371: 	vpmNudge.Sensitivity=5
372: 	vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)
373: 	PinMAMETimer.Interval=PinMAMEInterval:PinMAMETimer.Enabled=1
374: 	vpmCreateEvents AllSwitches
375: 	Set bsTrough=New cvpmBallStack
376: 		bsTrough.InitSw 28,29,30,31,0,0,0,0
377: 		bsTrough.InitKick BallRelease,105,6
378: 		bsTrough.Balls=3
379: 		bsTrough.InitExitSnd "ballrelease","ballrelease"
381: 	Set dtL = New cvpmDropTarget
382:    	  With dtL
383:    		.InitDrop Array(array(DropS,DropSa),array(DropH,DropHa),array(DropO,DropOa),array(DropW,DropWa)), Array(61,60,59,58)
384:         .Initsnd "DTL", "DTResetL"
385:        End With
387:   	Set dtR = New cvpmDropTarget
388:    	  With dtR
389:    		.InitDrop Array(array(DropA,DropAa),array(DropI,DropIa),array(DropR,DropRa)), Array(53,52,51)
390:         .Initsnd "DTR", "DTResetR"
391:        End With
393: 	Set bsLeftSaucer=New cvpmBallStack
394: 		bsLeftSaucer.InitSaucer Kicker1,57,138,20
395: 		'bsLeftSaucer.InitExitSnd "scoopexit","SolOn"
396: 		bsLeftSaucer.InitExitSnd "popper_ball", "popper_ball"
398: 	Set bsRightSaucer=New cvpmBallStack
399: 		bsRightSaucer.InitSaucer Kicker2,56,280,15
400: 		'bsRightSaucer.InitExitSnd "scoopexit","SolOn"
401: 		bsRightSaucer.InitExitSnd "popper_ball", "popper_ball"
403: 	Set bsVLock=New cvpmVLock
404: 		bsVLock.InitVLock Array(Trigger5,Trigger6),Array(Kicker3,Kicker4),Array(47,46)
405: 		bsVLock.CreateEvents "bsVLock"
406:         bsVLock.InitSnd "popper", "popper"
408: 	Set bsBottomSaucer=New cvpmBallStack
409: 		bsBottomSaucer.InitSaucer Kicker5,39,0,50
```

## Keys

```vbs
426: 	Sub Table1_KeyDown(ByVal KeyCode)
427: 		If KeyCode=LeftFlipperKey Then
428: 			Controller.Switch(5)=1
429: 			Controller.Switch(25)=1
430: 		End If
431: 		If KeyCode=RightFlipperKey Then
432: 			Controller.Switch(6)=1
433: 			Controller.Switch(26)=1
434: 		End If
435: 		If keycode = PlungerKey Then Playsound "PlungerPull":Plunger.Pullback
436: 		If KeyCode = 3 Then Controller.Switch(11) = True
437: 		If vpmKeyDown(KeyCode) Then Exit Sub
438: 	End Sub
440: 	Sub Table1_KeyUp(ByVal KeyCode)
441: 		If KeyCode=LeftFlipperKey Then
442: 			Controller.Switch(5)=0
443: 			Controller.Switch(25)=0
444: 		End If
445: 		If KeyCode=RightFlipperKey Then
446: 			Controller.Switch(6)=0
447: 			Controller.Switch(26)=0
448: 		End If
449: 		If keycode = PlungerKey Then StopSound "PlungerPull":Plunger.Fire
450: 		If KeyCode = 3 Then Controller.Switch(11) = False
451: 		'If KeyCode=KeyFront Then Controller.Switch(11)=0
452: 		If vpmKeyUp(KeyCode) Then Exit Sub
453: 	End Sub
```

## Switches

```vbs
457: 	Sub Drain_Hit:PlaySound "fx_drain":bsTrough.AddBall Me:End Sub
458: 	Sub BallRelease_UnHit():End Sub
459: 	Sub sw27_Hit:Controller.Switch(27)=1:PlaySound "sensor":End Sub
460: 	Sub sw27_unHit:Controller.Switch(27)=0:End Sub
461: 	Sub Kicker1_Hit:PlaySound "kicker_enter":bsLeftSaucer.AddBall 0:End Sub
462: 	Sub Kicker2_Hit:PlaySound "kicker_enter":RightDiverter.TimerEnabled=0:RightDiverter.IsDropped=0:RightDiverter2.IsDropped=1:bsRightSaucer.AddBall 0:RampTimer.Enabled=1: End Sub
463: 	Sub RampRight_Hit:Controller.Switch(55)=1:End Sub
464: 	Sub RampRight_UnHit:Controller.Switch(55)=0:End Sub
466: 	Sub sw41_Hit():vpmTimer.PulseSw 41:PlaySound "target":ME.TimerEnabled=1:End Sub
467: 	Sub sw41_Timer():ME.TimerEnabled=0:End Sub
468: 	Sub sw42_Hit():vpmTimer.PulseSw 42:PlaySound "target":ME.TimerEnabled=1:End Sub
469: 	Sub sw42_Timer():ME.TimerEnabled=0:End Sub
470: 	Sub sw43_Hit():vpmTimer.PulseSw 43:PlaySound "target":ME.TimerEnabled=1:End Sub
471: 	Sub sw43_Timer():ME.TimerEnabled=0:End Sub
472: 	Sub sw49_Hit():vpmTimer.PulseSw 49:PlaySound "target":ME.TimerEnabled=1:End Sub
473: 	Sub sw49_Timer():ME.TimerEnabled=0:End Sub
474: 	Sub sw50_Hit():vpmTimer.PulseSw 50:PlaySound "target":ME.TimerEnabled=1:End Sub
475: 	Sub sw50_Timer():ME.TimerEnabled=0:End Sub
476: 	Sub sw62_Hit():vpmTimer.PulseSw 62:PlaySound "target":ME.TimerEnabled=1:End Sub
477: 	Sub sw62_Timer():ME.TimerEnabled=0:End Sub
478: 	Sub sw65_Hit():vpmTimer.PulseSw 65:PlaySound "target":ME.TimerEnabled=1:End Sub
479: 	Sub sw65_Timer():ME.TimerEnabled=0:End Sub
480: 	Sub sw66_Hit():vpmTimer.PulseSw 66: PlaySound "target":ME.TimerEnabled=1:End Sub
481: 	Sub sw66_Timer():ME.TimerEnabled=0:End Sub
483: 	'Air Drop
484: 	Sub DropAa_Hit:dtr.Hit 1:DropADir = 0:DropAa.TimerEnabled = 1:End Sub
485: 	Sub DropIa_Hit:dtr.Hit 2:DropIDir = 0:DropIa.TimerEnabled = 1:End Sub
486: 	Sub DropRa_Hit:dtr.Hit 3:DropRDir = 0:DropRa.TimerEnabled = 1:End Sub
487: 	Sub DropSa_Hit:dtl.Hit 1:DropSDir = 0:DropSa.TimerEnabled = 1:End Sub
488: 	Sub DropHa_Hit:dtl.Hit 2:DropHDir = 0:DropHa.TimerEnabled = 1:End Sub
489: 	Sub DropOa_Hit:dtl.Hit 3:DropODir = 0:DropOa.TimerEnabled = 1:End Sub
490: 	Sub DropWa_Hit:dtl.Hit 4:DropWDir = 0:DropWa.TimerEnabled = 1:End Sub
493: 	Sub LeftInlane_Hit:Controller.Switch(35)=1:PlaySound "Sensor":End Sub
494: 	Sub LeftInlane_UnHit:Controller.Switch(35)=0:End Sub
495: 	Sub RightInlane_Hit:Controller.Switch(37)=1:PlaySound "Sensor":End Sub
496: 	Sub RightInlane_UnHit:Controller.Switch(37)=0:End Sub
497: 	Sub RightOutlane_Hit:Controller.Switch(38)=1:PlaySound "Sensor":End Sub
498: 	Sub RightOutlane_UnHit:Controller.Switch(38)=0:End Sub
500: 	Sub Kicker5_Hit:PlaySound "kicker_enter_left":LockDoor.IsDropped=0:bsBottomSaucer.AddBall 0:End Sub
502: 	Dim Speed1
503: 	Sub Kicker6_Hit:Speed1=SQR(ActiveBall.VelY*ActiveBall.VelY)/3:vpmTimer.PulseSw 73:Kicker6.DestroyBall:PlaySound "rail":Kicker8.TimerEnabled=1:End Sub
504: 	Kicker8.TimerInterval=150
505: 	Sub Kicker8_Timer ()
506: 		Kicker8.CreateBall: kicker8.Kick 180,Speed1
507: 		Kicker8.TimerEnabled=0
508: 	End Sub
509: 	Dim Speed2
510: 	Sub Kicker7_Hit:Speed2=SQR(ActiveBall.VelY*ActiveBall.VelY)/3:vpmTimer.PulseSw 74:Kicker7.DestroyBall:PlaySound "rail":Kicker9.TimerEnabled=1:End Sub
```

```vbs
530:  Sub LeftSlingShot_Slingshot
531:  	PlaySound "LSling":vpmTimer.PulseSw 33:LStep = 0:Me.TimerEnabled = 1
532:   End Sub
```

```vbs
544:  Sub RightSlingShot_Slingshot
545:  	PlaySound "RSling":vpmTimer.PulseSw 34:RStep = 0:Me.TimerEnabled = 1
546:   End Sub
```

```vbs
561: 	Sub Bumper1_Hit:RandomSoundBumper:vpmTimer.PulseSw 78:Bumper1Cover.image = "Bumper_On" :bump1 = 1:Me.TimerEnabled = 1:End Sub
```

```vbs
563: 	Sub Bumper2_Hit:RandomSoundBumper:vpmTimer.PulseSw 79:Bumper2Cover.image = "Bumper_On" :bump2 = 1:Me.TimerEnabled = 1:End Sub
```

```vbs
565: 	Sub Bumper3_Hit:RandomSoundBumper:vpmTimer.PulseSw 80:Bumper3Cover.image = "Bumper_On" :bump3 = 1:Me.TimerEnabled = 1:End Sub
```

The table's `AllSwitches` collection, which `vpmCreateEvents` turns into switch events by each object's timer interval, holds
Spinner1 (54), sw27 (27), SW72 (72), Trigger10 (63), Trigger7 (44), Trigger8 (45) and HighOrbit (75).

## Lamps

`Sub UpdateLamps` sets light `L<n>` and its companions `L<n>a` to `L<n>e` from public lamp n for 5-87, and then, for the rest:

```vbs
818: 	NFadeLm 89, LBumper1a
819: 	NFadeL 89, LBumper1
820: 	NFadeLm 90, LBumper3a
821: 	NFadeL 90, LBumper3
822: 	NFadeLm 91, LBumper2a
823: 	NFadeLm 91, LBumper2
824: 	NFadeLm 91, L91a
825: 	NFadeLm 91, L91b
826: 	NFadeL 91, L91
827: 	'NFadeLm 93, rightcenterplastic
828: 	'NFadeLm 93, L105
829: 	NFadeLm 92, L92a
830: 	NFadeLm 92, L92b
831: 	NFadeL 92, L92
832: 	NFadeL 94, L93
833: 	NFadeL 95, L94
834: 	NFadeL 96, L95
835: 	NFadeL 97, L96
836: 	NFadeL 98, L97
837: 	NFadeL 99, L98
838: 	NFadeLm 100, L99a
839: 	NFadeL 100, L99
840: 	NFadeL 101, L100
841: 	NFadeL 102, L101
842: 	NFadeL 103, L102
843: 	NFadeLm 104, L103a
844: 	NFadeLm 104, L103b
845: 	NFadeLm 104, L103c
846: 	NFadeLm 104, L103d
847: 	NFadeLm 104, L103e
848: 	NFadeL 104, L103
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

## Defects of the table

- Public 92 and 93 (CENTER GI 1 and 2, drawing 91 and 92) are bound one too low: L91 is lit by public 91 together with the left
  bumper's light, L92 by public 92, and public 93 by nothing.
- Its trigger SW72 stands about 0.08 from the opening of the opto pair on the board.
- Solenoids 21-25 and 28 drive nothing; the stunt flashers under those inserts are not modelled.
