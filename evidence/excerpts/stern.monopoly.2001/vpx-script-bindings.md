# Monopoly — Table Script Controller Bindings

Quoted from the embedded `script.vbs` (SHA-256 `07ab03e016d4448313f21820c741b383321fdb8e0c2626bb87a855203c1931c4`) of "Monopoly (Stern 2001).vpx" by JPSalas.
Line numbers count the extracted file's lines; blank lines are left out.

## Library, ROM and mechanism handling

```text
  53: LoadVPM "01120100", "sega.vbs", 3.23
```

```text
  77: Const cGameName = "monopoly"
```

```text
  93:         .HandleMechanics = True
```

```text
 102:     vpmNudge.TiltSwitch = swTilt     'plumb tilt
 103:     vpmNudge.Sensitivity = 5
 104:     vpmNudge.TiltObj = Array(sw59, sw62, sw41, sw42, sw43, sw49, sw50, sw51) ' Slings and Pop Bumpers
```

## Trough, scoop, ejects and plunger

```text
 106:     ' Trough
 107:     Set bsTrough = New cvpmBallStack
 108:     With bsTrough
 109:         .Initsw 0, 13, 12, 11, 14, 0, 0, 0
 110:         .InitKick BallRelease, 90, 4
 111:         .InitAddSnd "fx_Ballrel"
 112:         .InitEntrySnd "fx_Drain", "fx_Solenoid"
 113:         .InitExitSnd SoundFX("fx_ballrel",DOFContactors), SoundFX("fx_Solenoid",DOFContactors)
 114:         .CreateEvents "bsTrough", Drain
 115:         .IsTrough = True
 116:         .Balls = 4
 117:     End With
 119:     ' Chance Scoop
 120:     Set bsChance = New cvpmBallStack
 121:     With bsChance
 122:         .Initsw 0, 9, 0, 0, 0, 0, 0, 0
 123:         .InitKick sw9, 120, 7
 124:         .InitAddSnd "fx_kicker-enter"
 125:         .InitExitSnd SoundFX("fx_kicker",DOFContactors), SoundFX("fx_solenoid",DOFContactors)
 126:         .InitEntrySnd "fx_kicker_enter", "fx_solenoid"
 127:         .CreateEvents "bsChance", sw9
 128:     End With
 130:     ' Saucer (Electric Company)
 131:     Set bsSaucerEC = New cvpmBallStack
 132:     With bsSaucerEC
 133:         .InitSaucer sw26, 26, 315, 8
 134:         .InitExitSnd SoundFX("fx_kicker",DOFContactors), SoundFX("fx_solenoid",DOFContactors)
 135:         .CreateEvents "bsSaucerEC", sw26
 136:     End With
 138:     ' Saucer (Dice Eject)
 139:     Set bsSaucerDE = New cvpmBallStack
 140:     With bsSaucerDE
 141:         .InitSaucer sw52, 52, 90, 7
 142:         .InitExitSnd SoundFX("fx_kicker",DOFContactors), SoundFX("fx_solenoid",DOFContactors)
 143:         .CreateEvents "bsSaucerDE", sw52
 144:     End With
 146:     ' Saucer (Water Works)
 147:     Set bsSaucerWW = New cvpmBallStack
 148:     With bsSaucerWW
 149:         .InitSaucer kick_29, 29, 180, 15
 150:         .InitAltKick 340, 18
 151:         .KickForceVar = 3
 152:         .CreateEvents "bsSaucerWW", kick_29
 153:     End With
 155: 	' Magnet  (Water Works)
 156: 	Set mMagnet = New cvpmMagnet
 157: 		With mMagnet
 158: 			.InitMagnet magnetTrigger, 3
 159: 			.CreateEvents "mMagnet"
 160: 			.GrabCenter = False
 161: 		End With
 162:     mMagnet.MagnetOn=True
 165:     'Impulse Plunger, used as the autoplunger
 167:     Const IMPowerSetting = 42 ' Plunger Power
 168:     Const IMTime = 0.6        ' Time in seconds for Full Plunge
 169:     Set plungerIM = New cvpmImpulseP
 170:     With plungerIM
 171:         .InitImpulseP sw16, IMPowerSetting, IMTime
 172:         .Random 0.3
 173:         .Switch 16
 174:         .InitExitSnd SoundFX("fx_solenoid",DOFContactors), SoundFX("fx_solenoid",DOFContactors)
 175:         .CreateEvents "plungerIM"
 176:     End With
```

