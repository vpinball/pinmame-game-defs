# Austin Powers — VPX Script Runtime I/O Bindings

Transcribed from the retained VPX table `Austin Powers (Stern 2001) 1.01.vpx` embedded `script.vbs`
(SHA-256 `06c326502baef4d61e62b0b81d7aaa24ec3e70a935000300560167dd0bf463bc`, Javier / 32Assassin / Ninuzzu),
cross-checked against the pinned `vpxtable_scripts` corpus copy `Austin Powers (Stern 2001)_VPWmod_1.0.4.vbs`
(SHA-256 `e489d3f599f61f2ece80a7d26cb27a114cd1f7128fd1211c184f6d17ef277d7f`).

## Driver and Library Declaration
- `Const cGameName = "austin"`, `LoadVPM "01200000", "SEGA.VBS", 3.10`, `UseSolenoids = 1`, `UseLamps = 0`, `UseGI = 0`.

## Solenoid Callbacks
- `1`: `SolTrough` (`bsTrough.ExitSol_On`; also pulses `15` when `bsTrough.Balls > 0`)
- `2`: `SolAutoPlungerIM` (`plungerIM`)
- `3`: `bsScoop.SolOut` (Scoop kicker `Sw46b`)
- `4`: `SolLaserBeam` (Laser Beam Eject from `Sw45` along `PCannon` angle)
- `5`: `SetLamp 105` -> `F105`, `F105a` (Flash: Time Machine)
- `6`: `SolFlasher6` -> `FlasherL6` + `Flasher6/6m/6b` (Flash: Right Ramp Low, green dome)
- `7`: `SolAustinDance` -> `AustinDancerP` (Dancing Austin)
- `8`: `bsInodoro.SolOut` -> `Sw21` (Toilet Post)
- `12`: `SolFlasher12` -> `FlasherL12` + `Flasher12/12m/12b` (Flash: Left Ramp High, blue dome)
- `13`: `SolFlasher13` -> `FlasherL13` + `Flasher13/13m/13b` (Flash: Right Ramp High, red dome)
- `14`: `mMagnet` (`cvpmMagnet`, `Magnet` trigger, Time Machine Magnet)
- `19`: `mEvil` (`cvpmMech`, `Sol1 = 19`, Dr. Evil Motor; `AddSw 23, 0, 1`, `AddSw 22, 48, 49`; in VPW 1.0.4 also bound via `SolCallback(19) = "mrEvil"`)
- `20`: `SolTimeMachine` (Time Machine Motor Relay Board -> spins `TimeMachineP`)
- `21`: `mLaserGun` (`cvpmMech`, `Sol1 = 21`, Laser Beam Motor; `AddSw 43, 0, 0`, `AddSw 44, 40, 74`; in VPW 1.0.4 also bound via `SolCallback(21) = "Solcannon"`)
- `22`: `SolDiv` (`RampDiverter` / `RampDiverter2`, Laser Beam Diverter)
- `23`: `vpmSolGate Gate` (Orbit Diverter)
- `24`: `vpmSolSound SoundFX("fx_knocker", DOFKnocker)` — **table script defect/quirk**: manual p. 34/35/112 proves Q24 is Optional Coin Meter (5v DC, `091-5000-00`), not a physical knocker.
- `25`: `SetLamp 125` -> `FlasherLight25` (Flash: Left Orbit)
- `26`: `SetLamp 126` -> `FlasherLight26` (Flash: Toilet)
- `27`: `SolFlasher27` -> `FlasherLight27` (table places `FlasherLight27` / `F127a` on right side at `(776.1, 734.1)`, whereas manual p. 33 places `#27 Flash: Left Ramp` on upper-left near the Toilet/Left Ramp)
- `28`: `SetLamp 128` -> `FlasherLight28` (Flash: Center Ramp)
- `29`: `SetLamp 129` -> `FlasherLight29` (Flash: Right Ramp)
- `30`: `SetLamp 130` -> `FlasherLight30` (Flash: Right Orbit)
- `31`: `SetLamp 131` -> `FlasherLight31` (single light in table; manual p. 33/35 specifies 2x `#89` bulbs)
- `32`: `SolFlasher32` -> `FlasherL32` + `Flasher32/32m/32b` (Flash: Left Ramp Low, yellow dome)
- `sLRFlipper` (`46`): `SolRFlipper` (`RightFlipper`); `sLLFlipper` (`48`): `SolLFlipper` (`LeftFlipper`).
- Bumpers (`9, 10, 11`) and Slingshots (`17, 18`) are table-fired on switch hit (`Bumper1..3`, `LeftSlingshot`, `RightSlingshot`); ROM firing of `9, 10, 11, 17, 18` is proven by `austin-gameplay` and `austin-single-coil-test`.

## Switch & Lamp Bindings and Script Quirks
- `bsTrough.InitSwitches Array(14, 13, 12, 11)` (all active-high `1` when occupied); `SolTrough` pulses `15`.
- `Sw26Hit` (missing underscore in 1.01 script — `Sub Sw26Hit` instead of `Sub Sw26_Hit`) is a table defect in 1.01; `sw26` wall object is present in the MOJO bank.
- `Sw52` (Dancing Austin) is not bound in 1.01's script; `AustinDancerP` is driven by `SolCallback(7)`.
- Lamps `1-12, 16-54, 57-68, 73-76` are bound via `NFadeL` to `Light1..Light76` (`13, 14, 15` to `BumperL/R/T_Flasher`; `53` to `F53`/`L53`; `54` to single `Light54` parked in the pops at `(695.4, 439.5)` rather than the two Dr. Evil spotlights shown on manual p. 37).
- `GICallback = GetRef("UpdateGI")` toggles `GILights` (27 playfield lights) and `GILightsBackwalls` (10 flasher sprites) from GI channel `0`.
