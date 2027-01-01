# Hollywood Heat playfield positions from photographs

The retained table's playfield picture is a photograph of a bare board, stretched over the table (952 x 1974 units). A pixel of its 1975 x 4096 divided by that size is a table coordinate. Three further photographs, of two other boards and a complete machine, are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/gottlieb/hollywood-heat-1986-photo-register.json`; `tools/playfield_register.py` evaluates them.

| page | file | what it shows | controls | largest residual | largest leave-one-out miss |
| --- | --- | --- | --- | --- | --- |
| table-picture | `extracted/images/HHplayfield.png` | Photograph of a bare board from above: artwork, inserts, slots and holes | frame |  |  |
| stripped-underside | `pinside/pinside_forum_7759753_3fb75d99d45f.jpg` | Underside of a board taken apart, most lamp sockets in place | 73 | 0.0051 | 0.0054 |
| stripped-top | `pinside/pinside_forum_7766880_96cb0aec2bc3.jpg` | A second board from above, without its parts | 116 | 0.0067 | 0.0071 |
| wired-underside | `pinside/pinside_market_154361_81522559b1df.jpg` | The whole wired underside of a complete machine | 42 | 0.0079 | 0.0084 |

The controls are inserts, slots and holes. The register holds 125 positions. All but one are read on the table's picture and checked on at least one of the other boards; the tilt's two screws are read on the underside and checked on the wired machine. The largest difference between two pictures is 0.0095, at `spot-target-7`, within the limit of 0.0125. The fit that measures or checks a position leaves out the controls closest to it.

111 positions are also compared with the table's own object; the largest difference is 0.0087, at `lamp-14-a`. The table has no object at the exact place of the others: `ball-release`, `bottom-rollunder-wire`, `center-kicker`, `illumination-3`, `illumination-4`, `illumination-9`, `left-kicker`, `outhole`, `right-kicker`, `rubber-by-ramp-exit`, `tilt`, `top-kicker`, `top-rollunder-wire`, `trough-slot`.

## Outside the controls

One position lies outside the controls of both photographs that show it. Each photograph was fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `ball-release`, (0.842, 0.954): the cut-out below the release coil, under the right card of the apron. The two boards differ by 0.0014 (stripped-underside: 0.045 beyond its controls, 4 controls held out over 0.231, worst error 0.0046; stripped-top: 0.0613 beyond its controls, 2 controls held out over 0.1746, worst error 0.0063).

## Lamps

A lamp is placed on the centre of its insert. Lamps with two bulbs have two places: 14, 15 and 16 in the arc, 19 in front of the ramp, 23 at the left side rollover and at spot target 4, 47 beside the two banks. Lamp 13 has no insert: its two bulbs stand in the holes (0.501, 0.267) and (0.816, 0.191) below the ramp.

The chaser lamps have two places for each output. AL1 to AL6 stand in the lane in front of the ramp, AL7 to AL10 in the inserts at the left edge; the other bulb of each stands in the ring of red inserts around the pop bumper. The numbers are those of the location drawing.

## Contacts and coils

- The contact 32 has five places. Four are the kicking rubbers; each is placed on the opening of its kicking arm: top (0.547, 0.227), center right (0.833, 0.437), bottom left (0.278, 0.678), bottom right (0.747, 0.679). The fifth, (0.358, 0.306), is the hole of the contact without a coil.
- The three targets of a bank share one slot, and so do the spot targets 1 to 3 and 5 to 7. Each target stands in the middle of its third. The table's objects, one for each target, agree.
- The rollunders 72 and 74 are placed on the holes of their wires, (0.806, 0.048) and (0.415, 0.399). The table's triggers stand up to 0.03 away, where the ball passes.
- The tilt (0.444, 0.874) is the middle of its bracket's two screws.
- The left hole (0.065, 0.112), the right hole (0.203, 0.156), the outhole (0.494, 0.924) and the trough's slot (0.723, 0.879) are openings of the board.

## Open holes

The openings of the underside were listed one by one by a reader who did not know the register: 117. 102 of them are places of this register. The other 15 are named with their part in the register, one of them, a black object over the front edge, as not identified. No lamp hole is left over.