## Start state

```text
 182:     'Misc. Initialize
 183:     controller.switch(30) = True
 184:     controller.switch(33) = True ' sw33-36 are optos and not handled correctly in current VPM (this corrects that)
 185:     controller.switch(34) = True
 186:     controller.switch(35) = True
 187:     controller.switch(36) = True
 188:     UpDnPost.IsDropped = True
```

## Solenoid callbacks and handlers

```text
 240: SolCallback(1) = "bsTrough.SolOut"      ' Trough Up-Kicker
 241: SolCallback(2) = "Autofire"             ' AutoLaunch
 242: 'SolCallback(3)	= ""					' Lower Left  Pop (handled in the scrip)
 243: 'SolCallback(4)	= ""					' Lower Right Pop (handled in the scrip)
 244: 'SolCallback(5)	= ""					' Lower Bot   Pop (handled in the scrip)
 245: SolCallback(6) = "BankClose"    		' Bank Close
 246: SolCallback(7) = "DropReset"    		' DropTargetReset
 247: SolCallback(8) = "LockKickBack" 		' Lock Kicker
 248: 'SolCallback(9)	= "ULJet"				' Upper Left  Pop (handled in the scrip)
 249: 'SolCallback(10)	= "URJet"			' Upper Right Pop (handled in the scrip)
 250: 'SolCallback(11)	= "UBJet"			' Upper Bot   Pop (handled in the scrip)
 251: SolCallback(12) = "bsChance.SolOut" 	' Chance Scoop
 252: SolCallback(13) = "BankOpen"        	' Bank Open
 253: 'SolCallback(17)	= ""				' Left  Slingshot (handled in the scrip)
 254: 'SolCallback(18)	= ""				' Right Slingshot (handled in the scrip)
 255: SolCallback(19) = "SetLamp 119,"
 256: SolCallback(20) = "SetLamp 120,"
 257: SolCallback(21) = "SetLamp 121,"
 258: SolCallback(22) = "SetLamp 122,"
 259: SolCallback(23) = "SetLamp 123,"
 260: SolCallback(25) = "WWMotor"           	' WaterWorks Motor (Handled by Mech Handler)
 261: SolCallback(26) = "bsSaucerEC.SolOut" 	' Electric Company
 262: SolCallback(27) = "MRelay"            	' Motor Relay
 263: SolCallback(28) = "bsSaucerDE.SolOut" 	' Dice Eject
 264: SolCallback(29) = "SetLamp 129,"
 265: SolCallback(30) = "DivertLeft"        	' Left  Ramp Diverter
 266: SolCallback(31) = "DivertRight"       	' Right Ramp Diverter
 267: SolCallback(32) = "UpDown"            	' Top Lane Up/Down Post
 268: 'SolCallback(33)   = "LeftSave"			' Left   Outlane Post (UK)
 269: 'SolCallback(34)   = "CenterSave"		' Center Outlane Post (UK)
 270: 'SolCallback(35)   = "RightSave"		' Right  Outlane Post (UK)
 271: ' SolCallback()    = "RelayAC"			' AC Relay (currently no way to connect to VPM in Stern games)
```

