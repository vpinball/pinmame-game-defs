# Known-working script — controller bindings

`reviewed: true`; copied by the curator from the pinned corpus file on 2026-12-23
`source: sverrewl/vpxtable_scripts at 0c036bb61b4b4e8c778c37559f6795df8cd1521e, "Comet (Williams 1985) w VR Room v2.3.vbs", 144,367 bytes, SHA-256 dc60101475e01d488f595c893fc471988dd4cf30f7fac13a8b3b96a00022a13c`

The header credits the original table to Bord and version 2 to UnclePaulie. Lines are quoted verbatim with their
line numbers.

## Controller set-up

```vb
166: Const cGameName="comet_l5"
167: Const UseSolenoids=2
168: Const UseLamps=0
184: LoadVPM "01560000", "S11.VBS", 3.26
326:     vpmNudge.TiltSwitch=1
330:    Set bsTrough = New cvpmBallStack
331:        bsTrough.InitSw 0,45,0,0,0,0,0,0
332:        bsTrough.InitKick BallRelease, 90, 8
333:        bsTrough.Balls = 1
334:
335:    Set bsSaucer = New cvpmBallStack
336:        bsSaucer.InitSaucer sw24,24, 190, 8
337:        bsSaucer.KickForceVar = 0.5
338:        bsSaucer.KickAngleVar = 0.5
339:
340:   Set bsCycleSaucer = New cvpmBallStack
341:       bsCycleSaucer.InitSaucer sw25,25, 260, 8
342:       bsCycleSaucer.KickForceVar = 2
343:       bsCycleSaucer.KickAngleVar = 2
344:
```

## Solenoid callbacks

```vb
191: SolCallback(1) = "bsTrough.SolOut"
192: SolCallback(2) = "SolDT29"    'Drop Target
193: SolCallback(3) = "bsSaucer.SolOut"
194: SolCallback(4) = "Setlamp 104," 'Corkscrew Flash
195: SolCallback(5) = "Setlamp 105," 'Cycle Flash
196: SolCallback(6) = "bsCycleSaucer.SolOut"
197: SolCallback(7) = "Sol7"   'BG Left Fireworks
198: SolCallback(8) = "Sol8"   'BG Top Fireworks
199: SolCallback(9) = "Sol9"   'BG Bottom Fireworks
200: SolCallback(10) = "Sol10" 'BG Right Fireworks
201: SolCallback(13) = "Sol13" 'BG General Illumination lights
202: SolCallback(11) = "PFGI"
203: SolCallback(15) = "SolKnocker" 'Knocker
204: SolCallback(23) = "vpmNudge.SolGameOn"
206: SolCallback(sLRFlipper) = "SolRFlipper"
207: SolCallback(sLLFlipper) = "SolLFlipper"
```

`PFGI` (line 255) calls `GiOFF` while its argument is true and `GiON` while false. `Sol7`-`Sol10` show one backglass
flasher each; `Sol13` (line 4016, commented `'inverted lights`) hides the backglass illumination images while on.

## Switch writes

```vb
549:   vpmTimer.PulseSw 48
567:   vpmTimer.PulseSw 47
589: Sub sw33_Hit:vpmTimer.PulseSw 33:End Sub
590: Sub sw34_Hit:vpmTimer.PulseSw 34:End Sub
591: Sub sw35_Hit:vpmTimer.PulseSw 35:End Sub
592: Sub sw36_Hit:vpmTimer.PulseSw 36:End Sub
593: Sub sw37_Hit:vpmTimer.PulseSw 37:End Sub
594: Sub sw38_Hit:vpmTimer.PulseSw 38:End Sub
595: Sub sw39_Hit:vpmTimer.PulseSw 39:End Sub
601: Sub Bumper1_Hit
602:   vpmTimer.PulseSw 40
606: Sub Bumper2_Hit
607:   vpmTimer.PulseSw 41
611: Sub Bumper3_Hit
612:   vpmTimer.PulseSw 42
622: Sub Drain_Hit
623:   bsTrough.addball me
627: Sub sw24_Hit
628:   bsSaucer.AddBall 0
636: Sub sw25_Hit
637:   bsCycleSaucer.AddBall 0
654: Sub sw9_Hit:Controller.Switch(9) = 1:End Sub
657: Sub sw20_Hit:Controller.Switch(20) = 1:End Sub
660: Sub sw21_Hit:Controller.Switch(21) = 1:End Sub
663: Sub sw22_Hit:Controller.Switch(22) = 1:End Sub
666: Sub sw23_Hit:Controller.Switch(23) = 1:End Sub
669: Sub sw26_Hit:Controller.Switch(26) = 1:End Sub
672: Sub sw27_Hit:Controller.Switch(27) = 1:End Sub
675: Sub sw31_Hit:Controller.Switch(31) = 1:End Sub
678: Sub sw32_Hit:Controller.Switch(32) = 1:End Sub
681: Sub sw43_Hit:Controller.Switch(43) = 1:End Sub
684: Sub sw44_Hit:Controller.Switch(44) = 1:End Sub
687: Sub sw46_Hit:Controller.Switch(46) = 1:End Sub
697: Sub sw29_Hit
698:   DTHit 29
769: Sub sw19_Hit
770:   vpmTimer.PulseSw 19
774: Sub sw28_Hit
775:   vpmTimer.PulseSw 28
776:   WireRampOff ' Turn off the Plastic Ramp Sound
783: Sub sw50_Hit
784:   vpmTimer.PulseSw 50
785:   WireRampOn True 'Play Plastic Ramp Sound
```

The standup targets 10-18 are pulsed from `sw10_Hit`-`sw18_Hit` (lines 719-760). Line 785 starts the plastic-ramp sound
at switch 50 and line 776 stops it at 28: this table treats 50 as the ramp's entrance and 28 as its exit.

Uncertainty: `Bumper2` pulses 41 and `Bumper3` pulses 42. In the table `Bumper2` is the lower bumper and `Bumper3` the left
one, so 41 (left) and 42 (lower) are exchanged against the manual's matrix, lists and drawings. The script never writes
30 (lane change), 49 (playfield tilt) or a cabinet flipper switch; the script library handles those buttons.
