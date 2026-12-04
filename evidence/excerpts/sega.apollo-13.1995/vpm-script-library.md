# Apollo 13 — the VPinMAME Sega/Stern library the retained table loads

`sega2.vbs` (SHA-256 `5ed0bdcc659242a433c1003471417bdb3a73f22b3405b60eaee2f44ace31ba30`, "Last Updated in VBS v3.62"), copied byte for byte from the contributor's
Visual Pinball `Scripts` folder, and the `core.vbs` it executes (SHA-256 `d18e10580b5aa94e42ab5fd10ed9b219b29bc44b89c04cf1f7f1a1140f572ec8`, `VPinMAMEDriverVer = 3.62`).
The retained table calls `LoadVPM "01560000", "SEGA2.VBS", 3.56`. Quoted verbatim with line numbers.

## sega2.vbs header, constants and flipper setting (lines 1-39)

```text
    1: 'Last Updated in VBS v3.62
    2:
    3: ' GoldenEye and Apollo13 use different flipper techinques and switch locations than other Sega games.
    4:
    5: Option Explicit
    6: LoadCore
    7: Private Sub LoadCore
    8: 	On Error Resume Next
    9: 	If VPBuildVersion < 0 Or Err Then
   10: 		Dim fso : Set fso = CreateObject("Scripting.FileSystemObject") : Err.Clear
   11: 		ExecuteGlobal fso.OpenTextFile("core.vbs", 1).ReadAll    : If Err Then MsgBox "Can't open ""core.vbs""" : Exit Sub
   12: 		ExecuteGlobal fso.OpenTextFile("VPMKeys.vbs", 1).ReadAll : If Err Then MsgBox "Can't open ""vpmkeys.vbs""" : Exit Sub
   13: 	Else
   14: 		ExecuteGlobal GetTextFile("core.vbs")    : If Err Then MsgBox "Can't open ""core.vbs"""    : Exit Sub
   15: 		ExecuteGlobal GetTextFile("VPMKeys.vbs") : If Err Then MsgBox "Can't open ""vpmkeys.vbs""" : Exit Sub
   16: 	End If
   17: End Sub
   18:
   19: '----------------------------
   20: ' Apollo13 / GoldenEye Data
   21: '----------------------------
   22: ' Cabinet switches
   23: Const swBlack          =  0 'DED 8
   24: Const swGreen          = -1 'DED 7
   25: Const swRed            = -2 'DED 6
   26: Const swMemoryProtect  = -3 'Coin door memory protect switch
   27: Const swStartButton    = 3
   28: Const swTilt           = 1
   29: Const swSlamTilt       = 8
   30: Const swCoin3          = 4
   31: Const swCoin1          = 5
   32: Const swCoin2          = 6
   33:
   34: Const swLRFlip         = 64
   35: Const swLLFlip         = 63
   36:
   37: Const GameOnSolenoid = 48
   38: 'This game requires UseSolenoids = 2 for proper flipper activation
   39: Const UseSolenoids = 2
```

## sega2.vbs key handlers (lines 72-112)

