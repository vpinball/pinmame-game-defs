# The Party Zone (Bally 1991) — Mechanisms, Assemblies & Service Tests (Manual pp. 1-26, 1-35, 2.3-2.5, 2.16, 2.21-2.23, 2.25-2.32)

Source: `Bally_1991_Party_Zone_Manual.pdf`, PDF pages 40, 49, 65-67, 78, 83-85, 87-88, 90-94.
Transcribed visually from the rendered scans.

## Backbox Assembly (p. 2.3 / PDF p. 65)

- Item 2: `B-10686-1` Knocker & Bracket Assy. (coil `AE-23-800`, p. 2.22).
- Item 6: `A-12697-1` Power Driver Assembly.
- Item 7: `A-12738-20004` WPC Sound Board.
- Item 8: `A-12742-20004` WPC CPU Board.
- Item 12: `A-14039` Dot Matrix Controller Board.
- Item 13c: `5901-12784-00` Dot Matrix Display/Driver Bd. (128x32 DMD on Insert Board `20004-IN`).

## Major Playfield Mechanisms

- **Ball Trough & Outhole** (pp. 2.4, 2.25 / PDF pp. 66, 87): 3-ball game. `A-8039-3` Outhole Assy. (coil `AE-27-1200`, Sol 9; switch `5647-12133-12` `A-10417`, Sw 75); `B-8925` Ball Trough Switch Plate Assembly carrying Trough 1 (`5647-12693-08` `A-11680`, Sw 76), Trough 2 (`5647-09957-00`, Sw 77), Trough 3 (`5647-09957-00`, Sw 78); `C-9638` Ball Shooter Assy. with `B-9362-L-2` Coil & Bracket Assy. (coil `AE-26-1200`, Sol 10 Ball Release).
- **Flippers** (p. 2.16 / PDF p. 78): `C-13174-L` (Left) and `C-13174-R` (Right) Flipper Assemblies, dual-wound `FL-11630` (Red) coils with EOS switch `03-7811` (Note 2: "The tip of the EOS Switch must travel 0.150 (+.010, -.000) inch, before the contacts fully open, with the flipper in the actuated position.").
- **Jet Bumpers (3)** (p. 2.4, 2.18): Three `A-12842-4` Jumper Bumper Assemblies (Left Sw 43 / Sol 11, Right Sw 44 / Sol 12, Bottom Sw 45 / Sol 13; coils `AE-26-1200`, switches `SW-1A-187` `B-13267`, lamps 75-77 `#555` `A-14271`).
- **Slingshots (2)** (p. 2.21 / PDF p. 83): `B-12665` Kicker Arm (Slingshot) Assemblies with `B-11203-R-1` (Left, Sol 15) and `B-11203-L-1` (Right, Sol 16), coils `AE-26-1500`, switches `SW-1A-114` `A-4834-H` (Sw 73 Left, Sw 74 Right).
- **Back Ball Popper (Ozone / Rocket Ramp Exit)** (p. 2.26, 2.28 / PDF pp. 88, 90): `A-14863` Ball Popper Assembly mounted on `A-14909` Back Panel Assembly, coil `AE-26-1200` (Sol 1), microswitch `5647-12693-24` (Sw 41). Balls climb the left Ozone ramp (`A-14860`, Sw 72 Enter Left Ramp, Sw 31 Back Ramp Switch) into the Back Ball Popper, which launches them onto wire ramp `12-6984` back to the left inlane.
- **Right Ball Popper (Cosmic Cottage / Comic Shot)** (p. 2.22 / PDF p. 84): `D-11335-4` Ball Popper Assembly (note p. 2.4 prints `D-11335-2`), coil `AE-26-1200` (Sol 2), switch `SW-1A-167` `A-11657` (Sw 42). Fed by Cosmic Cottage (`A-14760`, Sw 71 Cottage Entrance, Sw 85 2nd Cottage Switch; `#906` flasher `A-14495` Sol 17) or the direct Comic shot.
- **D.J. Eject (Request Time Hole)** (p. 2.23 / PDF p. 85): `B-9361-R-1` Ball Eject Assembly with `B-9362-L-2` Coil & Bracket Assy. (coil `AE-26-1200`, Sol 4; switch `5647-12133-11` `A-9381-R`, Sw 67).
- **Captain B. Zarr Rotating Head & Jaw** (pp. 1-35, 2.30-2.31 / PDF pp. 49, 92-93): `A-14756` Captain B. Zarr Assembly combines `A-14759` Bracket & Motor Assy. (`14-7968` 12V DC motor driven via `A-14768` High Driver Board by Sol 23 Head On/Off and Sol 24 Head Direction; `03-8580` Opto Switch Actuator rotating past `A-14766` Motor Opto Switch board with 3 optos Sw 51-53) and `A-15008` Head Mechanism Assembly (`AE-26-1500` coil Sol 3 D.J. Mouth pulling jaw actuator rod `12-6987-1` to open Captain B. Zarr's jaw). T.12 Head Test (p. 1-35) prints:
  - Sample Dot Matrix Display: `POSITION 0`, `OPTOS` top row `100` (expected), bottom row `100` (actual, digits labeled right-to-left or top-to-bottom as `Opto 1`, `Opto 2`, `Opto 3`), `MOUTH OPEN/CLOSED`, `ERROR-XX/NO ERROR`.
  - `Head Position Movement` diagram: 7 positions around an arc from `6` (far left, `L`) through `5`, `4`, `3` (`Front`), `2`, `1` to `0` (far right, `R`).
- **Supersonic Robotic Comic Mouth** (p. 2.26, 2.29 / PDF pp. 88, 91): `A-14983` Mandible Mechanism Assembly mounted on Back Panel `A-14909`, coil `AE-30-2000` (Sol 6) actuating `03-8599` Robotic Comic Jaw. Three `#555` lamps on `A-14767` 3-Lamp Board (Lamps 83-85, Comic 1-3).
- **Dancing Dummy** (p. 2.32 / PDF p. 94): `A-14808` Dancer Mechanism Assembly (`AE-26-1200` coil Sol 5, push rod `A-14882`) bouncing `A-14803` Dancing Dummy Assembly (articulated arms and legs on pivot pins). No switch feedback.
