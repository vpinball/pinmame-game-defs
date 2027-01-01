# The table's script

Source: `script.vbs` embedded in "Tee_d Off (Gottlieb 1993).vpx" by rothbauerw and Dark, release of 8 January 2017, with rothbauerw/jpsalas credited for the script; SHA-256 `e95bd98e9b8d67ebbda6350f5405f268a229f6e900227a420c7342d49356bcd0`, 2463 lines. Line numbers are the file's. Repeated spaces and trailing remarks are dropped.

| Lines | Text |
| --- | --- |
| 764 | `LoadVPM "01560000", "GTS3.VBS", 3.26` |
| 770-771 | `Const UseSolenoids = 1 ' default =1, use fast flips = 2` · `Const UseLamps = 1` |
| 785 | `Const cGameName = "teedoff3"` |
| 828-831 | *nudge; 151 is no address of this board* `vpmNudge.TiltSwitch = 151` · `vpmNudge.Sensitivity = 5` · `vpmNudge.TiltObj = Array(Bumper1, LeftSlingShot, RightSlingShot, TopSlingShot)` |
| 834-839 | *balls and switches at the start* `Slot1.CreateSizedballWithMass Ballsize/2,Ballmass` · `Slot2.CreateSizedballWithMass Ballsize/2,Ballmass` · `Slot3.CreateSizedballWithMass Ballsize/2,Ballmass` · `Drain.CreateSizedballWithMass Ballsize/2,Ballmass` · `Controller.Switch(14) = 1` · `Controller.Switch(24) = 1` |
| 842-846 | *drop target bank* `Set dtDrop = new cvpmDropTarget` · `With dtDrop` · `.InitDrop Array(dt1, dt4, dt2, dt3), Array(7,17,27,37)` · `.Initsnd SoundFX("droptarget",DOFContactors), SoundFX("resetdrop",DOFContactors)` · `End With` |
| 848-852 | `Set ttGopherWheel = New cvpmTurntable` · `ttGopherWheel.InitTurntable ttGopherWheelTrig, 20` · `ttGopherWheel.spinup=100` · `ttGopherWheel.spindown=100` · `ttGopherWheel.CreateEvents "ttGopherWheel"` |
| 1171-1172 | *flipper keys down* `If KeyCode = LeftFlipperKey then FastFlips.FlipL True : FastFlips.FlipUL True: Controller.Switch(81) = 1` · `If KeyCode = RightFlipperKey then FastFlips.FlipR True : FastFlips.FlipUR True: Controller.Switch(82) = 1` |
| 1177 | `If keycode = StartGameKey Then Controller.Switch(4)= 1` |
| 1182-1185 | *library keys, tournament and door* `If vpmKeyDown(keycode) Then Exit Sub` · `if keycode=30 then controller.switch(5)=Not Controller.Switch(5) 'tournament switch "A"` · `if keycode=31 then controller.switch(6)=Not Controller.Switch(6) 'door switch "S"` |
| 1200-1201 | *flipper keys up* `If KeyCode = LeftFlipperKey then FastFlips.FlipL False : FastFlips.FlipUL False: Controller.Switch(81) = 0` · `If KeyCode = RightFlipperKey then FastFlips.FlipR False : FastFlips.FlipUR False: Controller.Switch(82) = 0` |
| 1206 | `If keycode = StartGameKey Then Controller.Switch(4) = 0` |
| 1245-1272 | *solenoid callbacks; 1 to 4, 20 to 24 and 27 have none* `SolCallback(5) = "MHGKicker"` · `SolCallback(6) = "PlungerGate"` · `SolCallback(7) = "dtDrop.SolDropUp"` · `SolCallback(8) = "TopUpKicker"` · `SolCallback(9) = "CenterUpKicker"` · `SolCallback(10) = "RightUpKicker"` · `SolCallback(11) = "Flasher11"` · `SolCallback(12) = "Flasher12"` · `SolCallback(13) = "Flasher13"` · `SolCallback(14) = "Flasher14"` · `SolCallback(15) = "Flasher15"` · `SolCallback(16) = "Flasher16"` · `SolCallback(17) = "Flasher17"` · `SolCallback(18) = "Flasher18"` · `SolCallback(19) = "Flasher19"` · `SolCallback(25) = "EngageRoulette"` · `SolCallback(26) = "GIRelay"` · `SolCallback(28) = "ReleaseBall"` · `SolCallback(29) = "SolOuthole"` · `SolCallback(30) = "vpmSolSound ""knocker"","` · `SolCallback(31) = "TiltRelay"` · `SolCallback(32) = "GameOn"` |
| 1275-1279 | `Sub GameOn(enabled)` · `vpmNudge.SolGameOn(enabled)` · `FastFlips.TiltSol(enabled)` · `End Sub` |
| 1288-1289 | *trough* `Sub Slot3_Hit():Controller.Switch(14) = 1:UpdateTrough:End Sub` · `Sub Slot3_UnHit():Controller.Switch(14) = 0:UpdateTrough:End Sub` |
| 1310-1326 | *outhole* `Sub Drain_Hit()` · `PlaySound "fx_drain", 0 , 0.25 * volumedial` · `UpdateTrough` · `BIP = BIP - 1` · `Controller.Switch(24) = 1` · `End Sub` · `Sub Drain_UnHit()` · `Controller.Switch(24) = 0` · `End Sub` · `Sub SolOuthole(enabled)` · `If enabled Then` · `Drain.kick 60,20` · `PlaySound SoundFX(SSolenoidOn,DOFContactors), 0, 2*VolumeDial` · `End If` · `End Sub` |
| 1328-1336 | *ball release* `Sub ReleaseBall(enabled)` · `If enabled Then` · `PlaySound SoundFX("fx_ballrel",DOFContactors), 0, 0.25 * volumedial` · `Slot1.kick 60, 9` · `UpdateTrough` · `BIP = BIP + 1` · `End If` · `End Sub` |
| 1341-1354 | *bottom upkicker* `Sub RightUpKicker(enabled)` · `If enabled Then` · `RUKa.kick 0,50,1.56` · `Controller.Switch(36) = 0` · `Playsound SoundFX("scoopexit",DOFContactors), 0, 2*VolumeDial` · `arm4.isdropped=0` · `vpmTimer.AddTimer 100, "arm4.isdropped=1'"` · `End If` · `End Sub` · `sub RUKa_hit` · `PlaySound "kicker_enter_center", 0, 2*VolumeDial` · `Controller.Switch(36) = 1` · `End sub` |
| 1361-1374 | *top hole* `Sub MHGKicker(enabled)` · `If enabled Then` · `MHG.kickZ 145,25,0,5` · `Controller.Switch(23) = 0` · `Playsound SoundFX("solenoid",DOFContactors), 0, 2*VolumeDial` · `twkicker1.Z = 78` · `vpmTimer.AddTimer 100, "twkicker1.Z = 58'"` · `End If` · `End Sub` · `Sub MHG_hit()` · `PlaySound "metalhit2", 0, 2*VolumeDial` · `Controller.Switch(23) = 1` · `End sub` |
| 1381-1394 | *center upkicker* `Sub CenterUpKicker(enabled)` · `If enabled Then` · `CUK.kick 0,35,1.56` · `Controller.Switch(26) = 0` · `Playsound SoundFX("solenoid",DOFContactors), 0, 2*VolumeDial` · `arm5.isdropped=0` · `vpmTimer.AddTimer 100, "arm5.isdropped=1'"` · `End If` · `End Sub` · `Sub CUK_hit()` · `PlaySound "kicker_enter_center", 0, 2*VolumeDial` · `Controller.Switch(26) = 1` · `End sub` |
| 1400-1413 | *top upkicker* `Sub TopUpKicker(enabled)` · `If enabled Then` · `TUKa.kick 0,65,1.56` · `Controller.Switch(16) = 0` · `Playsound SoundFX("vuk_exit",DOFContactors), 0, 2*VolumeDial` · `arm3.isdropped=0` · `vpmTimer.AddTimer 100, "arm3.isdropped=1'"` · `End If` · `End Sub` · `sub TUKa_hit` · `PlaySound "kicker_enter_center", 0, 2*VolumeDial` · `Controller.Switch(16) = 1` · `End sub` |
| 1420-1438 | *plunger gate* `Sub PlungerGate(enabled)` · `If enabled Then` · `BallLockPrim.Z = 26` · `BallLockWall.collidable = 0` · `Rubber13.collidable = 0` · `Playsound SoundFX("solenoid",DOFContactors), 0, 0.25*VolumeDial` · `Else` · `vpmTimer.AddTimer 175, "RaiseGate'"` · `End If` · `End Sub` · `Sub RaiseGate()` · `BallLockPrim.Z = 70` · `BallLockWall.collidable = 1` · `Rubber13.collidable = 1` · `Playsound SoundFX("solenoid",DOFContactors), 0, 0.25*VolumeDial` · `End Sub` |

