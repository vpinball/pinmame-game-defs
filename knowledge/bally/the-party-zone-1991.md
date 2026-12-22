# The Party Zone (Bally 1991)

Coverage: **partial** — full controller, switch, solenoid, flasher, lamp, G.I., display,
wiring, polarity, and mechanism definition curated from the Bally Operations Manual
(`16-20004-101`, August 1991), Operator's Handbook (`16-20004-103A`, September 1991), IPDB 1764,
pinned PinMAME (`46e1a01a`), six `pz_f4` LibPinMAME service-test harness runs, and the retained
VPX table (`2090989069_PartyZone(1991)SG1bsoNMod.vpx`).

## Identity and Hardware Editions

- **Machine**: The Party Zone, Bally (Midway Manufacturing Co., subsidiary of WMS Industries Inc.),
  Model `20004`, August 1991 (production Aug 12, 1991 – Feb 28, 1992; 3,862 confirmed units per
  IPDB 1764 / OPDB `G5oBw-ML3Kw`).
- **Two flipper hardware builds**: Most Party Zone machines shipped with conventional WPC-DMD
  relay-switched flippers (ROMs `L-1`, `L-2`, `L-3`, and community LED-ghost patches `D-1`, `D-2`,
  `D-3`), matching the August 1991 manual's Flipper and Lane Change Circuit (p. 3-2). IPDB notes
  that *"Some 'Party Zone' games are WPC Fliptronics generation of MPU"*, and `pz.c` warns that
  `F-4` is intended for the Fliptronic solid-state flipper system and must not be used on
  conventional-flipper games (`L-3` instead). Although `wpc.h` aliases both `wpc_mDMDS` and
  `wpc_mFliptronS` to `wpc_dmdS` and all nine PinMAME drivers share `pzGameData`, the six `L-x`/`D-x`
  drivers are marked `physical_compatibility: "different"` under this Fliptronic root record (and
  relay-manual `J109-5`/`J109-7` wiring is not asserted on Fliptronic coils `45-48`). These six
  `different` drivers block `author_ready` promotion until the conventional-flipper build is split
  into its own record (`driver_mapping` in `coverage.missing`).
- **PinMAME contract (`pz.c`)**: All nine drivers share `pzGameData` (`GEN_WPCFLIPTRON`, `0x8`,
  `FLIP_SWNO(12,11) | FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)`). Consumers drive Fliptronic button
  addresses `112` (lower right) and `114` (lower left); PinMAME copies them into matrix switches
  `11` and `12` and synthesizes EOS bits `111`/`113` from `core_getSol(sLRFlip/sLLFlip)` (46/48).
  `pzGameData.invSw[11] = 0x05` masks bits 0 and 2 (`111` and `113`), cancelling `wpc.c`'s
  `WPC_FLIPPERS` complement so the ROM sees `111`/`113` closed at rest (active in the T.1 grid at
  public `0`, opening while the flipper is held; T.1 prints `BLK-GRN BLK` and `BLK-BLU BLK`); manual
  p. 2.16 note 2 likewise specifies EOS contacts that open at full flipper stroke (`normally_closed = true`). Upper
  flipper positions `115-118` and `33-36` are unfitted.

## Settled Manual Discrepancies (Device Notes, Not Conflicts)

- **G.I. strings 0 and 1 swapped in manual**: Solenoid/Flasher Locations (p. 2.43) prints `01 Left
  Playfield` and `02 Red Playfield`. Both `pz_f4` T.6 General Illumination (`GI 0 = RED ILLUM.
  WHT-BRN/BRN`, `GI 1 = LEFT PFLD ILLUM. WHT-ORN/ORN`, `GI 2 = RT. PFLD ILLUM. WHT-YEL/YEL`,
  `GI 3 = LOWER BACK. ILLUM. WHT-GRN/GRN`, `GI 4 = UPPER BACK. ILLUM. WHT-VIO/VIO`) and the VPX
  script (`UpdateGI 0 = aGiRed`, `1 = aGiLeft`, `2 = aGiRight`) prove that public GI `0` (Brown,
  `J120-1`, `Q18`) is the Red Playfield string (pulsed during Big Bang) and GI `1` (Orange,
  `J120-2`, `Q10`) is Left Playfield.
- **Bonus multiplier lamps 65-68**: Lamp Matrix (p. 2.38) and Lamp Locations (p. 2.39) print
  `Bonus 5X / 10X / 15X / 20X`, whereas the manual's own Rules (p. A-9) and `pz_f4` T.8 Single
  Lamps (`BONUS - 2X`, `BONUS - 4X`, `BONUS - 6X`, `BONUS - 8X`) prove they are 2X, 4X, 6X, 8X.
