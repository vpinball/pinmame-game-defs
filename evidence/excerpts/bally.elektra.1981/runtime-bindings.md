# Elektra table scripts: controller bindings

Two scripts were read, and the lines are quoted verbatim with their line numbers.

- **Known-working script:** `jsm174/vpx-standalone-scripts` at `15d112648a1b94b9f59eb8b3c335d57283653c50`, `Elektra (Bally 1981) w VR Room v2.0.7/Elektra (Bally 1981) w VR Room v2.0.7.vbs`, SHA-256 `d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627`, `cGameName = "elektra"` (line 118). The table it belongs to, version 2.0.7, is retained too; its embedded script (SHA-256 `4247212ebffa98a8afca422ea94212d009c4a92cb4c2d9f3564cdd1f200c1527`) differs from this one only in how it keeps the records of its drop and standup targets.
- **Retained table script:** the script embedded in the retained 2020 table `Elektra (Bally 1981).vpx`, SHA-256 `6e8f5abfd48ccfc09c5d546dec65dc4774f7e6759f97c03ec0d4fbc66a0d7647`, `cGameName="elektra"` (line 9). That table gives no placement.

## v2.0.7: solenoids (lines 148-158)

```vb
SolCallback(6) 	= "SolKnocker"				'knocker solenoid
SolCallback(7) 	= "SolOutholeKicker"		'drain
SolCallBack(10) = "SolTopSaucer"			'Top level saucer
SolCallBack(11) = "SolRightSaucer"			'Right level saucer
SolCallback(12) = "SolDTDropUp"				'Drop Targets Raise
SolCallBack(13) = "SolLowerSaucer" 			'lower level saucer
SolCallback(17) = "SolGateDiverter"			'Rotate the plunger diverter gate
SolCallback(18) = "SolBGGI"					'Backglass GI

SolCallback(sllflipper)="SolLFlipper"
SolCallback(slrflipper)="SolRFlipper"
```

`SolGateDiverter` (lines 948-954) rotates `OutGate` to its start position while 17 is on and to its end position otherwise.
`SolBGGI` (line 4748) shows the `VRBGSol` backglass lights while 18 is on. The manual names output 18 (printed
solenoid 10) as the coin lockout door, so this binding is a visual proxy in the table, not the machine's wiring.

## v2.0.7: balls, trough and the lower flippers

```vb
	Set eBall1 = BallRelease.CreateSizedballWithMass(Ballsize/2,Ballmass)
	Set eBall2 = Slot.CreateSizedballWithMass(Ballsize/2,Ballmass)
	Set eBall3 = SW06.CreateSizedballWithMass(Ballsize/2,Ballmass)
	Set eBall4 = SW08.CreateSizedballWithMass(Ballsize/2,Ballmass)
...
	Controller.Switch(1) = 1
	Controller.Switch(2) = 1
	Controller.Switch(8) = 1
```

(lines 244-253). Lines 487-490 bind `BallRelease` to switch 2 and `Slot` to switch 1. `SolOutholeKicker` (line 512)
kicks from `BallRelease`, and `UpdateTroughTimer_Timer` (lines 498-501) moves balls `Drain` to `Slot` to `BallRelease`.
`SW08_Hit` sets switch 8 and `lowflipon = 0`; `SW08_Unhit` clears switch 8 and sets `lowflipon = 1` (lines 586-608).
`SolLFlipper` and `SolRFlipper` (lines 397-450) fire the main and upper flippers while `lowflipon = 0` and the
lower-level flippers otherwise: the table chooses which flippers move from the lower saucer switch, not from a
controller output. Pressing the left flipper key also sets matrix switch 5 (lines 319-321, 368-370).

## v2.0.7: switches

