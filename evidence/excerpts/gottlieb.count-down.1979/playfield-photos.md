# What the playfield photographs show

All positions read from the photographs are pinned, with their pixel coordinates, in
`tools/seeds/gottlieb/count-down-1979-photos.json`. The photographs stay outside the repository. Read 2026-12-23; the
bare board, the lamps of the general illumination and the hard-wired contacts 2026-12-24.

## From above

RightNut's stripped playfield (Pinside topic "Countdown is Dirty.", photograph 099) and Jody Dugan's sample
game, serial number 01007 (IPDB picture 74413). Legends printed on the playfield:

- Four drop-target banks of four, one colour each: green upper left, yellow upper right, red on the left
  side, blue on the right side. Each is marked ADD BONUS, 500 or 5000 WHEN LIT, with a round insert of its
  own colour.
- Two star rollover buttons under the bumper, 100 or 1000 WHEN LIT.
- Hole at the top centre. The insert on its left reads COUNT DOWN BONUS WHEN LIT, the one on its right 500
  or 5000 WHEN LIT.
- Upper left lane EXTRA BALL WHEN LIT and upper right lane SPECIAL WHEN LIT, both also adding bonus.
- Four bottom lanes, left to right red, green, yellow, blue: 1000 or 5000 WHEN LIT.
- BONUS MULTIPLIER 2X green, 3X yellow, 4X red, 5X blue.
- Bonus ladder 1,000 to 9,000, 10,000 and 20,000. SAME PLAYER SHOOTS AGAIN WHEN LIT between the lower
  flippers, with a peg below it.
- Four flippers: a long lower pair and a short upper pair.

The same board bare and unrestored, whole (same topic, photograph 018), shows sixteen round holes for lamps that have no
insert, `gi1` to `gi16` in the seed: one in each lower triangle, three along each side, one at each upper side lane and
three under each top plate. The ten openings of the 10-point contacts are smaller holes (a, b, c, d, i, j)
or notches in the slots of the drop targets (e, f, g, h).

## From below

Jody Dugan's sample game, IPDB picture 74416, `image-45.png` (front of the playfield at the top of the
photograph, left and right as seen by the player), and RightNut's photograph 023 (rear at the top, left and
right exchanged). Read there:

- Each controlled lamp stands in a bracket under its own insert.
- The bottom-lane lamp under the yellow insert has a white wire with purple stripes (777, L36), the one
  under the blue insert a white wire with blue stripes (666, L35).
- The backs of the multiplier inserts are green, yellow, red and blue from left to right.
- Drop-target switch wires, matched with the chart's codes: blue bank rear to front #1, #2, #3, #4; green and
  yellow banks left to right #1, #2, #3, #4. Both retained tables have the same order.
- Red bank: front to rear #1, #2, #3, #4. The two tables disagree here, so its leads were read twice, the
  second time by a reader who did not know the codes. The points are pinned in the seed as `red_bank_leads`.

  | Switch, from the rear | Photograph 023 | Picture 74416 | Chart wire |
  | --- | --- | --- | --- |
  | 1 | two leads, both with red | two leads, red with a dark stripe and red with brown | #4 is blue-red-red (622); the bank's return is brown-red-red (122) |
  | 2 | not settled | a dark stripe and brown | #3 is green-brown-brown (511) |
  | 3 | yellow | not settled | #2 is yellow-brown-brown (411) |
  | 4, the front one | not settled | hidden | #1 is yellow-black-black (400) |

  Of the four targets' wires only #4's has red in it. In the opposite order the rearmost switch would be #1 and
  could have one red lead at most, the return.
- One reset solenoid beside each bank, one solenoid at the hole, one at the bumper, one at the outhole.
- The two relays, two power transistors and two fuses are fixed under the rear edge.
- Each flipper has its own yellow coil, marked A-17875 on the lower right one, and beside its crank a stack of two
  leaves with a two-wire lead: the end-of-stroke contact.
- One stack with several leads stands behind the bumper's coil, on the right. It holds the bumper's contacts.
- The outhole kicker is one long bracket: the leaf switch and the kicker's arm lie under the outhole, the coil stands at
  its right end.
- The weighted tilt switch hangs beside the left lower flipper: a long leaf with a weight and a short one.

## Lamps of the general illumination

- In picture 74416 twelve of the sixteen holes have a socket on a bracket behind them, with a pair of dark twisted
  leads. The other four, `gi12` to `gi15`, are hidden by the plates of the green and the yellow bank.
- One more socket with the same pair of leads stands on an angled bracket just behind the hole. The controlled lamps
  beside it have single, plain leads. Photograph 022 of RightNut's topic shows the same bracket in his machine.
- RightNut's machine, lit between games (photographs 187 and 188, post 8402409): the cap of the bumper glows, and the
  hole glows from inside while the inserts to its left and right are dark.

## Fuse card

IPDB picture 74417, the open cabinet of the same sample game, photographed by Jody Dugan, `image-46.png`, SHA-256
`d49c4bcdf82cc082920a10087da622ef00beea224682ee16224103bbe51684ad`. Read 2026-12-24. A printed card lies below the row of
five fuses on the bottom board:

| LIGHTBOX LAMP FUSE | PLAYBOARD LAMP FUSE | 8V | 25V | 69V |
| --- | --- | --- | --- | --- |
| 10 AMP | 7½ AMP | 5 AMP SLO-BLO | 5 AMP SLO-BLO | ¼ AMP SLO-BLO |
