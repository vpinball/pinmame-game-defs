# Playboy - the pinned table script

Quoted from `Playboy (Bally 1978).vbs` in `sverrewl/vpxtable_scripts` at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e` (SHA-256 `bf3817f43e25a6078ce2fbeb26b1b4e88eeea4c6ee90908816517a53ed078a3e`, 4069 lines). Line numbers are the file's own. Sound, animation, VR, lighting and option lines between the quoted blocks are omitted.

Header, game name and library:

```
1: '+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
2: '                                                          +
3: '               PLAYBOY (BALLY 1978)                   +
4: '      originally built by: HiRez00 & Apophis  in 2023     +
100: Const cGameName="playboyb",UseSolenoids=2,UseLamps=1,UseGI=0,SCoin=""
101:
102: LoadVPM "01000100", "Bally.VBS", 1.2
```

Solenoid and flipper callbacks and the drop target reset:

```
181: SolCallback(6)  = "vpmSolSound SoundFX(""Knocker_1"",DOFKnocker),"
182: SolCallback(7)  = "bsTrough.SolOut"
183: SolCallback(8)  = "bsSaucer.SolOut"
184: SolCallback(9)  = "" 'Light as flasher
185: SolCallback(10) = "" 'Light as flasher
186: SolCallback(11) = "" 'Light as flasher
187: SolCallback(13) = "dtDropSolDropUp" 'Drop Targets
188:
189: SolCallback(sLRFlipper) = "SolRFlipper"
190: SolCallback(sLLFlipper) = "SolLFlipper"
191:
192:
193: Sub dtDropSolDropUp(Enabled)
194:   If Enabled Then
195:     DTRaise 1
196:     DTRaise 2
197:     DTRaise 3
198:     DTRaise 4
199:     DTRaise 5
200:     RandomSoundDropTargetReset sw1p
201:     RandomSoundDropTargetReset sw5p
202:     ' Make drop target shadows visible
203:     For Each xx In ShadowDT
204:       xx.visible = True
205:     Next
```

Flipper coils: the callbacks fire the `LF` and `RF` polarity objects and drop the flipper objects, and `InitPolarity` points `LF` at `LeftFlipper` and `RF` at `RightFlipper`:

```
216: Sub SolLFlipper(Enabled) 'Left flipper solenoid callback
217:   If Enabled Then
218:     LF.Fire  'leftflipper.rotatetoend
226:   Else
227:     LeftFlipper.RotateToStart
235: Sub SolRFlipper(Enabled) 'Right flipper solenoid callback
236:   If Enabled Then
237:     RF.Fire 'rightflipper.rotatetoend
245:   Else
246:     RightFlipper.RotateToStart
1197: Dim LF
1198: Set LF = New FlipperPolarity
1199: Dim RF
1200: Set RF = New FlipperPolarity
1208: Sub InitPolarity()
1237:    LF.Object = LeftFlipper
1238:    LF.EndPoint = EndPointLp
1239:    RF.Object = RightFlipper
1240:    RF.EndPoint = EndPointRp
```

Controller setup, nudge, the outhole stack and the Grotto saucer stack:

```
273: Sub Table1_Init
274:   vpmInit Me
275:   On Error Resume Next
276:     With Controller
277:     .GameName = cGameName
278:     If Err Then MsgBox "Can't start Game" & cGameName & vbNewLine & Err.Description : Exit Sub
279:     .SplashInfoLine = "Playboy Bally 1978"
280:     .HandleMechanics=0
281:     .HandleKeyboard=0
282:     .ShowDMDOnly=1
283:     .ShowFrame=0
284:     .ShowTitle=0
285:     .hidden = 1
286:         .Games(cGameName).Settings.Value("sound")=1
287:     .PuPHide = 1
288:          On Error Resume Next
289:         .Run GetPlayerHWnd
290:          If Err Then MsgBox Err.Description
291:          On Error Goto 0
292:      End With
293:      On Error Goto 0
294:
295:   PinMAMETimer.Interval=PinMAMEInterval
296:   PinMAMETimer.Enabled=1
297:   ' Nudging
298:   vpmNudge.TiltSwitch = 7
299:   vpmNudge.Sensitivity = 2
300:   vpmNudge.TiltObj = Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingShot)
301:
302:   Set bsTrough = New cvpmBallStack ' Trough handler
303:   bsTrough.InitSw 0,8,0,0,0,0,0,0
304:   bsTrough.InitKick BallRelease,90,5
305:     bsTrough.InitExitSnd SoundFX("BallRelease1",DOFContactors), SoundFX("Saucer_Empty",DOFContactors)
306:   bsTrough.Balls = 1
307:
308:   Set bsSaucer = New cvpmBallStack
309:   bsSaucer.InitSaucer sw32, 32, 0, 30
310:   bsSaucer.InitExitSnd SoundFX("Saucer_Kick",DOFContactors), SoundFX("Saucer_Empty",DOFContactors)
311:     bsSaucer.KickAngleVar=2
312:     bsSaucer.KickForceVar=4
```

Switch handlers:

```
460: Sub Drain_Hit:bsTrough.addball Drain : RandomSoundDrain Drain : End Sub
461: Sub sw32_Hit : bsSaucer.AddBall 0 : SoundSaucerLock: End Sub
462:
463: 'Drop Targets
464: Sub sw1_hit : DTHit 1 : End Sub
465: Sub sw2_hit : DTHit 2 : End Sub
466: Sub sw3_hit : DTHit 3 : End Sub
467: Sub sw4_hit : DTHit 4 : End Sub
468: Sub sw5_hit : DTHit 5 : End Sub
469:
470: 'Bumpers
471: Sub Bumper2_Hit : vpmTimer.PulseSwitch 38, 0, 0 : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
472: Sub Bumper1_Hit : vpmTimer.PulseSwitch 39, 0, 0 : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
473: Sub Bumper3_Hit : vpmTimer.PulseSwitch 40, 0, 0 : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
474:
475: 'Wire Triggers
476: Sub sw18_Hit   : Controller.Switch(18) =1 : End Sub
477: Sub sw18_UnHit : Controller.Switch(18) =0 : End Sub
478: Sub sw19_Hit   : Controller.Switch(19) =1 : End Sub
479: Sub sw19_UnHit : Controller.Switch(19) =0 : End Sub
480: Sub sw20_Hit   : Controller.Switch(20) =1 : End Sub
481: Sub sw20_UnHit : Controller.Switch(20) =0 : End Sub
482: Sub sw21_Hit   : Controller.Switch(21) =1 : End Sub
483: Sub sw21_UnHit : Controller.Switch(21) =0 : End Sub
484: Sub sw22_Hit   : Controller.Switch(22) =1 : End Sub
485: Sub sw22_UnHit : Controller.Switch(22) =0 : End Sub
486: Sub sw23_Hit   : Controller.Switch(23) =1 : End Sub
487: Sub sw23_UnHit : Controller.Switch(23) =0 : End Sub
488: Sub sw24_Hit   : Controller.Switch(24) =1 : End Sub
489: Sub sw24_UnHit : Controller.Switch(24) =0 : End Sub
490: Sub sw24a_Hit   : Controller.Switch(24) =1 : End Sub
491: Sub sw24a_UnHit : Controller.Switch(24) =0 : End Sub
492: Sub sw31_Hit   : Controller.Switch(31) =1 : End Sub
493: Sub sw31_UnHit : Controller.Switch(31) =0 : End Sub
494:
495: 'StandUp Targets
496: Sub sw17_Hit: STHit 17 :End Sub
497: Sub sw25_Hit: STHit 25 :End Sub
498: Sub sw26_Hit: STHit 26 :End Sub
499: Sub sw27_Hit: STHit 27 :End Sub
500: Sub sw28_Hit: STHit 28 :End Sub
501: Sub sw29_Hit: STHit 29 :End Sub
502:
503:
504: 'StarTrigger
505: Sub sw30_Hit   : Controller.Switch(30) =1 : End Sub
506: Sub sw30_UnHit : Controller.Switch(30) =0 : End Sub
507:
508: 'Scoring Rubber
509: Sub sw33_Hit : vpmTimer.pulseSw 33 : End Sub
```

Lamp mapping (the playfield lamps; back box lamps are drawn by the desktop and VR back glass code below):

```
511:
512: Set Lights(1)= l1
513: Set Lights(2)= l2
514: Set Lights(3)= l3
515: Set Lights(4)= l4
516: Set Lights(5)= l5
517: Set Lights(6)= l6
518: Set Lights(7)= l7
519: Set Lights(8)= l8
520: Set Lights(9)= l9
521: Set Lights(17)= l17
522: Set Lights(18)= l18
523: Set Lights(19)= l19
524: Set Lights(20)= l20
525: Set Lights(21)= l21
526: Set Lights(22)= l22
527: Set Lights(23)= l23
528: Set Lights(24)= l24
529: Set Lights(25)= l25
530: Set Lights(33)= l33
531: Set Lights(34)= l34
532: Set Lights(35)= l35
533: Set Lights(36)= l36
534: Set Lights(37)= l37
535: Set Lights(38)= l38
536: Set Lights(39)= l39
537: Set Lights(40)= l40
538: Set Lights(41)= l41
539: Set Lights(43)= l43
540: Set Lights(44)= l44
541: Set Lights(49)= l49
542: Set Lights(50)= l50
543: Set Lights(51)= l51
544: Set Lights(52)= l52
545: Set Lights(53)= l53
546: Set Lights(54)= l54
547: Set Lights(55)= l55
548: Set Lights(56)= l56
549: Set Lights(57)= l57
550: Set Lights(59)= l59
551: Set Lights(60)= l60
```

Playfield G.I. switched from lamp 13 (`UpdateMultipleLamps`):

```
646:   DTL=Controller.Lamp(13) 'GILights
647:   If DTL Then
648:     For each xx in GI_a:xx.State = 1: Flasher_S_ON.visible=1:Flasher_S_OFF.visible=0: Next
649:         For each xx in GI_b:xx.State = 1: Next
650:         For each xx in GI_Extra:xx.State = 1: Next
659:     Else
660:         For each xx in GI_a:xx.State = 0: Flasher_S_OFF.visible=1:Flasher_S_ON.visible=0: Next
661:         For each xx in GI_b:xx.State = 0: Next
662:         For each xx in GI_Extra:xx.State = 0: Next
663:     For Each xx In ShadowDT:xx.visible = False: Next
```

Lines 651-658 turn the drop target shadows on for targets that are up.

Back box lamps in the VR back glass update:

```
765:     If Controller.Lamp(11) = 0 Then: BGL11.visible=0: else: BGL11.visible=1 'Shoot Again
766:     If Controller.Lamp(13) = 0 Then: BGLit.visible=0: else: BGLit.visible=1 'Lit
767:     If Controller.Lamp(14) = 0 Then: BGL14.visible=0: else: BGL14.visible=1 '1 Player
768:     If Controller.Lamp(15) = 0 Then: BGL15.visible=0: else: BGL15.visible=1 'P1
769:     If Controller.Lamp(27) = 0 Then: BGL27.visible=0: else: BGL27.visible=1 'Match
770:     If Controller.Lamp(29) = 0 Then: BGL29.visible=0: else: BGL29.visible=1 'High Score to Date
771:     If Controller.Lamp(30) = 0 Then: BGL30.visible=0: else: BGL30.visible=1  '2 Players
772:     If Controller.Lamp(31) = 0 Then: BGL31.visible=0: else: BGL31.visible=1 'P2
773:     If Controller.Lamp(45) = 0 Then: BGL45.visible=0: else: BGL45.visible=1 'Game Over
774:     If Controller.Lamp(45) = 0 Then: BGIL45.visible=1: else: BGIL45.visible=0 'BIP
775:     If Controller.Lamp(46) = 0 Then: BGL46.visible=0: else: BGL46.visible=1 '3 Players
776:     If Controller.Lamp(47) = 0 Then: BGL47.visible=0: else: BGL47.visible=1 'P3
777:     If Controller.Lamp(61) = 0 Then: BGL61.visible=0: else: BGL61.visible=1 'Tilt
778:     If Controller.Lamp(62) = 0 Then: BGL62.visible=0: else: BGL62.visible=1 '4 Players
779:     If Controller.Lamp(63) = 0 Then: BGL63.visible=0: else: BGL63.visible=1 'P4
```

Slingshots:

```
1004: Sub RightSlingShot_Slingshot
1005:   RS.VelocityCorrect(activeball)
1006:   vpmTimer.pulseSw 36
1007:     RandomSoundSlingshotLeft sling1
1023: Sub LeftSlingShot_Slingshot
1024:   LS.VelocityCorrect(activeball)
1025:   vpmTimer.pulseSw 37
1026:     RandomSoundSlingshotRight sling2
```

Drop target bank:

```
2161:
2162: DT1 = Array(sw1, sw1a, sw1p, 1, 0, False)
2163: DT2 = Array(sw2, sw2a, sw2p, 2, 0, False)
2164: DT3 = Array(sw3, sw3a, sw3p, 3, 0, False)
2165: DT4 = Array(sw4, sw4a, sw4p, 4, 0, False)
2166: DT5 = Array(sw5, sw5a, sw5p, 5, 0, False)
2167:
2168: Dim DTArray
```

The script binds the outhole (8) and the Grotto saucer (32) through its ball stacks and fires them from outputs 7 and 8; it raises all five drop targets from output 13 and rings the knocker from 6. Its bumpers and slingshots are table objects that kick by themselves, so it binds no coil to outputs 9-12 or 14 and leaves `SolCallback(9)` to `(11)` empty. It writes no switch 34 or 35, and nothing above 40.
