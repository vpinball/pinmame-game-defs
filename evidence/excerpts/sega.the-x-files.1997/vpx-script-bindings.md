# The X Files — Controller Bindings of the Table Script

Quoted from the embedded script of The X Files (Sega 1997).vpx (SHA-256 `73be59842588e40cae9c3ab77e979d9ae385e39bd6761df00aabf75c209188de`). Line numbers are the file's own; blank lines are left out.

## Library and game

```text
  20: LoadVPM "01560000", "SEGA.VBS", 3.26
```

```text
  25: Const cGameName = "xfiles"
  26: Const UseSolenoids = 1
  27: Const UseGI = 0
  28: Const UseSync = 0
  29: Const HandleMech = 0
```

## Table setup

```text
  79:     vpmNudge.TiltSwitch = swTilt
  81:     ' Trough
  82:     Set bsTrough = New cvpmBallStack
  83:     With bsTrough
  84:         .InitSw 0, 15, 14, 13, 12, 0, 0, 0
  85:         .InitKick BallRelease, 90, 8
  86:         .InitExitSnd "ballrel", "Solenoid"
  87:         .Balls = 4
  88:     End With
  90:     'File Cabinet Magnet
  91:     Set mFCMag = New cvpmMagnet
  92:     With mFCMag
  93:         .InitMagnet fcMagnet, 40
  94:         .Solenoid = 14
  95:         .GrabCenter = 0
  96:     End With
```

```text
  98:     ' File Cabinet Motor
  99:     Set mechFC = New cvpmMech
 100:     With mechFC
 101:         .MType = vpmMechLinear + vpmMechReverse + vpmMechOneSol + vpmMechLengthSw
 102:         .Sol1 = 21
 103:         .Length = 135
 104:         .Steps = 135
 105:         .AddSw 45, 0, 4
 106:         .AddSw 44, 67, 69
 107:         .AddSw 43, 131, 135
 108:         .CallBack = GetRef("UpdateFC")
 109:         .Start
 110:     End With
```

```text
 117:     plunger.pullback
 118:     Trapdoor1.Collidable = 0:Trapdoor2.IsDropped = 1:Trapdoor3.IsDropped = 1
```

## Keys

```text
 133:     If keycode = PlungerKey Then controller.switch(53) = true
```

```text
 141:     If keycode = PlungerKey Then controller.switch(53) = false
```

## Switches

