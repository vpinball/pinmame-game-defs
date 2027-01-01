# Known-working script - the Big Guns controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "Big Guns (Williams 1987).vpx", SHA-256 b968fcd5816348c0ba13bab9d3dd015d3ec4b4fc0b8ebdd4cfe314d52244f5d8`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
9: Const cGameName="bguns_l8",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SCoin="coin"
...
11: LoadVPM "00990300", "S11.VBS", 3.36
...
17: SolCallback(1)="bsTrough.SolIn"
18: SolCallback(2)="bsTrough.SolOut"
19: SolCallback(3)="SolTowerPopper"
20: SolCallback(4)="bsLeftEject.SolOut"
21: SolCallback(5)="bsRightEject.SolOut"
22: SolCallback(6)="bsLeftCannon.SolOut"
23: SolCallback(7)="bsRightCannon.SolOut"
24: SolCallback(8)="vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
25: SolCallback(13)="dtr.SolDropUp"
26: SolCallback(14)="FF"
27: SolCallback(17)="KingChamber"'Backbox Kicker (King's Chamber)
28:
29: SolCallback(18) = "SolAPlunger"
30: SolCallBack(19) = "SolFlipperDiverter"
31: SolCallback(20)="dtl.SolDropUp"
32:
33: 	SolCallback(sLRFlipper) = "SolRFlipper"
34: 	SolCallback(sLLFlipper) = "SolLFlipper"
35:
36: 	Sub SolLFlipper(Enabled)
37: 		 If Enabled Then
38: 			 PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd:LeftFlipper1.RotateToEnd
39: 		 Else
40: 			 PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart:LeftFlipper1.RotateToStart
41: 		 End If
42: 	  End Sub
43:
44: 	Sub SolRFlipper(Enabled)
45: 		 If Enabled Then
46: 			 PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd:RightFlipper1.RotateToEnd
47: 		 Else
48: 			 PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart:RightFlipper1.RotateToStart
49: 		 End If
50: 	End Sub
...
55: SolCallback(9)= "LGI"	'Left GI Relay
56: SolCallback(10)= "RGI"	'Right GI Relay
...
59: SolCallback(15)= "vpmFlasher Flasher15,"'Playfield Invincible
60: SolCallback(25)= "vpmFlasher solenoid25,"'Playfield Back Panel
61: SolCallback(26)= "vpmFlasher Array(Flasher26,Flasher26b),"  'Lower Left / Queen Backglass
62: SolCallback(27)= "vpmFlasher Flasher27,"  'Lower Right
63: SolCallback(29)= "vpmFlasher Flasher29,"  'Left Cannon
64: SolCallback(30)= "vpmFlasher Flasher30,"  'Right Cannon
65: SolCallback(31)= "vpmFlasher Flasher31,"'Left Troll Playfield
66: SolCallback(32)= "vpmFlasher Flasher32,"'Right Troll Playfield
67:
68: 'Backglass ONLY
69: 'SolCallback(11)=			'Backbox GI Relay
70: 'SolCallback(16)=           'Backbox Top Flasher
71: SolCallback(28)= "vpmFlasher Flasher28b,"	'Mini Playfield
...
81: Sub SolFlipperDiverter(enabled)
82: 	If Enabled Then
83: 		 PlaySound SoundFX("fx_Flipperup",DOFContactors):Flipper3.RotateToEnd
84: 	Else
85: 		 PlaySound SoundFX("fx_Flipperdown",DOFContactors):Flipper3.RotateToStart
86: 	End If
87: End Sub
88:
89: Sub SolAPlunger(enabled)
90:     If enabled Then
91:        Plunger1.Fire
92:        PlaySound SoundFX("Popper",DOFContactors)
93:     Else
94:        Plunger1.PullBack
95:     End If
96: End Sub
97:
98: Sub SolTowerPopper(Enabled)
99: 	If Enabled Then
100: 		bsPopper.ExitSol_On
101: 		Kicker5.DestroyBall
102: 	End If
103: End Sub
...
106: Sub FF(Enabled)
107: 	If Enabled Then
108: 		If ForceField.IsDropped Then
109: 			Controller.Switch(15)=0
110: 			ForceField.IsDropped=0
111: 			L6a.visible=1
112: 			CenterPost.transz = 23
113: 			Playsound SoundFX("Centerpost_Up",DOFContactors)
114: 		Else
115: 			ForceField.IsDropped=1
116: 			Controller.Switch(15)=1
117: 			L6a.visible=0
118: 			CenterPost.transz = 0
119: 			Playsound SoundFX("Centerpost_Down",DOFContactors)
120: 		End If
121: 	End If
122: End Sub
123:
124: Sub LGI(Enabled)
125: 	If Enabled Then
126: 	'*****GI Lights Off
127: 		dim xx
128: 		For each xx in GIL:xx.State = 1: Next
129: 	Else
130: 		For each xx in GIL:xx.State = 2: Next
131: 	End if
132:  End Sub
133:
134: Sub RGI(Enabled)
135: 	If Enabled Then
136: 	'*****GI Lights Off
137: 		dim xxx
138: 		For each xxx in GIR:xxx.State = 1: Next
139: 	Else
140: 		For each xxx in GIR:xxx.State = 2: Next
141: 	End if
142:  End Sub
...
180: 	vpmNudge.TiltSwitch = swTilt
...
186: 	bsTrough.InitSw 10,11,12,13,0,0,0,0
187: 	bsTrough.InitKick BallRelease,50,7
188: 	bsTrough.InitExitSnd SoundFX("BallRelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
189: 	bsTrough.Balls = 3
...
191: 	set bsLeftCannon = new cvpmBallStack
192: 	bsLeftCannon.InitSw 0,37,0,0,0,0,0,0
193: 	bsLeftCannon.InitKick Kicker7,32,20
194: 	bsLeftCannon.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
195:
196: 	set bsRightCannon = new cvpmBallStack
197: 	bsRightCannon.InitSw 0,38,0,0,0,0,0,0
198: 	bsRightCannon.InitKick Kicker8,-35,20
199: 	bsRightCannon.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
200:
201: 	set bsLeftEject = new cvpmBallStack
202: 	bsLeftEject.InitSaucer Kicker3,35,107,8
203: 	bsLeftEject.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
204:
205: 	set bsRightEject = new cvpmBallStack
206: 	bsRightEject.InitSaucer Kicker4,36,267,8
207: 	bsRightEject.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
208:
209: 	Set dtL = New cvpmDropTarget
210: 	dtL.InitDrop Array(sw17,sw18,sw19),Array(17,18,19)
211: 	dtL.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)
212:
213: 	Set dtR = New cvpmDropTarget
214: 	dtR.InitDrop Array(sw20,sw21,sw22),Array(20,21,22)
215: 	dtR.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)
216:
217: 	Set bsPopper = new cvpmBallStack
218: 	bsPopper.InitSw 0,57,0,0,0,0,0,0
219: 	bsPopper.InitKick Kicker9,323,15
220: 	bsPopper.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
221:
222: Kicker6.CreateBall.Image="Red"
223: Plunger1.Pullback
224: ForceField.IsDropped=1
225: Controller.Switch(15)=1
...
232: Sub Table1_KeyUp(ByVal keycode)
233: 	If keycode=leftflipperkey then controller.switch(52)=0
234: 	If keycode=rightflipperkey then controller.switch(53)=0
235: 	If KeyUpHandler(keycode) Then Exit Sub
236: 	If keycode = PlungerKey Then Plunger.Fire:PlaySound"plunger"
237: End Sub
238:
239: Sub Table1_KeyDown(ByVal keycode)
240: 	If keycode=leftflipperkey then controller.switch(52)=1
241: 	If keycode=rightflipperkey then controller.switch(53)=1
242: 	If KeyDownHandler(keycode) Then Exit Sub
243: 	If keycode = PlungerKey Then Plunger.Pullback:playsound"plungerpull"
244: End Sub
...
248: Sub Drain_Hit:playsound"drain":bsTrough.addball me:End Sub
249:
250: Sub Kicker1_Hit:bsLeftCannon.AddBall Me:End Sub
251: Sub Kicker2_Hit:bsRightCannon.AddBall Me:End Sub
252: Sub Kicker3_Hit:bsLeftEject.AddBall 0:End Sub
253: Sub Kicker4_Hit:bsRightEject.AddBall 0:End Sub
254: Sub Kicker5_Hit:bsPopper.AddBall 0:End Sub
255:
256: Sub Kicker7_Hit:bsLeftCannon.AddBall Me:End Sub
257: Sub Kicker8_Hit:bsRightCannon.AddBall Me:End Sub
258:
259: Sub Kicker10_Hit:bsLeftCannon.AddBall Me:End Sub
260: Sub Kicker11_Hit:bsrighteject.addball Me:End Sub
...
264: Sub sw25_Hit:vpmTimer.PulseSw 25 :End Sub
265: Sub sw26_Hit:vpmTimer.PulseSw 26 :End Sub
266: Sub sw27_Hit:vpmTimer.PulseSw 27 :End Sub
267: Sub sw28_Hit:vpmTimer.PulseSw 28 :End Sub
268: Sub sw29_Hit:vpmTimer.PulseSw 29 :End Sub
269: Sub sw30_Hit:vpmTimer.PulseSw 30 :End Sub
270: Sub sw31_Hit:vpmTimer.PulseSw 31 :End Sub
271: Sub sw32_Hit:vpmTimer.PulseSw 32 :End Sub
272: Sub sw33_Hit:vpmTimer.PulseSw 33 :End Sub
273: Sub sw34_Hit:vpmTimer.PulseSw 34 :End Sub
274: Sub sw39_Hit:vpmTimer.PulseSw 39 :End Sub
275: Sub sw40_Hit:vpmTimer.PulseSw 40 :End Sub
276: Sub sw58_Hit:vpmTimer.PulseSw 58 :End Sub
...
279:  Sub Sw17_Hit: dtL.Hit 1 : End Sub
280:  Sub Sw18_Hit: dtL.Hit 2 : End Sub
281:  Sub Sw19_Hit: dtL.Hit 3 : End Sub
282:
283:  Sub Sw20_Hit: dtR.Hit 1 : End Sub
284:  Sub Sw21_Hit: dtR.Hit 2 : End Sub
285:  Sub Sw22_Hit: dtR.Hit 3 : End Sub
...
289: Sub sw23_Hit:Controller.Switch(23)=1 :playsound"rollover" : End Sub
290: Sub sw23_unHit:Controller.Switch(23)=0:End Sub
291: Sub sw24_Hit:Controller.Switch(24)=1 :playsound"rollover" : End Sub
292: Sub sw24_unHit:Controller.Switch(24)=0:End Sub
293: Sub sw60_Hit:Controller.Switch(60)=1 :playsound"rollover" : End Sub
294: Sub sw60_unHit:Controller.Switch(60)=0:End Sub
295: Sub sw61_Hit:Controller.Switch(61)=1 :playsound"rollover" : End Sub
296: Sub sw61_unHit:Controller.Switch(61)=0:End Sub
297: Sub sw54_Hit:Controller.Switch(54)=1 :playsound"rollover" : End Sub
298: Sub sw54_unHit:Controller.Switch(54)=0:End Sub
299: Sub sw55_Hit:Controller.Switch(55)=1 :playsound"rollover" : End Sub
300: Sub sw55_unHit:Controller.Switch(55)=0:End Sub
301: Sub sw56_Hit:Controller.Switch(56)=1 :playsound"rollover" : End Sub
302: Sub sw56_unHit:Controller.Switch(56)=0:End Sub
303: Sub sw59_Hit:Controller.Switch(59)=1 :playsound"rollover" : End Sub
304: Sub sw59_unHit:Controller.Switch(59)=0:End Sub
...
319: Sub KingChamber(Enabled)
320: 	If Enabled Then
321: 		R=RND*10
322: 		Kicker6.Kick 0,70+R
323: 		PlaySound SoundFX("Popper",DOFContactors)
324: 	End If
325: End Sub
326:
327: Sub Trigger4_Hit:Controller.Switch(41)=1:End Sub
328: Sub Trigger4_unHit:Controller.Switch(41)=0:End Sub
329: Sub Trigger5_Hit:Controller.Switch(42)=1:End Sub
330: Sub Trigger5_unHit:Controller.Switch(42)=0:End Sub
331: Sub Trigger6_Hit:Controller.Switch(43)=1:End Sub
332: Sub Trigger6_unHit:Controller.Switch(43)=0:End Sub
333: Sub Trigger7_Hit:Controller.Switch(44)=1:End Sub
334: Sub Trigger7_unHit:Controller.Switch(44)=0:End Sub
335: Sub Trigger8_Hit:Controller.Switch(45)=1:End Sub
336: Sub Trigger8_unHit:Controller.Switch(45)=0:End Sub
...
343: Lights(6)=array(L6,L6a)
344: Set Lights(7)=L7
345: Set Lights(8)=L8
346: Set Lights(10)=L10
347: Set Lights(11)=L11
348: Set Lights(12)=L12
349: Set Lights(13)=L13
350: Set Lights(14)=L14
351: Set Lights(15)=L15
352: Set Lights(16)=L16
353: Set Lights(17)=L17
354: Set Lights(18)=L18
355: Set Lights(19)=L19
356: Set Lights(20)=L20
357: Set Lights(21)=L21
358: Set Lights(22)=L22
359: Set Lights(23)=L23
360: Set Lights(24)=L24
361: Set Lights(25)=L25
362: Set Lights(26)=L26
363: Set Lights(27)=L27
364: Set Lights(28)=L28
365: Set Lights(29)=L29
366: Set Lights(30)=L30
367: Set Lights(31)=L31
368: Set Lights(32)=L32
369: Set Lights(33)=L33
370: Set Lights(34)=L34
371: Set Lights(35)=L35
372: Set Lights(36)=L36
373: Set Lights(37)=L37
374: Set Lights(38)=L38
375: Set Lights(39)=L39
376: Set Lights(40)=L40
377: Set Lights(41)=L41
378: Set Lights(42)=L42
379: Set Lights(43)=L43
380: Set Lights(44)=L44
381: Set Lights(45)=L45
382: Set Lights(46)=L46
383: Set Lights(47)=L47
384: Set Lights(48)=L48
385: Set Lights(54)=L54
386: Set Lights(55)=L55
387: Set Lights(56)=L56
388: Set Lights(62)=L62
389: Set Lights(63)=L63
390: Set Lights(64)=L64
391:
392: 'BackGlass
393: Set Lights(9)=Light9
394: Set Lights(1)=Light1
395: Set Lights(2)=Light2
396: Set Lights(3)=Light3
397: Set Lights(4)=Light4
398: Set Lights(5)=Light5
...
401: Sub LSample_Timer()
402: 	Flasher25.visible = solenoid25.state 'backwall light
403: End Sub
...
472: Sub RightSlingShot_Slingshot
473: 	vpmTimer.PulseSw 64
...
490: Sub LeftSlingShot_Slingshot
491: 	vpmTimer.PulseSw 63
```
