# RollerCoaster Tycoon — VPinMAME sega.vbs Constants and Key Handlers

Quoted from `sega.vbs` (SHA-256 `d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924`), the library both tables load with
`LoadVPM "01530000", "sega.vbs", 3.10`. Line numbers are the file's own.

## Constants

```text
  20: ' Sega / Stern Whitestar Data
  21: '----------------------------
  22: ' Flipper Solenoid
  23: Const GameOnSolenoid = 15
  24: ' Cabinet switches
  25: Const swBlack         =  0 'DED 8
  26: Const swGreen         = -1 'DED 7
  27: Const swRed           = -2 'DED 6
  28: Const swMemoryProtect = -3 'Coin door memory protect switch
  29: Const swStartButton   = 54
  30: Const swTilt          = 56
  31: Const swSlamTilt      = 55
  32: Const swCoin3         =  4
  33: Const swCoin1         =  5
  34: Const swCoin2         =  6
  35:
  36: Const swLRFlip        = 82
  37: Const swLLFlip        = 84
  38: Const swURFlip        = 81
  39: Const swULFlip        = 83
```

## Country DIP form

```text
  52: ' Dip Switch / Options Menu
  53: Private Sub segaShowDips
  54: 	If Not IsObject(vpmDips) Then ' First time
  55: 		Set vpmDips = New cvpmDips
  56: 		With vpmDips
  57: 			.AddForm 100, 240, "DIP Switches"
  58: 			.AddFrame 0, 0, 80, "Country", &H0f,_
  59: 			  Array("Austria",&H01, "Belgium", &H02, "Brazil",      &H0d,_
  60: 			        "Canada", &H03, "France",  &H06, "Germany",     &H07,_
  61: 			        "Italy",  &H08, "Japan",   &H09, "Netherlands", &H04,_
  62: 			        "Norway", &H0a, "Sweden",  &H0b, "Switzerland", &H0c,_
  63: 			        "UK",     &H05, "UK (New)",&H0e, "USA",         &H00)
  64: 		End With
  65: 	End If
  66: 	vpmDips.ViewDips
  67: End Sub
  68: Set vpmShowDips = GetRef("segaShowDips")
  69: Private vpmDips
```

## Flipper keys

```text
  72: Function vpmKeyDown(ByVal keycode)
  73: 	vpmKeyDown = True ' Assume we handle the key
  74: 	With Controller
  75: 		Select Case keycode
  76: 			Case LeftFlipperKey
  77: 				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
  78: 				If keycode = StagedLeftFlipperKey Then ' as vbs will not evaluate the Case StagedLeftFlipperKey then, also handle it here
  79: 					vpmFlips.FlipUL True
  80: 					If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = True
  81: 				End If
  82: 			Case RightFlipperKey
  83: 				.Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True
  84: 				If keycode = StagedRightFlipperKey Then ' as vbs will not evaluate the Case StagedRightFlipperKey then, also handle it here
  85: 					vpmFlips.FlipUR True
  86: 					If vpmFlips.FlipperSolNumber(3) <> 0 Then .Switch(swURFlip) = True
  87: 				End If
  88: 			Case StagedLeftFlipperKey vpmFlips.FlipUL True : If vpmFlips.FlipperSolNumber(2) <> 0 Then .Switch(swULFlip) = True
```

The library has no constant for public switch 88. With a staged right key it would write `swURFlip` (81), which is the right end-of-stroke input on
this machine, not the upper right flipper button.