```text
 147: ' Slings & div switches
 148: Sub LeftSlingShot_Slingshot:PlaySound SoundFX("slingshot",DOFContactors):vpmTimer.PulseSw 59:End Sub
 149: Sub RightSlingShot_Slingshot:PlaySound SoundFX("slingshot",DOFContactors):vpmTimer.PulseSw 62:End Sub
 151: ' Bumpers
 152: Sub Bumper1_Hit:vpmTimer.PulseSw 49:PlaySound SoundFX("bumper1",DOFContactors):End Sub
 153: Sub Bumper2_Hit:vpmTimer.PulseSw 50:PlaySound SoundFX("bumper2",DOFContactors):End Sub
 154: Sub Bumper3_Hit:vpmTimer.PulseSw 51:PlaySound SoundFX("bumper1",DOFContactors):End Sub
 156: ' Drain holes, vuks & saucers
 157: Sub Drain_Hit:PlaySound "drain":vpmTimer.PulseSw 10:bsTrough.AddBall Me:End Sub 'UpdateGI = 0:updateGITimer:
 158: Sub sw39_Hit:PlaySound "hole_enter":vpmTimer.PulseSw 39:UpdateGI = 2:End Sub 'updateGITimer:
 159: Sub sw42a_Hit:PlaySound "hole_enter":End Sub:
 160: Sub sw42_hit:vpmTimer.PulseSw 42:End Sub:
 161: Sub sw41_Hit:vpmTimer.PulseSw 41:End Sub:
 162: sub sw41a_Hit:PlaySound "hole_enter":UpdateGI = 2:updateGITimer:end sub
 163: Sub sw48_Hit:controller.Switch(48) = 1:end Sub
 164: Sub sw48_unHit:controller.Switch(48) = 0:End sub
 166: ' Rollovers & Ramp Switches
 167: Sub sw16_Hit:Controller.Switch(16) = 1:PlaySound "sensor":Plungerlight.state = 1:End Sub 'UpdateGI = 1:updateGITimer:
 168: Sub sw16_Unhit:Controller.Switch(16) = 0:Plungerlight.state = 0:End Sub
 169: Sub sw25_Hit:Controller.Switch(25) = 1:PlaySound "sensor":End Sub
 170: Sub sw25_Unhit:Controller.Switch(25) = 0:End Sub
 171: Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 172: Sub sw26_Unhit:Controller.Switch(26) = 0:PlaySound "metalrolling":End Sub
 173: Sub sw27_Hit:Controller.Switch(27) = 1:PlaySound "sensor":End Sub
 174: Sub sw27_Unhit:Controller.Switch(27) = 0:End Sub
 175: Sub sw28_Hit:Controller.Switch(28) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 176: Sub sw28_Unhit:Controller.Switch(28) = 0:PlaySound "metalrolling":End Sub
 177: Sub sw46_Hit:Controller.Switch(46) = 1:End Sub
 178: Sub sw46_Unhit:Controller.Switch(46) = 0:End Sub
 179: Sub sw47_Hit:Controller.Switch(47) = 1:PlaySound "sensor":End Sub
 180: Sub sw47_Unhit:Controller.Switch(47) = 0:End Sub
 181: Sub sw29_Hit:Controller.Switch(29) = 1:PlaySound "sensor":End Sub
 182: Sub sw29_UnHit:Controller.Switch(29) = 0:End Sub
 183: Sub sw30_Hit:Controller.Switch(30) = 1:PlaySound "sensor":End Sub
 184: Sub sw30_UnHit:Controller.Switch(30) = 0:End Sub
 185: Sub sw31_Hit:Controller.Switch(31) = 1:PlaySound "sensor":End Sub
 186: Sub sw31_UnHit:Controller.Switch(31) = 0:End Sub
 187: Sub sw33_Hit:Controller.Switch(33) = 1:PlaySound "sensor":End Sub
 188: Sub sw33_UnHit:Controller.Switch(33) = 0:End Sub
 189: Sub sw34_Hit:Controller.Switch(34) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 190: Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
 191: Sub sw35_Hit:Controller.Switch(35) = 1:PlaySound "sensor":End Sub
 192: Sub sw35_UnHit:Controller.Switch(35) = 0:End Sub
 193: Sub sw36_Hit:Controller.Switch(36) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 194: Sub sw36_UnHit:Controller.Switch(36) = 0:End Sub
 195: Sub sw37_Hit:Controller.Switch(37) = 1:PlaySound "sensor":End Sub
 196: Sub sw37_UnHit:Controller.Switch(37) = 0:End Sub
 197: Sub sw38_Hit:Controller.Switch(38) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 198: Sub sw38_UnHit:Controller.Switch(38) = 0:End Sub
 199: Sub sw57_Hit:Controller.Switch(57) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 200: Sub sw57_UnHit:Controller.Switch(57) = 0:End Sub
 201: Sub sw58_Hit:Controller.Switch(58) = 1:PlaySound "sensor":End Sub
 202: Sub sw58_UnHit:Controller.Switch(58) = 0:End Sub
 203: Sub sw61_Hit:Controller.Switch(61) = 1:PlaySound "sensor":End Sub
 204: Sub sw61_UnHit:Controller.Switch(61) = 0:End Sub
 205: Sub sw60_Hit:Controller.Switch(60) = 1:PlaySound "sensor":GIFlash.enabled = 1:End Sub ':UpdateGI = 0:UpdateGITimer
 206: Sub sw60_UnHit:Controller.Switch(60) = 0:End Sub
```

