# The Party Zone (Bally 1991)

- **Machine**: The Party Zone, Bally (Midway Manufacturing Co., subsidiary of WMS Industries Inc.),
  model `20004`, produced from 12 August 1991 to 28 February 1992, 3,862 units of both flipper builds (IPDB 1764 / OPDB `G5oBw-ML3Kw`).
- **Documents**: Operations Manual `16-20004-101` (August 1991), Operator's Handbook `16-20004-103A`
  (September 1991) and the factory's parts list, all from IPDB.

## Two flipper builds

Bally built the game with two flipper circuits. The first machines have conventional flippers, which the
August 1991 manual draws (p. 3-2): the cabinet button switches the coil, and the CPU only enables the
flippers with a relay. Later machines have the Fliptronic I board, which drives the coils for the ROM.
IPDB notes that "Some 'Party Zone' games are WPC Fliptronics generation of MPU", and `pz.c` warns not to
mix the ROMs: `F-4` belongs to the Fliptronic machine and `L-3` to the other.

This record is the Fliptronic machine: `pz_f4`, its community patch `pz_f5` and Zen Studios' `pz_f4pfx`.
The ROMs `L-1` to `L-3` and `D-1` to `D-3` have their own record,
`bally.the-party-zone-conventional-flippers.1991`. The rest of the hardware is the same: the three `L` ROMs
name and drive every other switch, coil, flasher, lamp and G.I. string as `F-4` does.

## Flippers

- Drive the cabinet buttons on public `112` (right) and `114` (left). PinMAME copies them into the
  matrix switches `11` and `12`, which the ROM still names `RIGHT FLIPPER` and `LEFT FLIPPER`.
- The ROM drives `45`/`46` (right power and hold) and `47`/`48` (left) while a ball is in play, and in
  test T.1. It drives nothing in attract mode or after a tilt.
- PinMAME makes the end-of-stroke inputs `111` and `113` itself. `pzGameData.invSw[11] = 0x05` cancels
  the complement that `wpc.c` applies to the flipper column, so the ROM sees them closed at rest, as
  the manual specifies for the contacts (p. 2.16, note 2), and open while the flipper is up.
- T.2 prints the board's wires: `F1` BLK-GRN/BLK, `F2` BLU-VIO/BLU, `F3` BLK-BLU/BLK, `F4` BLU-GRY/BLU.
  No manual for this build has been found, so the board's connector pins and the part numbers of its
  flipper coils are not recorded.
- There are no upper flippers: `115`-`118` and `33`-`36` are unfitted.

## What stays open

`spatial_placement`: only the places of the back popper (switch `41`, coil `1`) and the Comic's mouth (coil `6`);
see the spatial report.

## Where the documents disagree

- **G.I. strings 0 and 1**: Solenoid/Flasher Locations (p. 2.43) prints `01 Left Playfield` and `02 Red
  Playfield`. The ROM's T.6 test (`GI 0 RED ILLUM. WHT-BRN/BRN`, `GI 1 LEFT PFLD ILLUM. WHT-ORN/ORN`) and
  the table's script show the opposite: public GI `0` (Brown, `J120-1`, `Q18`) is the red string and GI
  `1` (Orange, `J120-2`, `Q10`) the left one. The brown wires on the machines go to red bulbs.
- **Bonus lamps 65-68**: Lamp Matrix (p. 2.38) and Lamp Locations (p. 2.39) print `Bonus 5X / 10X / 15X /
  20X`. The manual's rules (p. A-9) and the T.8 test give 2X, 4X, 6X and 8X.
- **Slingshot switches 73-74**: Switch Matrix (p. 2.40) prints `Left Ozone` / `Right Ozone`. Switch
  Locations (p. 2.41), T.1 and the script show that they are the slingshots.
