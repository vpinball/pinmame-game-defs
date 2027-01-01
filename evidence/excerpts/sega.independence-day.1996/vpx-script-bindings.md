# Independence Day — Controller Bindings of the Table Script

Quoted from the embedded script of Independence Day (Sega 1996) 2.0.vpx (SHA-256 `6ddf6eee0033e7362f11cf6aeeabba393ca5d7883a452e7ff17e29b12713fc36`). Line numbers are the file's own; blank lines are left out.

## Library and game

```text
   9: LoadVPM "01530000","SEGA.vbs",3.1
  10: '********************************************
  11: '**     Game Specific Code Starts Here     **
  12: '********************************************
  14: Const cGameName="id4",UseSolenoids=2,UseLamps=0,UseGI=0, SCoin="coin"
  15: Const cSingleLFlip = 0
  16: Const cSingleRFlip = 0
```

## Solenoids

```text
  22: SolCallback(1)="bsTroughKick.SolOut"
  23: SolCallback(2)="AutoPlunger"
  24: SolCallback(3)="bsVUK.SolOut"
  26: SolCallback(6) ="SetLamp 106," 'Flash Bottom
  27: SolCallback(7) ="SetLamp 107," 'Flash Right Ramp
  28: SolCallback(8) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
  29: 'SolCallback(9) = "vpmSolSound ""Bumper1"","
  30: 'SolCallback(10) = "vpmSolSound ""Bumper2"","
  31: 'SolCallback(11) = "vpmSolSound ""Bumper3"","
  32: 'SolCallback(12) = "vpmSolSound ""Slingshot_Left"","
  33: 'SolCallback(13) = "vpmSolSound ""Slingshot_Right"","
  35: SolCallback(17)="SolLockout"
  37: SolCallback(19) ="LGate"  'Left Control Gate
  38: SolCallback(20) ="RGate"  'Right Control Gate
  40: SolCallback(23) ="SetLamp 123," 'Flash Bottom
  42: SolCallback(25) ="SetLamp 125," 'F1
  43: SolCallback(26) ="SetLamp 126," 'F2
  44: SolCallback(27) ="SetLamp 127," 'F3
  45: SolCallback(28) ="SetLamp 128," 'F4
  46: SolCallback(29) ="SetLamp 129," 'F5
  47: SolCallback(30) ="SetLamp 130," 'F6
  48: SolCallback(31) ="SetLamp 131," 'F7
  49: SolCallback(32) ="SetLamp 132," 'F8
  51: SolCallback(34)="OpenAlien"
  53: SolCallback(sLRFlipper) = "SolRFlipper"
  54: SolCallback(sLLFlipper) = "SolLFlipper"
  56: Sub SolLFlipper(Enabled)
  57:      If Enabled Then
  58:          PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd
  59:      Else
  60:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart
  61:      End If
  62:   End Sub
  64: Sub SolRFlipper(Enabled)
  65:      If Enabled Then
  66:          PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd:UpperRightFlipper.RotateToEnd
  67:      Else
  68:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart:UpperRightFlipper.RotateToStart
  69:      End If
  70: End Sub
  73: Sub AutoPlunger(Enabled)
  74:     if enabled then
  75:     Plunger.Kick 0,55
  76:     PlaySound SoundFX("Popper",DOFContactors)
  77:     end if
  78: End Sub
  80: Sub LGate(Enabled)
  81:     if enabled then
  82:     LeftGate.Open = 1
  83:     PlaySound SoundFX("Popper",DOFContactors)
  84:     Else
  85:     LeftGate.Open = 0
  86:     end if
  87: End Sub
  90: Sub RGate(Enabled)
  91:     if enabled then
  92:     RightGate.Open = 1
  93:     PlaySound SoundFX("Popper",DOFContactors)
  94:     Else
  95:     RightGate.Open = 0
  96:     end if
  97: End Sub
  99: 'Stern-Sega GI
 100: set GICallback = GetRef("UpdateGI")
 101: Sub UpdateGI(no, Enabled)
 102: '       SetLamp 134, Enabled    'Backwall bulbs
 103:     If Enabled Then
 104:         Dim xx
 105:         For each xx in GI:xx.State = 1:Next
 106:         PlaySound "fx_relay"
 107:     Else
 108:         For each xx in GI:xx.State = 0:Next
 109:         PlaySound "fx_relay"
 110:     End If
 111: End Sub
```