The header, lines 1 to 5, reads "VPX by rothbauerw", "Script by rothbauerw/jpsalas (VP9)" and "Primitives by Dark".

## Bumper and kicking rubbers

| Line | Text |
| --- | --- |
| 1549 | `vpmTimer.PulseSw 10` |
| 1561 | `vpmTimer.PulseSw 11` |
| 1579 | `vpmTimer.PulseSw 12` |
| 1597 | `vpmTimer.PulseSw 13` |

## Targets, optos and rollovers, lines 1665 to 1725

| Line | Text |
| --- | --- |
| 1665 | `Sub dt1_dropped():DTdrop.Hit 1:End Sub` |
| 1666 | `Sub dt2_dropped():DTdrop.Hit 3:End Sub` |
| 1667 | `Sub dt3_dropped():DTdrop.Hit 4:End Sub` |
| 1668 | `Sub dt4_dropped():DTdrop.Hit 2:End Sub` |
| 1671 | `Sub sw91_Hit:vpmTimer.PulseSw 91:End Sub` |
| 1672 | `Sub sw101_Hit:vpmTimer.PulseSw 101:End Sub` |
| 1673 | `Sub sw111_Hit:vpmTimer.PulseSw 111:End Sub` |
| 1675 | `Sub sw92_Hit:vpmTimer.PulseSw 92:End Sub` |
| 1676 | `Sub sw102_Hit:vpmTimer.PulseSw 102:End Sub` |
| 1677 | `Sub sw112_Hit:vpmTimer.PulseSw 112:End Sub` |
| 1679 | `Sub sw83_Hit:vpmTimer.PulseSw 83:End Sub` |
| 1680 | `Sub sw93_Hit:vpmTimer.PulseSw 93:End Sub` |
| 1681 | `Sub sw103_Hit:vpmTimer.PulseSw 103:End Sub` |
| 1683 | `Sub sw21_Hit:vpmTimer.PulseSw 21:End Sub` |
| 1684 | `Sub sw22_Hit:vpmTimer.PulseSw 22:End Sub` |
| 1686 | `Sub sw31_Hit:vpmTimer.PulseSw 31:End Sub` |
| 1687 | `Sub sw32_Hit:vpmTimer.PulseSw 32:End Sub` |
| 1690 | `Sub sw80_Hit:Controller.Switch(80) = 1:End Sub` |
| 1691 | `Sub sw80_UnHit:Controller.Switch(80) = 0:End Sub` |
| 1693 | `Sub sw90_Hit:Controller.Switch(90) = 1:End Sub` |
| 1694 | `Sub sw90_UnHit:Controller.Switch(90) = 0:End Sub` |
| 1699 | `Sub sw33_Hit:Controller.Switch(33) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1700 | `Sub sw33_UnHit` |
| 1714 | `Sub sw34_Hit:Controller.Switch(34) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1715 | `Sub sw34_UnHit:Controller.Switch(34) = 0:End Sub` |
| 1716 | `Sub sw84_Hit:Controller.Switch(84) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1717 | `Sub sw84_UnHit:Controller.Switch(84) = 0:End Sub` |
| 1718 | `Sub sw94_Hit:Controller.Switch(94) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1719 | `Sub sw94_UnHit:Controller.Switch(94) = 0:End Sub` |
| 1720 | `Sub sw104_Hit:Controller.Switch(104) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1721 | `Sub sw104_UnHit:Controller.Switch(104) = 0:End Sub` |
| 1722 | `Sub sw113_Hit:Controller.Switch(113) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1723 | `Sub sw113_UnHit:Controller.Switch(113) = 0:End Sub` |
| 1724 | `Sub sw114_Hit:Controller.Switch(114) = 1:PlaySound "sensor",0,2*VolumeDial:End Sub` |
| 1725 | `Sub sw114_UnHit:Controller.Switch(114) = 0:End Sub` |

