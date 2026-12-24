# High Speed — the two sockets of lamp 40, 2026-12-24

Photographs of two High Speed playfields from below, used to locate both bulbs of lamp 40 (Ramp Earns
Hideout Jackpot). The Lamp-Matrix Table prints `[2] Two lamps in circuit` at address 40 and the manual never
says where the second lamp is.

The photographs stay external, under the working root's `review-artifacts/high-speed-1986/lamp-40-photos/`,
pinned by that folder's canonical manifest (`manifest.json`, SHA-256
`16ca3fa7c665a0a989af414ef0ce7715ebfd4058dbfe604983266b76d707dea0`), with the topic, the post and each file's
URL in `urls.tsv` and the posts' text in `posts.txt`. Copyright in each photograph stays with its
photographer; rights and license are `NOASSERTION`. This excerpt records only what they show.

## Photographs

| File | Pinside topic, post and member | SHA-256 |
| --- | --- | --- |
| `wired-underside.jpg` | `high-speed-restoration-in-low-speed-jan-2020`, 5550777, March 25th 2020, pin-pilot | `f43c11bad4b4bebe0a4c65a910a875871c3615e78f0c9d5aae1dc4fe3c2aba4f` |
| `bare-original-underside.jpg` | `high-speed-cpr-playfield-swap`, 5977044, November 23rd 2020, dmacy ("A bare old") | `cce5ccd0d5cae70d37edbf48d02fdbebe4bd6d757a93b36d0a2437480949b8ed` |
| `rebuilt-underside.jpg` | `high-speed-cpr-playfield-swap`, 5991894, December 3rd 2020, dmacy | `6b911ac548e0941e0bd2f4a3f1cf47f0bf1fd156ff0584ac315a0750a37bb07b` |

They are two machines: pin-pilot's, on its original playfield, and dmacy's, whose original playfield is seen
stripped and whose replacement playfield is seen with the original lamp harness back on.

## What they show

- **Two sockets at one insert.** On pin-pilot's playfield the long metal lamp strip under the Ramp Earns row
  (36-40) ends over the wide end of a dark red wedge, the last and largest insert of the row. One socket
  stands there on a tab of the strip. A second socket is on a separate bracket, screwed to the board
  beside it on the player's left, and leans over with its mouth at the edge of the same wedge, about halfway along, pointing
  into it.
- **One circuit.** A yellow lead runs from the side socket's diode to the strip socket. A second yellow lead
  runs from the side socket's solder tab to a harness splice with a yellow wire with a green trace, the
  Yel-Grn column wire of lamp 40 in the Lamp-Matrix Table (1J7-6). Each socket carries its own diode.
- **The bracket is where the factory put it.** dmacy's stripped original board has two worn screw holes at
  the same wedge, one for the strip's end and one for the bracket, in the same places as the two screws on
  pin-pilot's board: carried across by the other features, the bracket's screw lands 1.5 pixels from its
  hole and the strip's 2.7.
- **The other machine has two sockets there as well.** `rebuilt-underside.jpg` shows the harness of dmacy's
  machine laid out on the replacement board, with two sockets over the same wedge. The owner refitted
  these, so the photograph supports the count, not the exact position.

## Measurement

The pixel readings are in `tools/seeds/williams/high-speed-1986-lamp-40.json`, read by a reader who had not
seen the table's coordinates. `tools/curate_high_speed.py` does the arithmetic with `tools/photo_fit.py`:

1. The bare board is fitted to the table through its twenty round insert holes (lamps 3, 4, 5, 9 twice,
   13-15, 17-19, 22-24, 31-35 and 41). Worst leave-one-out offset 0.0063 normalized.
2. Ten features seen on both boards (eight screws, the wedge's tip and a corner of the next insert) carry
   the wired board onto the bare one. Worst leave-one-out offset 9.3 pixels, at the harness clamp's
   screw; leaving out any one feature moves neither placement by more than 0.0006 normalized.
3. Both placements lie inside both sets of controls, between the wedge's tip and its wide end and within
   0.007 of its middle line: the strip socket near the wide end, the side socket's bulb about halfway along.

The strip socket is read at its contact, seen end-on. The side socket lies over at an angle and neither its bulb
nor its open mouth can be seen: the solder tab hides the mouth. Its placement is therefore a projection, with
these bounds:

- The mouth is the middle between the two corners of the metal barrel's far end, (697, 854) and (721, 846); the
  corners at its base, (678, 832) and (705, 822), are as far apart to within 4 pixels. On the table the mouth is
  at (0.444319, 0.335435), at the wedge's near edge.
- The bulb points on from there in the barrel's direction and lights this wedge, so it lies between the mouth
  and the wedge's opposite edge, (0.453542, 0.329198). The placement is the middle of that stretch.
- With all four corners moved 3 pixels either way, the reader's stated error, in every combination, no end of
  the stretch is further than 0.0114 from the placement.

How far off can the side bulb be?

- **At most 0.053.** It lights this wedge, so it stands over the wedge's opening. No corner of the wedge, as fitted
  to the table, is further than 0.0462 from the placement, and the fit itself is good to 0.0063: together 0.0525.
  This holds whatever the camera does. `rebuilt-underside.jpg` shows it on the
  other machine: the end of the side socket's barrel stands over the middle of the open slot.
- **Probably within 0.022.** That is the sum of 0.0114 along the barrel, 0.0085 for the socket's height and 0.0023
  left over. The height term is an estimate. The camera, close above the board, shifts whatever stands above it away
  from the point below the camera. The contacts of the sockets of lamps 22-24, on the strip next to these, read at
  (702, 1083), (792, 1041) and (882, 993) and carried across in the same way, land 0.0088 to 0.0151 from the inserts they
  light. A shift of 0.0568 times the distance from one spot describes the three to 0.0023, and gives 0.0085 at the side
  socket for a part of the same height. This takes those three sockets to stand over the middles of their
  inserts, and they lie beyond the shared features, so it is no bound.

The same estimate gives 0.012 for the strip socket, which is read directly.
