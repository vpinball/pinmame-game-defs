# Pharaoh — VPX Script Bindings

Sources:
- Known-working corpus script: `Pharaoh (Williams 1981) w VR Room v2.0.3.vbs` (`sverrewl/vpxtable_scripts` rev `0c036bb6`, SHA-256 `d02dc6005d28c676...`; `jsm174/vpx-standalone-scripts` rev `15d11264`, `.original` matches the retained table's embedded `script.vbs` normalized for LF).
- Retained table embedded script: `vpx-sources/williams/pharaoh-1981/vr-room-2.0.3/extracted-vpxtool/script.vbs` (`cGameName="pharo_l2"`, `S7.VBS`).

## Solenoid callbacks (lines 264-281)
- `SolCallback(1) = "SolOuthole"` (kicks `Drain`, switch 36)
- `SolCallback(2) = "SolBallRelease"` (kicks `BallRelease`, switch 39)
- `SolCallback(3) = "SolBG3"` (Backbox GI Relay; `Enabled` turns GI off)
- `SolCallback(4) = "UGI"` (Upper Playfield GI Relay; `Enabled` turns GI off)
- `SolCallback(5) = "PGI"` (Lower Playfield GI Relay; `Enabled` turns GI off)
- `SolCallback(6) = "SolSlavesTombShooter"` (kicks `Kicker33`, switch 33)
- `SolCallback(7) = "SolHiddenTombShooter"` (kicks `Kicker43`, switch 43)
- `SolCallback(9) = "SolDtUL"` (raises drop targets 17, 18, 19)
- `SolCallback(10) = "SolDtUR"` (raises drop targets 21, 22, 23)
- `SolCallback(11) = "SOLDtLL"` (raises drop targets 25, 26, 27)
- `SolCallback(12) = "SolDtLR"` (raises drop targets 29, 30, 31)
- `SolCallback(13) = "SolUpperEjectHole"` (kicks `Kicker34`, switch 34)
- `SolCallback(14) = "SolLowerEjectHole"` (kicks `Kicker35`, switch 35)
- `SolCallback(15) = "SolKnocker"` (bell / knocker sound)
- `SolCallback(sLRFlipper) = "SolRFlipper"` (rotates `RightFlipper` and `RightFlipper1`)
- `SolCallback(sLLFlipper) = "SolLFlipper"` (rotates `LeftFlipper` and `LeftFlipper1`)
- Magnets (lines 381-391): `LMAG.Solenoid=21` on `MagnetL`, `RMAG.Solenoid=22` on `MagnetR`.

## Switch bindings
- Cabinet magnet buttons: `Controller.Switch(9)` (Left Magna-Save key) and `Controller.Switch(10)` (Right Magna-Save key).
- Rollovers: `SW13`, `SW14`, `SW15`, `SW16`, `SW40`, `SW41` (`Controller.Switch(n) = 1/0`).
- Drop target banks: `17-19` (`sw17p-19p`), `21-23` (`sw21p-23p`), `25-27` (`sw25p-27p`), `29-31` (`sw29p-31p`).
- Standup bull's-eye targets: `28` (`sw28`/`psw28`), `32` (`sw32`/`psw32`).
- Slingshots: `sw20_Slingshot` pulses `20`, `LeftSlingShot_Slingshot` pulses `24`, `RightSlingShot_Slingshot` pulses `44`.
- Kickers / trough: `Kicker33` (`33`), `Kicker34` (`34`), `Kicker35` (`35`), `Drain` (`36`), `Slot` (`38`), `BallRelease` (`39`), `Kicker43` (`43`).

## Lamp bindings and table defects (lines 3865-4007)
- `Lampz.MassAssign(n)` maps `8-35`, `43`, `46-64` to `Ln` / `lna` pairs (none with `show_bulb_mesh=true`).
- Defect: line 3884 writes `Lampz.MassAssign(11)= l14a` instead of `Lampz.MassAssign(14)= l14a`.
- Omission: playfield matrix lamps `44` (Slaves Tomb General Illumination) and `45` (Captive Ball General Illumination) are not mapped in `Lampz.MassAssign`.
