# CSI: Crime Scene Investigation (Stern, 2008)

Coverage: **partial - every address, name, wire, mechanism and firmware revision is settled; some places, mostly in the trough, along the edges, in the rear and above the playfield, are observed only**

## Identity and sources

This is Stern's S.A.M. machine of November 2008 (IPDB 5348, OPDB `GRokz-ML8oW`, model I-00A2), designed by Pat Lawlor, with a 128x32 dot-matrix display. The drivers `csi_102`, `csi_103`, `csi_104`, `csi_200`, `csi_210`, `csi_230` and `csi_240` are firmware revisions of this one machine. There is no Premium or Limited Edition.

Stern's own manual file has 74 pages, and its switch, lamp, coil and illumination charts are missing. The copies at IPDB and archive.org lack them too. The gaps are filled this way:

- The names and wire colours of all switches, coils and lamps come from the ROM's own tests, run on V2.4.
- The connector pins that every S.A.M. board shares come from the manual of a later machine with the same boards.
- Runs of the ROM show what it does with the switches, the skull and the centrifuge.
- A player's rule sheet says what the shots are for.
- Owners' photographs show the undersides of two machines.

Owners report that Stern has sent the missing switch chart on request, so a complete manual may still turn up.

Two letterings in the manual are left over from another game: Q7 and Q8 on the slingshots. The ROM's test fires them with 17 and 18.

## Balls, trough and shooter

Four balls rest in the trough. Roller microswitches 18, 19 and 20 report the three to the left, and the dual opto at the up-kicker reports the fourth (21) and a ball stuck on top of it (22). Coil 1 lifts the ball at 21 into the shooter lane, where it holds switch 23. The player plunges it, or coil 2 fires it. The skill shot is the hole of switch 36 at the right rear.

## The skull

The skull in the left rear corner moves up and down on a guide rod.

| Address | Part |
| --- | --- |
| Coil 29 | motor |
| Coil 32 | relay that selects the direction: off for up, on for down |
| Switch 12 | 0 while the skull is down |
| Switch 11 | 0 while it is in the middle |
| Switch 10 | 0 while it is up |
| Switch 37 | opto at the upper end of the center ramp |
| Switches 8 and 9 | a ball in the left or the right eye |

The motor turns a cam with three microswitches. Their bits are 0 at their own position and 1 elsewhere. So a recreation starts with 12 at 0 and 11 and 10 at 1. As the skull leaves a position it sets that bit to 1, and as it arrives it sets the next one to 0. The ROM runs the motor until the position it wants reads 0. With all three at 1 the motor never stops.

The center ramp leads to the skull. A first shot lights a lock and brings the skull up, and the next ones drop a ball into an eye. When both are full the skull lets the balls out, and they roll through a gate into the bumpers. Every further Skull Multiball needs more ramp shots. The retained table locks the balls in the middle position and lets them out at the top.

The Skull Motor Test is in the ROM's service menu under DIAG, GAME-SPECIFIC TESTS.

## The centrifuge

The centrifuge is a round pen whose floor is a spinning rubber-covered disk. The ball enters through the opto 33, and the ROM switches on coils 6 and 27 together, the motor and its relay. The ball flies round the wall and passes 34 once a turn.

- The display counts the turns down from 70 to 0. A recreation has to pulse 34 once for each turn, quickly at first and then more slowly.
- In the probe the motor ran for 8.4 seconds, with short gaps that followed the turns, and stayed off after that while the turns still counted.
- At 0 the display says CENTRIFUGE LOCK IS READY. The next ball is held: at its second pulse of 34 the ROM raises the post 12 in the entrance. The motor stays off.
- The post stayed up for 7.8 seconds in the probe and went down as the next ball was served.

The rule sheet describes what follows: the player spins the locked ball by pumping the flipper buttons, and a hit on the post or the end of a timer starts the multiball. No run shows that part.

The entrance opto sits on clear plastic brackets. Owners report that the motor spins without a ball when the pair loses its alignment.

Nothing names the part behind switch 34. Each of the two amplifier boards below the playfield serves two opto pairs on other Stern machines of these years. Three pairs are known here (33, 37 and 40), so 34 may be the fourth.

## The microscope

A loop at the right leads below a plastic microscope. Lane switches 5 and 6 stand at its two entrances and the opto 40 below the lens. When the ball interrupts 40, the ROM holds it with the magnet 3 and lets it go again. Coil 28 is the flash lamp there.

Three LEDs sit in the lens, public lamps 86 (blue), 87 (green) and 88 (red). They hang on an auxiliary board, and PinMAME publishes their brightness as the value. The colour tells which evidence counts. Five pieces of one colour light Microscope Multiball.

The fifteen inserts between the flippers show the evidence in three rows of five.

## Orbits, bumpers and the A/V Lab

- **Posts.** Two posts stand in the loop at the rear, coil 5 on the left and 30 on the right. They turn a ball into the bumpers or into the hole 36. In the probe the ROM raised 5 for the right orbit (39) and both for the left spinner (7). The retained table leaves 30 out.
- **A/V Lab.** The hole 36 is the skill shot, the morgue and the A/V Lab. Coil 13 lifts the ball onto a wire ramp that ends at the return lanes on the left.
- **Bumpers.** Coil 9 goes with switch 30 (top), 10 with 31 (right) and 11 with 32 (left). They feed the small flipper. The photographer's figure beside them carries a 12 V lamp behind its camera, the third lamp of coil 22.
- **Spinners.** 7 on the left builds the suspect's face for Suspect Shakedown, and 38 on the right counts for Fingerprint Frenzy. Each spinner carries a billboard with a small lamp (20 left, 21 right) and a flash lamp below an amber light hat (26 left, 31 right).

