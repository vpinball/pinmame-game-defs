# VPinMAME sega.vbs — Whitestar constants and key handlers

Quoted verbatim from `sega.vbs` ("Last Updated in VBS v3.61", SHA-256
`d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924`), the library the retained NASCAR tables load
with `LoadVPM "01560000", "SEGA.VBS", 3.26`. Retained at `vpx-sources/libraries/vpinmame-3.61/sega.vbs` beside
`core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`). Line numbers are the file's
own.

## Constants (lines 20-39)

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

`swSlamTilt = 55` is generic Whitestar: on NASCAR the Switch Matrix Grid prints 55 as `TOURNAMENT START` and the
optional slam tilt at 53. `swURFlip = 81` and `swULFlip = 83` correspond to the right and left end-of-stroke inputs
on a two-flipper Whitestar game; the key handlers write them only when an upper flipper solenoid is registered.

## Country DIP form (lines 52-69)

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
