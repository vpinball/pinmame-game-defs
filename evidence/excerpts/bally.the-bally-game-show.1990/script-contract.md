# Known-working script - the Game Show controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "The Bally Game Show (Bally 1990).vpx", SHA-256 afd6599e1c4b04ddb5e7323b7378742a0338be599dc2ec38d23d151ee66a22eb`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
9: Const cGameName="gs_l4",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
10:
11: LoadVPM "01550000", "s11.vbs", 3.26
...
28: SolCallback(1) = "bsTrough.SolIn"
29: SolCallback(2) = "bsTrough.SolOut"
30: SolCallback(5) = "bsL.SolOut"
31: SolCallback(7) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
32: SolCallback(8) = "dtCar.SolDropUp"
33: SolCallback(9) = "PFGI"
34: SolCallback(10) = "SolDIV"
35: SolCallback(11) = "SetLamp 111,"
36: SolCallback(13) = "vpmSolSound SoundFX(""Bell"",DOFContactors),"
37: SolCallback(14) = "VukTopPop"
38:
39: SolCallback(26) = "SetLamp 126,"
40: SolCallback(27) = "SetLamp 127,"
41: SolCallback(28) = "SetLamp 128,"
42: SolCallback(29) = "SetLamp 129,"
43:
44: SolCallback(sLRFlipper) = "SolRFlipper"
45: SolCallback(sLLFlipper) = "SolLFlipper"
...
47: Sub SolLFlipper(Enabled)
48:      If Enabled Then
49:          PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd
50:      Else
51:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart
52:      End If
53:   End Sub
54:
55: Sub SolRFlipper(Enabled)
56:      If Enabled Then
57:          PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd
58:      Else
59:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart
60:      End If
61: End Sub
62: '**********************************************************************************************************
...
68: Sub PFGI(Enabled)
69: 	If Enabled Then
70: 		dim xx, i
71: 		For each xx in GI:xx.State = 0: Next
72:         PlaySound "fx_relay"
73:         Diodes.Enabled = 0
74:         For each i in bd(0):SetLamp i, 0:Next
75:         For each i in bd(1):SetLamp i, 0:Next
76:         For each i in bd(2):SetLamp i, 0:Next
77: 	Else
78: 		For each xx in GI:xx.State = 1: Next
79:         PlaySound "fx_relay"
80:         Diodes.Enabled = 1
81: 	End If
82: End Sub
83:
84: Sub SolDIV(Enabled)
85: 	If Enabled Then
86: 		LockGate.Open = 1
87:         PlaySound "Diverter"
88: 	Else
89: 		LockGate.Open = 0
90:         PlaySound "Diverter"
91: 	End If
92: End Sub
...
94: 'Backwall diodes
95: Dim bd(2)
96: Dim bdCount:bdCount = 0
97:
98: bd(0) = Array(133, 136, 139, 142, 145)
99: bd(1) = Array(131, 134, 137, 140, 143, 146)
100: bd(2) = Array(132, 135, 138, 141, 144)
101:
102: Sub Diodes_Timer
103:     Dim i
104:     Select Case bdCount
105:         Case 0:For each i in bd(0):SetLamp i, 1:Next
106:             For each i in bd(2):SetLamp i, 0:Next
107:         Case 1:For each i in bd(1):SetLamp i, 1:Next
108:             For each i in bd(0):SetLamp i, 0:Next
109:         Case 2:For each i in bd(2):SetLamp i, 1:Next
110:             For each i in bd(1):SetLamp i, 0:Next
111:     End Select
112:     bdCount = bdCount + 1
113:     If bdCount> 2 Then bdCount = 0
114: End Sub
...
131: 		.HandleKeyboard=0
132: 		.ShowDMDOnly=1
133: 		.ShowFrame=0
134: 		.ShowTitle=0
135:         .hidden = 1
136:          On Error Resume Next
137:          .Run GetPlayerHWnd
138:          If Err Then MsgBox Err.Description
139:          On Error Goto 0
140:      End With
141:      On Error Goto 0
142:
143:     PinMAMETimer.Interval = PinMAMEInterval
144:     PinMAMETimer.Enabled = 1
145:
146:     vpmNudge.TiltSwitch = swTilt
...
150:     Set bsTrough = New cvpmBallStack
151:         bsTrough.InitSw 10, 11, 12, 0, 0, 0, 0, 0
152:         bsTrough.InitKick BallRelease, 80, 6
153:         bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
154:         bsTrough.Balls = 2
155:
156:     Set bsL = New cvpmBallStack
157:         bsL.InitSaucer sw23, 23, 0, 21
158:         bsL.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
159:         bsL.KickForceVar = 3
160:
161:     Set dtCar = New cvpmDropTarget
162:         dtCar.InitDrop sw39, 39
163:         dtCar.initsnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)
...
175: Sub Table1_KeyDown(ByVal KeyCode)
176:
177:  	If Keycode = LeftFlipperKey then Controller.Switch(58) = 1
178:  	If Keycode = RightFlipperKey then Controller.Switch(57) = 1
179: 	If keycode = PlungerKey Then Plunger.Pullback:playsound"plungerpull"
180: 	If KeyDownHandler(keycode) Then Exit Sub
181: End Sub
182:
183: Sub Table1_KeyUp(ByVal KeyCode)
184:
185:  	If Keycode = LeftFlipperKey then Controller.Switch(58) = 0
186:  	If Keycode = RightFlipperKey then Controller.Switch(57) = 0
187: 	If keycode = PlungerKey Then Plunger.Fire:PlaySound"plunger"
188:  	If KeyUpHandler(keycode) Then Exit Sub
189: End Sub
...
194: Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
195: Sub sw23_Hit:bsL.AddBall Me : playsound "rollover": End Sub
...
201:  Sub TopVUK_Hit()
202: 	Stopsound"Subway"
203: 	playsound"popper_ball"
204:  	TopVUK.Enabled=FALSE
205: 	Controller.switch (21) = True
206:  End Sub
207:
208:  Sub VukTopPop(enabled)
209: 	if(enabled and Controller.switch (21)) then
210: 		playsound SoundFX("Popper",DOFContactors)
211: 		TopVUK.DestroyBall
212:  		Set raiseball = TopVUK.CreateBall
213:  		raiseballsw = True
214:  		TopVukraiseballtimer.Enabled = True
215: 		TopVUK.Enabled=TRUE
216:  		Controller.switch (21) = False
217: 	else
218: 		PlaySound "Popper"
219: 	end if
220: End Sub
221:
222:  Sub TopVukraiseballtimer_Timer()
223:  	If raiseballsw = True then
224:  		raiseball.z = raiseball.z + 10
225:  		If raiseball.z > 190 then
226:  			'msgbox ("Over")
227:  			TopVUK.Kick 180, 10
228:  			Set raiseball = Nothing
229:  			TopVukraiseballtimer.Enabled = False
230:  			raiseballsw = False
231: 			PlaySound "Wire Ramp"
232:  		End If
233:  	End If
234:  End Sub
...
237:  Sub Sw39_Dropped:dtCar.Hit 1 :End Sub
...
240: Sub sw14_Hit:Controller.Switch(14) = 1 : playsound"rollover" : End Sub
241: Sub sw14_Unhit:Controller.Switch(14) = 0:End Sub
242: Sub sw17_Hit:Controller.Switch(17) = 1 : playsound"rollover" : End Sub
243: Sub sw17_Unhit:Controller.Switch(17) = 0:End Sub
244: Sub sw18_Hit:Controller.Switch(18) = 1 : playsound"rollover" : End Sub
245: Sub sw18_Unhit:Controller.Switch(18) = 0:End Sub
246: Sub sw19_Hit:Controller.Switch(19) = 1 : playsound"rollover" : End Sub
247: Sub sw19_Unhit:Controller.Switch(19) = 0:End Sub
248: Sub sw45_Hit:Controller.Switch(45) = 1 : playsound"rollover" : End Sub
249: Sub sw45_UnHit:Controller.Switch(45) = 0:End Sub
250: Sub sw46_Hit:Controller.Switch(46) = 1 : playsound"rollover" : End Sub
251: Sub sw46_UnHit:Controller.Switch(46) = 0:End Sub
252: Sub sw47_Hit:Controller.Switch(47) = 1 : playsound"rollover" : End Sub
253: Sub sw47_UnHit:Controller.Switch(47) = 0:End Sub
254: Sub sw48_Hit:Controller.Switch(48) = 1 : playsound"rollover" : End Sub
255: Sub sw48_UnHit:Controller.Switch(48) = 0:End Sub
...
258: Sub sw16_Hit:Controller.Switch(16) = 1 : playsound"Subway" : End Sub
259: Sub sw16_Unhit:Controller.Switch(16) = 0:End Sub
...
262: Sub sw20_Hit:vpmTimer.PulseSw 20:End Sub
263: Sub sw25_Hit:vpmTimer.PulseSw 25:End Sub
264: Sub sw26_Hit:vpmTimer.PulseSw 26:End Sub
265: Sub sw41_Hit:vpmTimer.PulseSw 41:End Sub
266: Sub sw43_Hit:vpmTimer.PulseSw 43:End Sub
...
269: Sub sw27_Hit:vpmTimer.PulseSw 27:End Sub
270: Sub sw28_Hit:vpmTimer.PulseSw 28:End Sub
271: Sub sw29_Hit:vpmTimer.PulseSw 29:End Sub
272: Sub sw30_Hit:vpmTimer.PulseSw 30:End Sub
273: Sub sw31_Hit:vpmTimer.PulseSw 31:End Sub
274: Sub sw32_Hit:vpmTimer.PulseSw 32:End Sub
275: Sub sw33_Hit:vpmTimer.PulseSw 33:End Sub
276: Sub sw34_Hit:vpmTimer.PulseSw 34:End Sub
277: Sub sw35_Hit:vpmTimer.PulseSw 35:End Sub
278: Sub sw36_Hit:vpmTimer.PulseSw 36:End Sub
279: Sub sw37_Hit:vpmTimer.PulseSw 37:End Sub
...
282: Sub sw42_Spin:vpmTimer.PulseSw 42 : playsound"fx_spinner" : End Sub
...
285: Sub Bumper1_Hit : vpmTimer.PulseSw(60) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
286: Sub Bumper2_Hit : vpmTimer.PulseSw(61) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
287: Sub Bumper3_Hit : vpmTimer.PulseSw(62) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
...
329:     NFadeL 1, l1
330:     NFadeL 2, l2
331:     NFadeL 3, l3
332:     NFadeL 4, l4
333:     NFadeL 5, l5
334:     NFadeL 6, l6
335:     NFadeL 7, l7
336:     NFadeL 8, l8
337:     NFadeL 9, l9
338:     NFadeL 10, l10
339:     NFadeL 11, l11
340:     NFadeL 12, l12
341:     NFadeL 13, l13
342:     NFadeL 14, l14
343:     NFadeL 15, l15
344:     NFadeL 16, l16
345:     NFadeL 17, l17
346:     NFadeL 18, l18
347:     NFadeL 19, l19
348:     NFadeL 20, l20
349:     NFadeL 21, l21
350:     NFadeL 22, l22
351:     NFadeL 23, l23
352:     NFadeL 24, l24
353:     NFadeL 25, l25
354:     NFadeL 26, l26
355:     NFadeL 27, l27
356:     NFadeL 28, l28
357:     NFadeL 29, l29
358:     NFadeL 30, l30
359:     NFadeL 31, l31
360:     NFadeL 32, l32
361:     NFadeL 33, l33
362:     NFadeL 34, l34
363:     NFadeL 35, l35
364:     NFadeL 36, l36
365:     NFadeL 37, l37
366:     NFadeL 38, l38
367:     NFadeL 39, l39
368:     NFadeL 40, l40
369:     NFadeL 41, l41
370:     NFadeL 42, l42
371:     NFadeL 43, l43
372:     Flash 44, F44 'Car BackWall
373:     NFadeL 45, l45
374:     NFadeL 46, l46
375:     NFadeL 47, l47
376:     NFadeL 48, l48
377:     NFadeL 49, l49
378:     NFadeL 50, l50
379:     NFadeL 51, l51
380:     NFadeL 52, l52
381:     NFadeL 53, l53
382:     NFadeL 54, l54
383:     NFadeLm 55, l55
384:     Flash 55, F55 'BackWall dollar sign
385:     NFadeLm 56, l56
386:     Flash 56, F56 'BackWall dollar sign
387:     NFadeLm 57, l57
388:     Flash 57, F57 'BackWall dollar sign
389:     NFadeL 58, l58
390:     NFadeL 59, l59
391:     NFadeL 60, l60
392:     NFadeL 61, l61
393:     NFadeL 62, l62
394:     NFadeL 63, l63
395:     NFadeL 64, l64
396:
397: 'Solenoid Controlled Flashers
398:
399: 	NFadeLm 111, S111
400:     NFadeL 111, S111a
401:
402: 	NFadeObjm 126, P126, "dome2_0_yellowON", "dome2_0_yellow"
403: 	Flash 126, F126
404:
405: 	NFadeLm 127, S127
406:     NFadeL 127, S127a
407:
408: 	NFadeLm 128, S128
409:     NFadeL 128, S128a
410:
411:     NFadeObjm 129, P129, "dome2_0_redON", "dome2_0_red"
412: 	NFadeL 129, S129
...
630: Sub RightSlingShot_Slingshot
631: 	vpmTimer.PulseSw 64
...
648: Sub LeftSlingShot_Slingshot
649: 	vpmTimer.PulseSw 63
```
