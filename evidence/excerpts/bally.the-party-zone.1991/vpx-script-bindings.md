# The Party Zone (Bally 1991) — VPX Script Bindings (`2090989069_PartyZone(1991)SG1bsoNMod.vpx`)

Source: Embedded `script.vbs` (SHA-256 `a9038a3385630233e873b8a35914545e3a261714babbd25d5dcf75b680bcff85`) extracted from `2090989069_PartyZone(1991)SG1bsoNMod.vpx` (SHA-256 `845c85bdbea1dbe526f992e17770da0d480d5a757a4ed090d16e9771bb67a649`; JPSalas v1.0.5 base with SG1bsoN visual/lighting mod).

- ROM: `cGameName = "pz_f4"`, `LoadVPM "01560000", "WPC.VBS", 3.26`, `UseSolenoids = 2`, `HandleMechanics = 1`.
- Startup switches: `.Switch(22) = 1` (Coin Door Closed), `.Switch(24) = 1` (Always Closed).
- Tilt: `vpmNudge.TiltSwitch = 14`.
- Trough (`bsTrough`): `.InitSw 75, 76, 77, 78, 0, 0, 0, 0`, `.InitKick BallRelease, 90, 4`, `.Balls = 3`, `.IsTrough = 1`, `Drain_Hit -> bsTrough.AddBall Me`, `SolCallback(9) = "bsTrough.SolIn"`, `SolCallback(10) = "bsTrough.SolOut"`.
- D.J. Eject (`bsDJ`): `.InitSaucer sw67, 67, 250, 9`, `SolCallback(4) = "SolDJPopper"`.
- Right Popper (`bsRP`): `.InitSaucer sw42, 42, 0, 55`, `SolCallback(2) = "bsRP.SolOut"`.
- Back Popper: `sw31_Hit` pulses switch 31 and sets switch 41 after timer; `SolCallback(1) = "SolBackPopper"` clears 41 and kicks from `sw41`.
- Playfield switches:
  - Targets (`HitTarget`): `sw16` (16), `sw17` (17), `sw18` (18), `sw34`-`sw38` (34-38), `sw56` (56), `sw66` (66), `sw68` (68), `sw81`-`sw84` (81-84).
  - Rollovers (`Trigger`): `sw26`-`sw28` (26-28), `sw54` (54), `sw55` (55), `sw57` (57), `sw58` (58), `sw61` (61), `sw62` (62), `sw63` (63), `sw65` (65), `sw71` (71), `sw72` (72), `sw85` (85).
  - Rubber (`Wall`): `sw64` (64).
  - Bumpers (`Bumper`): `Bumper1` (43), `Bumper2` (44), `Bumper3` (45).
  - Slingshots (`Wall`): `LeftSlingShot` (73), `RightSlingShot` (74).
  - Flippers: `SolCallback(sLRFlipper) = "SolRFlipper"` (`RightFlipper`), `SolCallback(sLLFlipper) = "SolLFlipper"` (`LeftFlipper`); keys handled by `WPC.VBS`.
- Solenoids: `1` Back Popper, `2` Right Popper, `3` D.J. Mouth (`pDJHead`/`pDJHeadOpen`), `4` D.J. Eject, `5` Dancin' Dummy (`dBody` + limbs), `6` Comic Mouth (`ComicMouth`), `7` Knocker, `9` Outhole, `10` Ball Release, `23` Head On/Off (`SolHeadOnOff`), `24` commented out (`'SolCallback(24) = "SolHeadDir"`).
- Flashers: `17` (`f17`, `f17a`, `f17b`), `18` (`f18`, `f18a`; dome `Flasherbase2`), `19` (`f19`), `20` (`f20`), `21` (`f21`; dome `Flasherbase1`), `22` (`f22`, `f22a`), `25` (`f25`), `26` (`f26`, `f26a`, `f26b`), `27` (`f27`, `f27a`, `f27b`), `28` (`f28`).
- Lamps: `11-74`, `81-82`, `86` bound via `NFadeL` to insert-overlay `Light` objects (`li11`..`li86`, `is_bulb_light=false`, `show_bulb_mesh=false`, `image="pf"`); `75-77` bound via `FadeObj` to bumper cap primitives `b1p`/`b2p`/`b3p`; `78` commented out (`'NFadeL 78, l78 'credit button`); `83-85` bound via `Flash` to `Flasher` objects `li83`-`li85` (Comic head lamps `PrComicEarRight`/`PrComicEarLeft1`/`PrComicEarLeft`).
- G.I. (`GiCallback2 = GetRef("UpdateGI")`): `0` -> `aGiRed` (20 lights), `1` -> `aGiLeft` (22 lights), `2` -> `aGiRight` (23 lights); strings `3` and `4` (backbox insert board) are not driven in the script.
