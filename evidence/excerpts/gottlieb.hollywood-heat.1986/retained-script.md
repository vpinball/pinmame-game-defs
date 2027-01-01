# Hollywood Heat retained table script

Source: `script.vbs` of the retained table (author BorgDog), by line number. Tabs are shown as four spaces.

Game name, trough and drop targets:

```vb
   4  Const cGameName = "hlywoodh"
```
```vb
  98      vpmNudge.TiltSwitch = 57
  99      vpmNudge.Sensitivity = 1
 100      vpmNudge.TiltObj = Array(leftslingshot, rightslingshot, TopSlingShot, URightSlingShot, bumper1)
 101
 102      Set dtLeft=New cvpmDropTarget
 103          dtLeft.InitDrop Array(sw40,sw50,sw60),Array(40,50,60)
 104          dtLeft.InitSnd SoundFX("drop1",DOFDropTargets),SoundFX("DTReset",DOFDropTargets)
 105
 106      Set dtRight=New cvpmDropTarget
 107          dtRight.InitDrop Array(sw41,sw51,sw61),Array(41,51,61)
 108          dtRight.InitSnd SoundFX("drop1",DOFDropTargets),SoundFX("DTReset",DOFDropTargets)
```

Solenoids, flippers and the paired targets:

```vb
 142  SolCallback(1) =    "SolLLock"
 143  SolCallback(2) =    "SolRLock"
 144  SolCallback(4) =    "dtDrop2"
 145  SolCallback(5) =    "SolLeftTargetReset"
 146  SolCallback(6) =    "SolRightTargetReset"
 147  SolCallback(7) =     "dtDrop3"
 148  SolCallback(8) =    "solknocker"
 149  SolCallback(9) =    "solballrelease"
 150  SolCallback(10) = "FastFlips.TiltSol"
 151
 152  SolCallback(sLRFlipper) = "SolRFlipper"
 153  SolCallback(sLLFlipper) = "SolLFlipper"
 154
 155  Sub SolLFlipper(Enabled)
 156       If Enabled Then
 157          PlaySound SoundFX("fx_Flipperup",DOFFlippers):LeftFlipper.RotateToEnd: LeftFlipper1.RotateToEnd
 158          controller.Switch(6)=1
 159       Else
 160          PlaySound SoundFX("fx_Flipperdown",DOFFlippers):LeftFlipper.RotateToStart: LeftFlipper1.RotateToStart
 161          controller.Switch(6)=0
 162       End If
 163    End Sub
 164
 165  ' paired drop target dropping in "In-Sync" mode
 166
 167  sub dtDrop2(enabled):dtLeft.hit 2:dtRight.hit 2:end sub
 168  sub dtDrop3(enabled):dtLeft.hit 3:dtRight.hit 3:end sub
 169
 170  Sub SolRFlipper(Enabled)
 171       If Enabled Then
 172           PlaySound SoundFX("fx_Flipperup",DOFFlippers):RightFlipper.RotateToEnd:RightFlipper1.RotateToEnd
 173          controller.Switch(16)=1
 174          controller.Switch(71)=1
 175       Else
 176           PlaySound SoundFX("fx_Flipperdown",DOFFlippers):RightFlipper.RotateToStart:RightFlipper1.RotateToStart
 177          controller.Switch(16)=0
 178          controller.Switch(71)=0
 179       End If
 180  End Sub
```

The ten chasing lamp pairs, run by a timer of the table:

```vb
 202  Sub ALlightsTimer_timer
 203
 204      if me.uservalue>1 then
 205              ALlights(me.uservalue-2).state=0
 206              ALlightsA(me.uservalue-2).state=0
 207          elseif me.uservalue=1 then
 208              ALlights(9).state=0
 209              ALlightsA(9).state=0
 210          else
 211              ALlights(8).state=0
 212              ALlightsA(8).state=0
 213      end if
 214
 215      ALlights(me.uservalue).state=1
 216      ALlightsA(me.uservalue).state=1
 217
 218      me.uservalue = me.uservalue+1
 219      if me.uservalue>9 then me.uservalue=0
 220  End sub
```

