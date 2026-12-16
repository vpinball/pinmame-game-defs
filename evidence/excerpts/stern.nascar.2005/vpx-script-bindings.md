# NASCAR — Retained VPX Embedded Script Controller Bindings

Quoted verbatim with 1-based line numbers from the retained primary table `Nascar (Stern 2005) 1.01_PMDsurround 1.02.vpx`
(Zedonius 1.01 / PMDsurround 1.02, derived from JPSalas VP10 1.0; embedded `script.vbs` SHA-256 `e78c4ee663dcfaf65bf4324193f6178097a0b396402a5d394474b5bd7f3aad59`).

## Primary table (`extracted-zedonius-1.01/script.vbs`)

```text
  27: LoadVPM "01560000", "SEGA.VBS", 3.26
  44: Dim bsTrough, bsVLock, bsL, bsT, dtR, bsC, bsTE, cbRight
  51: Const cGameName = "nascar" 'Nascar
  58:         .GameName = cGameName
  59:         If Err Then MsgBox "Can't start Game " & cGameName & vbNewLine & Err.Description:Exit Sub
  61:         .Games(cGameName).Settings.Value("sound") = 1: 'ensure the sound is on
  62:         .Games(cGameName).Settings.Value("rol") = 0
  67:         .HandleMechanics = 0
  76:     vpmNudge.TiltSwitch = 56                                                  'plumb tilt
  81:     Set bsTrough = New cvpmBallStack
  82:     With bsTrough
  83:         .InitSw 0, 14, 13, 12, 11, 0, 0, 0
  91: 		Set bsVLock = New cvpmVLock
  92: 		With bsVLock
  93: 	    .InitVLock Array(sw32, sw27, sw28), Array(k32, k27, k28), Array(32, 27, 28)
  96: 		.CreateEvents "bsVLock"
 102:         .InitSaucer sw29, 29, 180, 25
 109:         .InitSaucer sw23, 23, 90, 20
 116:         .InitDrop Array(sw17, sw18, sw19), Array(17, 18, 19)
 123:         .InitSw 0, 52, 0, 0, 0, 0, 0, 0
 131:         .InitSw 0, 30, 0, 0, 0, 0, 0, 0
 153: 	Controller.Switch(20) = 0
 167:         SetLamp 119, 1
 168:         SetLamp 129, 1
 169:         SetLamp 130, 1
 170:         SetLamp 131, 1
 171:         SetLamp 132, 1
 179:         SetLamp 119, 0
 180:         SetLamp 129, 0
 181:         SetLamp 130, 0
 182:         SetLamp 131, 0
 183:         SetLamp 132, 0
 192: SolCallBack(1) = "SolTrough"
 193: SolCallBack(2) = "vpmSolAutoPlunger AutoPlunger,0,"
 194: SolCallBack(3) = "TruckExit"
 195: SolCallBack(4) = "RotorRotate"      'Truck Motor Drive 'in this table the turn around sign
 196: SolCallBack(5) = "SolGarageDown" 'Garage Release - down animation
 197: SolCallBack(6) = "bsC.SolOut"    ' Garage kicker
 198: SolCallBack(7) = "SolTrackExit"  'Track Exit Popper
 199: SolCallBack(8) = "bsL.SolOut"
 203: SolCallBack(12) = "SolResetDroptargets"
 204: SolCallBack(13) = "SolRightDivert" 'Right Ramp Diverter
 205: SolCallBack(14) = "SolGarageUp"    'Garage Raise - up animation
 208: SolCallBack(19) = "SetLamp 119,"                   'Upper Right Back Panel
 209: SolCallback(20) = "TMag"                           'Upper Accelerator Magnet
 210: SolCallBack(21) = "vpmSolDiverter RDiverter,True," 'Right Track Exit Diverter
 211: SolCallBack(22) = "vpmSolDiverter LDiverter,True," 'Left Track Exit Diverter
 212: SolCallBack(23) = "vpmSolWall OrbitPost, True,"    'Inner Orbit Post
 213: SolCallBack(24) = "vpmSolSound SoundFX(""fx_knocker"",DOFKnocker),"
 214: SolCallback(25) = "LMag"                           'Lower Accelerator Magnet Left
 215: SolCallback(26) = "BMag"                           'Lower Accelerator Magnet Right
 216: SolCallBack(27) = "SolPitRLeft"                    'Pit Lock Release Left
 217: SolCallBack(28) = "SolPitRRight"                   'Pit Lock Release Right
 218: SolCallBack(29) = "FlagRotate"                   'Midway Sign (Hot Dog) In this tabke the lights of the left car
 219: SolCallBack(30) = "SetLamp 130,"                   'Flash Left x3
 220: SolCallBack(31) = "SetLamp 131,"                   'Flash Right x3
 221: SolCallBack(32) = "SetLamp 132,"                   'Flash Test Car x2
 310: 		Controller.Switch(20) = 0
 312: 		Controller.Switch(20) = 1
 318:     If Enabled AND bsTrough.Balls > 0 Then
 319:         bsTrough.ExitSol_On
 320:         vpmTimer.PulseSw 15
 326:     If Enabled AND bst.Balls > 0 Then
 327:         bsT.ExitSol_On
 340:         Controller.Switch(20) = 1
 344:         Controller.Switch(20) = 0
 358:         Controller.Switch(39) = 1
 370:         Controller.Switch(39) = 0
 401:     If Enabled AND bsTE.Balls > 0 Then
 402:         bsTE.ExitSol_On
 403:         bsTrough.AddBall 0
 513:        bsVLock.SolExit True
 520:     bsVLock.SolExit False
 527:         bsVLock.SolExit True
 534:     bsVLock.SolExit False
 549:     vpmTimer.PulseSw 59
 567:     vpmTimer.PulseSw 62
 588: Sub sw49_Hit:vpmTimer.PulseSw 49:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, -0.05, 0.05:End Sub
 589: Sub sw50_Hit:vpmTimer.PulseSw 50:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, 0.05, 0.05:End Sub
 590: Sub sw51_Hit:vpmTimer.PulseSw 51:PlaySound SoundFX("fx_bumper",DOFContactors), 0, 1, 0.03, 0.05:End Sub
 604: Sub sw16_Hit:Controller.Switch(16) = 1:PlaySound "fx_sensor", 0, Vol(ActiveBall), pan(ActiveBall), 0, Pitch(ActiveBall), 0, 0:End Sub
 605: Sub sw16_unHit:Controller.Switch(16) = 0:End Sub
 607: Sub sw21_Hit:Controller.Switch(21) = 1:End Sub
 608: Sub sw21_unHit:Controller.Switch(21) = 0:End Sub
 610: Sub sw24_Hit:vpmTimer.PulseSw 24:PlaySound "fx_gate", 0, 1, 0.05, 0.05:End Sub
 612: Sub sw25_Hit:Controller.Switch(25) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 613: Sub sw25_unHit:Controller.Switch(25) = 0:End Sub
 615: Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 616: Sub sw26_unHit:Controller.Switch(26) = 0:End Sub
 618: Sub sw57_Hit:Controller.Switch(57) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 619: Sub sw57_unHit:Controller.Switch(57) = 0:End Sub
 621: Sub sw58_Hit:Controller.Switch(58) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 622: Sub sw58_unHit:Controller.Switch(58) = 0:End Sub
 624: Sub sw60_Hit:Controller.Switch(60) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 625: Sub sw60_unHit:Controller.Switch(60) = 0:End Sub
 627: Sub sw61_Hit:Controller.Switch(61) = 1:PlaySound "fx_sensor", 0, 1, pan(ActiveBall):End Sub
 628: Sub sw61_unHit:Controller.Switch(61) = 0:End Sub
 631: Sub sw34_Hit:vpmTimer.PulseSw 34:End Sub
 632: Sub sw35_Hit:vpmTimer.PulseSw 35:End Sub
 633: Sub sw37_Hit:vpmTimer.PulseSw 37:End Sub
 634: Sub sw47_Hit:vpmTimer.PulseSw 47:End Sub
 635: Sub sw48_Hit:vpmTimer.PulseSw 48:End Sub
 641: Sub Drain_Hit:Playsound "fx_drain":bsTE.AddBall Me:End Sub
 642: Sub Drain1_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 643: Sub Drain2_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 644: Sub Drain3_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 645: Sub Drain4_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 646: Sub Drain5_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 647: Sub Drain6_Hit:Playsound "fx_hole-enter":Playsound "fx_drainmech":bsTE.AddBall Me:End Sub
 648: Sub sw23_Hit:PlaySound "fx_kicker_enter", 0, 1, -0.05, 0.05:bsT.AddBall 0:End Sub
 649: Sub sw29_Hit:PlaySound "fx_kicker_enter", 0, 1, -0.05, 0.05:bsL.AddBall 0:End Sub
 650: Sub sw52_Hit:PlaySound "fx_hole-enter":bsC.AddBall Me:End Sub
 651: Sub sw52a_Hit:PlaySound "fx_hole-enter":bsC.AddBall Me:End Sub
 652: Sub sw52b_Hit:PlaySound "fx_hole-enter":bsC.AddBall Me:End Sub
 653: Sub sw52c_Hit:PlaySound "fx_hole-enter":bsC.AddBall Me:End Sub
 654: Sub sw52d_Hit:PlaySound "fx_hole-enter":bsC.AddBall Me:End Sub
 662:     vpmTimer.PulseSw 36
 669:     vpmTimer.PulseSw 36
 676:     vpmTimer.PulseSw 38
 690:     vpmTimer.PulseSw 40
 696:     vpmTimer.PulseSw 43
 710:     vpmTimer.PulseSw 44
 724:     vpmTimer.PulseSw 45
 741: Sub sw17_Hit:dtR.Hit 1:dt17.Z = -70:End Sub
 742: Sub sw18_Hit:dtR.Hit 2:dt18.Z = -70:End Sub
 743: Sub sw19_Hit:dtR.Hit 3:dt19.Z = -70:End Sub
 749: Sub sw33_Spin:vpmTimer.PulseSw 33:PlaySound "fx_spinner", 0, 1, -0.05, 0.05:End Sub
 750: Sub sw42_Spin:vpmTimer.PulseSw 42:PlaySound "fx_spinner", 0, 1, 0.05, 0.05:End Sub
 787: SolCallback(sLRFlipper) = "SolRFlipper"
 788: SolCallback(sLLFlipper) = "SolLFlipper"
 920:     NFadeL 1, l1
 921:     NFadeL 2, l2
 922:     NFadeL 3, l3
 923:     NFadeL 4, l4
 924:     NFadeL 5, l5
 925:     NFadeL 6, l6
 926:     NFadeLm 7, l7b
 927:     NFadeL 7, l7
 928:     NFadeLm 8, l8a
 929:     NFadeL 8, l8b
 930:     NFadeL 9, l9
 931:     NFadeL 10, l10
 932:     NFadeL 11, l11
 933:     NFadeL 12, l12
 934:     NFadeL 13, l13
 935:     NFadeL 14, l14
 936:     NFadeLm 15, l15b
 937:     NFadeL 15, l15
 938:     NFadeL 16, l16
 939:     NFadeL 17, l17
 940:     NFadeL 18, l18
 941:     NFadeL 19, l19
 942:     NFadeL 20, l20
 943:     NFadeL 21, l21
 944:     NFadeL 22, l22
 945:     NFadeLm 23, l23b
 946:     NFadeL 23, l23
 947:     NFadeL 24, l24
 948:     NFadeL 25, l25
 949:     NFadeL 26, l26
 950:     NFadeL 27, l27
 951:     NFadeL 28, l28
 952:     NFadeL 29, l29
 953:     NFadeL 30, l30
 954:     NFadeL 31, l31
 955:     NFadeL 32, l32
 956:     NFadeL 33, l33
 957:     NFadeL 34, l34
 958:     NFadeL 35, l35
 959:     NFadeL 36, l36
 960:     NFadeL 37, l37
 961:     NFadeL 38, l38
 962:     NFadeL 39, l39
 963:     NFadeL 40, l40
 964:     NFadeL 41, l41
 965:     NFadeL 42, l42
 966:     NFadeL 43, l43
 967:     NFadeL 44, l44
 968:     NFadeL 45, l45
 969:     NFadeL 46, l46
 970:     NFadeL 47, l47
 971:     NFadeL 48, l48
 972:     NFadeL 49, l49
 973:     NFadeL 50, l50
 974:     NFadeL 51, l51
 975:     NFadeL 52, l52
 976:     NFadeL 53, l53
 977:     NFadeL 54, l54
 978:     NFadeL 55, l55
 979:     NFadeL 56, l56
 980:     NFadeL 57, l57
 981:     NFadeL 58, l58
 982:     NFadeL 59, l59
 983:     NFadeLm 60, l60a
 984:     NFadeL 60, l60b
 985:     NFadeL 61, l61
 986:     NFadeL 62, l62
 987:     NFadeL 63, l63
 988:     NFadeL 64, l64
 989:     NFadeL 65, l65
 990:     NFadeL 66, l66
 991:     NFadeL 67, l67
 992:     NFadeL 68, l68
 993:     NFadeL 69, l69
 994:     NFadeL 70, l70
 995:     NFadeL 71, l71
 996:     NFadeL 72, l72
 997:     NFadeL 73, l73
 998:     NFadeL 74, l74
 999:     NFadeL 75, l75
1000:     NFadeL 76, l76
1001:     NFadeL 77, l77
1002:     NFadeL 78, l78
1004:     NFadeL 80, l80 'Start Button
1005:     NFadeL 130, l60b
1006:     NFadeL 131, l60a
1007:     NFadeL 132, l40
1010:     NFadeL 119, l119
1031:         SetLamp x, 0
1035: Sub SetLamp(nr, value)
1044: Sub NFadeL(nr, object)
1051: Sub NFadeLm(nr, object) ' used for multiple lights
1210:             For each obj in aGILights
1214:             For each obj in aGILights
```

