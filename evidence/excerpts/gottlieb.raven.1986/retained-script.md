# Raven retained table script

Source: `script.vbs` of the retained table (authors Tom, Bord and Rascal, version 1.2), by line number. Tabs are shown as four spaces.

Game name and keys:

```vb
  50  Const cGameName="raven",UseSolenoids=2,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SFlipperOn="fx_Flipperup",SFlipperOff="fx_Flipperdown"
```
```vb
  67  Sub Table1_KeyDown(ByVal keycode)
  68      if keycode=leftflipperkey then controller.switch(6)=1
  69      if keycode=rightflipperkey then
  70          Controller.Switch(16)=1
  71          controller.switch(75)=1
  72      End If
  73      If vpmKeyDown(KeyCode) Then Exit Sub
  74      If keycode=PlungerKey Then Plunger.Pullback
  75  End Sub
  76
  77  Sub Table1_KeyUp(ByVal keycode)
  78      if keycode=leftflipperkey then controller.switch(6)=0
  79      if keycode=rightflipperkey then
  80          Controller.Switch(16)=0
  81          controller.switch(75)=0
  82      End If
  83      If vpmKeyUp(KeyCode) Then Exit Sub
  84      If keycode=PlungerKey Then Plunger.Fire:playsoundAtVol "plunger", Plunger, 1
  85  End Sub
```

Solenoids, flippers and the playfield lighting:

```vb
  90  SolCallback(1)="TLB.SolDropUp" 'Drop Targets
  91  SolCallback(2)="TRB.SolDropUp" 'Drop Targets
  92  Solcallback(4) = "SetLamp 94,"
  93  SolCallback(5)="BLB.SolDropUp" 'Drop Targets
  94  SolCallback(6)="BRB.SolDropUp" 'Drop Targets
  95  Solcallback(7) = "SetLamp 97,"
  96
  97  SolCallback(8)="vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
  98  SolCallback(9)="bsTrough.SolOut"
  99
 100  SolCallback(sLRFlipper) = "SolRFlipper"
 101  SolCallback(sLLFlipper) = "SolLFlipper"
 102
 103  Sub SolLFlipper(Enabled)
 104       If Enabled Then
 105           PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors), LeftFlipper, 1:LeftFlipper.RotateToEnd
 106       Else
 107           PlaySoundAtVol SoundFX("fx_Flipperdown",DOFContactors), LeftFlipper, 1:LeftFlipper.RotateToStart
 108       End If
 109    End Sub
 110
 111  Sub SolRFlipper(Enabled)
 112       If Enabled Then
 113           PlaySoundAtVol SoundFX("fx_Flipperup",DOFContactors), RightFlipper, 1:RightFlipper.RotateToEnd
 114       Else
 115           PlaySoundAtVol SoundFX("fx_Flipperdown",DOFContactors), RightFlipper, 1:RightFlipper.RotateToStart
 116       End If
 117  End Sub
 118
 119  'Playfield GI
 120  Sub PFGI(Enabled)
 121      If Enabled Then
 122          dim xx
 123          For each xx in GI:xx.State = 1: Next
 124          PlaySound "fx_relay"
 125          Timer1.Enabled = 0 'Aux Board 1
 126      Else
 127          For each xx in GI:xx.State = 0: Next
 128          PlaySound "fx_relay"
 129          Timer1.Enabled = 1 'Aux Board 1
 130      End If
 131  End Sub
```

Tilt, outhole and the four sniper targets:

```vb
 161      vpmNudge.TiltSwitch=57
 162      vpmNudge.Sensitivity=5
 163      vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,Bumper4,LeftSlingshot,RightSlingshot)
 164
 165      Set bsTrough=New cvpmBallstack
 166      bsTrough.InitSw 0,67,0,0,0,0,0,0
 167      bsTrough.InitKick BallRelease,120,3
 168      bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors),SoundFX("solon",DOFContactors)
 169      bsTrough.Balls=1
 170
 171      Set TLB=New cvpmDropTarget
 172      TLB.InitDrop Target11, 44
 173      TLB.InitSnd SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)
 174
 175      Set BLB=New cvpmDropTarget
 176      BLB.InitDrop Target15, 64
 177      BLB.InitSnd SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)
 178
 179      Set TRB=New cvpmDropTarget
 180      TRB.InitDrop Target13, 54
 181      TRB.InitSnd SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)
 182
 183      Set BRB=New cvpmDropTarget
 184      BRB.InitDrop Target16, 74
 185      BRB.InitSnd SoundFX("DTDrop",DOFDropTargets),SoundFX("DTReset",DOFContactors)
 186  End Sub
```

