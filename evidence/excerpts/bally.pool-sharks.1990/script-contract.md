# Known-working script - the Pool Sharks controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "Pool Sharks (Bally 1990).vpx", SHA-256 abd5f8b9e3ef2e1978fcb3ab7ccbe817265b05a1851ce7b92c1c996e2ce526e6`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
7: Const BallSize = 50
8: Const BallMass = 1.1
...
17: Const cGameName = "pool_l7"
18:
19: Const UseSolenoids = 2 'Fastflips enabled
20: Const UseLamps = 0
21: Const UseGI = 0
22: Const UseSync = 0 'set it to 1 if the table runs too fast
23: Const HandleMech = 0
...
44: LoadVPM "01550000", "S11.vbs", 3.26
...
77:     vpmNudge.TiltSwitch = swTilt
...
82:     Set bsTrough = New cvpmBallStack
83:     With bsTrough
84:         .InitSw 10, 11, 12, 0, 0, 0, 0, 0
85:         .InitKick BallRelease, 90, 6
86:         .InitExitSnd SoundFX("fx_ballrel", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
87:         .Balls = 2
88:     End With
89:
90:     ' Shark eject
91:     set bsSharkEject = new cvpmBallStack
92:     bsSharkEject.InitSaucer sw31, 31, 165, 10
93:     bsSharkEject.InitExitSnd SoundFX("fx_kicker", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
94:
95:     ' Top eject
96:     set bsTopEject = new cvpmBallStack
97:     bsTopEject.InitSaucer sw34, 34, 305, 10
98:     bsTopEject.InitExitSnd SoundFX("fx_kicker", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
99:
100:     ' HOT Targets
101:     Set dtHOT = New cvpmDropTarget
102:     dtHOT.InitDrop Array(sw17, sw18, sw19), Array(17, 18, 19) 'switch nummern im array
103:     dtHOT.initsnd SoundFX("", DOFDropTargets), SoundFX("fx_resetdrop", DOFContactors)
104:     dtHOT.CreateEvents "dtHOT"
105:
106:     ' SHOT Targets
107:     Set dtSHOT = New cvpmDropTarget
108:     dtSHOT.InitDrop Array(sw20, sw21, sw22, sw23), Array(20, 21, 22, 23) 'switch nummern im array
109:     dtSHOT.initsnd SoundFX("", DOFDropTargets), SoundFX("fx_resetdrop", DOFContactors)
110:     dtSHOT.CreateEvents "dtSHOT"
111:
112:     ' Captive Ball
113:     Set cbCaptive = New cvpmCaptiveBall
114:     cbCaptive.InitCaptive CaptiveTrigger, CaptiveWall, CaptiveKicker, 40
115:     cbCaptive.Start
116:     cbCaptive.ForceTrans = 1.8
117:     cbCaptive.MinForce = 3.5
118:     cbCaptive.CreateEvents "cbCaptive"
119:
120:     ' Init diverters
121:     Diverter.IsDropped = 1
122:     Controller.Switch(33) = 0
...
129:     vpmTimer.AddTimer 2000, "GiOn '"
...
145:     If vpmKeyDown(keycode)Then Exit Sub
146: End Sub
147:
148: Sub table1_KeyUp(ByVal Keycode)
149:     If vpmKeyUp(keycode)Then Exit Sub
...
165:     vpmTimer.PulseSw 39
...
183:     vpmTimer.PulseSw 40
...
197: Sub Bumper1_Hit:vpmTimer.PulseSw 36:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, -0.01:End Sub
198: Sub Bumper2_Hit:vpmTimer.PulseSw 35:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.03:End Sub
199: Sub Bumper3_Hit:vpmTimer.PulseSw 37:PlaySound SoundFX("fx_bumper", DOFContactors), 0, 1, 0.02:End Sub
200:
201: ' Drain & Saucers
202: Sub Drain_Hit:Playsound "fx_drain":bsTrough.AddBall Me:End Sub
203: Sub sw31_Hit:PlaySound "fx_kicker_enter", 0, 1, 0.04:bsSharkEject.AddBall 0:End Sub
204: Sub sw34_Hit:PlaySound "fx_kicker_enter", 0, 1, 0.05:bsTopEject.AddBall 0:End Sub
205:
206: ' Rollovers
207: Sub sw13_Hit:Controller.Switch(13) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
208: Sub sw13_UnHit:Controller.Switch(13) = 0:End Sub
209:
210: Sub sw14_Hit:Controller.Switch(14) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
211: Sub sw14_UnHit:Controller.Switch(14) = 0:End Sub
212:
213: Sub sw15_Hit:Controller.Switch(15) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
214: Sub sw15_UnHit:Controller.Switch(15) = 0:End Sub
215:
216: Sub sw16_Hit:Controller.Switch(16) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
217: Sub sw16_UnHit:Controller.Switch(16) = 0:End Sub
218:
219: Sub sw41_Hit:Controller.Switch(41) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
220: Sub sw41_UnHit:Controller.Switch(41) = 0:End Sub
221:
222: Sub sw44_Hit:Controller.Switch(44) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
223: Sub sw44_UnHit:Controller.Switch(44) = 0:End Sub
224:
225: Sub sw15_Hit:Controller.Switch(15) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
226: Sub sw15_UnHit:Controller.Switch(15) = 0:End Sub
227:
228: Sub sw28_Hit:Controller.Switch(28) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
229: Sub sw28_UnHit:Controller.Switch(28) = 0:End Sub
230:
231: Sub sw29_Hit:Controller.Switch(29) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
232: Sub sw29_UnHit:Controller.Switch(29) = 0:End Sub
233:
234: Sub sw30_Hit:Controller.Switch(30) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
235: Sub sw30_UnHit:Controller.Switch(30) = 0:End Sub
236:
237: Sub sw24_Hit:Controller.Switch(24) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
238: Sub sw24_UnHit:Controller.Switch(24) = 0:End Sub
239:
240: Sub sw32_Hit:Controller.Switch(32) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
241: Sub sw32_UnHit:Controller.Switch(32) = 0:End Sub
242:
243: Sub sw42_Hit:Controller.Switch(42) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
244: Sub sw42_UnHit:Controller.Switch(42) = 0:End Sub
245:
246: Sub sw43_Hit:Controller.Switch(43) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
247: Sub sw43_UnHit:Controller.Switch(43) = 0:End Sub
248:
249: 'Targets
250: Sub sw25_Hit:vpmTimer.PulseSw 25:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
251: Sub sw26_Hit:vpmTimer.PulseSw 26:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
252: Sub sw27_Hit:vpmTimer.PulseSw 27:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
253: Sub sw38_Hit:vpmTimer.PulseSw 38:PlaySound SoundFX("fx_target", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
254:
255: 'Droptargets (only sound effect)
256:
257: Sub sw17_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
258: Sub sw18_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
259: Sub sw19_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
260: Sub sw20_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
261: Sub sw21_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
262: Sub sw22_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
263: Sub sw23_Hit:PlaySound SoundFX("fx_droptarget", DOFDropTargets), 0, 1, pan(ActiveBall):End Sub
...
269: SolCallback(1) = "bsTrough.SolIn"
270: SolCallback(2) = "bsTrough.SolOut"
271: SolCallback(3) = "dtHOT.SolDropUp"
272: SolCallback(4) = "dtSHOT.SolDropUp"
273: SolCallback(5) = "bsTopEject.SolOut"
274: SolCallBack(6) = "SolDivert"
275: SolCallback(7) = "VpmSolSound SoundFX(""fx_knocker"",DOFKnocker),"
276: SolCallback(8) = "bsSharkEject.SolOut"
277: SolCallback(10) = "SolGi" 'playfield gi
278: SolCallBack(13) = "SharkMouth"
279: SolCallback(23) = "vpmNudge.SolGameOn"
280:
281: ' Flashers
282:
283: SolCallback(9) = "SetLamp 100,"
284: SolCallback(15) = "SetLamp 115,"
285: SolCallback(25) = "SetLamp 125,"
286: SolCallback(26) = "SetLamp 126,"
287: SolCallback(27) = "SetLamp 127,"
288: SolCallback(28) = "SetLamp 128,"
289: SolCallback(29) = "SetLamp 129,"
290: SolCallback(30) = "SetLamp 130,"
291: SolCallback(31) = "SetLamp 131,"
292: SolCallback(32) = "SetLamp 132,"
293:
294: 'Solenoid Subs
295:
296: Sub SolDivert(Enabled)
297:     If Enabled Then
298:         If Diverter.IsDropped Then
299:             Controller.Switch(33) = 1
300:             Diverter.IsDropped = 0
301:         Else
302:             Controller.Switch(33) = 0
303:             Diverter.IsDropped = 1
304:         End If
305:     End If
306: End Sub
307:
308: Sub SharkMouth(Enabled)
309:     If Enabled Then
310:         SharkFlipper.RotateToEnd
311:     Else
312:         SharkFlipper.RotateToStart
313:     End If
314: End Sub
315:
316: Sub SolGi(enabled)
317:     If enabled Then
318:         GiOff
319:     Else
320:         GiOn
321:     End If
322: End Sub
323:
324: Sub GiON
325:     For each x in aGiLights
326:         x.State = 1
327:     Next
328: End Sub
329:
330: Sub GiOFF
331:     For each x in aGiLights
332:         x.State = 0
333:     Next
334: End Sub
...
340: SolCallback(sLRFlipper) = "SolRFlipper"
341: SolCallback(sLLFlipper) = "SolLFlipper"
...
382:
383: Sub LampTimer_Timer()
384:     Dim chgLamp, num, chg, ii
385:     chgLamp = Controller.ChangedLamps
386:     If Not IsEmpty(chgLamp)Then
387:         For ii = 0 To UBound(chgLamp)
388:             FadingState(chgLamp(ii, 0)) = chgLamp(ii, 1) + 3 'fading step
389:         Next
390:     End If
391:     UpdateLamps
392:     UpdateLeds
393: End Sub
394:
395: Sub UpdateLamps
396:     ' playfield lights
397:     Lamp 1, li1
398:     Lamp 2, li2
399:     Lamp 3, li3
400:     Lamp 4, li4
401:     Lamp 5, li5
402:     Lamp 6, li6
403:     Lamp 7, li7
404:     Lamp 8, li8
405:     Lamp 9, li9
406:     Lamp 10, li10
407:     Lamp 11, li11
408:     Lamp 12, li12
409:     Lamp 13, li13
410:     Lamp 14, li14
411:     Lamp 15, li15
412:     Lamp 16, li16
413:     Lamp 17, li17
414:     Lamp 18, li18
415:     Lamp 19, li19
416:     Lamp 20, li20
417:     Lamp 21, li21
418:     Lamp 22, li22
419:     Lamp 23, li23
420:     Lamp 24, li24
421:     Lamp 25, li25
422:     Lamp 26, li26
423:     Lamp 27, li27
424:     Lamp 28, li28
425:     Lamp 29, li29
426:     Lamp 30, li30
427:     Lamp 31, li31
428:     Lamp 32, li32
429:     Lamp 33, li33
430:     Lamp 34, li34
431:     Lamp 35, li35
432:     Lamp 36, li36
433:     Lamp 37, li37
434:     Lamp 38, li38
435:     Lamp 39, li39
436:     Lamp 40, li40
437:     Lamp 41, li41
438:     Lamp 42, li42
439:     Lamp 43, li43
440:     Lamp 44, li44
441:     Lamp 45, li45
442:     Lamp 46, li46
443:     Lamp 47, li47
444:     Lamp 48, li48
445:     Lamp 49, li49
446:     Lamp 50, li50
447:     Lamp 51, li51
448:     Lamp 52, li52
449:     Lamp 53, li53
450:     Lamp 54, li54
451:     Lamp 55, li55
452:     Lamp 56, li56
453:     Lamp 57, li57
454:     Lamp 58, li58
455:     Lamp 59, li59
456:     Lamp 60, li60
457:     Lamp 61, li61
458:     Lamp 62, li62
459:     Lamp 63, li63
460:     Lamp 64, li64
461:
462:     'Flashers
463:     Lampm 100, f9a
464:     Lampm 100, f9b
465:     Lamp 100, f9
466:     Lampm 115, f15a
467:     Lampm 115, f15b
468:     Lamp 115, f15
469:     Lampm 125, f25a
470:     Lamp 125, f25
471:     Lampm 126, f26a
472:     Lamp 126, f26
473:     Lampm 127, f27a
474:     Lamp 127, f27
475:     Lampm 128, f28a
476:     Lamp 128, f28
477:     Lampm 129, f29a
478:     Lamp 129, f29
479:     Lampm 130, f30a
480:     Lamp 130, f30
481:     Lampm 131, f31a
482:     Lamp 131, f31
483:     Lampm 132, f32a
484:     Lampm 132, f32b
485:     Lampm 132, f32c
486:     Lamp 132, f32
```
