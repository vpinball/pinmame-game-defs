# Super Mario Bros. (ninuzzu, Tom Tower): controller bindings

Source: `SMB-TT-NZ_1.3.vbs` in the pinned `sverrewl/vpxtable_scripts` corpus at revision
`0c036bb61b4b4e8c778c37559f6795df8cd1521e`, a 35,288-byte LF file, SHA-256
`20677395d294c001e627d7c2e57d2ff283c64eba60455de4ed748f71b9734bb6`. The retained table embeds the version without its added sound
functions (31,044 bytes, SHA-256 `9ca17dbed4bd8d925d24f502006895c3be6287934d7f155f1b92e570257530c7`), whose controller bindings
are the same with other line numbers. Runs of white space are single spaces here, and the lines of a run are joined with " · ".

The header names the machine as `IPDB No. 2579` and the splash line as `Super Mario Bros. (Gottlieb 1994)`; IPDB has it as
machine 2435 of 1992.

## Controller, trough and drop target

| Line | Text |
| --- | --- |
| 68 | `Const cGameName= "smb3"` |
| 49 | `LoadVPM "01560000", "gts3.VBS", 3.26` |
| 55 | `Const UseSolenoids = 2` |
| 94 | `vpmNudge.TiltSwitch = 151` |
| 99-103 | `Set dtDrop = new cvpmDropTarget` · `With dtDrop` · `.InitDrop Array(sw30), Array(30)` · `.Initsnd SoundFX("droptarget",DOFContactors), SoundFX("resetdrop",DOFContactors)` · `End With` |
| 106-109 | `Slot1.CreateSizedballWithMass Ballsize/2,Ballmass` · `Slot2.CreateSizedballWithMass Ballsize/2,Ballmass` · `Slot3.CreateSizedballWithMass Ballsize/2,Ballmass` · `Controller.Switch(34) = 1` |
| 112 | `sw30.IsDropped=1` |

The pinned script sets `UseSolenoids = 2` where the embedded one has 1. Switch 151 is no address of System 3.

## Keys

| Line | Text |
| --- | --- |
| 130-141 | `Sub Table1_KeyDown(ByVal keycode)` · `If keycode = StartGameKey Then Controller.Switch(4)= 1` · `If keycode = LeftFlipperKey Then Controller.Switch(45) = 1` · `If keycode = RightFlipperKey Then Controller.Switch(47) = 1` · `If keycode = LeftTiltKey Then Nudge 90, 3:PlaySound SoundFX("fx_nudge", 0)` · `If keycode = RightTiltKey Then Nudge 270, 3:PlaySound SoundFX("fx_nudge", 0)` · `If keycode = CenterTiltKey Then Nudge 0, 3:PlaySound SoundFX("fx_nudge", 0)` · `If keycode = PlungerKey Then Controller.Switch(5)=1` · `If vpmKeyDown(keycode) Then Exit Sub` |
| 144-149 | `Sub Table1_KeyUp(ByVal keycode)` · `If keycode = StartGameKey Then Controller.Switch(4) = 0` · `If keycode = LeftFlipperKey Then Controller.Switch(45) = 0` · `If keycode = RightFlipperKey Then Controller.Switch(47) = 0` · `If keycode = PlungerKey Then Controller.Switch(5)=0` · `If vpmKeyUp(keycode) Then Exit Sub` |

## Solenoid callbacks

