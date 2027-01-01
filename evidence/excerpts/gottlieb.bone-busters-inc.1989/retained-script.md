# Bone Busters Inc. retained table script

Source: `script.vbs` of the retained table (author MaX, version 1.0, 2015), by line number. Tabs are shown as four spaces.

Game name, solenoids:

```vb
  56  Const cGameName="bonebstr",cCredits="Bone Busters",UseSolenoids=1,UseLamps=1,UseGI=0
  57  Const SSolenoidOn="SolOn",SSolenoidOff="SolOff",SFlipperOn="fx_flipperup",SFlipperOff="fx_flipperdown",SCoin="Coin3"
  58
  59  Const sBottomHole=1
  60  Const sTopHole=2
  61  Const sSkull=3
  62  Const sUpKicker=5
  63  Const s5BankReset=6
  64  Const sKnock=8
  65
  66  SolCallback(1)="Bot"
  67  SolCallback(2)="Holes"
  68  SolCallback(3)="KickB"
  69  SolCallback(5)="UPK"
  70  SolCallback(6)="TBank"
  71  SolCallback(8)="vpmSolSound""knocker"","
  72  SolCallback(9)="bsTrough.SolIn"
  73  SolCallback(sLLFlipper)="vpmSolFlipper LeftFlipper,LeftFlipper2,"
  74  SolCallback(sLRFlipper)="vpmSolFlipper RightFlipper,Rightflipper2,"
```

Trough, drop targets, holes:

```vb
 110      Set bsTrough=New cvpmBallStack
 111      bsTrough.InitSw 56,0,0,55,0,0,0,0
 112      bsTrough.initkick ballrelease,75,5
 113      bsTrough.InitExitSnd "ballrelease",""
 114      bsTrough.Balls=4
 115
 116      Set dtLow=New cvpmDropTarget
 117      dtLow.InitDrop Array(droptarget1a,droptarget2a,droptarget3a,droptarget4a,droptarget5a),Array(0,10,20,30,40)
 118      dtLow.InitSnd "droptargetdown","bankresetA 100P"
 119
 120      Set bsTopHole=New cvpmBallStack
 121      bsTopHole.InitSaucer KickerTopHole,26,180,5
 122      bsTopHole.InitExitSnd"popper_ball",""
 123
 124      Set bsBottom=New cvpmBallStack
 125      bsBottom.InitSaucer BottomholeSW36,36,160,5
 126      bsBottom.InitExitSnd"popper_ball",""
 127
 128      Set bsKickback=New cvpmBallStack
 129      bsKickback.InitSaucer KickerBack,42,0,20
 130      bsKickback.InitExitSnd"popper_ball",""
 131
 132      Set bsUpKick = New cvpmBallStack : With bsUpKick
 133          .InitSw 0,46,0,0,0,0,0,0
 134          .InitSaucer Kickerrighthole,46,180,29
 135          .KickZ = 1.4
 136          .InitExitSnd "popper_ball", ""
 137  '        .CreateEvents "bsUpKick", bsUpKick
 138      End With
 139
 140      vpmTimer.AddTimer 500,"Balltrap.CreateBall'"
 141      vpmTimer.AddTimer 500,"Balltrap.Kick 0,1'"
 142
 143       bsTrough.addball 0
```

Option switches:

```vb
 154  Sub editDips
 155       Dim vpmDips:Set vpmDips=New cvpmDips
 156       With vpmDips
 157           .AddForm  700,400,"Bone Busters - DIP switches"
 158           .AddFrame 2,4,190,"Maximum credits",49152,Array("8 credits",0,"10 credits",32768,"15 credits",&H00004000,"20 credits",49152)'dip 15&16
 159           .AddFrame 2,80,190,"Coin chute 1 and 2 control",&H00002000,Array("seperate",0,"same",&H00002000)'dip 14
 160           .AddFrame 2,126,190,"Playfield special",&H00200000,Array("replay",0,"extra ball",&H00200000)'dip 22
 161           .AddFrame 2,172,190,"High games to date control",&H00000020,Array("no effect",0,"reset high games 2-5 on power off",&H00000020)'dip 6
 162           .AddFrame 2,218,190,"Auto-percentage control",&H00000080,Array("disabled (normal high score mode)",0,"enabled",&H00000080)'dip 8
 163           .AddFrame 2,264,190,"Extra ball && special timing",&H40000000,Array("shorter",0,"longer",&H40000000)'dip 31
 164           .AddChk 2,316,150,Array("Bonus ball feature",&H80000000)'dip 32
 165           .AddFrame 205,4,190,"High game to date awards",&H00C00000,Array("not displayed and no award",0,"displayed and no award",&H00800000,"displayed and 2 replays",&H00400000,"displayed and 3 replays",&H00C00000)'dip 23&24
 166           .AddFrame 205,80,190,"Balls per game",&H01000000,Array("5 balls",0,"3 balls",&H01000000)'dip 25
 167           .AddFrame 205,126,190,"Replay limit",&H04000000,Array("no limit",0,"one per game",&H04000000)'dip 27
 168           .AddFrame 205,172,190,"Novelty",&H08000000,Array("normal",0,"extra ball and replay scores 500K",&H08000000)'dip 28
 169           .AddFrame 205,218,190,"Game mode",&H10000000,Array("replay",0,"extra ball",&H10000000)'dip 29
 170           .AddFrame 205,264,190,"3rd coin chute credits control",&H20000000,Array("no effect",0,"add 9",&H20000000)'dip 30
 171           .AddChk 170,316,100,Array("Match feature",&H02000000)'dip 26
 172           .AddChk 290,316,100,Array("Attract sound",&H00000040)'dip 7
 173           .AddLabel 50,340,300,20,"After hitting OK, press F3 to reset game with new settings."
```

