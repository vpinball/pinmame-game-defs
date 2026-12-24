# Photographs of three Xenons on Pinside

Thirteen photographs from two topics, acquired 2026-12-24: [xenon-club-pf-restore-thread](https://pinside.com/pinball/forum/topic/xenon-club-pf-restore-thread), in which two owners restore a playfield each (boards A and B), and [xenon-gi-problem-](https://pinside.com/pinball/forum/topic/xenon-gi-problem-), about the lamps at the Exit Chamber of a third machine (C). The originals are retained under `external:pinmame-manuals/by-machine/bally.xenon.1980/pinside` with an index (post, address, time, digest) and a manifest, SHA-256 `dc80b7e0738fc8facc8db288ccc46fbd697e21ebaf5643214432487223b3c69d`. This is what they show, in words; the pixel reads and the fits are in `tools/seeds/bally/xenon-1980-photo-register.json` and `xenon-1980-cameras.json`.

Wire colours follow Bally's printed code: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. An underside picture is mirrored: its left is the player's right.

| Photograph | Post | What it shows |
| --- | --- | --- |
| a-top-inserts | 9269646 | Board A bare, with new inserts, from above. |
| a-underside-front | 9246076 | The front of board A from below, stripped of its coils. |
| a-underside-raised | 9373587 | Board A from below, back in its cabinet. |
| b-top-bare-front | 9237541 | The front of board B bare, from above. |
| b-front-end-open, b-front-end-open-2 | 9224733, 9223461 | Board B before its restoration, without the apron: two lamps one behind the other on a bracket at the shooter lane, the release coil with its arm, and the hole with the credit lamp at the front left. |
| b-rear-assembled | 9223461 | The rear of the same machine with the tube, a strip of LEDs in place of the original light strip, and the small cover on top of the ramp at the tube entrance. |
| b-underside-wired | 9379555 | Board B from below with every lamp and switch, before the coils and lamp shrouds went back. |
| b-underside-rear-gi | 9424029 | The rear of board B from below; the owner has outlined the general illumination on the player's left side. |
| b-drop-lamps | 9442044 | The four bulbs behind the drop targets, one behind each. |
| c-side-saucer-lamps | 8654124 | The Exit Chamber of machine C. Its owner circled two dark bulbs, one at the rear and one at the front of the saucer. |
| c-aux-board-wires | 8654124 | The auxiliary lamp driver of machine C with the white wire that has a green trace circled at the connector. |
| c-side-saucer-lit | 8654527 | The same two bulbs lit. |

## Lamps around the Exit Chamber

- **Side saucer (69).** The owner of machine C found the two circled sockets wired together with a white wire with a green trace, 54 in Bally's code. Another member named pin 9 of J2 on the auxiliary driver; the bulbs lit when the metal tab of Q5 was grounded. W-1207-3 prints wire 54 at A9J2-9, Q5, SIDE SAUCER.
- **Five sockets.** Post 9424029 says that the owner of board B replaced the Exit Chamber's sockets, took them off the controlled circuit and added them to the general illumination. So the wire colours of that board at these sockets are not the factory's. The five are the saucer's two, two in the lane below the tube's exit, and one between the lane and the saucer.
- The owner repair in `auxiliary-owner-repair.md` describes the pair below the tube's exit, which the factory names END OF TUBE (85), and a lower bulb that blinks with the large orange insert at the tube entrance, which is lamp 26.

## Undersides

- Every lamp socket on both boards belongs to a switched lamp or to the general illumination.
- Each front slingshot has a general illumination socket in the outer end of its switch slot and one in a hole of its own.
- A leaf switch with a weighted blade hangs below the board at the front right: the panel tilt. IPDB picture 53640 shows the same part on another machine.
