# Gold Wings retained table script

Source: `script.vbs` of the retained table (32assassin's table, mod 1.0.0 by versins77), by line number. Tabs are shown as four spaces.

Game name:

```vb
  45  Const cGameName="goldwing",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin_in_1"
```

Solenoids:

```vb
  64  SolCallback(1)="bsSaucer.SolOut"
  65  SolCallback(2)="vpmFlasher Array(Flasher2,Flasher2a),"    'vertical loop lamps
  66  SolCallback(5)="vpmFlasher Array(Flasher5,Flasher5a),"  'Red Dome Flashers
  67  SolCallback(6)="vpmFlasher Flasher6,"                      'Blue Dome Flasher
  68  SolCallback(8)=  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
  69  SolCallback(9)="bsTrough.SolIn"
  70
  71  SolCallback(sLRFlipper) = "SolRFlipper"
  72  SolCallback(sLLFlipper) = "SolLFlipper"
```

Nudge, trough, hole and the second ball:

```vb
 185      vpmNudge.TiltSwitch=57
 186      vpmNudge.Sensitivity=5
 187      vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,Bumper4,LeftSlingShot,CenterSlingShot,RightSlingShot)
 188
 189      Set bsTrough=New cvpmBallstack
 190      bsTrough.InitSw 66,46,56,0,0,0,0,0
 191      bsTrough.InitKick BallRelease,115,3
 192      bsTrough.InitExitSnd SoundFX("ballrelease1",DOFContactors), SoundFX("Solenoid",DOFContactors)
 193      bsTrough.Balls=1
 194
 195      Set bsSaucer=New cvpmBallstack
 196      bsSaucer.InitSaucer Kicker1,74,180,5
 197      bsSaucer.InitExitSnd SoundFX("saucer_kick",DOFContactors), SoundFX("Solenoid",DOFContactors)
 198
 199      Kicker2.CreateBall
 200      Kicker2.Kick 180,1
 201  End Sub
 202  '**********************************************************************************************************
```

Flipper keys, which also close 16 and 76:

```vb
 206  Sub Table1_KeyDown(ByVal keycode)
 207      If KeyCode=LeftFlipperKey Then Controller.Switch(6)=1
 208      If KeyCode=RightFlipperKey Then
 209          Controller.Switch(16)=1
 210          Controller.Switch(76)=1
 211      End If
 212
```

Drain, hole and lanes:

```vb
 269  'Ball drain and siren ON =  stop Siren
 270  Sub Drain_Hit():bsTrough.AddBall ME:StopSound"Siren" : RandomSoundDrain Drain : End Sub
 271  Sub Kicker1_Hit:bsSaucer.AddBall 0 : playsound "saucer_enter_1" : End Sub
 272
 273  'Rollover trigger wires
 274  Sub sw42_Hit
 275  Controller.Switch(42)=1
 276  If Light24.State=1 Then
 277  StopSound"Siren"
 278  PlaySound"Siren"
 279  End If
 280  End Sub
 281  Sub sw42_unHit:Controller.Switch(42)=0:End Sub
 282  Sub sw50_Hit:Controller.Switch(50)=1:PlaySound"":End Sub
 283  Sub sw50_unHit:Controller.Switch(50)=0:End Sub
 284  Sub sw53_Hit:Controller.Switch(53)=1:PlaySound"":End Sub
 285  Sub sw53_unHit:Controller.Switch(53)=0:End Sub
 286  Sub sw54_Hit:Controller.Switch(54)=1:PlaySound"":End Sub
 287  Sub sw54_unHit:Controller.Switch(54)=0:End Sub
 288  Sub sw63_Hit:Controller.Switch(63)=1:PlaySound"":End Sub
 289  Sub sw63_unHit:Controller.Switch(63)=0:End Sub
 290  Sub sw73_Hit:Controller.Switch(73)=1:PlaySound"":End Sub
 291  Sub sw73_unHit:Controller.Switch(73)=0:End Sub
```

Bumpers, spinner, gates and targets:

```vb
 294  Sub Bumper1_Hit:vpmTimer.PulseSw 55 : RandomSoundBumperTop Bumper1: End Sub
 295  Sub Bumper2_Hit:vpmTimer.PulseSw 55 : RandomSoundBumpermiddle Bumper2: End Sub
 296  Sub Bumper3_Hit:vpmTimer.PulseSw 55 : RandomSoundBumperbottom Bumper3: End Sub
 297  Sub Bumper4_Hit:vpmTimer.PulseSw 55 : RandomSoundBumperbottom Bumper4: End Sub
 298
 299  'Spinner
 300  Sub sw43_Spin:vpmTimer.PulseSw 43:SoundSpinner sw43:End Sub
 301
 302  'Gate Triggers
 303  Sub sw40_Hit:vpmTimer.PulseSw 40:End Sub
 304  Sub sw41_Hit:vpmTimer.PulseSw 41:End Sub
 305  Sub sw44_Hit:vpmTimer.PulseSw 44:End Sub
 306  Sub sw45_Hit:vpmTimer.PulseSw 45:End Sub
 307  Sub sw54a_Hit:vpmTimer.PulseSw 54:End Sub
 308  Sub sw64_Hit:vpmTimer.PulseSw 64:End Sub
 309  Sub sw65_Hit:vpmTimer.PulseSw 65:End Sub
 310
 311  'Standup Targets
 312  Sub sw60_Hit:vpmTimer.PulseSw 60:End Sub
 313  Sub sw70_Hit:vpmTimer.PulseSw 70:End Sub
 314
 315  Sub sw51_Hit:vpmTimer.PulseSw 51:End Sub
 316  Sub sw61_Hit:vpmTimer.PulseSw 61:End Sub
 317  Sub sw71_Hit:vpmTimer.PulseSw 71:End Sub
 318
 319  Sub sw52_Hit:vpmTimer.PulseSw 52:End Sub
 320  Sub sw62_Hit:vpmTimer.PulseSw 62:End Sub
 321  Sub sw72_Hit:vpmTimer.PulseSw 72:End Sub
 322
 323  Sub sw55_Hit:vpmTimer.PulseSw 55:End Sub
```

Lamps:

```vb
 330  'Map lights to an array
 331  '**********************************************************************************************************
 332  Lights(0)=Array(GI_001,GI_002,GI_003,GI_004,GI_005,GI_006,GI_007,GI_008,GI_009,GI_020,GI_011,GI_012,GI_013,GI_014,GI_015,GI_016,GI_017,GI_018,GI_019,GI_020,GI_021,GI_31,GI_Bumper_1,GI_Bumper_2,GI_Bumper_3,GI_Bumper_4)  'gameover relay  GI controller
 333  Set Lights(3)=Light3
 334  Set Lights(5)=Light5
 335  Set Lights(6)=Light6
 336  Set Lights(7)=Light7
 337  Set Lights(8)=Light8
 338  Set Lights(9)=Light9
 339  Set Lights(10)=Light10
 340  Set Lights(11)=Light11
 341  Lights(14)=Array(Flasher14,Flasher14a)'flasher under ramp entrance
 342  Lights(15)=Array(Flasher15,Flasher15a)'Orange flasher
 343  Set Lights(16)=Light16
 344  Set Lights(17)=Light17
 345  Set Lights(18)=Light18
 346  Set Lights(19)=Light19
 347  Set Lights(20)=Light20
 348  Set Lights(21)=Light21
 349  Set Lights(22)=Light22
 350  Set Lights(23)=Light23
 351  Set Lights(24)=Light24
 352  Set Lights(25)=Light25
 353  Set Lights(26)=Light26
 354  Set Lights(27)=Light27
 355  Set Lights(28)=Light28
 356  Set Lights(29)=Light29
 357  Set Lights(30)=Light30
 358  Set Lights(31)=Light31
 359  Set Lights(32)=Light32
 360  Set Lights(33)=Light33
 361  Set Lights(34)=Light34
 362  Set Lights(35)=Light35
 363  Set Lights(36)=Light36
 364  Lights(37)=Array(Light37,AL1)
 365  Lights(38)=Array(Light38,AL2)
 366  Lights(39)=Array(Light39,AL3)
 367  Lights(40)=Array(Light40,AL4)
 368  Lights(41)=Array(Light41,AL5)
 369  Set Lights(42)=Light42
 370  Set Lights(43)=Light43
 371  Set Lights(44)=Light44
 372  Set Lights(45)=Light45
 373  Set Lights(46)=Light46
 374
 375  Lights(47)=Array(Light47,Light47B)
 376  Lights(51)=Array(Light51,Light51B)
 377
 378  'Game Control Lights
 379  Set Lights(12)=Light12 'Ball Release
```

Ball release on lamp output 12:

```vb
 381  Set MotorCallback=GetRef("Update12") 'Ball Release Routine
 382
 383  Dim LS12,CS12
 384  CS12=0:LS12=0
 385
 386  Sub Update12
 387      CS12=Light12.State
 388      If LS12<>CS12 Then
 389          If LS12=1 Then bsTrough.ExitSol_On
 390      End If
 391      LS12=CS12
 392  End Sub
 393
```

Kicking rubbers, first lines of each:

```vb
 507  Sub RightSlingShot_Slingshot
 508      vpmTimer.PulseSw 75:
 509      RandomSoundSlingshotRight SLING1
```
```vb
 525  Sub LeftSlingShot_Slingshot
 526      vpmTimer.PulseSw 75
 527      RandomSoundSlingshotLeft SLING2
```
```vb
 543  Sub CenterSlingShot_Slingshot
 544      vpmTimer.PulseSw 75
 545      RandomSoundSlingshotright SLING3
```

Line 200 throws the second ball out of Kicker2 toward the drain when the table starts, so two balls are in play. The three kicking rubbers all pulse 75. The machine has one kicking rubber, the right one, which reports as 30, and two rubber switches on 75.