Keys:

```vb
 179  Sub BoneBusters_KeyDown(ByVal KeyCode)
 180      If KeyCode=LeftMagnaSave Then Controller.Switch(6)=1
 181      If KeyCode=RightMagnaSave Then Controller.Switch(16)=1
 182      If KeyCode=LeftFlipperKey Then
 183          Controller.Switch(53)=1
 184      End If
 185      If KeyCode=RightFlipperKey Then
 186          Controller.Switch(35)=1
 187          Controller.Switch(45)=1
 188      End If
 189      If vpmKeyDown(KeyCode) Then Exit Sub
 190      If KeyCode=PlungerKey Then Plunger.Pullback:PlaySound "plungerpull",0,1,0.25,0.25
 191      If keycode = LeftTiltKey Then
 192          Nudge 90, 2
 193      End If
 194
 195      If keycode = RightTiltKey Then
 196          Nudge 270, 2
 197      End If
 198
 199      If keycode = CenterTiltKey Then
 200          Nudge 0, 2
 201      End If
 202  End Sub
 203
 204  Sub BoneBusters_KeyUp(ByVal KeyCode)
 205      If KeyCode=LeftMagnaSave Then Controller.Switch(6)=0
 206      If KeyCode=RightMagnaSave Then Controller.Switch(16)=0
 207      If KeyCode=LeftFlipperKey Then
 208          Controller.Switch(53)=0
 209      End If
 210      If KeyCode=RightFlipperKey Then
 211          Controller.Switch(35)=0
 212          Controller.Switch(45)=0
 213      End If
 214      If vpmKeyUp(KeyCode) Then Exit Sub
 215      If KeyCode=PlungerKey Then Plunger.Fire:PlaySound "plunger",0,1,0.25,0.25
 216  End Sub
```

Switch events:

```vb
 256  Sub sw1_Hit:vpmTimer.PulseSw 1:End Sub                        '1
 257  Sub sw2_Hit:Controller.Switch(2)=1:End Sub                    '2
 258  Sub sw2_Unhit:Controller.Switch(2)=0:End Sub
 259  Sub sw3_Hit:Controller.Switch(3)=1:End Sub                    '3
 260  Sub sw3_Unhit:Controller.Switch(3)=0:End Sub
 261  Sub sw4_Hit:Controller.Switch(4)=1:End Sub                    '4
 262  Sub sw4_Unhit:Controller.Switch(4)=0:End Sub
 263  Sub sw5_Hit:Controller.Switch(5)=1:End Sub                    '5
 264  Sub sw5_Unhit:Controller.Switch(5)=0:End Sub
 265
 266  Sub sw12_Hit:Controller.Switch(12)=1:End Sub                '12
 267  Sub sw12_Unhit:Controller.Switch(12)=0:End Sub
 268  Sub sw13_Hit:Controller.Switch(13)=1:End Sub                '13
 269  Sub sw13_Unhit:Controller.Switch(13)=0:End Sub
 270  Sub SpinnerSW14_Spin:vpmTimer.PulseSw 14:End Sub            '14
 271  Sub sw15_Hit:Controller.Switch(15)=1:End Sub                '15
 272  Sub sw15_Unhit:Controller.Switch(15)=0:End Sub
 273
 274  Sub sw20_Hit:dtLow.Hit 3:End Sub                            '20
 275
 276  Sub SpinnerSW24_Spin:vpmTimer.PulseSw 24:End Sub            '24
 277  Sub sw25_Hit:Controller.Switch(25)=1:End Sub    '25
 278  Sub sw25_Unhit:Controller.Switch(25)=0:End Sub
 279  Sub KickerTopHole_Hit:bsTopHole.AddBall 0:End Sub            '26
 280
 281  Sub sw32_Hit:Controller.Switch(32)=1:End Sub                '32
 282  Sub sw32_Unhit:Controller.Switch(32)=0:End Sub
 283  Sub sw33_Hit:Controller.Switch(33)=1:End Sub                '33
 284  Sub sw33_unHit:Controller.Switch(33)=0:End Sub
 285  Sub sw34_Hit:Controller.Switch(34)=1:End Sub                '33
 286  Sub sw34_unHit:Controller.Switch(34)=0:End Sub
 287
 288
 289  Sub BottomholeSW36_Hit:bsBottom.AddBall 0:End Sub            '36
 290
 291
 292  Sub KickerBack_Hit:bsKickback.AddBall 0:End Sub                '42
 293  Sub sw43_Hit:Controller.Switch(43)=1:End Sub                '43
 294  Sub sw43_Unhit:Controller.Switch(43)=0:End Sub
 295  Sub sw44_Hit:Controller.Switch(44)=1:End Sub                '44
 296  Sub sw44_Unhit:Controller.Switch(44)=0:End Sub
 297
 298  Sub Kickerrighthole_Hit:bsUpKick.AddBall Me:End Sub            '46
 299  Sub sw50_Hit:vpmTimer.PulseSw 50:End Sub                    '50
```