## Notable defects and differences versus ancestral table `NASCAR (Stern 2005).vpx` (JPSalas 1.2.0)

Ancestral table `NASCAR (Stern 2005).vpx` (`script.vbs` SHA-256 `db188c2430d92802c289639e93aafe73ffe3bb06f4201db6243a42b3f00e5ccc`) differs in three authoring-relevant ways:

- **G.I. callback:** JPSalas 1.2.0 binds `Set GICallback = GetRef("GIUpdate")` (line 1027) over `aGILights`; Zedonius 1.01 drops `GICallback` and replaces it with `GIUpdateTimer_Timer` polling `GetBalls` (lines 1204-1219).
- **Flashers 30, 31 and 32:** Zedonius 1.01 maps `NFadeL 130, l60b`, `NFadeL 131, l60a`, and `NFadeL 132, l40` (lines 1005-1007), colliding with matrix lamps `60` (`l60a`/`l60b`) and `40` (`l40`), then drives flasher sprites from `l60b.State`/`l60a.State`/`l40.State` (lines 870-916). JPSalas 1.2.0 binds `119/130/131/132` to separate `f19`/`f30*`/`f31*`/`f32` objects (lines 828-843).
- **Solenoids 4 and 29:** Zedonius 1.01 models the Rotating Car (`SolCallBack(4) = "RotorRotate"`, lines 195, 262-314) and Midway Sign / Hot Dog (`SolCallBack(29) = "FlagRotate"`, lines 218, 230-254) as animated primitives; JPSalas 1.2.0 uses a drop wall `TurnAround` for Q4 and four flasher proxies `f29a-d` for Q29.
- **Lower accelerator magnets 25 and 26:** Both scripts bind `SolCallback(25) = "LMag"` (`LeftMagnet`) and `SolCallback(26) = "BMag"` (`BottomMagnet`) following the manual table, opposite to the `nascar` 4.50 ROM firing order (`26` on `sw35`, `25` on `sw34`).
