# Strikes and Spares - the VPinMAME Bally library the table loads

The retained table script calls `LoadVPM "01560000", "bally.vbs", 3.26`. The retained copy is `Bally.vbs` from the local VPinMAME scripts folder (first line `'Last Updated in VBS v3.61`, SHA-256 `d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c`), kept with `core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`) under the table's evidence folder. Quoted constants, `Bally.vbs` lines 21-37:

```
Const GameOnSolenoid   = 19
Const swSelfTest       = -7
Const swCPUDiag        = -6
Const swSoundDiag      = -5
Const swTilt           =  7
Const swBallRollTilt   =  2
Const swSlamTilt       = 16
Const swCoin3          =  9
Const swCoin2          = 10
Const swCoin1          = 11
Const swStartButton    =  6
Const swLRFlip         = 82
Const swLLFlip         = 84
Const swURFlip         = 81
Const swULFlip         = 83
```

From `core.vbs` lines 2862-2865:

```
Const sLRFlipper = 46
Const sLLFlipper = 48
Const sURFlipper = 34
Const sULFlipper = 36
```

The library's key handler (`Bally.vbs` lines 77-123) writes `swLLFlip` (84) and `swLRFlip` (82) for the lower flipper keys, and `swULFlip` (83) and `swURFlip` (81) for the staged flipper keys while the upper flipper solenoid numbers are non-zero. `core.vbs` defaults those numbers to 36 and 34 (line 2090), and this table never clears them, so a staged flipper key does write 83 or 81.

The constants are generic to every Bally MPU game. On this game two of them name something else in the game's own manual: public 2 is the top "C" rollover lane, not a ball-roll tilt (the manual's ball tilt is one of the three contacts on public 7), and the coin constants number the chutes 11 = coin 1 and 10 = coin 2, where the manual's switch table calls public 10 "COIN I (LEFT)" and public 11 "COIN II (MIDDLE)".