The center rollover's `sw33_UnHit` opens 33 only when no ball is left on the rollover.

## Lamps

- 1733: `Set Lights(0) = l0`
- 1736: `Set Lights(2) = l2`
- 1737: `Set Lights(3) = l3`
- 1738: `Set Lights(4) = l4`
- 1739: `Set Lights(5) = l5`
- 1740: `Set Lights(6) = l6`
- 1741: `Set Lights(7) = l7`
- 1743: `Set Lights(10) = l10`
- 1744: `Set Lights(11) = l11`
- 1747: `Set Lights(12) = l12`
- 1748: `Set Lights(13) = l13`
- 1749: `Set Lights(14) = l14`
- 1750: `Set Lights(15) = l15`
- 1751: `Set Lights(16) = l16`
- 1752: `Set Lights(17) = l17`
- 1754: `Set Lights(21) = l21`
- 1755: `Set Lights(22) = l22`
- 1756: `Set Lights(23) = l23`
- 1757: `Set Lights(24) = l24`
- 1758: `Set Lights(25) = l25`
- 1759: `Set Lights(26) = l26`
- 1760: `Set Lights(27) = l27`
- 1761: `Set Lights(30) = l30`
- 1762: `Set Lights(31) = l31`
- 1763: `Set Lights(32) = l32`
- 1764: `Set Lights(33) = l33`
- 1765: `Set Lights(34) = l34`
- 1766: `Set Lights(35) = l35`
- 1767: `Set Lights(36) = l36`
- 1768: `Set Lights(37) = l37`
- 1769: `Set Lights(40) = l40`
- 1770: `Set Lights(41) = l41`
- 1771: `Set Lights(42) = l42`
- 1772: `Set Lights(43) = l43`
- 1773: `Set Lights(44) = l44`
- 1774: `Set Lights(45) = l45`
- 1775: `Set Lights(46) = l46`
- 1776: `Set Lights(47) = l47`
- 1777: `Set Lights(50) = l50`
- 1778: `Set Lights(51) = l51`
- 1779: `Set Lights(52) = l52`
- 1780: `Set Lights(53) = l53`
- 1781: `Set Lights(54) = l54`
- 1782: `Set Lights(55) = l55`
- 1783: `Set Lights(56) = l56`
- 1784: `Set Lights(57) = l57`
- 1785: `Set Lights(60) = l60`
- 1786: `Set Lights(61) = l61`
- 1787: `Set Lights(62) = l62`
- 1788: `Set Lights(63) = l63`
- 1789: `Set Lights(64) = l64`
- 1790: `Set Lights(65) = l65`
- 1791: `Set Lights(66) = l66`
- 1792: `Set Lights(67) = l67`
- 1793: `Set Lights(70) = l70`
- 1794: `Set Lights(71) = l71`
- 1795: `Set Lights(72) = l72`
- 1796: `Set Lights(73) = l73`
- 1797: `Set Lights(74) = l74`
- 1798: `Set Lights(75) = l75`
- 1799: `Set Lights(76) = l76`
- 1800: `Set Lights(77) = l77`
- 1801: `Set Lights(80) = l80`
- 1802: `Set Lights(81) = l81`
- 1803: `Set Lights(82) = l82`
- 1804: `Set Lights(83) = l83`
- 1805: `Set Lights(84) = l84`
- 1806: `Set Lights(85) = l85`
- 1807: `Set Lights(86) = l86`
- 1808: `Set Lights(87) = l87`
- 1811: `Lights(90) = Array(l90,l90b,l90c)`
- 1812: `Lights(91) = Array(l91,l91b,l91c)`
- 1813: `Lights(92) = Array(l92,l92b,l92c)`
- 1814: `Lights(93) = Array(l93,l93b,l93c)`
- 1817: `Set Lights(100) = l100`
- 1818: `Set Lights(101) = l101`
- 1819: `Set Lights(102) = l102`
- 1820: `Set Lights(103) = l103`
- 1821: `Set Lights(104) = l104`