Switch events:

```vb
 188  Sub Target18_Hit:VpmTimer.PulseSw 40:End Sub                                        '40
 189  Sub Target22_Hit:VpmTimer.PulseSw 41:End Sub                                        '41
 190  Sub Target24_Hit:VpmTimer.PulseSw 42:End Sub                                        '42
 191  Sub Trigger1_Hit:Controller.Switch(43)=1:End Sub                                '43
 192  Sub Trigger1_unHit:Controller.switch(43)=0:End Sub
 193  Sub TDrop4_dropped:TLB.Hit 1:End Sub                                                '44
 194  Sub Bumper1_Hit:VpmTimer.PulseSw 46:PlaySoundAtVol SoundFX("bumper",DOFContactors),Bumper1, VolBump :DOF 101, DOFPulse:End Sub                    '46
 195  Sub Bumper2_Hit:VpmTimer.PulseSw 46:PlaySoundAtVol SoundFX("bumper",DOFContactors),Bumper2, VolBump :DOF 103, DOFPulse:End Sub
 196  Sub Bumper3_Hit:VpmTimer.PulseSw 46:PlaySoundAtVol SoundFX("bumper",DOFContactors),Bumper3, VolBump :DOF 102, DOFPulse:End Sub
 197  Sub Bumper4_Hit:VpmTimer.PulseSw 46:PlaySoundAtVOl SoundFX("bumper",DOFContactors),Bumper4, VolBump :DOF 104, DOFPulse:End Sub
 198  Sub Target19_Hit:VpmTimer.PulseSw 50:End Sub                                        '50
 199  Sub Target27_Hit:VpmTimer.PulseSw 51:End Sub                                        '51
 200  Sub Target25_Hit:VpmTimer.PulseSw 52:End Sub                                        '52
 201  Sub Trigger2_Hit:Controller.Switch(53)=1:End Sub                                '53,
 202  Sub Trigger2_unHit:Controller.switch(53)=0:End Sub
 203  Sub TDrop3_dropped:TRB.Hit 1:End Sub                                                '54
 204  Sub LeftInlane_Hit:Controller.Switch(55)=1:End Sub                                '55
 205  Sub LeftInlane_unHit:Controller.Switch(55)=0:End Sub
 206  Sub RightInlane_Hit:Controller.Switch(55)=1:End Sub
 207  Sub RightInlane_UnHit:Controller.Switch(55)=0:End Sub
 208  Sub Target20_Hit:VpmTimer.PulseSw 60:End Sub                                        '60
 209  Sub Target23_Hit:VpmTimer.PulseSw 61:End Sub                                        '61
 210  Sub Target26_Hit:VpmTimer.PulseSw 62:End Sub                                        '62
 211  Sub Trigger3_Hit:Controller.Switch(63)=1:End Sub                                '63
 212  Sub Trigger3_unHit:Controller.switch(63)=0:End Sub
 213  Sub TDrop1_dropped:BLB.Hit 1:End Sub                                                '64
 214  Sub LeftOutlane_Hit:Controller.Switch(65)=1:End Sub                                '65
 215  Sub LeftOutlane_unHit:Controller.Switch(65)=0:End Sub
 216  Sub RightOutlane_Hit:Controller.Switch(65)=1:End Sub
 217  Sub RightOutlane_UnHit:Controller.Switch(65)=0:End Sub
 218  Sub Drain_Hit:PlaySound "drain":bsTrough.AddBall Me:End Sub                                         '67
 219  Sub Target21_Hit:VpmTimer.PulseSw 70:End Sub                                        '70
 220  Sub Trigger10_Hit:Controller.Switch(71)=1:End Sub                                '71
 221  Sub Trigger10_unHit:Controller.switch(71)=0:End Sub
 222  Sub Trigger11_Hit:Controller.Switch(72)=1:End Sub                                '72
 223  Sub Trigger11_unHit:Controller.switch(72)=0:End Sub
 224  Sub Trigger4_Hit:Controller.Switch(73)=1:End Sub                                '73
 225  Sub Trigger4_unHit:Controller.switch(73)=0:End Sub
 226  Sub Trigger5_Hit:Controller.Switch(73)=1:RLight.State=0:End Sub
 227  Sub Trigger5_unHit:Controller.switch(73)=0:RLight.State=1:End Sub
 228  Sub TDrop2_dropped:BRB.Hit 1:End Sub                                                '74
 229  Sub sw45b_Hit:vpmtimer.pulsesw 45:End Sub
 230  Sub sw45c_Hit:vpmtimer.pulsesw 45:End Sub
```