| Line | Text |
| --- | --- |
| 160 | `' SolCallback(1) = "" '1 - Left Pop Bumper` |
| 161 | `' SolCallback(2) = "" '2 - Top Pop Bumper` |
| 162 | `' SolCallback(3) = "" '3 - Bottom Pop Bumper` |
| 163 | `' SolCallback(4) = "" '4 - Left Slingshot` |
| 164 | `' SolCallback(5) = "" '5 - Right Slingshot` |
| 165 | `SolCallback(6) = "dtDrop.SolDropUp" '6 - Shield Reset` |
| 166 | `SolCallback(7) = "dtDrop.SolDropDown" '7 - Shield Trip` |
| 167 | `SolCallback(8) = "Ballsave" '8 - Kicksave` |
| 168 | `SolCallback(9) = "Shooter" '9 - Shooter` |
| 169 | `SolCallback(10) = "LeftKicker" '10 - Left upkicker` |
| 170 | `SolCallback(11) = "RightKicker" '11 - Right Upkicker` |
| 171 | `SolCallback(12) = "UpperKicker" '12 - Upper upkicker` |
| 172 | `SolCallback(13) = "SetLamp 153," '13 - Mario speaking Flasher` |
| 173 | `SolCallback(14) = "SetLamp 154," '14 - Mario speaking Flasher` |
| 174 | `SolCallback(15) = "SetLamp 155," '15 - castle/princess ??????` |
| 175 | `SolCallback(16) = "SetLamp 156," '16 - luigi and yoshi????????` |
| 176 | `SolCallback(17) = "Setlamp 157," '17 - Left Ramp Flash` |
| 177 | `SolCallback(18) = "SetLamp 158," '18 - Right Ramp Flash` |
| 178 | `SolCallback(19) = "SetLamp 159," '19 - Mario Cave Flash (x2)` |
| 179 | `SolCallback(20) = "SetLamp 160," '20 - Castle Flash (x2)` |
| 180 | `SolCallback(21) = "SetLamp 161," '21 - Bottom Left Flash` |
| 181 | `SolCallback(22) = "SetLamp 162," '22 - Upper Left Flash` |
| 182 | `SolCallback(23) = "SetLamp 163," '23 - Upper Center Flash (x2)` |
| 183 | `SolCallback(24) = "SetLamp 164," '24 - Upper Right Flash (x2)` |
| 184 | `SolCallback(25) = "CastleRotate" '25 - Motor Relay` |
| 185 | `SolCallback(26) = "GIRelay" '26 - LightBox Relay` |
| 186 | `SolCallback(28) = "ReleaseBall" '28 - Ball Release` |
| 187 | `SolCallback(29) = "SolOuthole" '29 - Outhole` |
| 188 | `SolCallback(30) = "SolKnocker" '30 - Knocker` |
| 189 | `SolCallback(31) = "TiltRelay" '31 - Tilt` |
| 190 | `SolCallback(32) = "vpmNudge.SolGameOn" '32 - Game Over Relay` |
| 192 | `SolCallback(sLRFlipper) = "SolRFlipper"` |
| 193 | `SolCallback(sLLFlipper) = "SolLFlipper"` |

The text after an apostrophe is the script's own comment. Outputs 1-5 are commented out.

## Trough, outhole and ball release

| Line | Text |
| --- | --- |
| 199 | `Sub Slot3_Hit():Controller.Switch(34) = 1:UpdateTrough:End Sub` |
| 200 | `Sub Slot3_UnHit():Controller.Switch(34) = 0:UpdateTrough:End Sub` |
| 209-213 | `Sub UpdateTroughTimer_Timer()` · `If Slot1.BallCntOver = 0 Then Slot2.kick 60, 9` · `If Slot2.BallCntOver = 0 Then Slot3.kick 60, 9` · `Me.Enabled = 0` · `End Sub` |
| 221-226 | `Sub Drain_Hit()` · `PlaySoundAtVol "fx_drain", drain ,1` · `UpdateTrough` · `BIP = BIP - 1` · `Controller.Switch(33) = 1` · `End Sub` |
| 228-230 | `Sub Drain_UnHit()` · `Controller.Switch(33) = 0` · `End Sub` |
| 232-238 | `Sub SolOuthole(enabled)` · `If enabled Then` · `Drain.kick 60,20` · `PlaySound SoundFX("",DOFContactors)` · `PlaySoundAtVol "Solenoid", Drain, 1` · `End If` · `End Sub` |
| 240-247 | `Sub ReleaseBall(enabled)` · `If enabled Then` · `PlaySoundAtVol SoundFX("fx_ballrel",DOFContactors), slot1, 1` · `Slot1.kick 60, 9` · `UpdateTrough` · `BIP = BIP + 1` · `End If` · `End Sub` |

## Upkickers, kicksave, shooter and knocker

