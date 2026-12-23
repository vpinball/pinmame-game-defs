# Star Wars Trilogy — controller bindings in the retained table's embedded script

Quoted from the embedded script of `Star Wars Trilogy (Sega 1997).vpx` (extracted `script.vbs`, SHA-256
`0bb91109471a7c035d563db0c7ef1964681a3ae10d246315d483c826193ab81c`): the controller set-up, solenoid callbacks and their handlers, G.I., ball stacks, the X-Wing mech,
every switch handler, the lamp updates and the slingshots, each with its line number. Whole-line comments and blank lines
are left out, trailing comments kept, trailing whitespace trimmed.

```text
    9: Const cGameName="swtril43",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
   11: LoadVPM "01000200", "SEGA.VBS", 3.02
   27: SolCallback(1) = "bsTrough.SolOut"
   28: SolCallback(2) = "AutoPlunger"
   29: SolCallBack(3) = "dtRight.SolDropUp"
   30: SolCallBack(4) = "VukTopPop" ' Wire ramp up kick
   31: SolCallBack(5) = "SolFireXWing" 'X-Wing Cannon
   32: SolCallBack(6) = "bsSaucer.SolOut"
   33: SolCallBack(7) = "SolRampMagnet" 'Cannon Magnet
   34: SolCallBack(17) = "SolDiv"  'X-Wing Diverter
   36: SolCallBack(20) = "dtRight.SolHit 1,"
   37: SolCallBack(21) = "dtRight.SolHit 2,"
   38: SolCallBack(22) = "dtRight.SolHit 3,"
   39: SolCallBack(23) = "dtRight.SolHit 4,"
   40: SolCallBack(25) = "SolMagnetSlide"  'ramp magnet + cannon animation
   41: SolCallBack(26) = "SolTieFighter" 'Tie Fighter Shake
   42: SolCallBack(27) = "SetLamp 103," 'F3
   43: SolCallBack(28) = "SetLamp 104," 'F4
   44: SolCallBack(29) = "SetLamp 105," 'F5
   45: SolCallBack(31) = "SetLamp 106," 'F6
   46: SolCallBack(30) = "SetLamp 107," 'F7
   47: SolCallBack(32) = "SetLamp 108," 'F8
   49: SolCallback(sLRFlipper) = "SolRFlipper"
   50: SolCallback(sLLFlipper) = "SolLFlipper"
   52: Sub SolLFlipper(Enabled)
   53:      If Enabled Then
   54:          PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd
   55:      Else
   56:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart
   57:      End If
   58:   End Sub
   60: Sub SolRFlipper(Enabled)
   61:      If Enabled Then
   62:          PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd
   63:      Else
   64:          PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart
   65:      End If
   66: End Sub
   72: Sub AutoPlunger(Enabled)
   73:     If Enabled Then
   74:         PlungerIM.AutoFire
   75:     End If
   76: End Sub
   79: Sub SolFireXWing(Enabled)
   80:     If Enabled AND Xwingshoot = 1 Then
   81:         bsSaucer1.InitKick sw37, KickDir, 32
   82:         bsSaucer1.ExitSol_On
   83:         Xwingshoot = 0
   84:         PlaySound SoundFX("Popper",DOFContactors)
   85:     End if
   86: End Sub
   89: Sub SolRampMagnet(Enabled)
   90:     If Enabled Then
   91:         Magnet.Enabled = True
   92:         Magnet1.Enabled = True
   93:         Magnet2.Enabled = True
   94:         Magnet3.Enabled = True
   95:         Magnet4.Enabled = True
   96:     Else
   97:         Magnet.Enabled = False
   98:         Magnet1.Enabled = False
   99:         Magnet2.Enabled = False
  100:         Magnet3.Enabled = False
  101:         Magnet4.Enabled = False
  102:     End If
  103: End Sub
  106: Sub Soldiv(Enabled)
  107:     If Enabled Then
  108:         Diverter.RotateToEnd
  109: 		PlaySound SoundFX("fx_Flipperup",DOFContactors)
  110:     Else
  111:         Diverter.RotateToStart
  112: 		PlaySound SoundFX("fx_Flipperdown",DOFContactors)
  113:     End If
  114: End Sub
  117: Sub SolMagnetSlide(Enabled)
  118:     If Enabled Then
  119: 		cannonpos = 0:
  120:         Cannonanimate.Enabled = True
  121:         PlaySound SoundFX("fx_Flipperup",DOFContactors)
  122:     End If
  123: End Sub
  126: Sub SolTieFighter(Enabled)
  127:     If Enabled Then
  128:         tiepostemp = 10
  129:         tiespeed = 10
  130:         Tiefightershake.Enabled = True
  131:     Else
  132: 		tiesound = False
  133:     End If
  134: End Sub
  137: set GICallback = GetRef("UpdateGI")
  138: Sub UpdateGI(no, Enabled)
  139: 	If Enabled Then
  140: 		dim xx
  141: 		For each xx in GI:xx.State = 1:	Next
  142:         PlaySound "fx_relay"
  144: 	Else For each xx in GI:xx.State = 0: Next
  145:         PlaySound "fx_relay"
  147: 	End If
  148: End Sub
  161: 	On Error Resume Next
  162: 		With Controller
  163: 		.GameName = cGameName
  164: 		If Err Then MsgBox "Can't start Game" & cGameName & vbNewLine & Err.Description : Exit Sub
  165: 		.SplashInfoLine = "Star Wars Trilogy - Sega 1997"&chr(13)&"You Suck"
  166: 		.HandleMechanics=0
  167: 		.HandleKeyboard=0
  168: 		.ShowDMDOnly=1
  181:     vpmNudge.TiltSwitch = 56
  183:     vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, Bumper4, LeftSlingshot, RightSlingshot)
  185:     Set bsTrough = New cvpmBallStack
  186:         bsTrough.InitSw 0, 15, 14, 13, 12, 0, 0, 0
  187:         bsTrough.InitKick BallRelease, 110, 5
  188:         bsTrough.InitExitSnd SoundFX("ballrelease",DOFContactors), SoundFX("Solenoid",DOFContactors)
  189:         bsTrough.IsTrough = True
  190:         bsTrough.Balls = 4
  192:     Set bsSaucer1 = New cvpmBallStack
  193:         bsSaucer1.InitSw 0, 37, 0, 0, 0, 0, 0, 0
  194:         bsSaucer1.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
  195:         bsSaucer1.Balls = 0
  197:     Set bsSaucer = New cvpmBallStack
  198:         bsSaucer.InitSw 0, 46, 0, 0, 0, 0, 0, 0
  199:         bsSaucer.InitKick sw46a, 190, 1
  200:         bsSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
  201:         bsSaucer.Balls = 0
  203:     Set dtRight = New cvpmDropTarget
  204:         dtRight.InitDrop Array(sw17, sw18, sw19, sw20), Array(17, 18, 19, 20)
  205:         dtRight.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)
  207:     Set mHole = New cvpmMagnet
  208:     With mHole
  209:         .initMagnet MagTrigger, 4.5
  210:         .X = 868
  211:         .Y = 1090
  212:         .Size = 65
  213:         .GrabCenter = 0
  214:         .MagnetOn = 1
  215:         .CreateEvents "mHole"
  216:     End With
  218:     Set mXWing = New cvpmMech
  219:     With mXWing
  220:         .MType = vpmMechOneSol + vpmMechReverse + vpmMechNonLinear
  221:         .Sol1 = 18 'motor relay
  222:         .Length = 260
  223:         .Steps = 260
  224:         .Acc = 10
  225:         .Ret = 1
  226:         .AddSw 35, 0, 0
  227:         .AddSw 36, 0, 80
  228:         .Callback = GetRef("UpdateXWing")
  229:         .Start
  230:     End With
  232:      Controller.Switch(35) = 1
  233:      Controller.Switch(36) = 1
  235: End Sub
  243:     If keycode = PlungerKey Then Controller.Switch(53) = 1
  244: 	If KeyDownHandler(keycode) Then Exit Sub
  245: End Sub
  247: Sub Table1_KeyUp(ByVal KeyCode)
  249:     If keycode = PlungerKey Then Controller.Switch(53) = 0
  250: 	If KeyUpHandler(keycode) Then Exit Sub
  251: End Sub
  253: 	Dim plungerIM
  254:     Const IMPowerSetting = 42 'Plunger Power
  255:     Const IMTime = 0.6        ' Time in seconds for Full Plunge
  256:     Set plungerIM = New cvpmImpulseP
  257:     With plungerIM
  258:         .InitImpulseP swplunger, IMPowerSetting, IMTime
  259:         .Random 0.3
  260:         .switch 16
  261:         .InitExitSnd  SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)
  262:         .CreateEvents "plungerIM"
  263:     End With
  269: Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
  271: Sub sw21_hit:sw21.destroyball:vpmTimer.PulseSwitch 21, 2500, "bsSaucer.AddBall": playsound "popper_ball": End Sub
  272: Sub sw21a_hit:sw21a.destroyball:vpmTimer.PulseSwitch 21, 2500, "bsSaucer.AddBall": playsound "popper_ball": End Sub
  273: Sub sw21b_hit:sw21b.destroyball:vpmTimer.PulseSwitch 21, 2500, "bsSaucer.AddBall": playsound "popper_ball": End Sub
  274: Sub sw21c_hit:sw21c.destroyball:vpmTimer.PulseSwitch 21, 2500, "bsSaucer.AddBall": playsound "popper_ball": End Sub
  275: Sub sw21d_hit:sw21d.destroyball:vpmTimer.PulseSwitch 21, 2500, "bsSaucer.AddBall": playsound "popper_ball": End Sub
  277: Sub sw37_Hit:bsSaucer1.AddBall Me : playsound "popper_ball": Xwingshoot = 1 : End Sub
  279: Sub sw46_hit:bsSaucer.AddBall Me : playsound "popper_ball": End Sub
  286:  Sub sw45_Hit()
  287:  	sw45.Enabled=FALSE
  288: 	Controller.switch (45) = True
  289: 	playsound"popper_ball"
  290:  End Sub
  292:  Sub VukTopPop(enabled)
  293: 	if(enabled and Controller.switch (45)) then
  294: 		playsound SoundFX("Popper",DOFContactors)
  295: 		sw45.DestroyBall
  296:  		Set raiseball = sw45.CreateBall
  297:  		raiseballsw = True
  298:  		sw45raiseballtimer.Enabled = True 'Added by Rascal
  299: 		sw45.Enabled=TRUE
  300:  		Controller.switch (45) = False
  301: 	else
  302: 		PlaySound "Popper"
  303: 	end if
  304: End Sub
  306:  Sub sw45raiseballtimer_Timer()
  307:  	If raiseballsw = True then
  308:  		raiseball.z = raiseball.z + 10
  309:  		If raiseball.z > 220 then
  310:  			sw45.Kick 0, 15
  311:  			Set raiseball = Nothing
  312:  			sw45raiseballtimer.Enabled = False
  313:  			raiseballsw = False
  314:  		End If
  315:  	End If
  319:  Sub sw17_Dropped:dtRight.Hit 1 :End Sub
  320:  Sub sw18_Dropped:dtRight.Hit 2 :End Sub
  321:  Sub sw19_Dropped:dtRight.Hit 3 :End Sub
  322:  Sub sw20_Dropped:dtRight.Hit 4 :End Sub
  325: Sub Bumper1_Hit : vpmTimer.PulseSw(49) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
  326: Sub Bumper2_Hit : vpmTimer.PulseSw(50) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
  327: Sub Bumper3_Hit : vpmTimer.PulseSw(51) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
  328: Sub Bumper4_Hit : vpmTimer.PulseSw(52) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
  333: Sub sw34_Hit:Controller.Switch(34) = 1 : playsound"rollover" : End Sub
  334: Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub
  335: Sub sw43_Hit:Controller.Switch(43) = 1 : playsound"rollover" : End Sub
  336: Sub sw43_UnHit:Controller.Switch(43) = 0:End Sub
  337: Sub sw44_Hit:Controller.Switch(44) = 1 : playsound"rollover" : End Sub
  338: Sub sw44_UnHit:Controller.Switch(44) = 0:End Sub
  339: Sub sw47_Hit:Controller.Switch(47) = 1 : playsound"rollover" : End Sub
  340: Sub sw47_UnHit:Controller.Switch(47) = 0:End Sub
  341: Sub sw57_Hit:Controller.Switch(57) = 1 : playsound"rollover" : End Sub
  342: Sub sw57_UnHit:Controller.Switch(57) = 0:End Sub
  343: Sub sw58_Hit:Controller.Switch(58) = 1 : playsound"rollover" : End Sub
  344: Sub sw58_UnHit:Controller.Switch(58) = 0:End Sub
  345: Sub sw60_Hit:Controller.Switch(60) = 1 : playsound"rollover" : End Sub
  346: Sub sw60_UnHit:Controller.Switch(60) = 0:End Sub
  349: Sub sw22_hit:Controller.Switch(22) = 1 : playsound"rollover" : End Sub
  350: Sub sw22_UnHit:Controller.Switch(22) = 0:End Sub
  351: Sub sw23_hit:Controller.Switch(23) = 1 : playsound"rollover" : End Sub
  352: Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub
  353: Sub sw24_hit:Controller.Switch(24) = 1 : playsound"rollover" : End Sub
  354: Sub sw24_UnHit:Controller.Switch(24) = 0:End Sub
  357: Sub sw28_Hit:vpmTimer.PulseSw 28:End Sub
  358: Sub sw29_Hit:vpmTimer.PulseSw 29:End Sub
  359: Sub sw30_Hit:vpmTimer.PulseSw 30:End Sub
  360: Sub sw31_Hit:vpmTimer.PulseSw 31:End Sub
  361: Sub sw32_Hit:vpmTimer.PulseSw 32:End Sub
  362: Sub sw38_Hit:vpmTimer.PulseSw 38:End Sub
  363: Sub sw39_Hit:vpmTimer.PulseSw 39:End Sub
  364: Sub sw40_Hit:vpmTimer.PulseSw 40:End Sub
  374: Sub Magnet_Hit() 'if magnet enabled move ball to left ramp over Trigger 5
  375:     ActiveBall.X = 197
  376: 	ActiveBall.Y = 153
  377: 	ActiveBall.Z = 120
  378: 	ActiveBall.VelX = 0
  379: 	ActiveBall.VelY = 0
  380: End Sub
  382: Sub Magnet1_Hit() 'if magnet enabled move ball to left ramp over Trigger 5
  383:     ActiveBall.X = 197
  384: 	ActiveBall.Y = 153
  385: 	ActiveBall.Z = 120
  386: 	ActiveBall.VelX = 0
  387: 	ActiveBall.VelY = 0
  388: End Sub
  390: Sub Magnet2_Hit() 'if magnet enabled move ball to left ramp over Trigger 5
  391:     ActiveBall.X = 197
  392: 	ActiveBall.Y = 153
  393: 	ActiveBall.Z = 120
  394: 	ActiveBall.VelX = 0
  395: 	ActiveBall.VelY = 0
  396: End Sub
  398: Sub Magnet3_Hit() 'if magnet enabled move ball to left ramp over Trigger 5
  399:     ActiveBall.X = 197
  400: 	ActiveBall.Y = 153
  401: 	ActiveBall.Z = 120
  402: 	ActiveBall.VelX = 0
  403: 	ActiveBall.VelY = 0
  404: End Sub
  406: Sub Magnet4_Hit() 'if magnet enabled move ball to left ramp over Trigger 5
  407:     ActiveBall.X = 197
  408: 	ActiveBall.Y = 153
  409: 	ActiveBall.Z = 120
  410: 	ActiveBall.VelX = 0
  411: 	ActiveBall.VelY = 0
  412: End Sub
  462: End Sub
  465: Dim KickDir, Xwingshoot
  467: Sub UpdateXWing(aNewPos, aSpeed, aLastPos)
  468:     KickDir = aNewPos / 4
  469:     XwingBase.RotAndTra2 = KickDir
  470:     xwing.RotAndTra2 = KickDir
  471:     PlaySound SoundFX("Motor",DOFContactors)
  472: End Sub
  475: Sub fixwing_Timer()
  476:      If KickDir <= 5 and Controller.Switch(35) = False Then
  477:      Controller.Switch(35) = True
  478:      End If
  479: End Sub
  502: Sub LampTimer_Timer()
  503:     Dim chgLamp, num, chg, ii
  504:     chgLamp = Controller.ChangedLamps
  505:     If Not IsEmpty(chgLamp) Then
  506:         For ii = 0 To UBound(chgLamp)
  507:             LampState(chgLamp(ii, 0) ) = chgLamp(ii, 1)       'keep the real state in an array
  508:             FadingLevel(chgLamp(ii, 0) ) = chgLamp(ii, 1) + 4 'actual fading step
  510:         Next
  511:     End If
  512:     UpdateLamps
  513: End Sub
  515: Sub UpdateLamps
  516:     NFadeL 3, l3
  517:     NFadeL 4, l4
  518:     NFadeL 5, l5
  519:     NFadeL 6, l6
  520:     NFadeL 7, l7
  521:     NFadeL 8, l8
  522:     NFadeL 9, l9
  524:     NFadeL 11, l11
  525:     NFadeL 12, l12
  526:     NFadeL 13, l13
  527:     NFadeL 17, l17
  528:     NFadeL 18, l18
  529:     NFadeL 19, l19
  530:     NFadeL 20, l20
  531:     NFadeL 21, l21
  532:     NFadeL 22, l22
  533:     NFadeL 23, l23
  534:     NFadeL 24, l24
  535:     NFadeL 25, l25
  536:     NFadeL 26, l26
  537:     NFadeL 27, l27
  538:     NFadeL 28, l28
  539:     NFadeL 29, l29
  540:     NFadeL 30, l30
  541:     NFadeL 31, l31
  542:     NFadeL 32, l32
  543:     NFadeL 33, l33
  544:     NFadeL 34, l34
  545:     NFadeL 35, l35
  546:     NFadeL 36, l36
  547:     NFadeL 37, l37
  548:     NFadeL 38, l38
  549:     NFadeL 39, l39
  550:     NFadeL 40, l40
  551:     NFadeL 41, l41
  552:     NFadeL 42, l42
  553:     NFadeL 43, l43
  554:     NFadeL 44, l44
  555:     NFadeL 45, l45
  556:     NFadeL 46, l46
  557:     NFadeL 47, l47
  558:     NFadeL 48, l48
  559:     Flash 49, F49 'han solo toy
  560:     Flash 50, F50 'han solo toy
  561:     Flash 51, F51 'han solo toy
  562:     Flash 52, F52 'han solo toy
  563:     Flash 53, F53 'han solo toy
  564:     Flash 54, F54 'han solo toy
  565:     Flash 55, F55 'han solo toy
  566:     Flash 56, F56 'han solo toy
  567:     NFadeObjm 57, P57, "TopRedOn", "TopRed"
  568:     NFadeLm 57, l57 'Bumer 1
  569:     NFadeL 57, l57a 'Bumer 1
  570:     NFadeObjm 58, P58, "TopRedOn", "TopRed"
  571:     NFadeLm 58, l58 'Bumer 2
  572:     NFadeL 58, l58a 'Bumer 2
  573:     NFadeObjm 59, P59, "TopRedOn", "TopRed"
  574:     NFadeLm 59, l59 'Bumer 3
  575:     NFadeL 59, l59a 'Bumer 3
  576:     NFadeObjm 60, P60, "TopRedOn", "TopRed"
  577:     NFadeLm 60, l60 'Bumer 4
  578:     NFadeL 60, l60a 'Bumer 4
  579:     NFadeL 61, l61
  580:     NFadeL 62, l62
  581:     NFadeObjm 63, P63, "bulbcover1_redOn", "bulbcover1_red"
  583:     NFadeObjm 64, P64, "bulbcover1_redOn", "bulbcover1_red"
  585:     NFadeL 65, l65
  586:     NFadeL 66, l66
  587:     NFadeL 67, l67
  588:     NFadeL 68, l68
  589:     NFadeL 69, l69
  590:     NFadeL 70, l70
  591:     NFadeL 71, l71
  592:     NFadeL 72, l72
  593:     NFadeL 73, l73
  594:     NFadeL 74, l74
  595:     NFadeL 75, l75
  596:     NFadeL 76, l76
  597:     NFadeL 77, l77
  598:     NFadeL 78, l78
  599:     NFadeL 79, l79
  600:     NFadeL 80, l80
  604:     NFadeLm 103, F103a
  605:     NFadeL 103, F103b
  607:     NFadeL 104, F104
  609:     NFadeL 105, F105
  611:     NFadeLm 106, F106a
  612:     NFadeLm 106, F106b
  613:     NFadeLm 106, F106c
  614:     NFadeL 106, F106d
  616:     NFadeL 107, F107
  618:     NFadeLm 108, F108a
  619:     NFadeLm 108, F108b
  620:     NFadeLm 108, F108c
  736: Sub RightSlingShot_Slingshot
  737: 	vpmTimer.PulseSw 62
  738:     PlaySound SoundFX("right_slingshot",DOFContactors), 0,1, 0.05,0.05 '0,1, AudioPan(RightSlingShot), 0.05,0,0,1,AudioFade(RightSlingShot)
  754: Sub LeftSlingShot_Slingshot
  755: 	vpmTimer.PulseSw 59
  756:     PlaySound SoundFX("left_slingshot",DOFContactors), 0,1, -0.05,0.05 '0,1, AudioPan(LeftSlingShot), 0.05,0,0,1,AudioFade(LeftSlingShot)
```
