# Known-working script - the Bugs Bunny's Birthday Ball controller bindings

`reviewed: true`; copied by the curator from the retained extraction on 2027-01-01
`source: the embedded script of "Bugs Bunny's Birthday Ball - [VR] (Bally 1991) Wrd1972 2.9b.vpx", SHA-256 549ac94d41d37cd049ed9b5d93fe798ac0373520d445afa7132c1970b3260280`

Lines are quoted verbatim with their line numbers; `...` separates non-adjacent ranges. Sound, animation and ball-physics code between them is omitted.

```vb
150: Const cGameName="bbnny_l2",UseSolenoids=2,UseLamps=0,UseGI=0,SSolenoidOn="fx_Solenoid",SSolenoidOff="fx_SolOff", SCoin="fx_Coin"
...
156: LoadVPM "01560000", "S11.VBS", 3.26
...
175: 	SolCallback(1) = "SolOuthole"
176: 	SolCallback(2) = "ReleaseBall"
177: 	SolCallBack(5) = "kickSaucer"
178: 	SolCallBack(6) = "ResetDrops" 'Drop Target Reset
179: 	SolCallBack(7) = "SolKnocker"
180: 	SolCallBack(13) = "TopKick"  'ball launcher
181: 	SolCallback(14) = "Sol14_Solenoid"  'Left outlane kickout
182: 	SolCallback(sLRFlipper) = "SolRFlipper"
183: 	SolCallback(sLLFlipper) = "SolLFlipper"
184: 	SolCallback(sURFlipper) = "SolURFlipper"
...
188: 	SolCallback(10) = "SetGI" 'PF GI solenoid
189: 	SolCallback(11) = "SetBBGI"
...
200: 	SolCallBack(9)  = "Flashlooney" 	'Looney solenoid
201: 	SolCallBack(16) = "Flashtunes" 	    'Tunes solenoid
202: 	SolCallback(25) = "SetLamp 125," 	'Left Ramp Flasher
203: 	SolCallback(26) = "SetLamp 126,"    'Left Target Flasher   	BG Top Left Sam Shot
204: 	SolCallBack(27) = "SetLamp 127,"  	'Millions Flasher		BG Cake
205: 	SolCallback(28) = "SetLamp 128," 	'Taz Flasher			BG Speaker Right
206: 	SolCallback(29) = "SetLamp 129," 	'Right Target Flasher	BG Speaker Center
207: 	SolCallBack(30) = "SetLamp 130," 	'Bugs Light				BG Speaker Left  "Sol30"
208: 	SolCallBack(31) = "SetLamp 131,"    'Back Wall Left			BG Top Right Road Runner
209: 	SolCallBack(32) = "SetLamp 132," 	'Back Wall Right		BG Bottom Right Taz
...
389:     vpmNudge.TiltSwitch= 1
390:     vpmNudge.Sensitivity=5
391:     vpmNudge.TiltObj=Array(Bumper1,Bumper2,Bumper3,LeftSlingshot,RightSlingshot)
...
394: 	set cball1 = sw11.CreateSizedballWithMass(Ballsize,Ballmass)
395: 	set cball2 = sw12.CreateSizedballWithMass(Ballsize,Ballmass)
...
401: 	Controller.Switch(11) = 1
402: 	Controller.Switch(12) = 1
403:
404: '***Drop Target Initialize
405: Set DTbank1 = New cvpmDropTarget
406: 	DTbank1.InitDrop Array(sw20, sw21, sw22), Array(20,21,22)
407: 	DTbank1.InitSnd "",SoundFX("fx_DropTargetReset",DOFContactors)
408:
...
410: 	Dim RandomBallKick
411: 		RandomBallKick = Int(Rnd*2)
412: 		If RandomBallKick = 1 then
413: 			Kicker2a.CreateBall
414: 			Kicker2a.Kick 0,3
415: 	Else
416: 			Kicker2b.CreateBall
417: 			Kicker2b.Kick 180,3
418: 	End If
419: 			Kicker2a.enabled = 0
...
591: 	If KeyDownHandler(keycode) Then Exit Sub
...
626: 	If KeyUpHandler(keycode) Then Exit Sub
...
632: Sub sw11_Hit():Controller.Switch(11) = 1:UpdateTrough:End Sub
633: Sub sw11_UnHit():Controller.Switch(11) = 0:UpdateTrough:End Sub
634: Sub sw12_Hit():Controller.Switch(12) = 1:UpdateTrough:End Sub
635: Sub sw12_UnHit():Controller.Switch(12) = 0:UpdateTrough:End Sub
...
649: Sub sw10_Hit() 'Drain
650: 	UpdateTrough
651: 	Controller.Switch(10) = 1
652: 	RandomSoundDrain sw10
653: End Sub
654:
655: Sub sw10_UnHit()  'Drain
656: 	Controller.Switch(10) = 0
657: End Sub
...
659: Sub SolOuthole(enabled)
660: 	If enabled Then
661: 		sw10.kick 65,20
662: 		'PlaySoundAt SoundFX("fx_Solenoid",DOFContactors), sw10
663: 	End If
664: End Sub
665:
666: Sub ReleaseBall(enabled)
667: 	If enabled Then
668: 		'PlaySoundAt SoundFX("fx_BallRelease",DOFContactors), sw11
669: 		RandomSoundBallRelease sw11
670: 		sw11.kick 60, 12
671: 		UpdateTrough
672: 	End If
673: End Sub
...
690:
691: Sub sw16_Hit
692: 	set ballsaucer = activeball
693: 	Controller.switch(16) = 1
694: End Sub
695:
696: Sub sw16_Unhit
697: 	Controller.Switch(16) = 0
698: 	BallinKicker = 0
...
783: Sub Sol14_Solenoid(enabled)
784: If Enabled then
785: plungerIM.AutoFire:pSol14.transY = 90:EMPos1	 = 90:PlungerTimer.Enabled = True
786: end if
787: End Sub
788:
789: Const Sol14_Power = 50 ' Kicker Power
790: Const Sol14_time = 0.6 ' Time in seconds for Full Plunge
791:  Set plungerIM = New cvpmImpulseP
792:     With plungerIM
793:         .InitImpulseP Sol14_kick, Sol14_Power, Sol14_time
794:         .Random 0
795:         .switch 51 'sw51
796:         .InitExitSnd SoundFX("fx_KickerRelease",DOFContactors), SoundFX("fx_KickerRelease",DOFContactors)
797:         .CreateEvents "plungerIM"
798:     End With
799:
...
801: Sub Sw18_Hit()Controller.Switch(18)=1:sw18p.TransY = -5
802:      vpmtimer.addtimer 10, "Wall5.collidable = True'"
803:      vpmtimer.addtimer 4000, "Wall5.collidable = False'"
804:      PlaySoundAt "zCB1",ActiveBall
805:      vpmtimer.addtimer 100, "Wall65.collidable = True'"
806:      vpmtimer.addtimer 4000, "Wall65.collidable = False'"
807: End Sub
808:
809: Sub Sw18_UnHit()
810: Controller.Switch(18)=0:sw18p.TransY = 0
811: End Sub
...
814: Sub Kicker1_Hit:PlaySoundAtVol "zLPFKickSet",Kicker1,2:Me.Kick 186,95:PlaySoundAtVol SoundFX("zLPFKick",DOFContactors),Kicker1,3:TKStep = 0:pTopKick.TransY = 50:Me.TimerEnabled = true:End Sub
...
824: Sub TopKick(Enabled)
825: 	If Enabled Then
826:
827: 		Kicker1.Enabled = True
828: 	Else
829: 		Kicker1.Enabled = False
830: 	End If
831: End Sub
...
836: Sub Bumper1_Hit:vpmTimer.PulseSw 54 : RandomSoundBumperBottom Bumper1: End Sub
837: Sub Bumper2_Hit:vpmTimer.PulseSw 53 : RandomSoundBumperMiddle Bumper2: End Sub
838: Sub Bumper3_Hit:vpmTimer.PulseSw 52 : RandomSoundBumperTop Bumper3: End Sub
...
850: Sub sw14_Hit():Controller.Switch(14) = 1:Stopsound "zIntro":BIPL=1:End Sub
851: Sub sw14_UnHit():Controller.Switch(14) = 0:Stopsound "zIntro":BIPL=0:End Sub
852:
853: Sub sw15_Hit:vpmTimer.PulseSw(15):bsRampOn:End Sub
854: Sub sw17_Hit:vpmTimer.PulseSw 17:Stopsound "zIntro":End Sub
...
866:     activeball.velz = activeball.velz*zMultiplier:vpmTimer.PulseSw 19:pSW19.TransY = -3:Target19Step = 1:sw19a.Enabled = 1
...
878: Sub sw20_hit: DTbank1.hit 1: SoundDropTargetDrop sw20:Dh20_21.isdropped = true: LeftDTDown.state = 1 :end sub
879: Sub sw21_hit: DTbank1.hit 2: SoundDropTargetDrop sw21:Dh20_21.isdropped = true: Dh21_22.isdropped = true: MiddleDTDown.state = 1 :end sub
880: Sub sw22_hit: DTbank1.hit 3: SoundDropTargetDrop sw22:Dh21_22.isdropped = true: RightDTDown.state = 1 :end sub
881:
882: Sub Dh20_21_Hit:DTbank1.hit 1:DTbank1.hit 2:SoundDropTargetDrop sw21:Dh20_21.isdropped = true: Dh21_22.isdropped = true :End Sub 'Double Drop
883: Sub Dh21_22_Hit:DTbank1.hit 2:DTbank1.hit 3:SoundDropTargetDrop sw22:Dh20_21.isdropped = true: Dh21_22.isdropped = true :End Sub 'Double Drop
884:
885: Sub ResetDrops(Enabled)
886: 	If Enabled Then
887: 		Dh20_21.isdropped = False:Dh21_22.isdropped = False
888: 		DTbank1.DropSol_On
889: 		LeftDTDown.state = 0
890: 		MiddleDTDown.state = 0
891: 		RightDTDown.state = 0
892: 	End if
893: End Sub
...
904:     activeball.velz = activeball.velz*zMultiplier:vpmTimer.PulseSw 24:pSW24.TransY = -3:Target24Step = 1:sw24a.Enabled = 1
...
915: Sub sw25_Hit:vpmTimer.PulseSw 25:End Sub
916: Sub sw26_Hit:vpmTimer.PulseSw 26:End Sub
917: Sub sw27_Hit:vpmTimer.PulseSw 27:End Sub
918: Sub sw28_Hit:vpmTimer.PulseSw 28:End Sub
919: Sub sw29_Hit:vpmTimer.PulseSw 29:End Sub
920: Sub sw30_Hit:vpmTimer.PulseSw 30:End Sub
...
926: Sub sw31_Hit:vpmTimer.PulseSw 31:End Sub
927: Sub sw32_Hit:vpmTimer.PulseSw 32:End Sub
928: Sub sw33_Hit:vpmTimer.PulseSw 33:End Sub
929: Sub sw34_Hit:vpmTimer.PulseSw 34:End Sub
930: Sub sw35_Hit:vpmTimer.PulseSw 35:End Sub
...
936: Sub sw36_Hit:vpmTimer.PulseSw 36:End Sub
937: Sub sw37_Hit:vpmTimer.PulseSw 37:End Sub
938: Sub sw38_Hit:vpmTimer.PulseSw 38:End Sub
939: Sub sw39_Hit:vpmTimer.PulseSw 39:PlaySoundAt "zCapturedBallSet",ActiveBall:activeball.color = RGB(75,75,75):End Sub
940: Sub sw40_Hit:vpmTimer.PulseSw 40:PlaySoundAt "zCapturedBallSet",ActiveBall:activeball.color = RGB(75,75,75):End Sub
941: Sub sw41_Hit:vpmTimer.PulseSw 41:End Sub
942: Sub sw42_Hit:vpmTimer.PulseSw 42: bsRampOnClear : End Sub
943:
944: Sub sw44_Hit:vpmTimer.PulseSw 44:End Sub
945: Sub sw45_Hit:vpmTimer.PulseSw 45:End Sub
946:  Sub Dh44_45_hit:vpmTimer.PulseSw 44:vpmTimer.PulseSw 45:End Sub 'Double Drop
947:
948: Sub sw46_Hit:vpmTimer.PulseSw 46:End Sub
949: Sub sw47_Hit:vpmTimer.PulseSw 47:End Sub
950: Sub sw48_Hit:vpmTimer.PulseSw 48:End Sub
...
952: Sub sw60_Hit:vpmTimer.PulseSw 60:End Sub
953: Sub sw61_Hit:vpmTimer.PulseSw 61:End Sub
954:  Sub sw62_Hit:vpmTimer.PulseSw 62:End Sub
955:  Sub Dh60_61_hit:vpmTimer.PulseSw 60:vpmTimer.PulseSw 61:End Sub 'Double Drop
956:  Sub Dh61_62_hit:vpmTimer.PulseSw 61:vpmTimer.PulseSw 62:End Sub 'Double Drop
...
960: 	vpmTimer.PulseSw 23
...
1250: 	Lampz.MassAssign(14) =L14
1251: 	Lampz.MassAssign(15) =L15
1252: 	Lampz.MassAssign(16) =L16
1253: 	Lampz.MassAssign(17) =L17
1254: 	Lampz.MassAssign(18) =L18
...
1316: 	Lampz.MassAssign(50) =L50
1317: 	Lampz.MassAssign(51) =L51
1318: 	Lampz.MassAssign(52) =L52
1319: 	Lampz.MassAssign(51) =L52a
...
1331: 	Lampz.MassAssign(109) =Looney0
1332: 	Lampz.MassAssign(109) =Looney1
1333: 	Lampz.MassAssign(109) =Looney2
1334: 	Lampz.MassAssign(109) =Looney3
1335: 	Lampz.MassAssign(109) =Looney4
1336: 	Lampz.MassAssign(109) =Looney5
...
1339: 	Lampz.MassAssign(116) =Tunes0
1340: 	Lampz.MassAssign(116) =Tunes1
1341: 	Lampz.MassAssign(116) =Tunes2
1342: 	Lampz.MassAssign(116) =Tunes3
1343: 	Lampz.MassAssign(116) =tunes4
...
1346: 	Lampz.MassAssign(125) =f125a
1347: 	Lampz.MassAssign(125) =f125c
1348:  	Lampz.MassAssign(126) =f125b
1349: 	Lampz.MassAssign(125) =F125FS
...
1362: 	Lampz.MassAssign(126) =f126b
...
1372: 	Lampz.MassAssign(127) = f127
...
1380: 	Lampz.MassAssign(128) = f128
...
1389: 	Lampz.MassAssign(129) = f129
...
1404: 	Lampz.MassAssign(131) = F131
...
1412: 	Lampz.MassAssign(132) = F132
...
1583: Sub SetGI(aOn)
1584: 	PlayRelay aOn, 13, 110		'aOn, endpoint, lamp number
1585: End Sub
1586:
1587: Sub SetBBGI(enabled)
1588: 	dim BGobj
1589: 	If enabled Then
1590: 		For each BGobj in VRBGGI : BGobj.visible = 0 : Next
...
1609: Sub Flashlooney (aOn)
1610: 	PlayRelay aOn, 17, 109		'aOn, endpoint, lamp number
1611: End Sub
1612:
1613: Sub FlashTunes (aOn)
1614: 	PlayRelay aOn, 19, 116		'aOn, endpoint, lamp number
1615: End Sub
...
1730: 	vpmTimer.PulseSw 55			'Slingshot Rom Switch
1731: 	RandomSoundSlingshotRight Sling1
1732: End Sub
...
1749: 	vpmTimer.PulseSw 56			'Slingshot Rom Switch
1750: 	RandomSoundSlingshotLeft Sling2
1751: End Sub
...
1775: 	vpmTimer.PulseSw 49
1776:     PlaySoundAtVol SoundFX("fx_SlingshotLeft",DOFContactors),SLING3,2
1777:     USling.Visible = 0
...
1798: Sub sw50_Hit:vpmTimer.PulseSw 50:vpmTimer.PulseSw 100:rubber29.visible = 0::rubber29a.visible = 1:sw50.timerenabled = 1:End Sub
```