- **Slingshot switches 73-74**: Switch Matrix (p. 2.40) misprints `Left Ozone` / `Right Ozone`;
  Switch Locations (p. 2.41), T.1 Switch Edges (`LEFT SLING` / `RIGHT SLING`, firing coils 15/16),
  and the VPX script prove they are Left and Right Slingshots.
- **Back Ball Popper coil (Sol 01)**: Operations Manual (pp. 2.28, 2.42, 2.43) prints `AE-26-1200`;
  Operator's Handbook (p. 4) prints `AE-26-900`.
- **Head Motor outputs (Sol 23-24)**: Pages 2.42/2.43 misprint `AE-26-1500` on Sol 23 and `A-14766`
  on Sol 23-24. Schematics `A-14768` (p. 3-5) and Solenoid Wiring (p. 3-6) prove both `J126-7`
  (Sol 23 Enable) and `J126-8` (Sol 24 Direction) drive the `A-14768` High Current Driver Board
  controlling the single `14-7968` 12V DC head motor.

## Mechanisms and Recreation Behavior

- **Captain B. Zarr Rotating Head & Jaw (`A-14756`)**: A 12V DC bidirectional motor (`14-7968`)
  driven by `A-14768` (Sol 23 On/Off, Sol 24 Direction) turns Captain B. Zarr's head to track the
  ball across 7 discrete positions (`0` far right, `3` center/front, `6` far left) read by three
  slotted optos (`5490-12451-00`) on `A-14766` (Sw `51-53`). PinMAME's `invSw[5] = 0x07` inverts
  `51-53` so public `0` is raw closed and triggers T.1 Switch Edges (`HEAD OPTO. - 1..3` on `1 -> 0`).
  `pz_f4` T.12 Head Test (`party-zone-pz_f4-head-test.json`) verifies all seven positions in raw
  `(Opto 3, Opto 2, Opto 1)` order and public `(51, 52, 53)` switch levels:
  `0 = 100 / (1,1,0)`, `1 = 000 / (1,1,1)`, `2 = 110 / (1,0,0)`, `3 = 111 / (0,0,0)`,
  `4 = 011 / (0,0,1)` (with `MOUTH OPEN`), `5 = 001 / (0,1,1)`, `6 = 101 / (0,1,0)`. Between
  Positions 1 and 2, PinMAME's `pz_handleMech` also traverses an eighth transitional band
  (`trick 24..35`: raw `010`, public `(51,52,53) = (1,0,1)`).
  Sol 3 (`AE-26-1500` in `A-15008`) pulls the jaw actuator rod to animate Captain B. Zarr's mouth.
- **Ball Trough & Outhole**: 3-ball trough (`75` Outhole -> Sol `9` -> `78`/`77`/`76` -> Sol `10`
  Ball Release -> `61` Shooter Lane).
- **Back Ball Popper (`A-14863`)**: Left Ozone ramp (`72`, `31`) feeds `41` -> Sol `1` launches onto
  wire ramp `12-6984` to the left inlane.
- **Right Ball Popper (`D-11335-4`)**: Cosmic Cottage (`71`, `85`) and Comic shots feed `42` -> Sol
  `2` launches onto the right wireform to the right inlane.
- **D.J. Eject (`B-9361-R-1`)**: Center Request Time saucer (`67`) -> Sol `4`.
- **Supersonic Robotic Comic Mouth (`A-14983`)**: Back-panel jaw driven by Sol `6` (`AE-30-2000`),
  lit by Comic 1-3 (`83-85`) on `A-14767`.
- **Dancing Dummy (`A-14808` / `A-14803`)**: Upper-left articulated dummy bounced by Sol `5`
  (`AE-26-1200`).
- **Jet Bumpers (3) & Slingshots (2)**: `43->11`, `44->12`, `45->13` (with cap lamps `75-77`);
  `73->15`, `74->16`.

## Remaining Blockers (`coverage.missing`)

1. `driver_mapping`: The six conventional relay-flipper drivers (`pz_l1`..`pz_l3`, `pz_d1`..`pz_d3`)
   are marked `physical_compatibility: "different"` under the `pz_f4` Fliptronic root and must be
   split into a separate non-Fliptronic physical record before this record can be promoted to
   `author_ready`.
2. `spatial_placement`: Trough switches 76-78 (`cvpmBallStack`), 55 playfield matrix lamps (insert
   overlays without bulbs), Comic lamps 83-85 (parked `Flasher` sprites), 8 playfield flashers
   (non-bulb glow lights), and Red Playfield G.I. string 0 (no bulb meshes) remain unplaced, and
   existing table placements are `observed` pending a factory-drawing callout check.
3. `variant_differences`: Full service-test runs cover `pz_f4`; the remaining ROM variants
   (`pz_f4pfx`, `pz_f5`, `pz_l1`..`pz_l3`, `pz_d1`..`pz_d3`) have not yet been compared
   address-by-address.
