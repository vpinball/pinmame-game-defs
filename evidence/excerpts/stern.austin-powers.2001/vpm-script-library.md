# VPinMAME Platform Script Library — `sega.vbs` and `core.vbs`

Retained machine-neutral VPinMAME script library excerpts verifying Whitestar (`sega.vbs` + `core.vbs`)
switch-key and flipper-callback conventions used by `Austin Powers (Stern 2001) 1.01.vpx` (`LoadVPM "01200000", "SEGA.VBS", 3.10`):

- `sega.vbs` (SHA-256 `d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924`):
  - `swLRFlip = 82`, `swLLFlip = 84` (dedicated flipper button switches; `81` = Right EOS, `83` = Left EOS).
  - `sLRFlipper = 46`, `sLLFlipper = 48` (canonical PinMAME lower-flipper solenoid callbacks).
  - Coin-door service switches: `swCoinDoor = -3` (Memory Protect), `swVolDown = -2` (Red/Left), `swVolUp = -1` (Green/Right), `swEnter = 0` (Black/Enter).
  - Standard matrix cabinet switches: `swCoin1 = 6` (Left), `swCoin2 = 5` (Center), `swCoin3 = 4` (Right), `swStartButton = 54`, `swSlamTilt = 55`, `swTilt = 56`.
- `core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`):
  - `cvpmTrough`, `cvpmSaucer`, `cvpmMagnet`, `cvpmMech` write active-high (`1` = closed/occupied) public switch states directly to `Controller.Switch(n)`.
