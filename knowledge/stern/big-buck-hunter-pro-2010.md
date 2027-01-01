# Big Buck Hunter Pro (Stern, 2010)

Coverage: **partial - every address, name, wire, mechanism and firmware revision is settled; some places, mostly in the trough, along the edges, on the back panel and above the playfield, are observed only**

## Identity and sources

This is Stern's S.A.M. machine of January 2010 (IPDB 5513, OPDB `G4N6n-MLxER`) with a 128x32 dot-matrix display. The drivers `bbh_140`, `bbh_150`, `bbh_160` and `bbh_170` are firmware revisions of this one machine. There is no Premium or Limited Edition.

Only part of the service manual has turned up, a scan of 41 pages with the assemblies and parts and without the switch, lamp and coil charts. The gaps are filled this way:

- The names and wire colours of all switches, coils and lamps come from the ROM's own tests, run on V1.6.
- The connector pins that every S.A.M. board shares come from the manual of a later machine with the same boards.
- Runs of the ROM show what it does with the switches, the Buck's motor and the Elk.
- Owners' photographs show how the Buck and the Elk are built.

Some letterings in the manual's drawings are left over from other games, such as D-10 and Q15 on the Elk's assembly and Q5, Q12 and Q30 on the up/down posts. The ROM's names decide.

## Balls, trough and shooter

Four balls rest in the trough. Roller microswitches 18, 19 and 20 report the three to the left, and the dual opto at the up-kicker reports the fourth (21) and a ball stuck on top of it (22). Coil 1 lifts the ball at 21 into the shooter lane, where it holds switch 23. The player plunges it, or coil 2 fires it. As the ball leaves the lane, the ROM raises the post at the top of the orbit (coil 23), so that it falls into the top lanes.

## The running Buck

A Buck runs across the playfield on a track while the player shoots at it.

| Address | Part |
| --- | --- |
| Coil 5 | relay that selects the direction: on for out, off for back |
| Coil 4 | motor on, out to the left (with coil 5 on) |
| Coil 3 | motor on, back to the right (with coil 5 off) |
| Switch 71 | home, at the right end beneath the Deer Blind |
| Switch 72 | away, at the left end |
| Switches 37 and 45 | two optos on a slotted disk on the motor's lead screw |
| Switch 1 | a hit on the Buck |

The ROM runs the motor until the switch at the end closes, and the disk's slots tell it how far the Buck has gone. If a move does not arrive, it tries four times. It looks for the home switch at power-up, so a recreation has to start with 71 closed, open it as the Buck leaves, pulse 37 and 45 while it moves and close 72 or 71 at the end. While 71 stays closed during a game, the ROM keeps switching coil 4 on.

Both retained tables leave the motor out. They move their Buck after the lamps of its path and never work 37 and 45. That plays, but it is not what the machine does.

The Buck's figure hangs loose on the carriage, and a hit swings a metal plate against a contact that travels along (switch 1). Five inserts in the shape of shotgun shells, lamps 16 (shell 5, left) to 20 (shell 1, right), lie along the track. A hit collects a shell, and the display asks for all five for a multiball. In the probes the shell was 1 or 2 with no clear link to the order of the hits, so how the ROM picks it is open.

The Buck Motor Test is in the ROM's service menu: press Back and then Select to get to the icons, then DIAG, GAME-SPECIFIC TESTS (four steps with Plus) and the Buck's menu. In the test, each press of Select moves the Buck to the other end.

## The Elk

The Elk is a figure on a platform that a flipper mechanism turns into the way of a ball coming round the left orbit. Spelling E-L-K with 25, 28 and 33 starts a hurry-up, and the left orbit collects it and starts Elk Multiball. The ROM then holds the Elk out with a train of short pulses on coil 14.

The mechanism has an end-of-stroke contact on dedicated input D-16, public 85. It is closed while the Elk is in and opens when the Elk is all the way out. A ball that hits the Elk knocks it back, the contact closes, and the ROM scores the jackpot. So a recreation holds public 85 at 1, sets it to 0 when the Elk has swung out and back to 1 when a ball hits it. Public 86 must stay at 0, because PinMAME copies it into 85.

## Ram, Bird, posts, ramp and the rest