Solenoids and the relay S:

```vb
 375  Sub Bot(Enabled)
 376      If Enabled Then
 377          If SRelay=0 Then
 378              If bsBottom.Balls Then bsBottom.ExitSol_On
 379          Else
 380              for each obj in Array(FlasherSol1a,FlasherSol1b): obj.visible=1:next
 381          End If
 382      Else
 383          If SRelay=1 Then
 384              for each obj in Array(FlasherSol1a,FlasherSol1b): obj.visible=0:next
 385          End If
 386      End If
 387  End Sub
 388
 389  Sub Holes(Enabled)
 390      If Enabled Then
 391          If SRelay=0 Then
 392              If bsTopHole.Balls Then bsTopHole.ExitSol_On
 393          Else
 394              for each obj in Array(FlasherSol2a,FlasherSol2b): obj.visible=1:next
 395              z100.state=1:z13.state=1
 396          End If
 397      Else
 398          If SRelay=1 Then
 399              for each obj in Array(FlasherSol2a,FlasherSol2b): obj.visible=0:next
 400              z100.state=0:z13.state=0
 401          end if
 402      End If
 403  End Sub
 404
 405  Sub KickB(Enabled)
 406      If Enabled Then
 407          If SRelay=1 Then
 408              If bsKickback.Balls Then
 409                  bsKickback.ExitSol_On
 410              Else
 411              for each obj in Array(FlasherSol3a): obj.visible=1:next
 412              End If
 413          End If
 414      Else
 415          If SRelay=1 Then
 416              for each obj in Array(FlasherSol3a): obj.visible=0:next
 417          end if
 418      End If
 419  End Sub
 420
 421  Sub UPK(Enabled)
 422      If Enabled Then
 423          If SRelay=0 Then
 424              If bsUpKick.Balls Then bsUpKick.ExitSol_On
 425          Else
 426              for each obj in Array(FlasherSol5a,FlasherSol5b): obj.visible=1:next
 427          End If
 428      Else
 429          If SRelay=1 Then for each obj in Array(FlasherSol5a,FlasherSol5b): obj.visible=0:next
 430      End If
 431  End Sub
 432
 433  Sub TBank(Enabled)
 434      If Enabled Then
 435          If SRelay=0 Then
 436              dtLow.DropSol_On
 437              if droptarget1pos=48 then rdt1.enabled=1
 438              if droptarget2pos=48 then rdt2.enabled=1
 439              if droptarget3pos=48 then rdt3.enabled=1
 440              if droptarget4pos=48 then rdt4.enabled=1
 441              if droptarget5pos=48 then rdt5.enabled=1
 442          Else
 443              for each obj in Array(FlasherSol6a,FlasherSol6b): obj.visible=1:next
 444              z12.state=1:z14.state=1:z15.state=1
 445          End If
 446      Else
 447          If SRelay=1 Then for each obj in Array(FlasherSol6a,FlasherSol6b): obj.visible=0:next
 448          z12.state=0:z14.state=0:z15.state=0
 449      End If
 450  End Sub
```
