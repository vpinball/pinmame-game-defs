# Retained table script — object bindings used for placement

`reviewed: true`; copied by the curator from the retained table's extracted script on 2026-12-23
`source: external:pinmame-vpx-sources/williams/comet-1985/archive2020/extracted/script.vbs, 81,331 bytes, SHA-256 a198bcbdf3e1e5b91c491eb9ffb7b85d51fca014cbeab315148a3122e3b4af13`

## Set-up and solenoids

```vb
735: Const cGameName="comet_l5",UseSolenoids=2,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
737: LoadVPM "01560000", "S11.VBS", 3.26
754: SolCallback(1) = "bsTrough.SolOut"
755: SolCallback(2) = "dtDTBank.SolDropUp"
756: SolCallback(3) = "bsSaucer.SolOut"
757: SolCallback(4) = "Setlamp 104,"    'Corkscrew Flash
758: SolCallback(5) = "Setlamp 105,"    'Cycle Flash
759: SolCallback(6) = "bsCycleSaucer.SolOut"
760: 'SolCallback(7) = ""    'Player3 Flasher
761: 'SolCallback(8) = ""    'Player1 Flasher
762: 'SolCallback(9) = ""    'Player4 Flasher
763: 'SolCallback(10) = ""    'Player2 Flasher
764: SolCallback(11) = "PFGI"
765: SolCallback(15) =  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
766: SolCallback(23) = "vpmNudge.SolGameOn"
767:
768: SolCallback(sLRFlipper) = "SolRFlipper"
769: SolCallback(sLLFlipper) = "SolLFlipper"
889:        bsTrough.InitSw 0,45,0,0,0,0,0,0
890:        bsTrough.InitKick BallRelease, 90, 8
894:    Set bsSaucer = New cvpmBallStack
895:        bsSaucer.InitSaucer sw24,24, 175, 8
900:   Set bsCycleSaucer = New cvpmBallStack
901:       bsCycleSaucer.InitSaucer sw25,25, 260, 8
906:   Set dtDTBank = new cvpmdroptarget
907:       dtDTBank.InitDrop sw29,29
```

## Switches

```vb
1291: Sub Drain_Hit:bsTrough.addball me : playsound"drain" : End Sub
1292: Sub sw24_Hit:bsSaucer.AddBall 0 : playsound "popper_ball": End Sub
1293: Sub sw25_Hit:bsCycleSaucer.AddBall 0 : playsound "popper_ball": End Sub
1296: Sub sw9_Hit:Controller.Switch(9) = 1:PlaySound"rollover":End Sub
1300: Sub sw10_Hit:vpmTimer.PulseSw 10:playsound"target":End Sub
1301: Sub sw11_Hit:vpmTimer.PulseSw 11:playsound"target":End Sub
1302: Sub sw12_Hit:vpmTimer.PulseSw 12:playsound"target":End Sub
1303: Sub sw13_Hit:vpmTimer.PulseSw 13:playsound"target":End Sub
1304: Sub sw14_Hit:vpmTimer.PulseSw 14:playsound"target":End Sub
1305: Sub sw15_Hit:vpmTimer.PulseSw 15:playsound"target":End Sub
1306: Sub sw16_Hit:vpmTimer.PulseSw 16:playsound"target":End Sub
1307: Sub sw17_Hit:vpmTimer.PulseSw 17:playsound"target":End Sub
1308: Sub sw18_Hit:vpmTimer.PulseSw 18:playsound"target":End Sub
1311: Sub sw19_Hit:vpmTimer.PulseSw 19:End Sub
1312: Sub sw28_Hit:vpmTimer.PulseSw 28:End Sub
1313: Sub sw50_Hit:vpmTimer.PulseSw 50:End Sub
1316: Sub Sw29_Dropped:dtDTBank.Hit 1 :playsound"plastichit":End Sub
1319: Sub sw33_Hit:vpmTimer.PulseSw 33 : playsound"flip_hit_3" : End Sub
1320: Sub sw34_Hit:vpmTimer.PulseSw 34 : playsound"flip_hit_3" : End Sub
1321: Sub sw35_Hit:vpmTimer.PulseSw 35 : playsound"flip_hit_3" : End Sub
1322: Sub sw36_Hit:vpmTimer.PulseSw 36 : playsound"flip_hit_3" : End Sub
1323: Sub sw37_Hit:vpmTimer.PulseSw 37 : playsound"flip_hit_3" : End Sub
1324: Sub sw38_Hit:vpmTimer.PulseSw 38 : playsound"flip_hit_3" : End Sub
1325: Sub sw39_Hit:vpmTimer.PulseSw 39 : playsound"flip_hit_3" : End Sub
1328: Sub sw20_Hit:Controller.Switch(20) = 1:PlaySound"rollover":End Sub
1330: Sub sw21_Hit:Controller.Switch(21) = 1:PlaySound"rollover":End Sub
1332: Sub sw22_Hit:Controller.Switch(22) = 1:PlaySound"rollover":End Sub
1334: Sub sw23_Hit:Controller.Switch(23) = 1:PlaySound"rollover":End Sub
1336: Sub sw26_Hit:Controller.Switch(26) = 1:PlaySound"rollover":End Sub
1338: Sub sw27_Hit:Controller.Switch(27) = 1:PlaySound "rollover":End Sub
1340: Sub sw31_Hit:Controller.Switch(31) = 1:PlaySound"rollover":End Sub
1342: Sub sw32_Hit:Controller.Switch(32) = 1:PlaySound"rollover":End Sub
1344: Sub sw43_Hit:Controller.Switch(43) = 1:PlaySound"rollover":End Sub
1346: Sub sw44_Hit:Controller.Switch(44) = 1:PlaySound"rollover":End Sub
1348: Sub sw46_Hit:Controller.Switch(46) = 1:PlaySound"rollover":End Sub
1352: Sub Bumper1_Hit : vpmTimer.PulseSw(40) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
1353: Sub Bumper2_Hit : vpmTimer.PulseSw(41) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
1354: Sub Bumper3_Hit : vpmTimer.PulseSw(42) : playsound SoundFX("fx_bumper1",DOFContactors): End Sub
1864: Sub RightSlingShot_Slingshot
1865:     vpmTimer.PulseSw 48
1882: Sub LeftSlingShot_Slingshot
1883:     vpmTimer.PulseSw 47
```

## Lamps and flashers

```vb
1553:        NFadeLm 56, l56a
1554:     NFadeLm 56, l56z
1555:     NFadeLm 57, l57
1556:
1557:        NFadeLm 60, l60
1558:        NFadeLm 60, l60a
1575:     Flashm 104, f104
1576:     NFadeLm 104, f104c
1577:     NFadeLm 104, f104d
1578:     Nfadelm 104, i104dummy
1580:      Flashm 105, f105
1581:      Flashm 105, f105a
1582:     NFadeLm 105, f105c
1583:     NFadeLm 105, f105d
1584:     Nfadelm 105, i105dummy
```

Every lamp 9-56 and 60-64 is bound the same way as 56: `lN` is the drawn insert, `lNa` and `lNz` are bulb lights under it.
Lamp 57 has only `l57`, a light parked off the playfield at x 1179.3 that switches the sign's texture. Lamps 1-8, 58 and
59 are not bound.