## Keys

```text
 118: Sub Table1_KeyDown(ByVal KeyCode)
 119:     If KeyCode=PlungerKey Then Controller.Switch(53)=1
 120:     If vpmKeyDown(KeyCode) Then Exit Sub
 121: End Sub
 123: Sub Table1_KeyUp(ByVal KeyCode)
 124:     If KeyCode=PlungerKey Then Controller.Switch(53)=0
 125:     If vpmKeyUp(KeyCode) Then Exit Sub
 126: End Sub
```

## Table setup

```text
 158:     vpmNudge.TiltSwitch=1:
 159:     vpmNudge.Sensitivity=2
 160:     vpmNudge.TiltObj=Array(LeftSlingShot, RightSlingShot, LeftBumper, BotBumper, RightBumper)
 162:     set bsTrough = new cvpmBallStack
 163:         bsTrough.InitSw 0,14,13,12,11,0,0,0
 164:         bsTrough.Balls = 4
 166:     Set bsTroughKick = new cvpmBallStack
 167:         bsTroughKick.Initsaucer BallRelease,15,85,7
 168:         bsTroughKick.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
 170:     set bsvuk =new cvpmballstack
 171:         bsvuk.initsw 0,44,0,0,0,0,0,0
 172:         bsvuk.initkick Super_Vuk,180,10
 173:         bsvuk.InitExitSnd SoundFX("popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
 176:     AlienHeadWall.IsDropped=False
```

## Trough and up-kicker

```text
 184: Sub SolLockout(Enabled)
 185:     If Enabled Then
 186:         bsTrough.ExitSol_On
 187:         BallRelease.CreateBall
 188:         bsTroughKick.AddBall 0
 189:     End If
 190: End Sub
 192: '*****************************
 193: '**        FrontVuk         **
 194: '*****************************
 196: Sub  FrontVuk_Hit
 197:      vpmTimer.PulseSw 45
 198:      FrontVuk.DestroyBall
 199:      playsound "popper_ball"
 200:      bsvuk.AddBall 0
 201: End Sub
 203: '*****************************
 204: '**        SideVuk          **
 205: '*****************************
 207: Sub  SideVuk_Hit
 208:      vpmTimer.PulseSw 46
 209:      vpmTimer.PulseSw 41
 210:      SideVuk.DestroyBall
 211:      playsound "popper_ball"
 212:      bsvuk.AddBall 0
 213: End Sub
 215: '*****************************
 216: '**        RearVuk          **
 217: '*****************************
 219: Sub  RearVuk_Hit
 220:      vpmTimer.PulseSw 43
 221:      vpmTimer.PulseSw 41
 222:      RearVuk.DestroyBall
 223:      playsound "popper_ball"
 224:      bsvuk.AddBall 0
 225: End Sub
```

## Alien head

```text
 246: Sub TriggerAlienHeadOpto_Hit:vpmTimer.PulseSw 42:End Sub
 248: Sub OpenAlien(Enabled)
 249:     If Enabled Then
 250:     Controller.Switch(52)=True
 251:     AlienHeadWall.IsDropped=True
 252:     LeftHeadPrim.TransX = +25
 253:     LeftHeadPrim.RotZ = +25
 254:     RightHeadPrim.TransX = -25
 255:     RightHeadPrim.RotZ = -25
 256:     PlaySound SoundFX("fx_Flipperup",DOFContactors)
 257:     Else
 258:     Controller.Switch(52)=False
 259:     AlienHeadWall.IsDropped=False
 260:     LeftHeadPrim.TransX = 0
 261:     LeftHeadPrim.RotZ = 0
 262:     RightHeadPrim.TransX = 0
 263:     RightHeadPrim.RotZ = 0
 264:     End If
 265: End Sub
```

## Targets and bumpers

