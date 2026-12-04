# Apollo 13 — controller bindings in the retained table's embedded script

Every non-comment line of the embedded script of `Apollo 13 (Sega 1995) w VR Room v2.1.4.vpx` (extracted `script.vbs`,
SHA-256 `2d3c32b7a960e98d2532c18c577fb6bbdc2f65163b49c55a9858aad05f0c53e2`) that names the controller, a switch write or pulse, a stand-up target, the moon magnet, a solenoid
callback or handler, a kick, a lamp or G.I. assignment, a flasher it switches or a toy it moves from a solenoid, quoted
verbatim with its line number. Selected with a fixed pattern over the whole file; whole-line comments are left out,
trailing comments kept. Tabs are kept as in the file; trailing whitespace is trimmed. The pinned
`sverrewl/vpxtable_scripts` corpus file `Apollo 13 (Sega 1995) w VR Room v2.1.4.vbs` at
`0c036bb61b4b4e8c778c37559f6795df8cd1521e` is the same script with its whitespace reformatted and two physics lines
patched (`'Thalamus-patched:`), not a byte copy; every line below appears in it with the same tokens.

```text
   88: ExecuteGlobal GetTextFile("controller.vbs")
   89: If Err Then MsgBox "You need the controller.vbs in order to run this table, available in the vp10 package"
  104: Dim I, x, obj, drp, mmoon, lfd, rfd
  135: Const cGameName="apollo13",UseLamps=0,UseGI=0 ',UseSolenoids=2 already in vbs file
  138: LoadVPM  "01560000", "SEGA2.VBS", 3.56
  175: SolCallBack(1) 			= "SolBallRelease"
  176: SolCallback(2) 			= "SolAPlunger"
  177: SolCallback(3) 			= "SolRightEject"
  178: SolCallback(4) 			= "SolTopEject"
  179: SolCallback(5) 			= "SolRocketEject"   'Rocket Ball Eject
  180: SolCallback(7) 			= "ShakeRocket"
  181: SolCallback(8) 			= "SolKnocker"
  182: SolCallback(14)         = "SolTroughSuperVUKOut"' VUK under apron controlling rocket ball from subway to TroughVUKOut
  183: SolCallback(15)         = "SolLFlipperd" 'for DOF callout
  184: SolCallback(16)         = "SolRFlipperd" 'for DOF callout
  185: SolCallback(sLRFlipper) = "SolRFlipper"
  186: SolCallback(sLLFlipper) = "SolLFlipper"
  187: SolCallback(17) 		= "SolTroughLock"
  188: SolCallback(18)			= "SolRampLift"
  189: SolCallback(19) 		= "SolmoonLift"
  190: SolCallback(20) 		= "SolRocketLift"  '  Rocket motor relay
  191: SolCallback(21) 		= "SolTrapDoor"
  192: SolCallback(22)			= "Sol8BLockPlunger"
  193: SolCallback(23)			= "SolDrainPost"
  194: SolCallback(34)			= "SolMoon"
  197: SolCallback(25)			= "SolFLamp1"
  198: SolCallback(26)			= "SolFLamp2"
  199: SolCallback(27)			= "SolFLamp3"
  200: SolCallback(28)			= "SolFLamp4"
  201: SolCallback(29)			= "SolFLamp5"
  202: SolCallback(30)			= "SolFLamp6"
  203: SolCallback(31)			= "SolFLamp7"
  204: SolCallback(32)			= "SolFLamp8"
  207: Sub sollFlipperd(Enabled)
  210: Sub solrFlipperd(Enabled)
  252: 	With Controller
  253: 		.GameName=cGameName
  255: 		If Err Then MsgBox "Can't start Game" & cGameName & vbNewLine & Err.Description : Exit Sub
  262: 		.Games(cGameName).Settings.Value("rol")	= 0
  263: 		.Games(cGameName).Settings.Value("sound") = 1 ' Set sound (0=OFF, 1=ON)
  272: 	Controller.SolMask(0)=0
  273:     vpmTimer.AddTimer 2000,"Controller.SolMask(0)=&Hffffffff'"
  279: 	vpmNudge.TiltSwitch		= 1
  280: 	vpmNudge.Sensitivity	= 3
  281: 	vpmNudge.TiltObj 		= Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)
  312: 	Controller.Switch(10) = 1
  313: 	Controller.Switch(11) = 1
  314: 	Controller.Switch(12) = 1
  315: 	Controller.Switch(13) = 1
  316: 	Controller.Switch(14) = 1
  317: 	Controller.Switch(15) = 0
  318: 	Controller.Switch(16) = 0
  321: 	Controller.Switch(17) = 1
  322: 	Controller.Switch(18) = 1
  323: 	Controller.Switch(19) = 1
  324: 	Controller.Switch(20) = 1
  325: 	Controller.Switch(21) = 1
  326: 	Controller.Switch(22) = 1
  327: 	Controller.Switch(23) = 1
  328: 	Controller.Switch(24) = 1
  331: 	Set mmoon = New cvpmMagnet
  332: 		With mmoon
  333: 			.InitMagnet mMoonLock, 90
  336: 			.CreateEvents "mmoon"
  342: 		mmoon.MagnetOn = 0
  346: 		MultiBallPost.IsDropped = 0
  364: Sub table1_Paused:Controller.Pause = 1:End Sub
  365: Sub table1_unPaused:Controller.Pause = 0:End Sub
  368: 	Controller.Stop
  392: 	If keycode = PlungerKey Or keycode = LockBarKey Then Controller.Switch(9) = True
  433: 	If keycode = PlungerKey Or keycode = LockBarKey Then Controller.Switch(9) = False
  466: Sub SolLFlipper(Enabled)
  490: Sub SolRFlipper(Enabled)
  533: set GICallback = GetRef("UpdateGI")
  537: 		For each xx in GI:xx.State = 1:	Next
  539: 		Flasher001.visible = 1
  540: 		Flasher002.visible = 1
  541: 		Flasher003.visible = 1
  542: 		Flasher004.visible = 1
  551: 		SetLamp 110, 1 'Controls GI
  552: 		SetLamp 111, 1 'Prim and Ball GI Updates
  555: 		For each xx in GI:xx.State = 0: Next
  557: 		Flasher001.visible = 0
  558: 		Flasher002.visible = 0
  559: 		Flasher003.visible = 0
  560: 		Flasher004.visible = 0
  569: 		SetLamp 110, 0 'Controls GI
  570: 		SetLamp 111, 0 'Prim and Ball GI Updates
  576: 			Controller.b2ssetdata 79,1
  578: 			Controller.b2ssetdata 79,0
  596: Sub Drain_Hit():Controller.Switch(10) = 1:RandomSoundDrain Drain:UpdateTrough:End Sub
  597: Sub Drain_UnHit():Controller.Switch(10) = 0:UpdateTrough:End Sub
  598: Sub sw11_Hit():Controller.Switch(11) = 1:UpdateTrough:End Sub
  599: Sub sw11_UnHit():Controller.Switch(11) = 0:UpdateTrough:End Sub
  600: Sub sw12_Hit():Controller.Switch(12) = 1:UpdateTrough:End Sub
  601: Sub sw12_UnHit():Controller.Switch(12) = 0:UpdateTrough:End Sub
  602: Sub sw13_Hit():Controller.Switch(13) = 1:UpdateTrough:End Sub
  603: Sub sw13_UnHit():Controller.Switch(13) = 0:UpdateTrough:End Sub
  604: Sub sw14_Hit():Controller.Switch(14) = 1:UpdateTrough:End Sub
  605: Sub sw14_UnHit():Controller.Switch(14) = 0:UpdateTrough:End Sub
  606: Sub sw15_Hit():Controller.Switch(15) = 1:UpdateTrough:End Sub
  607: Sub sw15_UnHit():Controller.Switch(15) = 0:UpdateTrough:End Sub
  615: 	If sw14.BallCntOver = 0 Then sw13.kick 60, 9
  616: 	If sw13.BallCntOver = 0 Then sw12.kick 60, 9
  617: 	If sw12.BallCntOver = 0 Then sw11.kick 60, 9
  618: 	If sw11.BallCntOver = 0 Then drain.kick 60, 12
  622: Sub SolBallRelease(Enabled)
  625: 		sw15.Kick 70, 25
  629: Sub SolTroughLock(Enabled)
  631: 		sw14.Kick 60,12
  643: Sub sw54k_Hit()
  644: 	Controller.Switch(54) 	= True
  647: Sub sw54k_Unhit()
  648: 	Controller.Switch(54) 	= False
  651: Sub SolTopEject(Enabled)
  653: 		sw54k.Kick 220,10+ Int(Rnd()*5)
  660: Sub sw47k_Hit()
  661: 	Controller.Switch(47) 	= True
  664: Sub sw47k_Unhit()
  665: 	Controller.Switch(47) 	= False
  668: Sub SolRightEject(Enabled)
  670: 		sw47k.Kick 200,10+ Int(Rnd()*5)
  680: Sub SolDrainPost(Enabled)
  682: 		DrainPost.TransZ = 30
  685: 		PlaySoundAtLevelStatic SoundFX("DropTarget_Up", DOFContactors), 1, DrainPost
  687: 		DrainPost.TransZ = 0
  690: 		PlaySoundAtLevelStatic SoundFX("DropTarget_Down", DOFContactors), 1, DrainPost
  699: Sub SubwayBallReleaseSuperVUK_Hit()
  700: 	Controller.Switch(48) = 1
  705: Sub SubwayBallReleaseSuperVUK_UnHit()
  706: 	Controller.Switch(48) = 0
  710: Sub SolTroughSuperVUKOut(Enabled)
  712: 		SubwayBallReleaseSuperVUK.kick 120,25, 1.56
  716: Sub SubSlot_008_Hit : 	UpdateSubTrough : End Sub
  717: Sub SubSlot_008_UnHit : UpdateSubTrough : End Sub
  718: Sub SubSlot_007_Hit : 	UpdateSubTrough : End Sub
  719: Sub SubSlot_007_UnHit : UpdateSubTrough : End Sub
  720: Sub SubSlot_006_Hit : 	UpdateSubTrough : End Sub
  721: Sub SubSlot_006_UnHit : UpdateSubTrough : End Sub
  722: Sub SubSlot_005_Hit : 	UpdateSubTrough : End Sub
  723: Sub SubSlot_005_UnHit : UpdateSubTrough : End Sub
  724: Sub SubSlot_004_Hit : 	UpdateSubTrough : End Sub
  725: Sub SubSlot_004_UnHit : UpdateSubTrough : End Sub
  726: Sub SubSlot_003_Hit : 	UpdateSubTrough : End Sub
  727: Sub SubSlot_003_UnHit : UpdateSubTrough : End Sub
  728: Sub SubSlot_002_Hit : 	UpdateSubTrough : End Sub
  729: Sub SubSlot_002_UnHit : UpdateSubTrough : End Sub
  730: Sub SubSlot_001_Hit : 	UpdateSubTrough : End Sub
  731: Sub SubSlot_001_UnHit : UpdateSubTrough : End Sub
  740: 	If SubwayBallReleaseSuperVUK.BallCntOver = 0 Then SubSlot_008.kick 185, 3
  741: 	If SubSlot_008.BallCntOver = 0 Then SubSlot_007.kick 185, 3
  742: 	If SubSlot_007.BallCntOver = 0 Then SubSlot_006.kick 185, 3
  743: 	If SubSlot_006.BallCntOver = 0 Then SubSlot_005.kick 185, 3
  744: 	If SubSlot_005.BallCntOver = 0 Then SubSlot_004.kick 185, 3
  745: 	If SubSlot_004.BallCntOver = 0 Then SubSlot_003.kick 185, 3
  746: 	If SubSlot_003.BallCntOver = 0 Then SubSlot_002.kick 185, 3
  747: 	If SubSlot_002.BallCntOver = 0 Then SubSlot_001.kick 185, 3
  757: Sub SolTrapDoor(Enabled)
  780: 		trapDoorPrim.RotZ=-45
  785: 		trapDoorPrim.RotZ=0
  791: sub Sol8BLockPlunger(Enabled)
  792: 		MultiBallPost.IsDropped = 1
  795: 		sw24b.Kick 180,1
  797: 		sw23b.Kick 180,1
  799: 		sw22b.Kick 180,1
  801: 		sw21b.Kick 180,1
  803: 		sw20b.Kick 180,1
  805: 		sw19b.Kick 180,1
  807: 		sw18b.Kick 180,1
  809: 		sw17b.Kick 180,1
  811: 		Controller.Switch(17) = 0
  812: 		Controller.Switch(18) = 0
  813: 		Controller.Switch(19) = 0
  814: 		Controller.Switch(20) = 0
  815: 		Controller.Switch(21) = 0
  816: 		Controller.Switch(22) = 0
  817: 		Controller.Switch(23) = 0
  818: 		Controller.Switch(24) = 0
  821: Sub sw16b_hit()
  824: 		MultiBallPost.IsDropped = 0
  842: Sub sw16_Hit
  843: 	Controller.Switch(16) = 1
  847: Sub sw16_UnHit
  848: 	Controller.Switch(16) = 0
  852: Sub sw17b_Hit()
  853: 	Controller.Switch(17) 	= True
  855: Sub sw17b_Unhit()
  856: 	Controller.Switch(17) 	= False
  858: Sub sw18b_Hit()
  859: 	Controller.Switch(18) 	= True
  862: Sub sw18b_Unhit()
  863: 	Controller.Switch(18) 	= False
  866: Sub sw19b_Hit()
  867: 	Controller.Switch(19) 	= True
  870: Sub sw19b_Unhit()
  871: 	Controller.Switch(19) 	= False
  874: Sub sw20b_Hit()
  875: 	Controller.Switch(20) 	= True
  878: Sub sw20b_Unhit()
  879: 	Controller.Switch(20) 	= False
  882: Sub sw21b_Hit()
  883: 	Controller.Switch(21) 	= True
  886: Sub sw21b_Unhit()
  887: 	Controller.Switch(21) 	= False
  890: Sub sw22b_Hit()
  891: 	Controller.Switch(22) 	= True
  894: Sub sw22_Unhit()
  895: 	Controller.Switch(22) 	= False
  898: Sub sw23b_Hit()
  899: 	Controller.Switch(23) 	= True
  902: Sub sw23b_Unhit()
  903: 	Controller.Switch(23) 	= False
  906: Sub sw24b_Hit()
  907: 	Controller.Switch(24) 	= True
  910: Sub sw24b_Unhit()
  911: 	Controller.Switch(24) 	= False
  923: Sub sw25_Hit
  924: 	STHit 25
  927: Sub sw25o_Hit
  931: Sub sw26_Hit
  932: 	STHit 26
  935: Sub sw26o_Hit
  939: Sub sw27_Hit
  940: 	STHit 27
  943: Sub sw27o_Hit
  947: Sub sw28_Hit
  948: 	STHit 28
  951: Sub sw28o_Hit
  958: Sub sw29_Hit
  959: 	STHit 29
  962: Sub sw29o_Hit
  966: Sub sw30_Hit
  967: 	STHit 30
  970: Sub sw30o_Hit
  974: Sub sw31_Hit
  975: 	STHit 31
  978: Sub sw31o_Hit
  982: Sub sw32_Hit
  983: 	STHit 32
  986: Sub sw32o_Hit
  990: Sub sw38_Hit
  991: 	STHit 38
  994: Sub sw38o_Hit
  998: Sub sw40_Hit
  999: 	STHit 40
 1002: Sub sw40o_Hit
 1006: Sub sw49a_Hit
 1007: 	STHit 491
 1010: Sub sw49ao_Hit
 1014: Sub sw49b_Hit
 1015: 	STHit 492
 1018: Sub sw49bo_Hit
 1022: Sub sw49c_Hit
 1023: 	STHit 493
 1026: Sub sw49co_Hit
 1034: Sub Bumper1_Hit()
 1035: 	vpmTimer.PulseSw 35
 1039: Sub Bumper2_Hit()
 1040: 	vpmTimer.PulseSw 33
 1044: Sub Bumper3_Hit()
 1045: 	vpmTimer.PulseSw 34
 1064: Sub DiverterTriggerLeft_Hit()
 1071: Sub DiverterTriggerRight_Hit()
 1089: Sub sw41_Spin()
 1090: 	vpmTimer.PulseSw 41
 1101: Sub sw55_Hit()
 1102: 	vpmTimer.PulseSw 55
 1103: 	GatesWire_hit(sw55)
 1115: dim RampLiftPos, RampLiftHeight
 1117: Sub SolRampLift(Enabled)
 1119: 		RampLiftPos=1
 1120: 		RampLiftHeight= 70
 1121: 		RampLiftTimer.Interval=5
 1122: 		RampLiftTimer.Enabled=1
 1125: 		RampLiftPos=2
 1126: 		RampLiftHeight= 0
 1127: 		RampLiftTimer.Interval=5
 1128: 		RampLiftTimer.Enabled=1
 1133: Sub RampLiftTimer_Timer()
 1134: Select Case RampLiftPos
 1136: 		RampLiftHeight=RampLiftHeight-RampLiftTimer.Interval
 1137: 		RampLiftDown.collidable = 1
 1138: 		RampLiftUp.collidable = 0
 1139: 		RampLiftVisual.HeightBottom=RampLiftHeight
 1140: 		If RampLiftHeight <= 0 then RampLiftTimer.enabled=False
 1142: 		RampLiftHeight=RampLiftHeight+RampLiftTimer.Interval
 1143: 		RampLiftDown.collidable = 0
 1144: 		RampLiftUp.collidable = 1
 1145: 		RampLiftVisual.HeightBottom=RampLiftHeight
 1146: 		If RampLiftHeight >= 70 then RampLiftTimer.enabled=False
 1155: Sub sw43k_Hit()
 1156: 	Controller.Switch(43) 	= True
 1159: Sub sw43k_Unhit()
 1160: 	Controller.Switch(43) 	= False
 1173: 		Controller.Switch(50) = True
 1174: 		Controller.Switch(51) = False
 1181: Sub SolRocketEject(Enabled)
 1183: 		sw43k.kick 155+int(rnd(10)), 0.1
 1189: Sub SolRocketLift(Enabled)
 1201: 		If Rocket.RotX <= -18 Then
 1203: 			sw43k.kick 155+int(rnd(10)), 0.1
 1206: 			Controller.Switch(51) 	= True  ' it's up
 1207: 			Controller.Switch(50) 	= False  ' it's not home
 1213: 			Controller.Switch(51) 	= False  ' it's not up
 1214: 			Controller.Switch(50) 	= False  ' it's not home
 1218: 			Rocket.RotX = Rocket.RotX - 0.1
 1222: 		If Rocket.RotX >=0 Then
 1225: 			Controller.Switch(51) 	= False  ' it's not up
 1226: 			Controller.Switch(50) 	= True  ' it's home
 1230: 			Rocket.RotX =0
 1232: 		Elseif Rocket.RotX <-12 Then
 1233: 			Controller.Switch(51) 	= False  ' it's not up
 1234: 			Controller.Switch(50) 	= False  ' it's not home
 1237: 			Rocket.RotX = Rocket.RotX + 0.1
 1239: 			Controller.Switch(51) 	= False  ' it's not up
 1240: 			Controller.Switch(50) 	= False  ' it's not home
 1243: 			Rocket.RotX = Rocket.RotX + 0.1
 1262: 		Rocket.RotX = Rocket.RotY - 1
 1264: 		Rocket.RotX = Rocket.RotX + 1
 1266: 		Rocket.RotX = Rocket.RotY - 1
 1268: 		Rocket.RotY = Rocket.RotY - 1
 1270: 		Rocket.RotY = Rocket.RotY + 1
 1272: 		Rocket.RotY = Rocket.RotY - 1
 1274: 		Rocket.RotY = Rocket.RotY + 1
 1276: 		Rocket.RotY = Rocket.RotY - 1
 1278: 		Rocket.RotY = Rocket.RotY + 1
 1300: 	Controller.Switch(36) 	= True
 1301: 	Controller.Switch(37) 	= False
 1305: Sub SolMoon(Enabled)
 1307: 		if Controller.Switch(36) Then
 1308: 			mmoon.MagnetOn = 1
 1312: 		mmoon.MagnetOn = 0
 1316: 		if Controller.Switch(36) Then
 1317: 			If Controller.Switch(19) = 0 Then
 1328: Sub MoonLock_Hit()
 1329: 	If Controller.Switch(36) Then
 1339: 		mmoon.MagnetOn = 0
 1344: sub SolmoonLift(Enabled)
 1353: 	mmoon.MagnetOn = 0
 1357: 	if controller.Solenoid(19) Then
 1358: 		If Moon.RotX <= -180 Then
 1359: 				Controller.Switch(37) 	= True
 1360: 			If Controller.Solenoid(34)=0 Then
 1369: 			Controller.Switch(36) = False
 1370: 			Moon.RotX 	= Moon.RotX - .5 ' was 1  'oqqsan modified
 1373: 		If Moon.RotX >= Moon.ObjRotX Then
 1374: 				Controller.Switch(36) 	= True
 1375: 			If Controller.Solenoid(34)=0 Then
 1383: 			Controller.Switch(37) = False
 1384: 			Moon.RotX 	= Moon.RotX +1  '   was 2 -actvb	'oqqsan modified
 1388: 				angle= abs(moon.rotX)
 1407: Sub Trigger026_hit()
 1411: Sub TriggerRR4_hit()
 1415: Sub TriggerLiftr_hit()
 1419: Sub TriggerOR1_hit()
 1423: Sub TriggerEBR1_hit()
 1427: Sub TriggerEBR2_hit()
 1431: Sub TriggerRREN1_hit()
 1435: Sub TriggerRREN2_hit()
 1439: Sub TriggerRRO_hit()
 1443: Sub TriggerRRO1_hit()
 1447: Sub TriggerRRER1_hit()
 1451: Sub TriggerRREL1_hit()
 1455: Sub TriggerOR3_hit()
 1459: Sub TriggerRRE_hit()
 1469: Sub sw52_Hit()
 1470: 	controller.Switch(52)=1
 1472: Sub sw52_Unhit()
 1473: 	controller.Switch(52)=0
 1475: Sub sw53_Hit()
 1476: 	controller.Switch(53)=1
 1478: Sub sw53_Unhit()
 1479: 	controller.Switch(53)=0
 1483: Sub sw45_Hit()
 1484: 	controller.Switch(45)=1
 1486: Sub sw45_Unhit()
 1487: 	controller.Switch(45)=0
 1489: Sub sw46_Hit()
 1490: 	controller.Switch(46)=1
 1492: Sub sw46_Unhit()
 1493: 	controller.Switch(46)=0
 1497: Sub sw59_Hit()
 1498: 	controller.Switch(59)=1
 1500: Sub sw59_Unhit()
 1501: 	controller.Switch(59)=0
 1503: Sub sw60_Hit()
 1504: 	controller.Switch(60)=1
 1506: Sub sw60_Unhit()
 1507: 	controller.Switch(60)=0
 1511: Sub sw57_Hit()
 1512: 	controller.Switch(57)=1
 1514: Sub sw57_Unhit()
 1515: 	controller.Switch(57)=0
 1517: Sub sw58_Hit()
 1518: 	controller.Switch(58)=1
 1520: Sub sw58_Unhit()
 1521: 	controller.Switch(58)=0
 1525: Sub sw44_Hit()
 1526: 	controller.Switch(44)=1
 1528: Sub sw44_Unhit()
 1529: 	controller.Switch(44)=0
 1532: Sub sw56_Hit()
 1533: 	controller.Switch(56)=1
 1535: Sub sw56_Unhit()
 1536: 	controller.Switch(56)=0
 1543: Sub SolAPlunger(Enabled)
 1545: 		AutoPlunger.Kick 0, 35-int(Rnd(30))
 1550: Sub SolKnocker(Enabled)
 1563: Sub RightSlingShot_Slingshot
 1565: 	vpmTimer.PulseSw 62
 1582: Sub LeftSlingShot_Slingshot
 1584: 	vpmTimer.PulseSw 61
 1851: Sub TargetBounce_Hit(idx)
 1910: Sub TriggerLF_Hit() : LF.Addball activeball : End Sub
 1911: Sub TriggerLF_UnHit() : LF.PolarityCorrect activeball : End Sub
 1912: Sub TriggerRF_Hit() : RF.Addball activeball : End Sub
 1913: Sub TriggerRF_UnHit() : RF.PolarityCorrect activeball : End Sub
 2492: Sub dPosts_Hit(idx)
 2497: Sub dSleeves_Hit(idx)
 2669: Set ST25 = (new StandupTarget)(sw25, psw25,25, 0)
 2670: Set ST26 = (new StandupTarget)(sw26, psw26,26, 0)
 2671: Set ST27 = (new StandupTarget)(sw27, psw27,27, 0)
 2672: Set ST28 = (new StandupTarget)(sw28, psw28,28, 0)
 2673: Set ST29 = (new StandupTarget)(sw29, psw29,29, 0)
 2674: Set ST30 = (new StandupTarget)(sw30, psw30,30, 0)
 2675: Set ST31 = (new StandupTarget)(sw31, psw31,31, 0)
 2676: Set ST32 = (new StandupTarget)(sw32, psw32,32, 0)
 2677: Set ST38 = (new StandupTarget)(sw38, psw38,38, 0)
 2678: Set ST40 = (new StandupTarget)(sw40, psw40,40, 0)
 2679: Set ST491 = (new StandupTarget)(sw49a, psw49a,49, 0)
 2680: Set ST492 = (new StandupTarget)(sw49b, psw49b,49, 0)
 2681: Set ST493 = (new StandupTarget)(sw49c, psw49c,49, 0)
 2696: Sub STHit(switch)
 2789: 			vpmTimer.PulseSw switch
 3470: Sub Rollovers_Hit(idx)
 3477: Sub Rubbers_Hit(idx)
 3510: Sub Walls_Hit(idx)
 3519: 			Case 1 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_1"), Vol(ActiveBall) * WallImpactSoundFactor
 3520: 			Case 2 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_2"), Vol(ActiveBall) * WallImpactSoundFactor
 3521: 			Case 3 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_5"), Vol(ActiveBall) * WallImpactSoundFactor
 3522: 			Case 4 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_7"), Vol(ActiveBall) * WallImpactSoundFactor
 3523: 			Case 5 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_9"), Vol(ActiveBall) * WallImpactSoundFactor
 3528: 			Case 1 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_3"), Vol(ActiveBall) * WallImpactSoundFactor
 3529: 			Case 2 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_4"), Vol(ActiveBall) * WallImpactSoundFactor
 3530: 			Case 3 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_6"), Vol(ActiveBall) * WallImpactSoundFactor
 3531: 			Case 4 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_8"), Vol(ActiveBall) * WallImpactSoundFactor
 3536: 			Case 1 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_4"), Vol(ActiveBall) * WallImpactSoundFactor
 3537: 			Case 2 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_6"), Vol(ActiveBall) * WallImpactSoundFactor
 3538: 			Case 3 : PlaySoundAtLevelExistingActiveBall ("Wall_Hit_8"), Vol(ActiveBall) * WallImpactSoundFactor
 3550: Sub Metals_Hit (idx)
 3582: 	PlaySoundAtLevelActiveBall ("Apron_Hard_Hit_" & Int(Rnd*3)+1), BottomArchBallGuideSoundFactor * 0.25
 3585: Sub Apron_Hit (idx)
 3613: 	PlaySoundAtLevelActiveBall SoundFX("Target_Hit_" & Int(Rnd*4)+5,DOFTargets), Vol(ActiveBall) * 0.45 * TargetSoundFactor
 3617: 	PlaySoundAtLevelActiveBall SoundFX("Target_Hit_" & Int(Rnd*4)+1,DOFTargets), Vol(ActiveBall) * TargetSoundFactor
 3631: Sub Targets_Hit (idx)
 3675: Sub Gates_hit(idx)
 3679: Sub GatesWire_hit(idx)
 3694: Sub Arch1_hit()
 3702: Sub Arch1_unhit()
 3708: Sub Arch2_hit()
 3716: Sub Arch2_unhit()
 3808: Dim ObjLevel(20), objbase(20), objlit(20), objflasher(20), objbloom(20), objlight(20)
 3871: 	objflasher(nr).opacity = 1000 *  FlasherFlareIntensity * ObjLevel(nr)^2.5
 3872: 	objbloom(nr).opacity = 100 *  FlasherBloomIntensity * ObjLevel(nr)^2.5
 3873: 	objlight(nr).IntensityScale = 0.5 * FlasherLightIntensity * ObjLevel(nr)^3
 3879: 				objbase(nr).BlendDisableLighting =  2 + 10 * ObjLevel(nr)^3
 3881: 				objbase(nr).BlendDisableLighting =  0.5 + 10 * ObjLevel(nr)^3
 3885: 				objbase(nr).BlendDisableLighting =  2 + 10 * ObjLevel(nr)^3
 3887: 				objbase(nr).BlendDisableLighting =  0.5 + 10 * ObjLevel(nr)^3
 3891: 				objbase(nr).BlendDisableLighting =  0.5 + 10 * ObjLevel(nr)^3
 3893: 				objbase(nr).BlendDisableLighting =  0.3 + 10 * ObjLevel(nr)^3
 3897: 	objlit(nr).BlendDisableLighting = 10 * ObjLevel(nr)^2
 3898: 	UpdateMaterial "Flashermaterial" & nr,0,0,0,0,0,0,ObjLevel(nr),RGB(255,255,255),0,0,False,True,0,0,0,0
 3899: 	ObjLevel(nr) = ObjLevel(nr) * 0.9 - 0.01
 3900: 	If ObjLevel(nr) < 0 Then objflasher(nr).TimerEnabled = False : objflasher(nr).visible = 0 : objbloom(nr).visible = 0 : objlit(nr).visible = 0 : End If
 3962: Sub SolFLamp1(Enabled)
 3963: 	Lampz.state(101) = Enabled
 3967: 		BGFlamp1.visible = 1
 3969: 		BGFlamp1.visible = 0
 3974: Sub SolFLamp2(Enabled)
 3975: 	Lampz.state(102) = Enabled
 3979: 		BGFlamp2.visible = 1
 3981: 		BGFlamp2.visible = 0
 3986: Sub SolFLamp3(Enabled)
 3987: 	Lampz.state(103) = Enabled
 3991: 		BGFlamp3.visible = 1
 3993: 		BGFlamp3.visible = 0
 3998: Sub SolFLamp4(Enabled)
 3999: 	Lampz.state(104) = Enabled
 4000: 	Objlevel(6) = 1 : FlasherFlash6_Timer
 4004: 		BGFlamp4.visible = 1
 4006: 		BGFlamp4.visible = 0
 4010: Sub SolFLamp5(Enabled)
 4012: 		Objlevel(1) = 1 : FlasherFlash1_Timer
 4013: 		Objlevel(2) = 1 : FlasherFlash2_Timer
 4014: 		Objlevel(5) = 1 : FlasherFlash5_Timer
 4018: Sub SolFLamp6(Enabled)
 4020: 		Objlevel(3) = 1 : FlasherFlash3_Timer
 4021: 		Objlevel(4) = 1 : FlasherFlash4_Timer
 4025: Sub SolFLamp7(Enabled)
 4026: 	Lampz.state(107) = Enabled
 4027: 	Objlevel(7) = 1 : FlasherFlash7_Timer
 4031: 		BGFlamp7.visible = 1
 4033: 		BGFlamp7.visible = 0
 4037: Sub SolFLamp8(Enabled)
 4038: 	lf8a.state= Enabled
 4039: 	lf8b.state= Enabled
 4040: 	lf8c.state= Enabled
 4044: 		BGFlamp8a.visible = 1
 4045: 		BGFlamp8b.visible = 1
 4047: 		BGFlamp8a.visible = 0
 4048: 		BGFlamp8b.visible = 0
 4058: Set LampCallback = GetRef("Lamps")
 4069: 	Lampz.state(aNr) = abs(aOn)
 4078: 	if UsingROM then chglamp = Controller.ChangedLamps
 4081: 			Lampz.state(chglamp(x, 0)) = chglamp(x, 1)
 4093: 	Lampz.state(id) = val
 4114: 	Lampz.MassAssign(1)= l1
 4115: 	Lampz.MassAssign(1)= l1a
 4116: 	Lampz.Callback(1) = "DisableLighting p1, 150,"
 4117: 	Lampz.MassAssign(2)= l2
 4118: 	Lampz.MassAssign(2)= l2a
 4119: 	Lampz.Callback(2) = "DisableLighting p2, 150,"
 4120: 	Lampz.MassAssign(3)= l3
 4121: 	Lampz.MassAssign(3)= l3a
 4122: 	Lampz.Callback(3) = "DisableLighting p3, 150,"
 4123: 	Lampz.Callback(4) = "DisableLighting p4, 150,"
 4124: 	Lampz.MassAssign(5)= l5
 4125: 	Lampz.MassAssign(5)= l5a
 4126: 	Lampz.Callback(5) = "DisableLighting p5, 150,"
 4127: 	Lampz.MassAssign(6)= l6
 4128: 	Lampz.MassAssign(6)= l6a
 4129: 	Lampz.Callback(6) = "DisableLighting p6, 150,"
 4130: 	Lampz.MassAssign(7)= l7
 4131: 	Lampz.MassAssign(7)= l7a
 4132: 	Lampz.Callback(7) = "DisableLighting p7, 150,"
 4133: 	Lampz.MassAssign(8)= l8
 4134: 	Lampz.MassAssign(8)= l8a
 4135: 	Lampz.Callback(8) = "DisableLighting p8, 150,"
 4136: 	Lampz.MassAssign(9)= l9
 4137: 	Lampz.MassAssign(9)= l9a
 4138: 	Lampz.Callback(9) = "DisableLighting p9, 150,"
 4139: 	Lampz.MassAssign(10)= l10
 4140: 	Lampz.MassAssign(10)= l10a
 4141: 	Lampz.Callback(10) = "DisableLighting p10, 150,"
 4142: 	Lampz.MassAssign(11)= l11
 4143: 	Lampz.MassAssign(11)= l11a
 4144: 	Lampz.Callback(11) = "DisableLighting p11, 150,"
 4145: 	Lampz.MassAssign(12)= l12
 4146: 	Lampz.MassAssign(12)= l12a
 4147: 	Lampz.Callback(12) = "DisableLighting p12, 150,"
 4148: 	Lampz.MassAssign(13)= l13
 4149: 	Lampz.MassAssign(13)= l13a
 4150: 	Lampz.Callback(13) = "DisableLighting p13, 150,"
 4151: 	Lampz.MassAssign(15)= l15
 4152: 	Lampz.MassAssign(15)= l15a
 4153: 	Lampz.Callback(15) = "DisableLighting p15, 150,"
 4154: 	Lampz.MassAssign(16)= l16
 4155: 	Lampz.MassAssign(16)= l16a
 4156: 	Lampz.Callback(16) = "DisableLighting p16, 150,"
 4157: 	Lampz.Callback(17) = "DisableLighting p17, 250,"    'flat prim
 4158: 	Lampz.Callback(18) = "DisableLighting p18, 250,"    'flat prim
 4159: 	Lampz.Callback(19) = "DisableLighting p19, 250,"    'flat prim
 4160: 	Lampz.Callback(20) = "DisableLighting p20, 250,"    'flat prim
 4161: 	Lampz.Callback(21) = "DisableLighting p21, 250,"    'flat prim
 4162: 	Lampz.Callback(22) = "DisableLighting p22, 250,"    'flat prim
 4163: 	Lampz.Callback(23) = "DisableLighting p23, 250,"    'flat prim
 4164: 	Lampz.Callback(24) = "DisableLighting p24, 250,"    'flat prim
 4165: 	Lampz.MassAssign(25)= l25
 4166: 	Lampz.MassAssign(25)= l25a
 4167: 	Lampz.Callback(25) = "DisableLighting p25, 80,"
 4168: 	Lampz.MassAssign(26)= l26
 4169: 	Lampz.MassAssign(26)= l26a
 4170: 	Lampz.Callback(26) = "DisableLighting p26, 80,"
 4171: 	Lampz.MassAssign(27)= l27
 4172: 	Lampz.MassAssign(27)= l27a
 4173: 	Lampz.Callback(27) = "DisableLighting p27, 80,"
 4174: 	Lampz.MassAssign(28)= L28
 4175: 	Lampz.Callback(29) = "DisableLighting p29, 250,"    'flat prim
 4176: 	Lampz.Callback(30) = "DisableLighting p30, 250,"    'flat prim
 4177: 	Lampz.Callback(31) = "DisableLighting p31, 250,"    'flat prim
 4178: 	Lampz.Callback(32) = "DisableLighting p32, 250,"    'flat prim
 4179: 	Lampz.MassAssign(33)= l33a
 4180: 	Lampz.Callback(33) = "DisableLighting p33, 250,"    'flat prim
 4181: 	Lampz.MassAssign(34)= l34a
 4182: 	Lampz.Callback(34) = "DisableLighting p34, 250,"    'flat prim
 4183: 	Lampz.MassAssign(35)= l35a
 4184: 	Lampz.Callback(35) = "DisableLighting p35, 250,"    'flat prim
 4185: 	Lampz.MassAssign(36)= l36a
 4186: 	Lampz.Callback(36) = "DisableLighting p36, 250,"    'flat prim
 4187: 	Lampz.MassAssign(37)= l37a
 4188: 	Lampz.Callback(37) = "DisableLighting p37, 250,"    'flat prim
 4189: 	Lampz.MassAssign(38)= l38a
 4190: 	Lampz.Callback(38) = "DisableLighting p38, 250,"    'flat prim
 4191: 	Lampz.MassAssign(39)= l39a
 4192: 	Lampz.Callback(39) = "DisableLighting p39, 250,"    'flat prim
 4193: 	Lampz.MassAssign(40)= l40a
 4194: 	Lampz.Callback(40) = "DisableLighting p40, 250,"    'flat prim
 4195: 	Lampz.MassAssign(41)= l41
 4196: 	Lampz.MassAssign(41)= l41a
 4197: 	Lampz.Callback(41) = "DisableLighting p41, 150,"
 4198: 	Lampz.MassAssign(42)= l42
 4199: 	Lampz.MassAssign(42)= l42a
 4200: 	Lampz.Callback(42) = "DisableLighting p42, 150,"
 4201: 	Lampz.MassAssign(43)= l43
 4202: 	Lampz.MassAssign(43)= l43a
 4203: 	Lampz.Callback(43) = "DisableLighting p43, 80,"
 4204: 	Lampz.MassAssign(44)= l44
 4205: 	Lampz.MassAssign(44)= l44a
 4206: 	Lampz.Callback(44) = "DisableLighting p44, 80,"
 4207: 	Lampz.MassAssign(45)= l45
 4208: 	Lampz.MassAssign(45)= l45a
 4209: 	Lampz.Callback(45) = "DisableLighting p45, 80,"
 4210: 	Lampz.MassAssign(46)= l46
 4211: 	Lampz.MassAssign(46)= l46a
 4212: 	Lampz.Callback(46) = "DisableLighting p46, 80,"
 4213: 	Lampz.MassAssign(47)= l47
 4214: 	Lampz.MassAssign(47)= l47a
 4215: 	Lampz.Callback(47) = "DisableLighting p47, 80,"
 4216: 	Lampz.MassAssign(48)= l48
 4217: 	Lampz.MassAssign(48)= l48a
 4218: 	Lampz.Callback(48) = "DisableLighting p48, 150,"
 4219: 	Lampz.Callback(49) = "DisableLighting p49, 20,"
 4220: 	Lampz.MassAssign(50)= l50
 4221: 	Lampz.MassAssign(50)= l50a
 4222: 	Lampz.Callback(50) = "DisableLighting p50, 150,"
 4223: 	Lampz.MassAssign(51)= l51
 4224: 	Lampz.MassAssign(51)= l51a
 4225: 	Lampz.Callback(51) = "DisableLighting p51, 150,"
 4226: 	Lampz.Callback(52) = "DisableLighting p52, 250,"    'flat prim
 4227: 	Lampz.MassAssign(53)= l53
 4228: 	Lampz.MassAssign(53)= l53a
 4229: 	Lampz.Callback(53) = "DisableLighting p53, 150,"
 4233: 	Lampz.MassAssign(54)= bumpersmalllight1
 4234: 	Lampz.MassAssign(54)= bumperbiglight1
 4235: 	Lampz.MassAssign(54)= bumpershadow1
 4236: 	Lampz.MassAssign(54)= bumperhighlight1
 4237: 	Lampz.Callback(54) = "bumperbulb1flash"
 4238: 	Lampz.MassAssign(55)= bumpersmalllight3
 4239: 	Lampz.MassAssign(55)= bumperbiglight3
 4240: 	Lampz.MassAssign(55)= bumpershadow3
 4241: 	Lampz.MassAssign(55)= bumperhighlight3
 4242: 	Lampz.Callback(55) = "bumperbulb3flash"
 4243: 	Lampz.MassAssign(56)= bumpersmalllight2
 4244: 	Lampz.MassAssign(56)= bumperbiglight2
 4245: 	Lampz.MassAssign(56)= bumpershadow2
 4246: 	Lampz.MassAssign(56)= bumperhighlight2
 4247: 	Lampz.Callback(56) = "bumperbulb2flash"
 4250: 	Lampz.MassAssign(60)= l60
 4251: 	Lampz.MassAssign(60)= l60a
 4252: 	Lampz.Callback(60) = "DisableLighting p60, 150,"
 4253: 	Lampz.MassAssign(61)= L61
 4254: 	Lampz.MassAssign(62)= l62
 4255: 	Lampz.MassAssign(62)= l62a
 4256: 	Lampz.Callback(62) = "DisableLighting p62, 150,"
 4257: 	Lampz.MassAssign(63)= L63
 4258: 	Lampz.MassAssign(63)= F63
 4259: 	Lampz.Callback(64) = "DisableLighting p64, 20,"
 4262: 	Lampz.MassAssign(57)= F57
 4264: 	Lampz.MassAssign(65)= F65
 4265: 	Lampz.MassAssign(66)= F66
 4266: 	Lampz.MassAssign(67)= F67
 4267: 	Lampz.MassAssign(68)= F68
 4268: 	Lampz.MassAssign(69)= F69
 4269: 	Lampz.MassAssign(70)= F70
 4270: 	Lampz.MassAssign(71)= F71
 4271: 	Lampz.MassAssign(72)= F72
 4274: 	Lampz.MassAssign(101)= lf1a
 4275: 	Lampz.MassAssign(101)= lf1b
 4276: 	Lampz.MassAssign(101)= lf1c
 4277: 	Lampz.Callback(101) = "DisableLighting p1a, 250,"
 4278: 	Lampz.Callback(101) = "DisableLighting p1b, 250,"
 4279: 	Lampz.Callback(101) = "DisableLighting p1c, 250,"
 4280: 	Lampz.MassAssign(102)= lf2a
 4281: 	Lampz.MassAssign(102)= lf2b
 4282: 	Lampz.MassAssign(102)= lf2c
 4283: 	Lampz.Callback(102) = "DisableLighting p2a, 250,"
 4284: 	Lampz.Callback(102) = "DisableLighting p2b, 250,"
 4285: 	Lampz.Callback(102) = "DisableLighting p2c, 250,"
 4286: 	Lampz.MassAssign(103)= lf3a
 4287: 	Lampz.MassAssign(103)= lf3b
 4288: 	Lampz.MassAssign(103)= lf3c
 4289: 	Lampz.Callback(103) = "DisableLighting p3a, 250,"
 4290: 	Lampz.Callback(103) = "DisableLighting p3b, 250,"
 4291: 	Lampz.Callback(103) = "DisableLighting p3c, 250,"
 4292: 	Lampz.Callback(104) = "DisableLighting p4a, 250,"
 4293: 	Lampz.MassAssign(104)= l4a
 4294: 	Lampz.MassAssign(104)= l4aa
 4295: 	Lampz.Callback(104) = "DisableLighting p4b, 250,"
 4296: 	Lampz.MassAssign(104)= l4b
 4297: 	Lampz.MassAssign(104)= l4ba
 4298: 	Lampz.Callback(107) = "DisableLighting p7f, 250,"
 4299: 	Lampz.MassAssign(107)= l7f
 4300: 	Lampz.MassAssign(107)= l7fa
 4303: 		Lampz.MassAssign(110)= x
 4306: 	Lampz.Callback(111) = "GIUpdates"
 4738: 	trapDoorPrim.blenddisablelighting = 0.025 * alvl + .025
 4775: 	chgLED = Controller.ChangedLEDs(&Hffffffff, &Hffffffff)
```