Ramp:

```vb
 238  Ramp_Init
 239  Sub Ramp_Init
 240      Ramp_Move 0
 241  End Sub
 242
 243  Sub Ramp_Move (Enabled)
 244      If Enabled = 1 Then 'Up
 245          ramp12.Collidable = False
 246          PlaySound SoundFX("flapopen",DOFContactors)
 247          AuxRampLamps = 0
 248          rampmove.rotx=12
 249      Else                'Down
 250          ramp12.Collidable = True
 251          PlaySound SoundFX("flapclose",DOFContactors)
 252          AuxRampLamps = 1
 253          rampmove.rotx=0
 254      End If
 255      Timer2.Enabled = 0 'Aux Board 2
 256  End Sub
```

Lamp outputs that are no lamps:

```vb
 336  Sub LampTimer_Timer()
 337      Dim chgLamp, num, chg, ii
 338      chgLamp = Controller.ChangedLamps
 339      If Not IsEmpty(chgLamp) Then
 340          For ii = 0 To UBound(chgLamp)
 341              LampState(chgLamp(ii, 0) ) = chgLamp(ii, 1)       'keep the real state in an array
 342              FadingLevel(chgLamp(ii, 0) ) = chgLamp(ii, 1) + 4 'actual fading step
 343
 344              'Special Handling
 345              If chgLamp(ii,0) = 2 Then MotorChooper chgLamp(ii,1)
 346              If chgLamp(ii,0) = 4 Then PFGI chgLamp(ii,1)
 347              If (chgLamp(ii,0) = 12 And chgLamp(ii,1) = 1) Then TLB.Hit 1
 348              If (chgLamp(ii,0) = 13 And chgLamp(ii,1) = 1) Then TRB.Hit 1
 349              If (chgLamp(ii,0) = 14 And chgLamp(ii,1) = 1) Then BLB.Hit 1
 350              If (chgLamp(ii,0) = 15 And chgLamp(ii,1) = 1) Then BRB.Hit 1
 351              If chgLamp(ii,0) = 16 Then Ramp_Move chgLamp(ii,1)
 352
 353          Next
 354      End If
 355      UpdateLamps
 356  End Sub
```

Flash lamps of solenoids 4 and 7:

```vb
 418  'Solenoid Controlled Flashers
 419      Flash 94, fl3
 420      Flashm 94, Fl1
 421      Flashm 94, Fl2
 422      Flash 97, fr3
 423      Flashm 97, fr1
 424      Flashm 97, fr2
```

Spinner and helicopter:

```vb
 563  Sub sw76_Spin()
 564      vpmTimer.PulseSw 76
 565       playsoundatvol "fx_spinner", sw76, VolSpin
 566  End Sub
```
```vb
 585  Sub MotorChooper(Enabled)
 586      If Enabled Then 'Blade On when Light 2 is on
 587  '        bladeRevs = bladeRevsMax
 588  '        bladetimer.interval = 20
 589          bladeTimer.Enabled = 1
 590      Else
 591          largetimer.enabled=1
 592      End if
 593  End Sub
```

Kicking rubbers:

```vb
 703  Sub RightSlingShot_Slingshot
 704    ' PlaySound SoundFX("slingshot",DOFContactors), 0,1, 0.05,0.05 '0,1, AudioPan(RightSlingShot), 0.05,0,0,1,AudioFade(RightSlingShot)
 705      RandomSoundSlings
 706      DOF 106, DOFPulse
 707      vpmtimer.pulsesw 45
 708      RSling.Visible = 0
 709      RSling1.Visible = 1
 710      sling1.rotx = 20
 711      RStep = 0
 712      RightSlingShot.TimerEnabled = 1
 713  End Sub
```
```vb
 723  Sub LeftSlingShot_Slingshot
 724    ' PlaySound SoundFX("slingshot",DOFContactors), 0,1, -0.05,0.05 '0,1, AudioPan(LeftSlingShot), 0.05,0,0,1,AudioFade(LeftSlingShot)
 725      RandomSoundSlings
 726      DOF 105, DOFPulse
 727      vpmtimer.pulsesw 45
 728      LSling.Visible = 0
 729      LSling1.Visible = 1
 730      sling2.rotx = 20
 731      LStep = 0
 732      LeftSlingShot.TimerEnabled = 1
 733  End Sub
```