| Line | Text |
| --- | --- |
| 253-261 | `Sub LeftKicker(enabled)` · `If enabled Then` · `sw16a.kick 0,35,1.56` · `Controller.Switch(16) = 0` · `vpmTimer.AddTimer 500, "sw16.enabled=1'"` · `vpmTimer.AddTimer 600, "Lkick.collidable=0'"` · `PlaysoundAtVol SoundFX("scoopexit",DOFContactors), sw16a, 1` · `End If` · `End Sub` |
| 263-268 | `Sub sw16a_hit()` · `PlaySoundAtVol "fx_kicker_catch", sw16a, 1` · `Controller.Switch(16) = 1` · `sw16.enabled=0` · `Lkick.collidable=1` · `End Sub` |
| 276-284 | `Sub RightKicker(enabled)` · `If enabled Then` · `sw26a.kick 0,52,1.56` · `Controller.Switch(26) = 0` · `vpmTimer.AddTimer 500, "sw26.enabled=1'"` · `vpmTimer.AddTimer 600, "Rkick.collidable=0'"` · `PlaysoundAtVol SoundFX("scoopexit",DOFContactors), sw26a, 1` · `End If` · `End Sub` |
| 286-308 | `sub sw26a_hit` · `StopSound "fx_subway"` · `PlaySoundAtVol "fx_kicker_catch", sw26a, 1` · `Controller.Switch(26) = 1` · `sw26.enabled= 0` · `Rkick.collidable=1` · `End sub` · `Sub sw26_hit: PlaySoundAtVol "kicker_enter",sw26,1: End Sub` · `Sub sw27_hit: vpmTimer.PulseSw 27:PlaySoundAtVol "kicker_enter",sw27,1: End Sub` · `Sub TrSubway_hit: PlaySoundAtVol "fx_subway",ActiveBall,1 : End sub` · `Sub UpperKicker(enabled)` · `If enabled Then` · `sw36.kick 0,35,1.56` · `Controller.Switch(36) = 0` · `PlaysoundAtVol SoundFX("vuk_exit",DOFContactors), sw36,1` · `End If` · `End Sub` |
| 295 | `Sub sw27_hit: vpmTimer.PulseSw 27:PlaySoundAtVol "kicker_enter",sw27,1: End Sub` |
| 296 | `Sub TrSubway_hit: PlaySoundAtVol "fx_subway",ActiveBall,1 : End sub` |
| 302-308 | `Sub UpperKicker(enabled)` · `If enabled Then` · `sw36.kick 0,35,1.56` · `Controller.Switch(36) = 0` · `PlaysoundAtVol SoundFX("vuk_exit",DOFContactors), sw36,1` · `End If` · `End Sub` |
| 310 | `Sub sw36_hit: PlaySoundAtVol "vuk_enter",sw36,1 : Controller.Switch(36) = 1 : End sub` |
| 316 | `Sub BallSave(enabled) : If enabled Then PlaySound SoundFX(SSolenoidOn,DOFContactors) :BallSaver.enabled = True:Else BallSaver.enabled = False:End If: End Sub` |
| 317 | `Sub BallSaver_Hit() : PlaySound SoundFX(SSolenoidOn,DOFContactors) : BallSaver.kick 0,35+(rnd*20) : BallSaver.enabled = False : End Sub` |
| 323-328 | `Sub Shooter(Enabled)` · `If Enabled Then` · `Plunger.Fire` · `PlaySoundAtVol SoundFX("fx_plunger2",DOFContactors), plunger, 1` · `End If` · `End Sub` |
| 334-338 | `Sub SolKnocker(enabled)` · `If enabled Then` · `PlaySound SoundFX("knocker",DOFKnocker)` · `End If` · `End Sub` |

## Flippers

| Line | Text |
| --- | --- |
| 349-362 | `Sub SolLFlipper(Enabled)` · `If Enabled Then` · `PlaySoundAtVol SoundFX("fx_flipper1",DOFContactors), LeftFlipper, VolFlip` · `LeftFlipper.RotateToEnd` · `Flipper1.RotateToEnd` · `Else` · `PlaySoundAtVol SoundFX("fx_flipperdown",DOFContactors), LeftFlipper, VolFlip` · `LeftFlipper.RotateToStart` · `Flipper1.RotateToStart` · `LeftFlipper.TimerEnabled = 1` · `LeftFlipper.TimerInterval = 16` · `LeftFlipper.return = returnspeed * 0.5` · `End If` · `End Sub` |
| 364-375 | `Sub SolRFlipper(Enabled)` · `If Enabled Then` · `PlaySoundAtVol SoundFX("fx_flipper2",DOFContactors), RightFlipper, VolFlip` · `RightFlipper.RotateToEnd` · `Else` · `PlaySoundAtVol SoundFX("fx_flipperdown",DOFContactors), RightFlipper, VolFlip` · `RightFlipper.RotateToStart` · `RightFlipper.TimerEnabled = 1` · `RightFlipper.TimerInterval = 16` · `RightFlipper.return = returnspeed * 0.5` · `End If` · `End Sub` |

## Bumpers, slingshots, targets and rollovers