```text
 209: Sub sw17_Hit:vpmTimer.PulseSw 17:sw17.TransY = 5:TargetTimer.Enabled = 1:PlaySound "target":End Sub
 210: Sub sw18_Hit:vpmTimer.PulseSw 18:sw18.TransY = 5:TargetTimer.Enabled = 1:PlaySound "target":End Sub
 211: Sub sw19_Hit:vpmTimer.PulseSw 19:sw19.TransY = 5::TargetTimer.Enabled = 1:PlaySound "target":End Sub
 212: Sub sw20_Hit:vpmTimer.PulseSw 20:sw20.TransY = -5:TargetTimer.Enabled = 1:PlaySound "target":End Sub
 213: Sub sw21_Hit:vpmTimer.PulseSw 21:sw21.TransY = -5:TargetTimer.Enabled = 1:PlaySound "target":End Sub
 214: Sub sw22_Hit:vpmTimer.PulseSw 22:sw22.TransY = -5:TargetTimer.Enabled = 1:PlaySound "target":End Sub
```

## Solenoids

```text
 229: SolCallBack(1) = "bsTrough.SolOut"
 230: SolcallBack(2) = "vpmsolautoplunger plunger,32,"
 231: Solcallback(3) = "VUK"
 232: Solcallback(17) = "SolTrapdoor"
 233: Solcallback(18) = "SolRampdiv"
 234: Solcallback(19) = "SolLoopdiv"
 235: ' (20) ' Not used
 236: ' (21) 'FileCabinet Motor
 237: SolCallback(22) = "Flasher22" 'Fash top Mid x2
 238: 'SolCallback(23) = "Flasher23" 'Flash Trapdoor x1 under trapdoor (not visible?)
 239: SolCallback(25) = "Flasher25" 'Flash RT Ramp Top x 1
 240: SolCallback(26) = "Flasher26"   'Flash Pops x2
 241: SolCallback(27) = "Flasher27"   'Flash LT Ramp x2
 242: SolCallback(28) = "Flasher28"   'Flash Bot LT x2
 243: SolCallback(29) = "Flasher29"	'Flash Bot RT x1
 244: SolCallback(30) = "Flasher30"	'Flash RT Ramp Top x1
 245: SolCallback(31) = "Flasher31" 'Flash RT Ramp BOT x1
 246: SolCallback(32) = "Flasher32" 'Flash Miniloop x1
```

```text
 248: Sub SolTrapdoor(Enabled)
 249:     If Enabled Then
 250:         trapdoor1.Collidable = 1
 251: 		TDCase = 1
 252: 		sw42a.timerenabled = 1
 253:         trapdoor2.isdropped = false
 254:         trapdoor3.isdropped = false
 255:         sw42a.Enabled = true
 256:         controller.switch(40) = true
 257: 		Trappdoorlight.state = 1
 259:     Else
 260:         trapdoor1.Collidable = 0
 261: 		TDCase = 3
 262: 		sw42a.timerenabled = 1
 263:         trapdoor2.isdropped = true
 264:         trapdoor3.isdropped = true
 265:         sw42a.Enabled = false
 266:         controller.switch(40) = false
 267: 		Trappdoorlight.state = 0
 268:     End If
```

```text
 281: Sub VUK(enabled)
 282: 	sw48.kickz 0, 86, 0, 175
 283: 	Playsound SoundFX("solenoid",DOFContactors)
 284: 	controller.Switch(48)=0
 285: End Sub
 287: Sub SolRampdiv(Enabled)
 288:     If Enabled Then
 289:         Diverter1.isdropped = false
 290: 		diverter.ObjRoty = 0
 291:     Else
 292:         Diverter1.isdropped = true
 293: 		diverter.ObjRotY = 15
 294:     End If
 295: End Sub
 297: Sub SolLoopdiv(Enabled)
 298:     If Enabled Then
 299:         loopdiv.isdropped = false
 300:     Else
 301:         loopdiv.isdropped = true
 302:     end if
 303: End Sub
```