- **Back popper coil (1)**: the Operations Manual prints `AE-26-1200`, the Handbook (p. 4) `AE-26-900`.
- **Head motor (23, 24)**: pages 2.42 and 2.43 print `AE-26-1500` on 23 and `A-14766` on both. The
  schematics (pp. 3-5, 3-6) show that `J126-7` (23, on/off) and `J126-8` (24, direction) go to the
  driver board `A-14768`, which runs the one 12 V motor `14-7968`.

## Mechanisms

- **Captain B. Zarr's head and jaw (`A-14756`)**: a 12 V DC motor (`14-7968`) turns the head to follow
  the ball. `23` switches it on and `24` sets the direction (1 = left). Three slotted optos (`5490-12451-00`)
  on `A-14766` read seven positions, 0 at the far right, 3 at the front, 6 at the far left. PinMAME's
  `invSw[5] = 0x07` inverts `51`-`53`, so public `0` is a clear beam. Test T.12 gives the raw code
  (opto 3, 2, 1) and the public levels (`51`, `52`, `53`) of each position:
  `0 = 100 / (1,1,0)`, `1 = 000 / (1,1,1)`, `2 = 110 / (1,0,0)`, `3 = 111 / (0,0,0)`,
  `4 = 011 / (0,0,1)`, `5 = 001 / (0,1,1)`, `6 = 101 / (0,1,0)`. Between 1 and 2 PinMAME's
  `pz_handleMech` passes through one more code (raw `010`, public `(1,0,1)`). Coil `3` (`AE-26-1500` in
  `A-15008`) pulls the jaw open; a spring closes it.
- **Trough**: three balls. A drained ball closes the outhole `75`; coil `9` kicks it into the trough, where
  the balls rest on `76`, `77` and `78`, one ball apart, from the right. Coil `10` serves the ball at `76`
  to the shooter lane (`61`).
- **Ozone ramp and back popper (`A-14860`, `A-14863`)**: a ball up the left ramp passes `72` at the entrance
  and `31` at the top and drops into the popper behind the playfield's rear edge (`41`). Coil `1` throws it
  onto the wire ramp `12-6984` to the left inlane.
- **Cosmic Cottage and right popper (`A-14930`, `D-11335-4`)**: a ball through the cottage passes `71` and
  `85` and falls into the right popper (`42`). Coil `2` throws it onto the right wire ramp to the right
  inlane.
- **D.J. eject (`B-9361-R-1`)**: the saucer `67` under the head; coil `4` kicks the ball out.
- **Supersonic Robotic Comic (`A-14983`)**: the head on the back panel at the right. Coil `6`
  (`AE-30-2000`) moves its jaw, the lamps `83`, `84` and `85` stand behind it at the top, the left and the
  right ear, and flasher `20` lights it from below. The place of the mouth is observed only: photographs of two
  groups of machines do not fix it closely enough, and the drawing ends its callout on the box behind the head.
- **Dancing Dummy (`A-14808`, `A-14803`)**: coil `5` (`AE-26-1200`) pushes a rod that makes the jointed
  dummy at the upper left bounce.
- **Jet bumpers and slingshots**: `43`, `44`, `45` fire `11`, `12`, `13`; `73`, `74` fire `15`, `16`. The bumper
  caps hold the lamps `75`-`77`.

## Lights

- The playfield has 54 G.I. bulbs, eighteen to a string: 45 in holes and nine on brackets behind the
  target banks. The red string (GI `0`), for the Big Bang show, is spread over the whole playfield and
  has red #44 bulbs; the strings `1` (left) and `2` (right) have clear ones. The strings `3` and `4` light
  the backbox and the coin door.
- Flashers `17`, `18`, `20`, `21`, `22`, `26`, `27` and `28` have one more bulb in the backbox. `19` (two bulbs,
  one of them under an insert) and `25` (one bulb under the insert behind the bumpers) do not.
- Flasher `17` stands at the foot of the cottage, `18` in the red tail of the toy rocket, `21` under the
  Ozone dome on the back panel, and `28` under the head.