| Line | Text |
| --- | --- |
| 407 | `Sub Bumper1_Hit:PlaySoundAtVol SoundFX("fx_bumper1",DOFContactors),Bumper1,VolBump:Me.TimerEnabled = 1:vpmTimer.PulseSw 10:Me.TimerInterval = 20:End Sub` |
| 408 | `Sub Bumper2_Hit:PlaySoundAtVol SoundFX("fx_bumper2",DOFContactors),Bumper2,VolBump:Me.TimerEnabled = 1:vpmTimer.PulseSw 12:Me.TimerInterval = 20:End Sub` |
| 409 | `Sub Bumper3_Hit:PlaySoundAtVol SoundFX("fx_bumper3",DOFContactors),Bumper3,VolBump:Me.TimerEnabled = 1:vpmTimer.PulseSw 11:Me.TimerInterval = 20:End Sub` |
| 449 | `vpmTimer.PulseSw 13` |
| 467 | `vpmTimer.PulseSw 14` |
| 488 | `Sub sw20_Hit:vpmTimer.PulseSw 20:End Sub` |
| 489 | `Sub sw21_Hit:vpmTimer.PulseSw 21:End Sub` |
| 490 | `Sub sw21a_Hit:vpmTimer.PulseSw 21:End Sub` |
| 491 | `Sub sw22_Hit:vpmTimer.PulseSw 22:End Sub` |
| 492 | `Sub sw23_Hit:vpmTimer.PulseSw 23:End Sub` |
| 493 | `Sub sw24_Hit:vpmTimer.PulseSw 24:End Sub` |
| 494 | `Sub sw30_hit:DTdrop.Hit 1:End Sub` |
| 497 | `Sub sw17_Hit:Controller.Switch(17) = 1:End Sub` |
| 498 | `Sub sw17_UnHit:Controller.Switch(17) = 0:End Sub` |
| 502 | `Sub sw32_Hit:Controller.Switch(32) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 503 | `Sub sw32_UnHit:Controller.Switch(32) = 0:End Sub` |
| 504 | `Sub sw40_Hit:Controller.Switch(40) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 505 | `Sub sw40_UnHit:Controller.Switch(40) = 0:End Sub` |
| 506 | `Sub sw41_Hit:Controller.Switch(41) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 507 | `Sub sw41_UnHit:Controller.Switch(41) = 0:End Sub` |
| 508 | `Sub sw42_Hit:Controller.Switch(42) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 509 | `Sub sw42_UnHit:Controller.Switch(42) = 0:End Sub` |
| 510 | `Sub sw43_Hit:Controller.Switch(43) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 511 | `Sub sw43_UnHit:Controller.Switch(43) = 0:End Sub` |
| 512 | `Sub sw44_Hit:Controller.Switch(44) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 513 | `Sub sw44_UnHit:Controller.Switch(44) = 0:End Sub` |
| 514 | `Sub sw46_Hit:Controller.Switch(46) = 1:PlaySoundAtVol "rollover",ActiveBall, 1:End Sub` |
| 515 | `Sub sw46_UnHit:Controller.Switch(46) = 0:End Sub` |

## Castle and G.I.

| Line | Text |
| --- | --- |
| 524-532 | `Sub CastleRotate(enabled)` · `If Enabled Then` · `CastleTimer.Enabled = 1` · `stepAngle=15` · `stopRotation=0` · `Else` · `stopRotation=1` · `End If` · `End Sub` |
| 534-548 | `Sub CastleTimer_Timer()` · `discAngle = discAngle + stepAngle` · `If discAngle >= 360 Then` · `discAngle = discAngle - 360` · `End If` · `Prim_Castle.RotZ = 360 - discAngle` · `If stopRotation Then` · `stepAngle = stepAngle - 0.1` · `If stepAngle <= 0 Then` · `CastleTimer.Enabled = 0` · `End If` · `End If` · `Prim_CastleDecal.RotZ = Prim_Castle.RotZ` · `Prim_CastleBolts.RotZ = -Prim_Castle.RotZ` · `End Sub` |
| 856-868 | `Sub GIRelay(enabled)` · `If Enabled Then` · `for each xx in GI:xx.State=0:Next` · `for each xx in GIbulbs:xx.intensityscale=0:Next` · `Table1.ColorGradeImage = "ColorGrade_1"` · `Playsound "fx_relay_off"` · `Else` · `for each xx in GI:xx.State=1:Next` · `for each xx in GIbulbs:xx.intensityscale=1:Next` · `Table1.ColorGradeImage = "ColorGrade_8"` · `Playsound "fx_relay_on"` · `End If` · `End Sub` |
| 870-882 | `Sub TiltRelay(enabled)` · `If Enabled Then` · `for each xx in GI:xx.State=0:Next` · `for each xx in GIbulbs:xx.intensityscale=0:Next` · `Table1.ColorGradeImage = "ColorGrade_1"` · `Playsound "fx_relay_off"` · `Else` · `for each xx in GI:xx.State=1:Next` · `for each xx in GIbulbs:xx.intensityscale=1:Next` · `Table1.ColorGradeImage = "ColorGrade_8"` · `Playsound "fx_relay_on"` · `End If` · `End Sub` |