## Saucer, targets and lanes

- **Bullet saucer.** The ball holds 35, the ROM gives the award and flashes 25, and coil 4 kicks the ball out. The lamp 46 lights the plastic bullet above.
- **Bullet targets.** 1 beside the saucer, 49 left of the centrifuge, 44 and 45 at the right, 41 in the microscope's loop. All five light Ballistics at the saucer.
- **D-N-A.** The drop targets 4, 3 and 2 at the left edge. Coil 7 lifts all three. The word lights the Lab award at the saucer.
- **C-S-I.** The return lanes 51 (C) and 25 (S) on the left and 28 (I) on the right raise the bonus multiplier. The ROM's names for the two on the left are LEFT RETURN LANE -S for 51 and LEFT RETURN LANE for 25.
- **Outlanes.** 24 and 29.
- **Slingshots.** Coil 17 with 26 and coil 18 with 27. Each has two blade switches on its one address.

## Flippers

Coils 15 and 16 drive the lower flippers with buttons 84 and 82. Coil 14 drives the small flipper at the left, with the second contact of the left button on 88, so a consumer sets 84 and 88 together. The normally closed end-of-stroke contacts are 83, 81 and 87. The retained table moves the small flipper with coil 15 and leaves 14 unbound.

Coil 8 runs an optional shaker motor and coil 24 an optional coin meter.

## Lamps

The ROM's test names the lamps 1 to 80 and 86 to 88; 81 to 85 are NOT USED. Lamps 31 to 33 light the skull, the centrifuge and the microscope.

The flash lamps are coils 19 (two domes on the slingshots), 20 (two at the centrifuge), 21 (three at the skull), 22 (three at the bumpers), 23 (two domes in the back panel), 25 (bullet), 26 and 31 (spinners) and 28 (microscope). Only two of the three lamps of 21 are identified. The third is probably the one under the red dome at the upper left corner.

One relay switches the general illumination, public G.I. 0. Its record has 38 lamps: 23 sockets in the playfield, five reflector lamps and ten in the back panel. The list comes from the drawings, because the chart is missing. Two more openings in the drawing, a large round one and a long one near switch 14, are not identified and not counted.

## Address notes

- Public 73 to 80 are no inputs of this board. Held in the ROM's switch test, none of them shows up.
- PinMAME publishes a synthetic game-on state as solenoid 33. It knows the address for it in V2.4 only.
- Public 51 to 66 belong to auxiliary coil boards that this game does not have.
- Held in the switch test, the flipper buttons show the name of the end-of-stroke contact, because PinMAME copies the button into that bit.
- In the coil test, selecting 6 also switches 27 on. Selecting 29 runs the skull's motor, and while no position switch answers, the test stays at 29 for two more steps.
- Switch 2 is the letter A of D-N-A and 4 is the D. The step labels of the gameplay probe have the two the other way round; the ROM's names decide.
- When the ROM misses a ball it fires all coils in turn. Two of the probes show that.

## Placements

`tools/csi_register.py` measures the places. Every page is fitted to objects of the retained table:

| Page | Controls | Worst residual | Worst leave-one-out |
| --- | ---: | ---: | ---: |
| the front half of machine 1's underside | 22 | 0.0164 | 0.0231 |
| the front half of machine 2's underside | 27 | 0.0170 | 0.0222 |
| the rear half of machine 1's underside | 13 | 0.0167 | 0.0201 |
| the rear half of machine 2's underside | 14 | 0.0158 | 0.0187 |
| the manual's drawing of the top (PDF page 6) | 25 | 0.0136 | 0.0171 |
| the manual's drawing of the underside (PDF page 7) | 36 | 0.0116 | 0.0130 |

A place counts as validated when two independent sources put it at the same point, for example the table's object and the drawing of the underside, or the drawing and a photograph.

These places are observed only, because one weak source gives them:

| Parts | Source | What would settle it |
| --- | --- | --- |
| Trough switches 18 to 22 and up-kicker 1 | the drawing of the top, beyond its controls | undersides whose controls enclose the trough |
| Lane switches 14, 23, 24, 29 and 39, top bumper, lower flippers | the table, and views beyond their controls | undersides with controls out to the edges |
| Skull (8 to 12 and 29), spinners 7 and 38, ramp opto 37, drop targets 2 to 4 | the table | photographs from above of two machines |
| Centrifuge turn switch 34 | the table | a photograph of the open centrifuge |
| Posts 5, 12 and 30, motor 6, relays 27 and 32 | the drawings | undersides with controls out to the edges |
| Slingshot switches and coils | the drawing on the left, the table on the right | reads on two undersides |
| Flash lamps, billboards, bullet and microscope | one drawing, or photographs beyond their controls | photographs of two machines |
| Inserts 9, 18, 30, 34, 35, 41, 43, 47, 64, 65 and 75 | the table | clear reads on two undersides |
| Skull, centrifuge and microscope illumination 31 to 33 | the table's light | the missing lamp chart or a photograph |
| Most of the general illumination | one drawing | undersides of two machines |

## Firmware

The tables of names in the seven images are the same. The tests and probes ran on V2.4, and the lamp counts that the coil test prints after five flash lamps (X2 or X3) were read there only.