```text
 311: SolCallback(sLRFlipper) = "SolRFlipper"
 312: SolCallback(sLLFlipper) = "SolLFlipper"
```

## File cabinet

```text
 344: Sub UpdateFC(aCurrPos, aSpeed, aLastPos)
 345: 	PlaySound SoundFX("Motor1",DOFGear)
 346:     FCCurrPos = aCurrPos
 347: 	FileCabinet.transY = (aCurrPos -135)
 348: 	FileCabinetDoor.Z = (aCurrPos +75)
 349: 	CabLightG.TransY = (aCurrPos -135)
 350: 	CabLightR.TransY = (aCurrPos -135)
 351: 	CabLightSrew1.TransY = (aCurrPos -135)
 352: 	CabLightSrew2.TransY = (aCurrPos -135)
 353: 	l73.bulbHaloHeight = aCurrPos +135
 354: 	l74.bulbhaloHeight = aCurrPos +135
 355: 	FlasherLED74.Height = aCurrPos +160
 356: 	FlasherLED73.Height = aCurrPos +160
 358: 	If aCurrPos < 4 Then CabFront.isDropped = 1
 359: 	If aCurrPos > 4 Then CabFront.isDropped = 0
 360: end Sub
 362: Sub cabtimer_Timer
 363: 		If controller.Switch(45) = True Then
 364: 		CabFront.isdropped = 1
 365: 	Else
 366: 		CabFront.isdropped = 0
 367: 	End If
 368: 	me.enabled = 0
 369: End Sub
 371: Sub CabFront_Hit
 372: 	UpdateGI = 0
```

## Lamps

```text
 677: Set LampCallback = GetRef("Lamps") ' individual lampcallbacks instead of using vpmMapLights (no reason, just because)
 678: 	Sub Lamps
 679: 		L1.State = Controller.Lamp(1)
 680: 		L2.State = Controller.Lamp(2)
 681: 		L3.State = Controller.Lamp(3)
 682: 		L4.State = Controller.Lamp(4)
 683: 		L5.State = Controller.Lamp(5)
 684: 		L6.State = Controller.Lamp(6)
 685: 		L7.State = Controller.Lamp(7)
 686: 		L8.State = Controller.Lamp(8)
 687: 		L9.State = Controller.Lamp(9)
 688: 		l9a.State = Controller.Lamp(9)
 689: 		L10.State = Controller.Lamp(10)
```

```text
 775: 		L55.State = Controller.Lamp(55) 'Left Spotlight
 776: 		L55b.state = Controller.Lamp(55)'Left Spotlight
 777: 		L55b1.state = Controller.Lamp(55)'Left Spotlight
 778: 		L55b2.state = Controller.Lamp(55)'Left Spotlight
 779: 		L56.State = Controller.Lamp(56) 'Right Spotlight
 780: 		L56b.state = Controller.Lamp(56)'Right Spotlight
 781: 		L56b1.state = Controller.Lamp(56)'Right Spotlight
```

```text
 798: 		L65.State = Controller.Lamp(65)
 799: 		L66.State = Controller.Lamp(66)
 800: 		L66a.State = Controller.Lamp(66)
 801: 		L68.State = Controller.Lamp(68)
 802: 		L68a.State = Controller.Lamp(68)
 803: 		L71.State = Controller.Lamp(71)
 804: 		l71a.State = Controller.Lamp(71)
 805: 		L73.State = Controller.Lamp(73)
 806: 		L74.State = Controller.Lamp(74)
```

## General illumination

```text
 825: Set GICallback = GetRef("GIUpdate")
 827: Sub GIUpdate(no, Enabled)
 828: Dim x
 832:     For each x in GI
 833:         x.State = ABS(Enabled)
 834:     Next
 838:     For each x in GI3
 839:         x.State = ABS(Enabled)
 840:     Next
```

Lines 679 to 806 write one light object `L<n>` per lamp `n`, most of them with a second one `l<n>a`. Every number from 1 to 66, 68, 71, 73 and 74 appears; 67, 69, 70, 72 and 75 to 80 don't.
