# Transcription: VPinMAME script-library flipper constants (core.vbs as installed with Visual Pinball)

Source: the VPinMAME Visual Basic script library the retained known-working table
loads at runtime (`script.vbs` line 130 `ExecuteGlobal GetTextFile("controller.vbs")`,
line 134 `LoadVPM "01560000", "Capcom.VBS", 3.10`; `Capcom.VBS` in turn executes
`core.vbs` and `VPMKeys.vbs`). This copy was read from the contributor's working
Visual Pinball installation at `L:\Visual Pinball\Scripts\core.vbs`
(SHA-256 `d380c476c555cdcc4c13e160841211a6aefb5bcb271d807fc04ec42a6945bd72`);
an older retained copy in the same installation's `_setup-backups` tree carries
the same values.

The table script binds its two flipper handlers with:

```vbs
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

and the library defines (core.vbs, "-- Flipper solenoids (all games)" block):

```vbs
'-- Flipper solenoids (all games)
Const sLRFlipper = 46
Const sLLFlipper = 48
Const sURFlipper = 34
Const sULFlipper = 36
```

Capcom's own switch constants in `Capcom.VBS` ("Last Updated in VBS v3.61") for
reference:

```vbs
Const swLRFlip      = 82
Const swLLFlip      = 84
Const swURFlip      = 81
Const swULFlip      = 83

Const GameOnSolenoid = 51
```

Consequence recorded by this definition: the symbolic flipper-solenoid numbers
are environment-owned `core.vbs` constants naming the **hold**-side synthetic
addresses (46/48/34/36). At the pinned PinMAME revision `src/wpc/capcom.c`'s
`io_w` copies each flipper coil to its own side's **power** and **hold**
address: 9 (left) to 47/48, 10 (right) to 45/46 and 11 (upper right) to 33/34.
The retained table's two `SolCallback(sLRFlipper/sLLFlipper)` bindings
therefore receive the ROM's right and left flipper drive. (Older revisions
wrote only the power side, and crossed the lower pair.)

## Keyboard path to the flipper-button inputs

The retained table sets `.HandleKeyboard = 0` in `Table_Init` (`script.vbs`
line 256), and `Table_KeyDown`/`Table_KeyUp` end with
`If vpmKeyDown(keycode) Then Exit Sub` (line 472) and
`If vpmKeyUp(keycode) Then Exit Sub` (line 514), with no earlier exit on the
flipper keys. `Capcom.VBS` supplies both handlers; their flipper cases read:

```vbs
Function vpmKeyDown(ByVal keycode)
...
			Case LeftFlipperKey
				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
...
			Case RightFlipperKey
				.Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True
```

```vbs
Function vpmKeyUp(ByVal keycode)
...
			Case LeftFlipperKey
				.Switch(swLLFlip) = False : vpmKeyUp = False : vpmFlips.FlipL False
...
			Case RightFlipperKey
				.Switch(swLRFlip) = False : vpmKeyUp = False : vpmFlips.FlipR False
```

(`...` marks omitted lines; the omitted staged-flipper branches only act when
a staged flipper key is configured.) With `swLLFlip = 84` and `swLRFlip = 82`,
the known-working table presses the left flipper button through public 84 and
the right through public 82, and never writes the ROM-read switches 5/6.