```text
 271: Sub MiniLoopSU_Hit:vpmTimer.PulseSw 25:Playsound "target":End Sub
 272: Sub CenterRampSU_Hit:vpmTimer.PulseSw 27:Playsound "target":End Sub
 273: Sub RightRampLeftSU_Hit:vpmTimer.PulseSw 28:Playsound "target":End Sub
 274: Sub RightRampRightSU_Hit:vpmTimer.PulseSw 29:Playsound "target":End Sub
 275: Sub superjackpotSU_Hit:vpmTimer.PulseSw 24:Playsound "target":End Sub
 276: Sub Area51Bot_Hit:vpmTimer.PulseSw 47:Playsound "target":End Sub
 277: Sub Area51Mid_Hit:vpmTimer.PulseSw 34:Playsound "target":End Sub
 278: Sub Area51Top_Hit:vpmTimer.PulseSw 33:Playsound "target":End Sub
 279: Sub HurryUpBot_hit:vpmTimer.PulseSw 48:Playsound "target":End Sub
 280: Sub HurryUpMid_Hit:vpmTimer.PulseSw 36:Playsound "target":End Sub
 281: Sub HurryUpTop_Hit:vpmTimer.PulseSw 35:Playsound "target":End Sub
 283: '*****************************
 284: '**     TurboBumpers        **
 285: '*****************************
 287: Sub LeftBumper_Hit:vpmTimer.PulseSw 49:Playsound "fx_bumper1":End Sub
 288: Sub BotBumper_Hit:vpmTimer.PulseSw 50:Playsound "fx_bumper3":End Sub
 289: Sub RightBumper_Hit:vpmTimer.PulseSw 51:Playsound "fx_bumper2":End Sub
```

## Lanes, ramps and orbits

```text
 297: Sub Drain_Hit:bsTrough.AddBall Me:Playsound "drain":End Sub
 298: Sub Trigger16_Hit:Controller.switch(16) = True : playsound"rollover" : End Sub
 299: Sub Trigger16_Unhit:Controller.switch(16) = False:end sub
 300: Sub Trigger18_Hit:Controller.switch(18) = True : playsound"RampUp" : End Sub
 301: Sub Trigger18_Unhit:Controller.switch(18) = False:end sub
 302: Sub Trigger19_Hit:Controller.switch(19) = True : playsound"fx_metalrolling" : End Sub
 303: Sub Trigger19_Unhit:Controller.switch(19) = False:end sub
 304: Sub Trigger20_Hit:Controller.switch(20) = True : playsound"RampUp" : End Sub
 305: Sub Trigger20_Unhit:Controller.switch(20) = False:end sub
 306: Sub Trigger21_Hit:Controller.switch(21) = True : playsound"rollover" : End Sub
 307: Sub Trigger21_Unhit:Controller.switch(21) = False:end sub
 308: Sub Trigger22_Hit:Controller.switch(22) = True : playsound"RampUp" : End Sub
 309: Sub Trigger22_Unhit:Controller.switch(22) = False:end sub
 310: Sub Trigger23_Hit:Controller.switch(23) = True : playsound"fx_metalrolling" : End Sub
 311: Sub Trigger23_Unhit:Controller.switch(23) = False:end sub
 312: Sub Trigger57_Hit:Controller.switch(57) = True : playsound"rollover" : End Sub
 313: Sub Trigger57_Unhit:Controller.switch(57) = False:end sub
 314: Sub Trigger58_Hit:Controller.switch(58) = True : playsound"rollover" : End Sub
 315: Sub Trigger58_Unhit:Controller.switch(58) = False:end sub
 316: Sub Trigger60_Hit:Controller.switch(60) = True : playsound"rollover" : End Sub
 317: Sub Trigger60_Unhit:Controller.switch(60) = False:end sub
 318: Sub Trigger61_Hit:Controller.switch(61) = True : playsound"rollover" : End Sub
 319: Sub Trigger61_Unhit:Controller.switch(61) = False:end sub
 320: Sub Trigger37_Hit:Controller.switch(37) = True : playsound"rollover" : End Sub
 321: Sub Trigger37_Unhit:Controller.switch(37) = False:end sub
 322: Sub Trigger38_Hit:Controller.switch(38) = True : playsound"RampMidway" : End Sub
 323: Sub Trigger38_Unhit:Controller.switch(38) = False:end sub
 324: Sub Trigger39_Hit:Controller.switch(39) = True : playsound"rollover" : End Sub
 325: Sub Trigger39_Unhit:Controller.switch(39) = False:end sub
 326: Sub Trigger40_Hit:Controller.switch(40) = True : playsound"RampEnd" : End Sub
 327: Sub Trigger40_Unhit:Controller.switch(40) = False:end sub
 328: Sub Trigger30_Hit:Controller.switch(30) = True : playsound"rollover" : End Sub
 329: Sub Trigger30_Unhit:Controller.switch(30) = False:end sub
 330: Sub Trigger31_Hit:Controller.switch(31) = True : playsound"RampMidway" : End Sub
 331: Sub Trigger31_Unhit:Controller.switch(31) = False:end sub
 332: Sub Trigger32_Hit:Controller.switch(32) = True : playsound"RampEnd" : End Sub
 333: Sub Trigger32_Unhit:Controller.switch(32) = False:end sub
 334: Sub Trigger9_Hit:Controller.switch(9) = True : playsound"rollover" : End Sub
 335: Sub Trigger9_Unhit:Controller.switch(9) = False:end sub
```

