# Laser Cue — VPX Script Bindings

Sources:

- Retained table's embedded script: `vpx-sources/williams/laser-cue-1984/unclepaulie-3.0.2/extracted-vpxtool/script.vbs`, 7197 lines (`cGameName = "lsrcu_l2"`, `s7.vbs`, `UseSolenoids = 2`). Line numbers below are its own.
- Pinned corpus script: `Laser Cue (Williams 1984) w VR Room 2.0.0.vbs`, 4230 lines (`sverrewl/vpxtable_scripts` rev `0c036bb6`), the older version of the same table.

## Solenoid callbacks (lines 1163-1190)

- `SolCallback(1) = "SolOuthole"`: kicks the ball from `Drain` to the shooter lane.
- `SolCallback(2..6) = "SolDropTarget1..5"`: `DTRaise 33`, `34`, `35`, `36`, `37`, one target each (lines 2095-2133).
- `SolCallback(7) = "SolDTBank"`: `DTDrop 33` to `DTDrop 37`, all five targets down (line 2135).
- `SolCallback(11) = "SolGI"`: `Enabled` runs `PFGI 0`, G.I. off; release runs `PFGI 1`, G.I. on (line 5205). The 2.0.0 script leaves callback 11 commented out: `'General Illumination 'Never gets called, so did not use` (its line 150).
- `SolCallback(14) = "SolBell"`: bell sample, no table object.
- `SolCallback(15) = "SolKnocker"`: knocker sound.
- 8, 9, 10, 12, 13, 16 and 17-22 are comments only: `Not Used`, `Coin Lockout`, `Slingshot`, `Lower Jet Bumper`, `Right Jet Bumper`, `Upper Left Jet Bumper`, `Not Used`, `Not Used`.
- `sLRFlipper` / `sLLFlipper`: `RightFlipper` / `LeftFlipper`; `sURFlipper` / `sULFlipper`: `UpRightFlipper` / `UpLeftFlipper`. The right-flipper handler also writes `Controller.Switch(43)` (lines 1266 and 1276).

## Switch bindings

- `Drain_Hit` / `Drain_UnHit`: 9.
- `sw10`, `sw11`, `sw12`, `sw28`, `sw29`, `sw30`, `sw31` triggers: `Controller.Switch(n) = 1/0`.
- `Bumper1_Hit`, `Bumper2_Hit`, `Bumper3_Hit`: pulse 17, 18, 19.
- `sw20`-`sw23`, `sw25`-`sw27`, `sw38`-`sw40` hit targets: `STHit n`.
- `sw24_Spin`: pulses 24.
- `sw33p`-`sw37p`: drop-target primitives for 33-37.
- `LeftSlingShot_Slingshot`: pulses 41 (line 1337).
- `PhysSensor42_hit`, `PhysSensor15_hit`, `PhysSensor16_hit`: pulse 42, 15, 16 (lines 1494-1496).
- `vpmNudge.TiltSwitch = 1` (line 342). Nothing drives 32, Playfield Tilt.

## Lamp bindings

- `vpmMapLights AllLamps` (line 339) maps every light in the collection to the lamp number stored in its `TimerInterval`.
- Defect: the glow light `l44a` carries `TimerInterval` 41 instead of 44.