```text
   72: Function vpmKeyDown(ByVal keycode)
   73: 	vpmKeyDown = True ' Assume we handle the key
   74: 	With Controller
   75: 		Select Case keycode
   76: 			Case RightFlipperKey .Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True
   77: 			Case LeftFlipperKey  .Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
   78: 			Case keyInsertCoin1  vpmTimer.AddTimer 750,"vpmTimer.PulseSw swCoin1'" : If Not IsEmpty(Eval("SCoin")) Then Playsound SCoin
   79: 			Case keyInsertCoin2  vpmTimer.AddTimer 750,"vpmTimer.PulseSw swCoin2'" : If Not IsEmpty(Eval("SCoin")) Then Playsound SCoin
   80: 			Case keyInsertCoin3  vpmTimer.AddTimer 750,"vpmTimer.PulseSw swCoin3'" : If Not IsEmpty(Eval("SCoin")) Then Playsound SCoin
   81: 			Case StartGameKey    .Switch(swStartButton) = True
   82: 			Case keyBlack        .Switch(swBlack)       = True
   83: 			Case keyGreen        .Switch(swGreen)       = True
   84: 			Case keyRed          .Switch(swRed)         = True
   85: 			Case keySlamDoorHit  .Switch(swSlamTilt)    = True
   86: 			Case keyCoinDoor     If toggleKeyCoinDoor Then .Switch(swMemoryProtect) = Not .Switch(swMemoryProtect) Else .Switch(swMemoryProtect) = Not inverseKeyCoinDoor
   87: 			Case keyBangBack     vpmNudge.DoMechTilt
   88: 			Case Else            vpmKeyDown = False
   89: 		End Select
   90: 	End With
   91: End Function
   92:
   93: Function vpmKeyUp(ByVal keycode)
   94: 	vpmKeyUp = True ' Assume we handle the key
   95: 	With Controller
   96: 		Select Case keycode
   97: 			Case RightFlipperKey .Switch(swLRFlip) = False : vpmKeyUp = False : vpmFlips.FlipR False
   98: 			Case LeftFlipperKey  .Switch(swLLFlip) = False : vpmKeyUp = False : vpmFlips.FlipL False
   99: 			Case StartGameKey    .Switch(swStartButton) = False
  100: 			Case keyBlack        .Switch(swBlack)       = False
  101: 			Case keyGreen        .Switch(swGreen)       = False
  102: 			Case keyRed          .Switch(swRed)         = False
  103: 			Case keySlamDoorHit  .Switch(swSlamTilt)    = False
  104: 			Case keyCoinDoor     If toggleKeyCoinDoor = False Then .Switch(swMemoryProtect) = inverseKeyCoinDoor
  105: 			Case keyShowOpts     .Pause = True : vpmShowOptions : .Pause = False
  106: 			Case keyShowKeys     .Pause = True : vpmShowHelp : .Pause = False
  107: 			Case keyAddBall      .Pause = True : vpmAddBall  : .Pause = False
  108: 			Case keyReset        .Stop : BeginModal : .Run : vpmTimer.Reset : EndModal
  109: 			Case Else            vpmKeyUp = False
  110: 		End Select
  111: 	End With
  112: End Function
```

## core.vbs flipper and solenoid lines

```text
 2384: 			err.clear
 2385: 		On Error Goto 0
 2386:
 2387: 		If UseSolenoids >= 2 Then
 2388: 			On Error Resume Next
 2389: 				If UseSolenoids > 2 Then
 2390: 					Solenoid = UseSolenoids
 2391: 				Else
 2392: 					err.clear
 2393: 					if IsEmpty(GameOnSolenoid) or Err then msgbox "VPMflips error: " & err.description
 2394: 					if err = 500 then 'Error 500 - Variable not defined
 2395: 						msgbox "UseSolenoids = 2 error!" & vbnewline & vbnewline & "GameOnSolenoid is not defined!" & vbnewline & _
 2396: 						"System may be incompatible (Check the compatibility list) or your system scripts may be out of date"
 2397: 					End If
 2398: 					Solenoid = GameOnSolenoid
 2399: 				End If
 2400: 			On Error Goto 0
 2720: 				If(Not IsEmpty(ChgNVRAM)) Then NVRAMCallback ChgNVRAM
 2721: 			End If
 2722: 		End If
 2723: 		If UseSolenoids Then ChgSol = Controller.ChangedSolenoids
 2724: 		MotorCallback
 2725: 	On Error Goto 0
 2726:
 2727: 	Dim pwmScale: If UseModSol >= 2 Then pwmScale = 1.0 / 255.0 Else pwmScale = 1 ' User has activated physical output and expects a 0..1 value for solenoids/lamps/GI/AlphaNumSegments
 2728:
 2729: 	If Not IsEmpty(ChgSol) Then
 2730: 		InitSolCallbacks
 2731: 		Dim cb, nsol, state, bstate
 2732: 		For ii = 0 To UBound(ChgSol)
 2733: 			nsol = ChgSol(ii, 0)
 2734: 			state = ChgSol(ii, 1) * pwmScale
 2735: 			If SolOnAboveZero(nsol) Then bstate = CBool(state > 0) Else bstate = CBool(state >= 0.5)
 2736: 			If bstate <> SolPrevState(nsol) Then
 2737: 				SolPrevState(nsol) = bstate
 2738: 				Set cb = SolCallbackRef(nsol)
 2739: 				If Not cb Is Nothing Then cb bstate
 2740: 			End If
 2741: 			If UseModSol >= 1 Then
 2742: 				Set cb = SolModCallbackRef(nsol)
 2743: 				If Not cb Is Nothing Then cb state
 2744: 			End If
 2745: 			If UseSolenoids > 1 Then If nsol = vpmFlips.Solenoid Then vpmFlips.TiltSol bstate
 2746: 		Next
 2747: 	End If
 3126:
 3127: '-- Flipper solenoids (all games)
 3128: Const sLRFlipper = 46
 3129: Const sLLFlipper = 48
 3130: Const sURFlipper = 34
 3131: Const sULFlipper = 36
```