```text
 279: Sub Autofire(enabled)
 280:     If enabled Then
 281:         PlungerIM.AutoFire
 282:     End If
 283: End Sub
 285: Sub BankClose(enabled)
 286:     If enabled Then
 287:         BankFlipper.RotateToStart
 288: 		DOF 103, DOFPulse
 289:     End If
 290: End Sub
 292: Sub DropReset(enabled)
 293:     If enabled Then
 294:         PlaySound SoundFX("fx_dropreset",DOFContactors)
 295:         sw38.IsDropped = False
 296:         Controller.Switch(38) = False
 297:     End If
 298: End Sub
 300: Sub BankOpen(enabled)
 301:     If enabled Then
 302:         BankFlipper.RotateToEnd
 303: 		DOF 103, DOFPulse
 304:     End If
 305: End Sub
 307: Sub DivertLeft(enabled)
 308:     If enabled Then
 309:         DivLeft.RotatetoEnd
 310:     Else
 311:         DivLeft.RotateToStart
 312:     End If
 313: End Sub
 315: Sub DivertRight(enabled)
 316:     If enabled Then
 317:         DivRight.RotatetoEnd
 318:     Else
 319:         DivRight.RotateToStart
 320:     End If
 321: End Sub
 323: Sub UpDown(enabled)
 324:     If enabled Then
 325:         UpDnPost.IsDropped = False
 326:     Else
 327:         UpDnPost.IsDropped = True
 328:     End If
 329: End Sub
```

## Water Works flipper

```text
 331: '*****************************
 332: ' WaterWorks Flipper
 333: ' - parts from Pacdude's pre-VPX table
 334: ' - modified to use a single flipper;
 335: '   the multiple flipper approach had
 336: '   balls going through walls, playfield and flipper.
 337: '   the single flipper still passes through the ball occasionally
 338: '*****************************
 339: 'Motor relay - direction
 340: dim Direction:Direction = 0
 342: Sub MRelay(enabled)
 343:     Direction = abs(enabled)
 344: End Sub
 346: ' WaterWorks Motor
 347: Sub WWMotor(enabled)
 348:     If enabled then
 349:         UpdateFlipper.enabled = true
 350:     else
 351:         UpdateFlipper.enabled = false
 352:     End If
 353: End Sub
 355: ' WaterWorks FlipperController
 356: dim WWPos, WWLastPos, WWSpeed, WWCounter, WWInterval:WWCounter = 0:WWInterval = 24
 357: WWPos = 0:WWLastPos = WWPos
 359: Sub UpdateFlipper_Timer()
 360:     WWSpeed = abs(controller.getmech(1) ) ' Get speed from internal mech since only it has access to that value
 362:     ' Speed select
 363:     If WWSpeed = 0 Then UpdateFlipper.Interval = 28
 364:     If WWSpeed = 1 Then UpdateFlipper.Interval = 26
 365:     If WWSpeed = 2 Then UpdateFlipper.Interval = 14
 366:     If WWSpeed = 3 Then UpdateFlipper.Interval = 12
 367:     If WWSpeed = 4 Then UpdateFlipper.Interval = 7
 369:     If Direction = 1 Then     ' Position Counter (direction flag comes from solenoid 27)
 370:         WWPos = WWPos + 1
 371:     Else
 372:         WWPos = WWPos - 1
 373:     End If
 374:     If WWPos > 71 Then WWPos = 0
 375:     If WWPos < 0 Then WWPos = 71
 377:     ' ROM Service Menu and some parts of the manual identify switch 40 as the home position switch (not 30)
 378:     ' and with switch 40 there are more directional changes
 379:     If WWPos >= 0 and WWPos <= 3 Then controller.switch(40) = 1:else:controller.switch(40) = 0:end if 'home position
 380: '    If WWPos >= 0 and WWPos <= 3 Then controller.switch(30) = 1:else:controller.switch(30) = 0:end if 'home position
 382:     WWFlipper.Visible = False
 384:     ' The Start & End angle setting (and this If statement) is needed to stop visual flipper jump that occurs
 385:     ' when rotating clockwise and moving from position 71 to 0 (355 to 0 degrees)
 386:     If Direction = 1 Then
 387:         WWFlipper.StartAngle = INT(WWLastPos * 5)
 388:         WWFlipper.EndAngle = INT(WWPos * 5)
 389:     Else
 390:         If NOT(WWPos=71 and WWLastPos=0) Then
 391:             WWFlipper.StartAngle = INT(WWPos * 5)
 392:             WWFlipper.EndAngle = INT(WWLastPos * 5)
 393:         End If
 394:     End If
 395:     WWFlipper.RotateToEnd
 397:     If WWPos >= 9 and WWPos <= 17 Then:kick_29.enabled = False:else:kick_29.enabled = True    ' saucer disabled while flipper moves over it
 398:     If (WWPos = 8 or WWPos = 9) and Direction = 1 Then:bsSaucerWW.SolOut 1:End If            ' kick ball out at points near flipper movement
 399:     If (WWPos = 20 or WWPos = 19) and Direction <> 1 Then:bsSaucerWW.SolOutAlt 1:End If
 401:     WWLastPos = WWPos
 402:     WWFlipper.Visible = True
 404: End Sub
 406: ' Introduced magnet to help pull ball into kicker; flipper not reliable
 407: Sub sw29_Hit
 408:     mMagnet.MagnetOn=False
 409: End Sub
 411: Sub sw29_UnHit
 412:     MagnetCycle.enabled=True
 413: End Sub
 415: Sub MagnetCycle_Timer
 416:     me.enabled=False
 417:     mMagnet.MagnetOn=True
 418: End Sub
 421: '***************
 422: '  Slingshots
 423: '***************
 424: Dim LStep, RStep
```