- **Ram.** A ball in front of the Ram interrupts the opto 34, and the ROM throws the Ram forward with coil 12 at once. Hits light double scoring.
- **Bird.** Target 35 stands behind an up/down post (coil 7), and hits count down to Bird Multiball. In the probe the ROM fired the post with the first two hits and not with the third. The opto 43 across the shot did nothing by itself in the probe. Lamps 27 to 30 light four bird figures that stand one above the other.
- **Left ramp.** The gate at the entrance is 5. The gate at the exit, 14, carries the Moose.
- **Jugs.** Targets 40, 41 and 42 at the left edge give a mystery award.
- **B-U-C-K.** Targets 38, 36, 10 and 39 raise the Buck's jackpot.
- **Spinner.** Switch 44 closes once a turn. The spinner has no motor.
- **Bumpers.** Coil 9 goes with switch 30 (left), 10 with 31 (right) and 11 with 32 (bottom). The retained tables pulse 32, 30 and 31 instead and so fire the wrong coils.
- **Slingshots.** Coil 17 with 26 and coil 18 with 27. Each has two blade switches on its one address.
- **Flippers.** Coils 15 and 16 with buttons 84 and 82 and normally closed end-of-stroke contacts 83 and 81.

Coil 8 runs an optional shaker motor and coil 24 an optional coin meter.

## Lamps

The ROM's test names the inserts 3 to 26 (not 4, 12 and 13), 31 to 59 (not 34, 36, 37, 44, 48, 56 and 58), 63 and 65 to 70, the cabinet buttons 1 and 2, the birds 27 to 30 and the bumper caps 60 to 62. The attract mode drives 78 of the 80 addresses, those without a lamp included, so a driven address says nothing about a fitted lamp.

The flash lamps are coils 19 (two between the bumpers), 20 and 22 (the ramp's domes), 21 (Bird), 25 (left side), 26 (Deer Blind), 27 (Ram), 29 (right side), 31 and 32 (slingshots). Pinned PinMAME also types coil 28 as a bulb; the game has no such output.

One relay switches the general illumination, public G.I. 0. Its record has 38 lamps: 31 sockets in the playfield, two reflector lamps and five in the back panel.

## Address notes

- Public 73 to 80 are no inputs of this board. Held in the ROM's switch test, none of them shows up. Version 1.10 of the table writes 73, 75 and 79 without effect.
- PinMAME publishes a synthetic game-on state as solenoid 33. It knows the address for it in V1.7 only.
- Public 51 to 66 belong to auxiliary boards that this game does not have.
- Held in the switch test, the flipper buttons 84 and 82 show the name of the end-of-stroke contact, because PinMAME copies the button into that bit.

## Placements

`tools/big_buck_hunter_register.py` measures the places. Every page is fitted to the table's flat picture of the playfield:

| Page | Controls | Worst residual | Worst leave-one-out |
| --- | ---: | ---: | ---: |
| photograph 1 of a playfield from above | 51 | 0.0067 | 0.0077 |
| photograph 2 of a playfield from above | 49 | 0.0065 | 0.0074 |
| photograph 3 of a playfield from above | 49 | 0.0034 | 0.0039 |
| photograph 4 of a playfield from above | 49 | 0.0049 | 0.0053 |
| the underside of machine 1 | 31 | 0.0098 | 0.0146 |
| the underside of machine 2 | 27 | 0.0142 | 0.0187 |
| the underside of machine 3 | 28 | 0.0166 | 0.0192 |
| the manual's drawing of the top (PDF page 31) | 53 | 0.0123 | 0.0129 |
| the manual's drawing of the underside (PDF page 32) | 64 | 0.0182 | 0.0193 |

A place counts as validated when two independent sources put it at the same point within .025, for example the table's object and a drawing, or the undersides of two machines. Parts above the board were also located with eight photographs of five machines: the bumpers, the flippers, four domes, the spinner and the Deer Blind.

These places are observed only, because one weak source gives them:

| Parts | Source | What would settle it |
| --- | --- | --- |
| Trough switches 18 to 22 and up-kicker 1 | the drawing of the top, beyond its controls | undersides whose controls enclose the trough |
| Gates 5 and 14, lane switches 6, 13 and 23, launcher 2 | the table | photographs of two machines with the parts in view |
| The Buck's contact 1, Bird 35 and 43, jugs 40 and 42, bird lamps 27 to 30 | the table | photographs from above of two machines |
| The Buck's motor (3, 4, 37 and 45) and relays 5 | the drawing of the underside | undersides without the cover over the motor |
| The Ram's slot (34 and 12), slingshot switches and coils | the drawing of the underside | reads on two undersides |
| Post 23 and 16 sockets of the general illumination | the drawing of the underside, mostly beyond its controls | undersides with controls out to the edges |
| The left dome 20 and two reflector lamps | the drawing of the top | photographs from above of two machines |
| The lamp of the Deer Blind (26) | photographs, which show the hut and not the lamp | a photograph of the lamp |
| Five lamps of the back panel | the panel's drawing | a photograph of the panel with controls on both sides |

The parts list has four reflectors and the drawing shows two; the others have no place here.

## Firmware

The tables of names in the four images are the same. The tests and probes ran on V1.6, and V1.7's switch test prints the same names. The V1.7 image in the library differs from the one PinMAME pins, so nothing here rests on that revision alone.
