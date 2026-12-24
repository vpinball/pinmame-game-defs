# What the playfield photographs show

All positions read from the photographs are pinned, with their pixel coordinates, in
`tools/seeds/gottlieb/devil-s-dare-1982-photos.json`. The photographs stay outside the repository; each file name, page and
digest is in its source record. Read 2026-12-24.

## Boards without parts

IPDB image 15859 shows a bare board from straight above, whole, 684x1338. A photograph in the Pinside machine gallery shows
another one at an angle, 2048x2731; a lamp's reflection covers part of the 2X insert. Both have the same holes:

- An insert for each controlled lamp 3 to 7 and 15 to 47, and two red arrows in the black left outlane, one behind and
  one in front of the rollover slot, about (0.04, 0.65) and (0.04, 0.76), under the words "BALL SAVE active when lit".
- Three openings for the pop bumpers and one long slot for each drop target bank. The rear edge of the right bank's slot has
  a notch behind its middle.
- 24 round holes of one small size without an insert, listed below, that take lamps, and 13 more that do not.
- Under the apron: two slanted slots under the trough, about (0.77, 0.89) and (0.86, 0.87), an L-shaped cut-out for the
  outhole assembly, a small square cut-out beside the shooter lane, a rectangular one at the end of the left outlane, a round
  one and a long one.

| Socket | Lamp hole | About |
| --- | --- | --- |
| socket-1 | rear left corner, behind the Captive Pit | (0.07, 0.04) |
| socket-2 | rear left corner, beside the Captive Pit | (0.05, 0.08) |
| socket-3 | behind the Captive Pit, right | (0.16, 0.07) |
| socket-4 | left of the left top targets | (0.25, 0.05) |
| socket-5 | behind the left top targets | (0.36, 0.04) |
| socket-6 | rear edge, between the left top targets and the top bank | (0.52, 0.03) |
| socket-7 | right top targets, left | (0.78, 0.04) |
| socket-8 | right top targets, right | (0.86, 0.05) |
| socket-9 | rear right corner, beside the top flipper | (0.96, 0.07) |
| socket-10 | behind the upper left kicking rubber, left | (0.17, 0.16) |
| socket-11 | behind the upper left kicking rubber, right | (0.22, 0.15) |
| socket-12 | right edge, below the top flipper | (0.95, 0.21) |
| socket-13 | rear end of the left bank | (0.13, 0.26) |
| socket-14 | rear left of the centre plastic | (0.49, 0.33) |
| socket-15 | rear right of the centre plastic | (0.57, 0.34) |
| socket-16 | front left of the centre plastic | (0.48, 0.39) |
| socket-17 | front right of the centre plastic | (0.56, 0.41) |
| socket-18 | left edge, behind the left bottom targets | (0.04, 0.47) |
| socket-19 | left edge, between the left bottom targets | (0.04, 0.52) |
| socket-20 | left edge, in front of the left bottom targets | (0.04, 0.57) |
| socket-21 | left slingshot, rear | (0.22, 0.65) |
| socket-22 | right slingshot, rear | (0.69, 0.66) |
| socket-23 | left slingshot, front | (0.21, 0.72) |
| socket-24 | right slingshot, front | (0.71, 0.72) |

| Small hole without a lamp | About | What passes it |
| --- | --- | --- |
| upper left kicking rubber, two | (0.27, 0.15), (0.29, 0.20) | its contacts |
| centre kicking rubber, two | (0.58, 0.33), (0.67, 0.36) | its contacts |
| right kicking rubber | (0.87, 0.54) | its contact |
| left slingshot, two | (0.25, 0.66), (0.27, 0.71) | its contacts |
| right slingshot, two | (0.66, 0.68), (0.65, 0.73) | its contacts |
| in front of the spinners, two | (0.20, 0.24), (0.79, 0.30) | the spinners' links |
| beside the centre plastic | (0.42, 0.37) | the rollunder's link |
| right of the right pop bumper | (0.77, 0.27) | a ten point contact |

The top flipper's pivot hole at (0.88, 0.10) is of about the same size.

## Playfield with only the lamps and rubbers

Five photographs in the Pinside machine gallery show one restored playfield without its plastics:

- A clear bulb stands in the holes of sockets 1 to 4, 10 and 11 in the close view 129_80f873308c5d.jpg, and in those of
  sockets 14 to 17 in 129_6c4d5f9e3eef.jpg. The wider ones show more of them,
  among them the ones at the slingshots and the left edge.
- The rollunder's gate hangs from a bracket between two posts beside the centre plastic; its link goes down through the hole.
- A contact blade stands in the notch of the right bank's slot (129_6c4d5f9e3eef.jpg).
- The two trough wires stand in the slots of the trough.
- The outhole assembly lies on the board over the L-shaped cut-out: its coil over the right leg, its arm at the corner of the
  two rails, over the left leg. The ball release coil lies over the square cut-out, its arm at the right end of the trough.
- The ball saver lies on the board at the end of the left outlane, over the rectangular cut-out, with a leaf switch at its front.

## Complete underside

The IPDB photograph described in `underside-photo.md`, fitted here on 20 inserts and 19 cut-outs and corners:

- A lamp bracket, base or wired solder end at the holes of sockets 2 and 4 to 24, and one behind each red arrow of the
  outlane. Cables cover sockets 1 and 3.
- Leaf stacks with their own wires at the kicking rubber and ten point holes, and long levers at the holes of the spinners
  and the rollunder.
- A leaf switch along the left leg of the outhole cut-out; the coil fills the right one.
- One leaf switch with a weighted blade, between the flippers, the only such part. The inserts of lamps 3 and 39 and the
  rear corner of the outhole cut-out surround its base; those three alone put it at (0.50, 0.83) too.

## Where the other measured parts lie

To two places, as a check on the pixel readings in the seed; the 24 sockets are listed above.

| Placement | About |
| --- | --- |
| `gi.playboard-illumination.bumper-left` | (0.44, 0.22) |
| `gi.playboard-illumination.bumper-top` | (0.57, 0.16) |
| `gi.playboard-illumination.bumper-right` | (0.62, 0.25) |
| `relay.ball-save.lamp-rear` | (0.04, 0.65) |
| `relay.ball-save.lamp-front` | (0.04, 0.76) |
| `switch.rollunder.sw16` | (0.42, 0.37) |
| `switch.ten-point.sw35a` | (0.48, 0.41) |
| `switch.first-position-trough.photo` | (0.86, 0.87) |
| `switch.third-position-trough.photo` | (0.77, 0.89) |
| `switch.tilt.photo` | (0.50, 0.83) |
| `coil.outhole-kicker.effect` | (0.67, 0.93) |
| `coil.ball-release.effect` | (0.87, 0.96) |