## Slingshots, bumpers and switches

```text
 426: Sub sw59_Slingshot
 427:     vpmTimer.PulseSw 59
```

```text
 444: Sub sw62_Slingshot
 445:     vpmTimer.PulseSw 62
```

```text
 465: Sub sw49_Hit:vpmTimer.PulseSw 49:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.04, 0.05:End Sub
 466: Sub sw50_Hit:vpmTimer.PulseSw 50:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.01, 0.05:End Sub
 467: Sub sw51_Hit:vpmTimer.PulseSw 51:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.02, 0.05:End Sub
 468: Sub sw43_Hit:vpmTimer.PulseSw 43:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.06, 0.05:End Sub
 469: Sub sw41_Hit:vpmTimer.PulseSw 41:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.05, 0.05:End Sub
 470: Sub sw42_Hit:vpmTimer.PulseSw 42:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.03, 0.05:End Sub
 472: '*********************
 473: ' Switches & Rollovers
 474: '*********************
 475: Sub sw15_Hit:Controller.Switch(15) = 1:End Sub
 476: Sub sw15_unHit:Controller.Switch(15) = 0:End Sub
 478: Sub sw57_Hit:Controller.Switch(57) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 479: Sub sw57_unHit:Controller.Switch(57) = 0:End Sub
 481: Sub sw58_Hit:Controller.Switch(58) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 482: Sub sw58_unHit:Controller.Switch(58) = 0:End Sub
 484: Sub sw60_Hit:Controller.Switch(60) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 485: Sub sw60_unHit:Controller.Switch(60) = 0:End Sub
 487: Sub sw61_Hit:Controller.Switch(61) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 488: Sub sw61_unHit:Controller.Switch(61) = 0:End Sub
 490: Sub sw25_Hit:Controller.Switch(25) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 491: Sub sw25_unHit:Controller.Switch(25) = 0:End Sub
 493: Sub sw27_Hit:Controller.Switch(27) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 494: Sub sw27_unHit:Controller.Switch(27) = 0:End Sub
 496: Sub sw28_Hit:Controller.Switch(28) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 497: Sub sw28_unHit:Controller.Switch(28) = 0:End Sub
 499: Sub sw17_Hit:Controller.Switch(17) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 500: Sub sw17_unHit:Controller.Switch(17) = 0:End Sub
 502: Sub sw18_Hit:Controller.Switch(18) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 503: Sub sw18_unHit:Controller.Switch(18) = 0:End Sub
 505: Sub sw19_Hit:Controller.Switch(19) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 506: Sub sw19_unHit:Controller.Switch(19) = 0:End Sub
 508: 'magnets optos
 509: Sub sw33_Hit:Controller.Switch(33) = False:End Sub
 510: Sub sw33_UnHit:Controller.Switch(33) = True:End Sub
 511: Sub sw34_Hit:Controller.Switch(34) = False:End Sub
 512: Sub sw34_UnHit:Controller.Switch(34) = True:End Sub
 513: Sub sw35_Hit:Controller.Switch(35) = False:End Sub
 514: Sub sw35_UnHit:Controller.Switch(35) = True:End Sub
 515: Sub sw36_Hit:Controller.Switch(36) = False:End Sub
 516: Sub sw36_UnHit:Controller.Switch(36) = True:End Sub
 518: '***************
 519: '   Targets
 520: '***************
 521: Sub sw44_Hit
 522:     vpmTimer.PulseSw 44
 523:     PlaySound SoundFX("fx_target",DOFContactors), 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0
 524: End Sub
 526: Sub sw47_Hit
 527:     vpmTimer.PulseSw 47
 528:     PlaySound SoundFX("fx_target",DOFContactors), 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0
 529: End Sub
 531: Sub sw46_Hit
 532:     vpmTimer.PulseSw 46
 533:     PlaySound SoundFX("fx_target",DOFContactors), 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0
 534: End Sub
 536: '*******************
 537: ' Police Drop Target
 538: '*******************
 539: Sub sw38_Hit()
 540:     PlaySound SoundFX("fx_droptarget",DOFContactors), 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0
 541:     controller.switch(38) = True
 542: End Sub
 544: '*********
 545: ' Spinner
 546: '*********
 547: Sub Spinner1_Spin:vpmTimer.PulseSw 45:PlaySound "fx_spinner", 0, 1, 0.05, 0.05:End Sub
 549: '*********
 550: '  Gates
 551: '*********
 552: Sub sw10_hit:vpmTimer.PulseSw 10:PlaySound "fx_gate", 0, 1, pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 554: Sub sw39_hit:vpmTimer.PulseSw 39:PlaySound "fx_gate", 0, 1, pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 556: Sub sw48_hit:vpmTimer.PulseSw 48:PlaySound "fx_gate", 0, 1, pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 558: Sub sw31_hit:vpmTimer.PulseSw 31:PlaySound "fx_gate", 0, 1, pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
```

