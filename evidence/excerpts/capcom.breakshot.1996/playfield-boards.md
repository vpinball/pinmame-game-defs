# Breakshot — lamp sockets on the production board

What five photographs and one scan show at the 54 G.I. sockets of the lamp drawing (`lamp-locations.md`). All six files are
retained under `external:pinmame-manuals/by-machine/capcom.breakshot.1996/playfield-boards/` with their addresses in
`sources.json` and a manifest. Coordinates are normalized, x from the left and y from the rear.

## The bare board scan (`breakshot-bare-playfield-scan.png`, 2235x5120)

A scan of the bare printed playfield, whole board, cropped to its edges, so pixel/2235 and pixel/5120 are the normalized
coordinates. Its lamp holes are round, each with a printed ring, about 0.02 of the width in radius (68H and 68J have
none printed, being under the right orbit's edge). Hole centres were measured by a circle fit in a window around each socket;
every fit was checked by eye. The measured centres are in `tools/seeds/capcom/breakshot-1996-board-scan.json`.

- Each of the 47 sockets the record places on a table light has a hole there: every hole centre lies within 0.006 of its
  light.
- At 67A (0.211, 0.032), 67B (0.285, 0.023) and 67F (0.630, 0.022) the board is unbroken printed white. The nearest openings
  are the three small holes of the left gate's bracket at about (0.243, 0.039) and of the right gate's at about (0.671, 0.025).
- At 68B (0.755, 0.039) there is no hole of its own: the point is the front right corner of the right gate's rectangular
  cut-out.
- At 68K (0.889, 0.443) the board is unbroken printed white. The nearest hole is 68M's.
- One hole of the lamp holes' size and ring has no disc on the drawing: at the right rear, (0.955, 0.086).
- One larger ringed hole, about 1.4 times as wide, has none either: at the left rear, (0.099, 0.042).

## A second board (`pinside-6120902-nos-playfield.jpg`, Pinside post 6120902)

An unused playfield hung as wall art, its owner calling it "an untouched NOS playfield", with some plastics, the bumpers and
part of its lamps fitted and light behind it, so every open hole glows. A homography on the eleven visible holes 66C-66H, 66J,
68A, 68C, 68H and 68J fits them within 1.2 pixels of 1535x2048.

- The right rear hole and the larger left rear hole glow where that fit puts the scan's.
- No hole glows at 67A, 68B or 68K. At 68B the rectangular cut-out glows beside the point.
- 67B and 67F lie under the metal trim across the top of the picture and cannot be judged.

## The wired underside (`ipdb-3784-image-26.jpg`, IPDB machine 3784, image 26)

The underside of a complete machine with its lamps lit, `949` written on the board. A homography on ten holes and front-edge
fasteners fits them within 5 pixels of 800x1592.

- A lit socket stands in the right rear hole, on a black and a white lead, beside 68C.
- Sockets are fitted at every other lettered hole that is not behind a cable or a mechanism, except 66G and 66H, whose holes
  are open on this machine.
- No socket stands at 68K, where the board is bare between 68M and the upper flipper's plate, nor at 67F, bare beside the
  right gate's coil.
- 67A and 67B lie behind the rear cable, with bare board on both sides of it and no socket or bulb light showing. At 68B only
  light shining through the gate's cut-out shows.
- The larger left rear hole has a folded cable over it and no socket in it.

## A lit machine from above (`pinside-3858744-lit-rear.jpg`, Pinside post 3858744)

A restored machine with its original bulbs lit, seen across the rear arch. Both gates and the deck round them are in full
view.

- Bulbs are lit at 67C, 67D, 67E and the top lane guides.
- No bulb stands beside either gate, where the drawing prints 67A, 67B, 67F and 68B, and that deck is dark. The bright points
  above the arch between the gates are the lane guides mirrored in the clear ball guide.

## The right saucer without its plastics (`pinside-4086698-saucer-without-plastics.jpg`, Pinside post 4086698)

- Two bulbs stand round the saucer's deflector plate, 68L in front of it and 68M behind it. A third image of a bulb is 68M's
  reflection in the plate.
- The white field behind 68M, where the drawing prints 68K, carries no bulb.

## What this record derives

The production board has no socket at 67A, 67B, 67F, 68B or 68K: no hole to hold one, no lamp in the gate assemblies beside
four of them (`gi-wiring.md`), and none on a complete machine. The board does carry one socket the drawing does not letter, at the right
rear. Its leads look black and white, which fits string 68's BLK and BLK/WHT, and every other socket the drawing letters on
that side is on 68, so the record counts it there. No source prints its name.
