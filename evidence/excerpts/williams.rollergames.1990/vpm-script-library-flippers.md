# Rollergames: flipper keys through the VPinMAME script library

Sources: the embedded script of the retained table (`script.vbs` of `RollerGames (Drop Target Mod) - (Williams 1990) 1.2.vpx`, SHA-256
`253b1e2c88d69cb3dfb2fceaae682f39b481eb3d9a24d4bbe56ec2fa7abdc57e`) and the VPinMAME script library it loads, retained from the
contributor's working installation as `s11.vbs` (SHA-256 `5582155ffbdaeeeb3d86fcb54d7738d9ea5f9c24951b607e30a316f88dfd5f91`,
"Last Updated in VBS v3.61") and `core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`). Read from
the files. The table asks for library version 3.10; the retained library is newer, and the lines quoted below are the ones the
table's flipper keys reach.

`script.vbs` line 14 defines `UseSolenoids`, line 40 loads the library, and lines 85 and 89 leave the keyboard and mechanisms to
the script:

```vbscript
Const UseSolenoids = 1
 LoadVPM "01120100", "S11.VBS", 3.10
        .HandleKeyboard = 0
        .HandleMechanics = 0
```

`s11.vbs` lines 37-40:

```vbscript
Const swLRFlip       = 82
Const swLLFlip       = 84
Const swURFlip       = 81
Const swULFlip       = 83
```

`s11.vbs` `vpmKeyDown` (line 69) sets the lower flipper switches from the cabinet keys (lines 74 and 80), and `vpmKeyUp`
(line 104) clears them the same way with `= False` (lines 109 and 115):

```vbscript
			Case LeftFlipperKey
				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
...
			Case RightFlipperKey
				.Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True
```

The same two functions write the upper constants only from a staged flipper key and only while `vpmFlips` holds an upper flipper
solenoid number (lines 77, 83, 85, 86, 112, 118, 120 and 121), for example:

```vbscript
			Case StagedRightFlipperKey vpmFlips.FlipUR True : If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = True
```

`RollerGames_KeyDown` (line 305) and `RollerGames_KeyUp` (line 313) handle the plunger and nudge keys and hand every key to the
library (lines 310 and 315):

```vbscript
    If vpmKeyDown(keycode) Then Exit Sub
...
    If vpmKeyUp(keycode) Then Exit Sub
```

Lines 334 and 335 bind the synthetic flipper outputs to the table's flipper subs:

```vbscript
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

No line of the script writes `Controller.Switch(57)` or `Controller.Switch(58)`, or any of `81-88` by number. The script never
calls `NoUpperLeftFlipper` or `NoUpperRightFlipper`, never names a staged flipper key, and never defines `cSingleLFlip` or
`cSingleRFlip`.