## Flippers

```text
 563: SolCallback(sLRFlipper) = "SolRFlipper"
 564: SolCallback(sLLFlipper) = "SolLFlipper"
 566: Sub SolLFlipper(Enabled)
 567:     If Enabled Then
 568:         PlaySound SoundFX("fx_flipperup",DOFContactors), 0, 1, -0.05, 0.05
 569:         LeftFlipper.RotateToEnd
 570:     Else
 571:         PlaySound SoundFX("fx_flipperdown",DOFContactors), 0, 1, -0.05, 0.05
 572:         LeftFlipper.RotateToStart
 573:     End If
 574: End Sub
 576: Sub SolRFlipper(Enabled)
 577:     If Enabled Then
 578:         PlaySound SoundFX("fx_flipperup",DOFContactors), 0, 1, 0.05, 0.05
 579:         RightFlipper.RotateToEnd
 580:         RightFlipper1.RotateToEnd
 581:     Else
 582:         PlaySound SoundFX("fx_flipperdown",DOFContactors), 0, 1, 0.05, 0.05
 583:         RightFlipper.RotateToStart
 584:         RightFlipper1.RotateToStart
 585:     End If
 586: End Sub
 588: Sub LeftFlipper_Collide(parm)
 589:     PlaySound "fx_rubber_flipper", 0, parm / 10, -0.05, 0.05
 590: End Sub
 592: Sub RightFlipper_Collide(parm)
 593:     PlaySound "fx_rubber_flipper", 0, parm / 10, 0.05, 0.05
 594: End Sub
 596: Sub RightFlipper1_Collide(parm)
 597:     PlaySound "fx_rubber_flipper", 0, parm / 10, 0.05, 0.05
 598: End Sub
 600: Sub BankFlipper_Collide(parm)
```

## General illumination

```text
 917: Set GICallback = GetRef("GIUpdate")
 919: Sub GIUpdate(no, Enabled)
 920:     For each obj in aGiTopLights
 921:         obj.State = ABS(Enabled)
 922:     Next
 923:     For each obj in aGiBottomLights
 924:         obj.State = ABS(Enabled)
 925:     Next
 926:     For each obj in aFlasherBackWall
 927:         obj.Visible = ABS(Enabled)
 928:     Next
 929:     If cScoopLights=True Then
 930:         For each obj in aScoopLights
 931:             obj.State = ABS(Enabled)
 932:         Next
 933:     End If
 934: End Sub
```