## Flash lamps

| Line | Text |
| --- | --- |
| 1825 | `Sub Flasher11(enabled):F11.state = enabled:F11b.state = enabled:End Sub` |
| 1826 | `Sub Flasher12(enabled):F12.state = enabled:F12b.state = enabled:End Sub` |
| 1827 | `Sub Flasher13(enabled)` |
| 1838 | `Sub Flasher14(enabled):F14.state = enabled:F14b.state = enabled:End Sub` |
| 1839 | `Sub Flasher15(enabled):F15.state = enabled:F15b.state = enabled:End Sub` |
| 1840 | `Sub Flasher16(enabled):F16.state = enabled:F16b.state = enabled:End Sub` |
| 1841 | `Sub Flasher17(enabled):F17.state = enabled:F17b.state = enabled:End Sub` |
| 1842 | `Sub Flasher18(enabled):F18.state = enabled:F18b.state = enabled:End Sub` |
| 1843 | `Sub Flasher19(enabled):F19.state = enabled:F19b.state = enabled:End Sub` |

`Flasher13`, lines 1827 to 1837, switches `F13` and `F13b` and also lights the volcano in three steps.

## General illumination and gopher wheel

- 1882-1909 `TiltRelay`: while the relay is on, every light of the collections `GI` and `GI_Upper` is off.
- 1930-1938 `Init_Roulette`: one small ball in the kicker `GW0`, one captive ball from `Kicker2`.
- 1940 `EngageRoulette`: solenoid 25 starts the wheel's timer. Lines 1942-1985: at the start all twelve wheel switches open and the kickers throw the ball out; the wheel speeds up, coasts and stops at a multiple of 30 degrees.
- 1993 `Rswitches = array(40,41,42,43,44,45,50,51,52,53,54,55)`; 1995-2006 `GetRouletteSw` closes the switch of the letter, 30 degrees wide, that the ball lies at.
