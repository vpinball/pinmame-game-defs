# Fire! — Displays, Backbox, and Mechanism Assemblies

Source: `Williams_1987_Fire_Instruction_Manual.pdf` (75 pages, SHA-256
`ca74750161c39853dfcb77d477376b08ceea094fa6c322dd372fd49d589c5c60`), PDF pages 41 (`FIRE! 36`), 48
(`FIRE! 43`), 50 (`FIRE! 45`), 51 (`FIRE! 46`), 52 (`FIRE! 47`), 54 (`FIRE! 49`), 60 (`FIRE! 55`), and
63 (`FIRE! 58`). Read visually from the 300 dpi grayscale renders.

## Alphanumeric Display Unit Board (PDF page 41, `FIRE! 36`)
- Board: `D-11610` (`5760-12134-00` bare PCB).
- `DSPY1`, `DSPY2`: `5670-10873-00`, 7-character alphanumeric display glass (Players 1 and 2).
- `DSPY3`, `DSPY4`: `5670-09439-00`, 7-character 7-segment numeric display glass (Players 3 and 4).
- No separate 4-digit credit/ball-in-play glass (System 11A shows Match/Ball-in-Play and Credits on the
  player displays, matching PinMAME `s11_dispS11a`).

## Backbox & Bell Assembly (PDF page 48, `FIRE! 43`)
- `C-11706` Bell Assembly mounted on top of the backbox: `20-9546` Bell, `B-11711` Bell Striker
  (Kicker Assy) with coil `AE-23-800-02` (Solenoid `08C` = public `32`).
- `B-10686` Knocker Assembly mounted inside upper-right backbox (Solenoid `08A` = public `8`, coil
  `AE-23-800-03`).
- `D-8345-554` Power Supply Assembly (hosts backbox G.I. Relay K1, Solenoid 11, `5580-09555-01`).
- `D-11392-556` CPU Board Assembly, `D-11581-556` Audio Board Assembly, `C-9939-554` Flipper Power Supply.

## Ball Shooter Lane Feeder & Right Eject Hole (Lockup) (PDF page 50, `FIRE! 45`)
- `C-9638` assembly used for both Ball Shooter Lane Feeder (Solenoid `02A` = public `2`, `AE-23-800-03`)
  and Right Eject Hole / Lockup (Solenoid `06A` = public `6`, `AE-23-800-02`).

## Fireplug Assembly (PDF page 50, `FIRE! 45`)
- `C-11661` Fireplug Assembly mounted between the lower flippers:
  - Single coil `AE-23-800-06` (Solenoid `05A` = public `5`) drives a flat-cam (`03-8090`) alternating-
    latch plunger (`B-11662`) capped with `23-8623` Fireplug Bumper Rubber.
  - Each pulse alternates the post between UP (raised between flippers) and DOWN (retracted flush).
  - Microswitch with roller `5647-12073-06` (Switch `26`, `FIRE PLUG (down)`) closes when the post is
    down.

## Ball Trough Switch Assembly (PDF page 51, `FIRE! 46`)
- `B-8644` Ball Trough Switch Assembly holds three ball-trough microswitches (`54` left / #3, `55` mid /
  #2, `56` right / #1) plus the outhole switch (`10`) and outhole kicker (`B-8039`, Sol `01A` = public `1`).

## Ramp Lifting Mechanism (PDF page 52, `FIRE! 47`)
- `B-11304` Ramp Lifting Mechanism (two identical assemblies: Left Ramp `B-11502` and Right Ramp `B-11503`):
  - Raise coil `AE-24-900-02` (Left: Sol `03A` = public `3`; Right: Sol `07A` = public `7`) drives Lift
    Crank Assembly `A-11137` up until `01-8390` L Crank Lock mechanically latches the ramp raised.
  - Lower/release coil `SM-26-600-DC` (Left: Sol `04A` = public `4`; Right: Sol `05C` = public `29`)
    unlatches `A-11139` Armature / L Crank Lock so the ramp drops by gravity.
  - Microswitch `5647-12001-00` (Left: Switch `41`; Right: Switch `42`) closes when the ramp is down.

## Flames Tube, Flames Lamps, Window & Awning, and Ladder Ramp Motor (PDF page 54, `FIRE! 49`)
- `B-11492` Flames Tube Assembly: `14-7944` 10 rpm motor rotating `B-11498` Tube & Decal Assembly behind
  the playfield flame window.
- `B-11715` Flames Lamps Assembly: two `#1683` 28V lamps (`24-8771`) in sockets `24-8789` inside the
  flames tube, switched together with the `14-7944` motor by Solenoid `13` (`Flames/Motor Relay (P'fld)`).
- `B-11501` "Window" (& Awning) Assembly: two swinging windows with two `5647-12073-05` microswitches
  wired in parallel (normally open) to Switch `60` (`L & R Windows`).
- Ladder Ramp Motor Assembly (`B-11486`): `14-7944` 10 rpm motor (switched by Solenoid `09`, `Center Ramp
  Motor Relay`) driving `03-79030-1` Ladder Ramp Cam with two limit switches: `17-1012` (`59` Center Ramp
  Down) and `17-1074` (`63` Center Ramp Up).

## Cabinet Wiring Diagram (PDF page 63, `FIRE! 58`)
- Coin-door switches `7SW1`-`7SW8` on Column 1 (`1J8-1 GRN-BRN`) and Rows 1-8 (`1J10-9..1`): Plumb Bob
  Tilt (`1`), Ball Roll Tilt (`2` — drawn in generic cabinet diagram, listed `Not Used` in Fire! switch
  tables), Credit Button (`3`), Right/Center/Left Coin Chutes (`4-6`), Slam Tilt (`7`), High Score Reset (`8`).
- Diagnostic buttons on `1J14`: `7SW75` Advance (`-7`), `7SW74` Auto-Up/Manual-Down (`-6`), plus `7SW76`
  Memory Protect interlock on coin door.
- Cabinet Flipper Buttons (`SW-10A-48`) wired directly between `1J19-1`/`1J19-2` and `8J3-34`/`8J3-32`
  (playfield flipper coils `FL11630-50VDC`), with parallel lane-change leaf switches (`23`/`24`).