## Electric Company display

```text
1077: Dim LED(15)
1079: LED(0) = Array(d1, d2, d3, d4, d5, d6, d7)
1080: LED(1) = Array(d8, d9, d10, d11, d12, d13, d14)
1081: LED(2) = Array(d15, d16, d17, d18, d19, d20, d21)
1082: LED(3) = Array(d22, d23, d24, d25, d26, d27, d28)
1083: LED(4) = Array(d29, d30, d31, d32, d33, d34, d35)
1084: LED(5) = Array(d36, d37, d38, d39, d40, d41, d42)
1085: LED(6) = Array(d43, d44, d45, d46, d47, d48, d49)
1086: LED(7) = Array(d50, d51, d52, d53, d54, d55, d56)
1087: LED(8) = Array(d57, d58, d59, d60, d61, d62, d63)
1088: LED(9) = Array(d64, d65, d66, d67, d68, d69, d70)
1089: LED(10) = Array(d71, d72, d73, d74, d75, d76, d77)
1090: LED(11) = Array(d78, d79, d80, d81, d82, d83, d84)
1091: LED(12) = Array(d85, d86, d87, d88, d89, d90, d91)
1092: LED(13) = Array(d92, d93, d94, d95, d96, d97, d98)
1093: LED(14) = Array(d99, d100, d101, d102, d103, d104, d105)
1095: Sub LedTimer_Timer
1096:     Dim ChgLED, ii, num, chg, stat, obj, objf, x, y
1097:     ChgLED = Controller.ChangedLEDs(&H00000000, &Hffffffff)
1098:     If Not IsEmpty(ChgLED) Then
1099:         For ii = 0 To UBound(chgLED)
1100:             num = chgLED(ii, 0):chg = chgLED(ii, 1):stat = chgLED(ii, 2)
1101:             For y = 0 to 6
1102:                 If chg And 1 Then
1103:                     If(stat and 1) = 1 Then
1104:                         If cLEDBlue=True Then
1105:                             Led(num) (y).color = RGB(1, 1, 255)
1106:                         Else
1107:                             Led(num) (y).color = RGB(255, 0, 0)
1108:                         End If
1109:                     Else
1110:                         If cLEDBlue=True Then
1111:                             led(num) (y).color = RGB(255, 244, 1)
1112:                         Else
1113:                             led(num) (y).color = RGB(92, 92, 92)
1114:                         End If
1115:                     End If
1116:                 End If
1117:                 chg = chg \ 4:stat = stat \ 4
1118:             Next
1119:         Next
1120:     End If
1121: End Sub
```

## Locks

```text
1126: Sub Lock1_Hit() 'lower lock
1127:     Controller.Switch(22) = 1
1128:     Lock2.Enabled = 1
1129: End Sub
1131: Sub Lock2_Hit() 'middle lock
1132:     Controller.Switch(21) = 1
1133:     Lock3.Enabled = 1
1134: End Sub
1136: Sub Lock3_Hit() 'top lock
1137:     Controller.Switch(20) = 1
1138: End Sub
1140: Sub LockKickBack(enabled)
1141:     If Enabled then
1142:         PlaySound SoundFX("fx_kicker",DOFContactors), 0, 1, -0.2, 0.05
1143:         ' release top lock
1144:         Lock3.enabled = False
1145:         Lock3.Kick 0, 32
1146:         Controller.Switch(20) = 0
1147:         ' release middle lock
1148:         Lock2.enabled = False
1149:         Lock2.Kick 0, 32
1150:         Controller.Switch(21) = 0
1151:         ' release lower lock
1152:         Lock1.Kick 0, 32
1153:         Controller.Switch(22) = 0
1154:     End If
1155: End Sub
```

## Lamps