`SW12`, `SW13`, `SW14` drive 12-14 directly (lines 617-622). Rollover stars pulse 24, 27 (`sw27a/b/c`), 28 (`sw28a/b/c`),
38 (`sw38a/b`), 25 (`sw25l`) and 26 (`sw26l`) (lines 627-686). `Spinner2` and `Spinner1` both pulse 25
(lines 695-702), so this table never asserts 26 from its left spinner; that is a defect of the table. `RubberBandsw32a` and `RubberBandsw32b` pulse 32 (lines 930-931). The slings pulse 40 and 39
(lines 976, 995). `sw18` and `sw19` call `DTHit` (lines 901-906). The standup targets `sw07`, `sw20`-`sw23`,
`sw29`-`sw31` and `sw33`-`sw37` have their own `_Hit` subs (lines 727-838).

## v2.0.7: lamps

`Lampz.MassAssign(n)` and `Lampz.Callback(n)` bind playfield objects for lamps 1-10, 12, 14, 15, 17-26, 28, 30, 31,
33-40, 42-44, 46, 49, 50, 52-56, 59, 60, 62, 65-70, 81-86, 97-102, 113-115 and 118 (lines 3630-3862). Lamps 9 and 25 light the
shooter-lane rollover stars `pstar38a` and `pstar38b` (lines 3748, 3761); the manual places the A and B ELEKTRA lamps
in the backbox. Lamp 53 lights both `p53a`/`bulb53a` and `pstar24` (lines 3723-3724, 3782). Lamps 102 and 118 light
the lower-level rollover stars `pstar26l` and `pstar25l` (lines 3849, 3862). Lamp 63 drives `GIUpdates`
(line 3864), the table's general illumination. Lamp 61 drives the backglass tilt reel (line 4486).

## Retained 2020 script: solenoids and flippers (lines 18-38)

```vb
SolCallback(6) = "vpmSolSound ""Knocker"","
SolCallback(7) = "bsTrough.SolOut"
SolCallBack(10) = "bsTSaucer.SolOut"
SolCallBack(11) = "bsRSaucer.SolOut"
SolCallback(12) = "dtDrop.SolDropUp"
SolCallBack(13) = "bsLSaucer.SolOut"
SolCallback(17) = "vpmSolDiverter OutGate, ""Gate"", Not"
SolCallback(19) = "vpmNudge.SolGameOn"
...
vpmSolFlipper LeftFlipperLower, nothing, (Not Controller.Switch(8)) And enabled
vpmSolFlipper LeftFlipper, LeftFlipperUpper, Controller.Switch(8) And enabled
...
vpmSolFlipper RightFlipperLower, nothing, (Not Controller.Switch(8)) And enabled
vpmSolFlipper RightFlipper, RightFlipperUpper, Controller.Switch(8) And enabled
```

The 2020 script also chooses the flippers from switch 8, and binds 19 to the game-on (flipper enable) state.

## Retained 2020 script: switches and lamps

Line 204 is `Sub SW32_Slingshot : vpmTimer.PulseSwitch 23, 0, 0 : playsound "slingshot" : End Sub`: the 10 point
rebound wall pulses switch 23, not 32. The known-working script pulses 32 from both rebound rubbers, and the
manual names 32 "10 POINT REBOUND (2)", so this line is a defect in the 2020 table.

`Spinner2` pulses 25 and `Spinner1` pulses 26 (lines 158-159). `SW21U`/`SW22U`/`SW23U` and `SW21L`/`SW22L`/`SW23L`
pulse 21-23, and `SW29`-`SW31` and `SW29L`-`SW31L` pulse 29-31 (lines 163-215): each number is one target on the
middle level and one on the lower level, as the manual's switch table says.

Lines 250-304 bind `Lights(n) = Ln` for lamps 1-10, 12, 14, 15, 17-26, 28, 30, 31, 33-40, 42-44, 46, 49, 50,
52-56, 59, 60, 62, 65-70, 81-86, 97-102, 113-115 and 118. Line 297 is `lights(53) = array(L53,L53a)`: lamp 53 has
two table lights, `L53` on the special rollover button and `L53a` near the apron. Line 273 comments lamp 43
`'Shoot Again PF and Backglass`.

No line of either script binds lamps 11, 13, 27, 29, 41, 45, 47, 51, 57, 58, 61 (other than the tilt reel), 63
(other than `GIUpdates`), 71, 87, 103, 116, 117 or 119 to a playfield object.