Holes, trough, drain and the two lamp outputs that work coils:

```vb
 260  Sub sw46_Hit:PlaySound "holein":bslLock.AddBall 0:End Sub
 261  Sub sw56_Hit:PlaySound "holein":bsrLock.AddBall 0:End Sub
 262
 263  Sub SolLLock(enabled)
 264      If enabled Then
 265          bslLock.ExitSol_On
 266          LeftKickTimer.uservalue = 0
 267          PkickarmL.RotZ = 15
 268          LeftKickTimer.Enabled = 1
 269      End If
 270  End Sub
```
```vb
 281  Sub SolRLock(enabled)
 282      If enabled Then
 283          bsrLock.ExitSol_On
 284          RightKickTimer.uservalue = 0
 285          PkickarmR.RotZ = 15
 286          RightKickTimer.Enabled = 1
 287      End If
 288  End Sub
```
```vb
 304  Sub sw10_Hit():Controller.Switch(10) = 1:UpdateTrough:End Sub
 305  Sub sw10_UnHit():Controller.Switch(10) = 0:UpdateTrough:End Sub
 306  Sub sw20_Hit():Controller.Switch(20) = 1:UpdateTrough:End Sub
 307  Sub sw20_UnHit():Controller.Switch(20) = 0:UpdateTrough:End Sub
 308  Sub sw76_Hit():Controller.Switch(76) = 1:UpdateTrough:End Sub
 309  Sub sw76_UnHit():Controller.Switch(76) = 0:UpdateTrough:End Sub
 310
 311  Sub UpdateTrough()
 312      UpdateTroughTimer.Interval = 500
 313      UpdateTroughTimer.Enabled = 1
 314  End Sub
 315
 316  Sub UpdateTroughTimer_Timer()
 317      If sw76.BallCntOver = 0 Then sw20.kick 60, 1
 318      UpdateTroughTimer1.Interval = 500
 319      UpdateTroughTimer1.Enabled = 1
 320      Me.Enabled = 0
 321  End Sub
 322
 323  Sub UpdateTroughTimer1_Timer()
 324      If sw20.BallCntOver = 0 Then sw10.kick 60, 1
 325      Me.Enabled = 0
 326  End Sub
 327
 328  '******************************************************
 329  '                DRAIN & RELEASE
 330  '******************************************************
 331
 332  Sub sw66_Hit()
 333      PlaySoundat "drain", sw66
 334      UpdateTrough
 335      Controller.Switch(66) = 1
 336  End Sub
 337
 338  Sub sw66_UnHit()
 339      Controller.Switch(66) = 0
 340  End Sub
 341
 342  Sub solballrelease(enabled)
 343      If enabled Then
 344          sw66.kick 60,40
 345          PlaySoundat SoundFX("fx_Solenoid",DOFContactors), sw66
 346      End If
 347  End Sub
 348
 349  set Lights(12) = L12
 350
 351  Set LampCallback = GetRef("UpdateMultipleLamps")
 352  Sub UpdateMultipleLamps
 353      if controller.lamp(12)=true and sw76.BallCntOver > 0 then
 354          sw76.kick 60, 7
 355          PlaySoundAt SoundFX("ballrelease",DOFContactors), sw76
 356          UpdateTrough
 357      end if
 358
 359      if controller.lamp(2)=true then dtleft.hit 1:dtRight.hit 1
 360  End Sub
 361
 362
 363
 364  '**********************************************************************************************************
 365  'Plunger code
 366  '**********************************************************************************************************
```

Switch events:

```vb
 467  Sub SolRightTargetReset(enabled)
 468      dim xx
 469      if enabled then
 470          dtRight.SolDropUp enabled
 471      end if
 472  End Sub
 473
 474  Sub SolLeftTargetReset(enabled)
 475      dim xx
 476      if enabled then
 477          dtLeft.SolDropUp enabled
 478      end if
 479  End Sub
 480
 481  'Bumpers
 482
 483  Sub bumper1_Hit : vpmTimer.PulseSw 30 : PlaySoundAt SoundFX("fx_bumper4",DOFContactors), Bumper1: DOF 206, DOFPulse:End Sub
 484
 485
 486
 487
 488  'Wire Triggers
 489  Sub SW42_Hit:Controller.Switch(42)=1::End Sub
 490  Sub SW42_unHit:Controller.Switch(42)=0:End Sub
 491  Sub SW52_Hit:Controller.Switch(52)=1::End Sub
 492  Sub SW52_unHit:Controller.Switch(52)=0:End Sub
 493  Sub SW62_Hit:Controller.Switch(62)=1::End Sub
 494  Sub SW62_unHit:Controller.Switch(62)=0:End Sub
 495  Sub SW73_Hit:Controller.Switch(73)=1::End Sub
 496  Sub SW73_unHit:Controller.Switch(73)=0:End Sub
 497  Sub SW45_Hit:Controller.Switch(45)=1:End Sub
 498  Sub SW45_unHit:Controller.Switch(45)=0:End Sub
 499  Sub SW55_Hit:Controller.Switch(55)=1:End Sub
 500  Sub SW55_unHit:Controller.Switch(55)=0:End Sub
 501  Sub SW65_Hit:Controller.Switch(65)=1:End Sub
 502  Sub SW65_unHit:Controller.Switch(65)=0:End Sub
 503  Sub SW75_Hit:Controller.Switch(75)=1:End Sub
 504  Sub SW75_unHit:Controller.Switch(75)=0:End Sub
 505  Sub SW72_Hit:Controller.Switch(72)=1:End Sub
 506  Sub SW72_unHit:Controller.Switch(72)=0:End Sub
 507  Sub SW70_Hit:Controller.Switch(70)=1:End Sub
 508  Sub SW70_unHit:Controller.Switch(70)=0:End Sub
 509  Sub SW74_Hit:Controller.Switch(74)=1:End Sub
 510  Sub SW74_unHit:Controller.Switch(74)=0:End Sub
 511  Sub SW31_Hit:Controller.Switch(31)=1:End Sub
 512  Sub SW31_unHit:Controller.Switch(31)=0:End Sub
 513
 514
 515  'Targets
 516  Sub sw43_Hit:vpmTimer.PulseSw (43):End Sub
 517  Sub sw53_Hit:vpmTimer.PulseSw (53):End Sub
 518  Sub sw63_Hit:vpmTimer.PulseSw (63):End Sub
 519  Sub sw44_Hit:vpmTimer.PulseSw (44):End Sub
 520  Sub sw54_Hit:vpmTimer.PulseSw (54):End Sub
 521  Sub sw64_Hit:vpmTimer.PulseSw (64):End Sub
 522  Sub sw73_Hit:vpmTimer.PulseSw (73):End Sub
```

Kicking rubbers:

```vb
 604  Sub RightSlingShot_Slingshot
 605      PlaySoundAt SoundFX("fx_slingshot",DOFContactors), slingR
 606      DOF 202, DOFPulse
 607      vpmtimer.PulseSw(32)
 608      RSling.Visible = 0
```
```vb
 623  Sub LeftSlingShot_Slingshot
 624      PlaySoundAt SoundFX("fx_slingshot",DOFContactors), slingL
 625      DOF 201, DOFPulse
 626      vpmtimer.pulsesw(32)
 627      LSling.Visible = 0
```
```vb
 642  Sub TopSlingShot_Slingshot
 643      PlaySoundAt SoundFX("fx_slingshot",DOFContactors), slingT
 644      DOF 203, DOFPulse
 645      vpmtimer.pulsesw(32)
 646      Tsling.Visible = 0
```
```vb
 661  Sub URightSlingShot_Slingshot
 662      PlaySoundAt SoundFX("fx_slingshot",DOFContactors), slingUR
 663      DOF 204, DOFPulse
 664      vpmtimer.PulseSw(32)
 665      URSling.Visible = 0
```

Two procedures are named sw73_Hit, in lines 495 and 522. The later one, which pulses 73, replaces the first. The spot target's object is sw73a, and no procedure is named for it.