```text
 625:             LampState(chgLamp(ii, 0) ) = chgLamp(ii, 1)       'keep the real state in an array
 626:             FadingLevel(chgLamp(ii, 0) ) = chgLamp(ii, 1) + 4 'actual fading step
 627:         Next
 628:     End If
 629:     UpdateLamps
 630: End Sub
 632: Sub UpdateLamps
 633:     NFadeL 1, l1
 634:     NFadeL 2, l2
 635:     NFadeL 3, l3
 636:     NFadeL 4, l4
 637:     NFadeL 5, l5
 638:     NFadeL 6, l6
 639:     NFadeL 7, l7
 640:     NFadeL 8, l8
 641:     NFadeL 9, l9
 642:     NFadeL 10, l10
 643:     NFadeL 11, l11
 644:     NFadeL 12, l12
 645:     NFadeL 13, l13
 646:     NFadeL 14, l14
 647:     NFadeL 15, l15
 648:     NFadeL 16, l16
 649:     NFadeL 17, l17
 650:     NFadeL 18, l18
 651:     NFadeL 19, l19
 652:     NFadeL 20, l20
 653:     NFadeL 21, l21
 654:     NFadeL 22, l22
 655:     NFadeL 23, l23
 656:     NFadeL 24, l24
 657:     NFadeL 25, l25
 658:     NFadeL 26, l26
 659:     NFadeL 27, l27
 660:     NFadeL 28, l28
 661:     NFadeL 29, l29
 662:     NFadeL 30, l30
 663:     NFadeL 31, l31
 664:     NfadeL 32, l32
 665:     NFadeL 33, l33
 666:     NFadeL 34, l34
 667:     NFadeL 35, l35
 668:     NFadeL 36, l36
 669:     NFadeL 37, l37
 670:     NFadeL 38, l38
 671:     NFadeL 39, l39
 672:     NFadeL 40, l40
 673:     NFadeLm 41, l41a
 674:     NFadeL 41, l41
 675:     NFadeLm 42, l42a
 676:     NFadeL 42, l42
 677:     Flash 43, l43
 678:     Flash 44, l44
 679:     NFadeL 45, l45
 680:     NFadeLm 46, l46a
 681:     NFadeL 46, l46
 682:     NFadeLm 47, l47
 683:     Flash 47, l47a
 684:     Flash 48, l48
 685:     NFadeLm 49, l49
 686:     Flash 49, l49a
 687:     NFadeL 50, l50
 688:     NFadeL 51, l51
 689:     NFadeL 52, l52
 690:     NFadeL 53, l53
 691:     NFadeL 54, l54
 692:     NFadeL 55, l55
 693:     NFadeL 56, l56
 694:     NFadeL 57, l57
 695:     NFadeL 58, l58
 696:     NFadeL 59, l59
 697:     NFadeL 60, l60a
 698:     NFadeL 60, l60
 699:     NFadeL 61, l61a
 700:     NFadeL 61, l61
 701:     NFadeL 62, l62a
 702:     NFadeL 62, l62
 703:     Flash 63, l63
 704:     Flash 64, l64
 705:     NFadeL 65, l65
 706:     NFadeL 66, l66
 707:     NFadeL 67, l67
 708:     NFadeL 68, l68
 709:     NFadeL 69, l69
 710:     NFadeL 70, l70
 711:     NFadeL 71, l71
 712:     NFadeL 72, l72
 713:     NFadeL 73, l73
 714:     NFadeL 74, l74
 715:     NFadeL 75, l75
 716:     NFadeL 76, l76
 717:     NFadeL 77, l77
 718:     NFadeL 78, l78
 719:     NFadeL 79, l79
 720:     NFadeL 80, l80
 722:     'Flashers
 723:     Flashm 119, f19a
 724:     Flash 119, f19
 725:     Flashm 120, f20a
 726:     Flashm 120, f20b
 727:     Flash 120, f20
 728:     NFadeLm 121, f21b
 729:     Flashm 121, f21a
 730:     Flashm 121, f21c
 731:     Flashm 121, f21d
 732:     Flash 121, f21
 733:     NFadeLm 122, f22b
 734:     Flashm 122, f22a
 735:     Flashm 122, f22c
 736:     Flash 122, f22
 737:     Flashm 123, f23a
 738:     Flash 123, f23
 739:     Flashm 129, f29a
 740:     Flash 129, f29
 742: End Sub
 744: ' div lamp subs
 745: Sub InitLamps()
```
