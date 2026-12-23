# Eight Ball - the pinned table script

Quoted from `Eight Ball (Bally 1977) v600.vbs` in `sverrewl/vpxtable_scripts` at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e` (SHA-256 `b4b686052321410095761485001087920b7f870a9396e86125990069ccb8367c`, 973 lines). Line numbers are the file's own. `...` marks a gap; sound, animation, flipper tuning, desktop LED and rolling-ball code is omitted.

Header, library, game name and driver options:

```
1: ' Bally's Eight Ball / IPD No. 760 / September, 1977 / 4 Players
2: ' VPX8 - version by JPSalas 2022, version 6.0.0
...
15: LoadVPM "01550000", "Bally.VBS", 3.26
...
19: Const cGameName = "eightbll"
20:
21: Const UseSolenoids = 2
22: Const UseLamps = 0
23: Const UseGI = 0
24: Const UseSync = 0 'set it to 1 if the table runs too fast
25: Const HandleMech = 0
```

Tilt, ball handling and the kickback at start-up:

```
84:     ' Nudging
85:     vpmNudge.TiltSwitch = 7
86:     vpmNudge.Sensitivity = 3
87:     vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingshot, RightSlingshot)
88:
89:     ' Trough
90:     Set bsTrough = New cvpmBallStack
91:     With bsTrough
92:         .InitNoTrough BallRelease, 8, 90, 4
93:         .InitExitSnd SoundFX("fx_ballrel", DOFContactors), SoundFX("fx_Solenoid", DOFContactors)
94:     End With
...
103:     ' kickback
104:     Plunger1.Pullback
```

Switch handlers:

```
135: Sub LeftSlingShot_Slingshot
...
140:     vpmTimer.PulseSw 37
...
153: Sub RightSlingShot_Slingshot
...
158:     vpmTimer.PulseSw 36
...
173: Sub sw1_Hit:vpmTimer.PulseSw 1:End Sub
174: Sub sw1a_Hit:vpmTimer.PulseSw 1:End Sub
175: Sub sw1b_Hit:vpmTimer.PulseSw 1:End Sub
...
178: Sub Bumper1_Hit:vpmTimer.PulseSw 38:PlaySoundAt SoundFX("fx_bumper", DOFContactors), Bumper1:End Sub
179: Sub Bumper2_Hit:vpmTimer.PulseSw 39:PlaySoundAt SoundFX("fx_bumper", DOFContactors), Bumper2:End Sub
180: Sub Bumper3_Hit:vpmTimer.PulseSw 40:PlaySoundAt SoundFX("fx_bumper", DOFContactors), Bumper3:End Sub
...
183: Sub Drain_Hit:PlaysoundAt "fx_drain", Drain:bsTrough.AddBall Me:End Sub
...
186: Sub sw34_Hit:Controller.Switch(34) = 1:PlaySoundAt "fx_sensor", sw34:End Sub
187: Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
188:
189: Sub sw26_Hit:Controller.Switch(26) = 1:PlaySoundAt "fx_sensor", sw26:End Sub
190: Sub sw26_UnHit:Controller.Switch(26) = 0:End Sub
191:
192: Sub sw33_Hit:Controller.Switch(33) = 1:PlaySoundAt "fx_sensor", sw33:End Sub
193: Sub sw33_UnHit:Controller.Switch(33) = 0:End Sub
194:
195: Sub sw29_Hit:Controller.Switch(29) = 1:PlaySoundAt "fx_sensor", sw29:End Sub
196: Sub sw29_UnHit:Controller.Switch(29) = 0:End Sub
197:
198: Sub sw30_Hit:Controller.Switch(30) = 1:PlaySoundAt "fx_sensor", sw30:End Sub
199: Sub sw30_UnHit:Controller.Switch(30) = 0:End Sub
200:
201: Sub sw31_Hit:Controller.Switch(31) = 1:PlaySoundAt "fx_sensor", sw31:End Sub
202: Sub sw31_UnHit:Controller.Switch(31) = 0:End Sub
203:
204: Sub sw32_Hit:Controller.Switch(32) = 1:PlaySoundAt "fx_sensor", sw32:End Sub
205: Sub sw32_UnHit:Controller.Switch(32) = 0:End Sub
206:
207: Sub sw3_Hit:Controller.Switch(3) = 1:PlaySoundAt "fx_sensor", sw3:End Sub
208: Sub sw3_UnHit:Controller.Switch(3) = 0:End Sub
...
211: Sub Spinner1_Spin:vpmTimer.PulseSw 17:PlaySoundAt "fx_spinner", Spinner1:End Sub
212:
213: 'Targets
214: Sub sw2_Hit:vpmTimer.PulseSw 2:PlaySoundAtBall SoundFX("fx_target", DOFDropTargets):End Sub
215: Sub sw25_Hit:vpmTimer.PulseSw 25:PlaySoundAtBall SoundFX("fx_target", DOFDropTargets):End Sub
216: Sub sw27_Hit:vpmTimer.PulseSw 27:PlaySoundAtBall SoundFX("fx_target", DOFDropTargets):End Sub
217: Sub sw28_Hit:vpmTimer.PulseSw 28:PlaySoundAtBall SoundFX("fx_target", DOFDropTargets):End Sub
```

Solenoid and flipper callbacks:

```
223: SolCallback(2) = "vpmSolSound ""Bell1"","
224: SolCallback(3) = "vpmSolSound ""Bell2"","
225: SolCallback(4) = "vpmSolSound ""Bell3"","
226: SolCallback(5) = "vpmSolSound ""Bell4"","
227: SolCallback(6) = "vpmSolSound""fx_knocker"","
228: SolCallback(7) = "bsTrough.SolOut"
229: SolCallback(8) = "vpmSolAutoPlunger Plunger1,1,"
230: SolCallback(19) = "vpmNudge.SolGameOn"
...
236: SolCallback(sLRFlipper) = "SolRFlipper"
237: SolCallback(sLLFlipper) = "SolLFlipper"
...
239: Sub SolLFlipper(Enabled)
240:     If Enabled Then
...
242:         LeftFlipper.RotateToEnd
...
244:     Else
...
246:         LeftFlipper.RotateToStart
...
251: Sub SolRFlipper(Enabled)
252:     If Enabled Then
...
254:         RightFlipper.RotateToEnd
...
256:     Else
...
258:         RightFlipper.RotateToStart
```

General illumination, which follows the presence of a ball on the table and no PinMAME output:

```
101:     vpmtimer.AddTimer 2000, "GiOn '"
...
373: Sub GiON
374:     For each x in aGiLights
375:         x.State = 1
376:     Next
...
381: Sub GiOFF
382:     For each x in aGiLights
383:         x.State = 0
384:     Next
...
389: Sub GIUpdate
390:     Dim tmp, obj
391:     tmp = Getballs
392:     If UBound(tmp) <> OldGiState Then
393:         OldGiState = Ubound(tmp)
394:         If UBound(tmp) = -1 Then
395:             GiOff
396:         Else
397:             GiOn
398:         End If
399:     End If
400: End Sub
```

Lamps: `LampTimer_Timer` copies `Controller.ChangedLamps` into the fading state, and `UpdateLamps` binds lamp n to the light `li`n for every n from 1 to 64. Its one exception is lamp 43, which drives two lights:

```
415: Sub LampTimer_Timer()
416:     Dim chgLamp, num, chg, ii
417:     chgLamp = Controller.ChangedLamps
418:     If Not IsEmpty(chgLamp)Then
419:         For ii = 0 To UBound(chgLamp)
420:             LampState(chgLamp(ii, 0)) = chgLamp(ii, 1)       'keep the real state in an array
421:             FadingStep(chgLamp(ii, 0)) = chgLamp(ii, 1)
422:         Next
423:     End If
...
433:     Lamp 1, li1
434:     Lamp 2, li2
...
475:     Lampm 43, li43a
476:     Lamp 43, li43
...
498: End Sub
...
520: Sub Lamp(nr, object)
521:     Select Case FadingStep(nr)
522:         Case 1:object.state = 1:FadingStep(nr) = -1
523:         Case 0:object.state = 0:FadingStep(nr) = -1
524:     End Select
525: End Sub
```

The script names no part of the machine beside the numbers: it gives no lamp or switch descriptions. `Bumper1` here pulses 38 and `Bumper3` 40, the reverse of the retained table's names (`Bumper1` 40, `Bumper3` 38, see `vpx-table.md`); object names are each table's own, and this script alone does not say where its `Bumper1` stands.