Both relays switch the same collections, `GI` (light1-light18) and `GIbulbs` (Flasher1-Flasher10 and l81a-l81a5).

## UpdateLamps

Lamp addresses 153-164 are the script's own, set by the callbacks of outputs 13-24.

| Address | Lines | Objects |
| --- | --- | --- |
| 0 | 614 | `l0` |
| 1 | 615 | `l1` |
| 2 | 616 | `l2` |
| 3 | 617 | `l3` |
| 4 | 618 | `l4` |
| 5 | 619 | `l5` |
| 6 | 620 | `l6` |
| 7 | 621 | `l7` |
| 10 | 623 | `l10` |
| 11 | 624 | `l11` |
| 12 | 625 | `l12` |
| 13 | 626 | `l13` |
| 14 | 627 | `l14` |
| 15 | 628 | `l15` |
| 16 | 629 | `l16` |
| 17 | 630 | `l17` |
| 20 | 632 | `l20` |
| 21 | 633 | `l21` |
| 22 | 634 | `l22` |
| 23 | 635 | `l23` |
| 24 | 636 | `l24` |
| 25 | 637 | `l25` |
| 26 | 638 | `l26` |
| 27 | 639 | `l27` |
| 30 | 641 | `l30` |
| 31 | 642 | `l31` |
| 32 | 643 | `l32` |
| 33 | 644 | `l33` |
| 34 | 645 | `l34` |
| 35 | 646 | `l35` |
| 36 | 647 | `l36` |
| 37 | 648 | `l37` |
| 40 | 650 | `l40` |
| 41 | 651 | `l41` |
| 42 | 652 | `l42` |
| 43 | 653 | `l43` |
| 44 | 654 | `l44` |
| 45 | 655-657 | `l45`, `l45a`, `l45b` |
| 46 | 658-660 | `l46`, `l46a`, `l46b` |
| 47 | 661-663 | `l47`, `l47a`, `l47b` |
| 50 | 665 | `l50` |
| 51 | 666 | `l51` |
| 52 | 667 | `l52` |
| 53 | 668 | `l53` |
| 54 | 669 | `l54` |
| 55 | 670 | `l55` |
| 56 | 671 | `l56` |
| 57 | 672 | `l57` |
| 60 | 674 | `l60` |
| 61 | 675 | `l61` |
| 62 | 676 | `l62` |
| 63 | 677 | `l63` |
| 64 | 678 | `l64` |
| 65 | 679 | `l65` |
| 66 | 680 | `l66` |
| 67 | 681 | `l67` |
| 70 | 683 | `l70` |
| 71 | 684 | `l71` |
| 72 | 685 | `l72` |
| 73 | 686 | `l73` |
| 74 | 687 | `l74` |
| 75 | 688 | `l75` |
| 76 | 689 | `l76` |
| 77 | 690 | `l77` |
| 81 | 692 | `l81` |
| 82 | 693 | `l82` |
| 83 | 694 | `l83` |
| 84 | 695 | `l84` |
| 85 | 696 | `l85` |
| 86 | 697 | `l86` |
| 87 | 698 | `l87` |
| 90 | 700 | `l90` |
| 91 | 701 | `l91` |
| 92 | 702 | `l92` |
| 93 | 703 | `l93` |
| 94 | 704 | `l94` |
| 95 | 705 | `l95` |
| 96 | 706 | `l96` |
| 97 | 707 | `l97` |
| 153 | 710-711 | `f13`, `f13a` |
| 154 | 712 | `f14` |
| 155 | 714-715 | `f15`, `f15a` |
| 156 | 717-720 | `f16`, `f16a`, `f16b`, `f16c` |
| 157 | 722-725 | `f17`, `f17a`, `f17b`, `f17c` |
| 158 | 727-730 | `f18`, `f18a`, `f18b`, `f18c` |
| 159 | 732 | `f19` |
| 160 | 734-738 | `f20`, `f20a`, `f20b`, `f20c`, `f20d` |
| 161 | 740 | `f21` |
| 162 | 742-745 | `f22`, `f22a`, `f22b`, `f22c` |
| 163 | 747-754 | `f23`, `f23a`, `f23b`, `f23e`, `f23f`, `f23c`, `f23d`, `f23g` |
| 164 | 756-762 | `f24`, `f24a`, `f24b`, `f24e`, `f24c`, `f24d`, `f24f` |

The script binds nothing to lamps 80 and 102-117.