## Lamps and flash lamps

```text
 404: Sub UpdateLamps()
 405: NFadeL 1, Light1
 406: NFadeL 2, Light2
 407: NFadeL 3, Light3
 408: NFadeL 4, Light4
 409: NFadeL 5, Light5
 410: NFadeL 6, Light6
 411: NFadeL 7, Light7
 412: NFadeL 8, Light8
 413: NFadeL 9, Light9
 414: NFadeL 10, Light10
 415: NFadeL 11, Light11
 416: NFadeL 12, Light12
 417: NFadeL 13, Light13
 418: NFadeL 14, Light14
 419: NFadeL 15, Light15
 420: NFadeL 16, Light16
 421: NFadeL 17, Light17
 422: NFadeL 18, Light18
 423: NFadeL 19, Light19
 424: NFadeL 20, Light20
 425: NFadeL 21, Light21
 426: NFadeL 22, Light22
 427: NFadeL 23, Light23
 428: NFadeL 24, Light24
 429: NFadeL 25, Light25
 430: NFadeL 26, Light26
 431: NFadeL 27, Light27
 432: NFadeL 28, Light28
 433: NFadeL 29, Light29
 434: NFadeL 30, Light30
 435: NFadeL 31, Light31
 436: NFadeL 32, Light32
 437: NFadeL 33, Light33
 438: NFadeL 34, Light34
 439: NFadeL 35, Light35
 440: NFadeL 36, Light36
 441: NFadeL 37, Light37
 442: NFadeL 38, Light38 'Ramp LED
 443: NFadeL 39, Light39
 444: 'NFadeL 40, Light40 'Not used
 445: NFadeL 41, Light41
 446: NFadeL 42, Light42
 447: NFadeL 43, Light43
 448: NFadeL 44, Light44
 449: NFadeL 45, Light45
 450: NFadeL 46, Light46
 451: NFadeL 47, Light47
 452: NFadeL 48, Light48
 453: NFadeL 49, Light49 'Bumper
 454: NFadeL 50, Light50 'Bumper
 455: NFadeL 51, Light51 'Bumper
 456: NFadeL 52, Light52
 457: NFadeL 53, Light53
 458: NFadeL 54, Light54
 459: NFadeL 55, Light55
 460: NFadeL 56, Light56
 461: 'NFadeL 57, Light57 'Alien Head
 462: NFadeL 58, Light58
 463: NFadeL 59, Light59
 464: NFadeL 60, Light60
 465: NFadeL 61, Light61
 466: NFadeL 62, Light62
 467: NFadeL 63, Light63
 468: 'NFadeL 64, Light64 'Launch Button
 469: NFadeL 65, Light65
 471: 'Solenoid Controlled Lamps
 473:  NFadeL 106, S106
 474:  NFadeL 107, S107
 475:  NFadeL 123, S123
 476:  NFadeL 125, S125
 477:  NFadeL 126, S126
 478:  NFadeL 127, S127
 479:  NFadeL 128, S128
 480:  NFadeL 129, S129
 481:  NFadeLm 130, S130a
 482:  NFadeL 130, S130
 483:  NFadeL 131, S131
 484:  NFadeL 132, S132
 486: End Sub
```

## Slingshots

```text
 605: Sub RightSlingShot_Slingshot
 606:     vpmTimer.PulseSw 62
```

```text
 625: Sub LeftSlingShot_Slingshot
 626:     vpmTimer.PulseSw 59
```
