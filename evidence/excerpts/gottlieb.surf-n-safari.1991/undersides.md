# Undersides, coin door and owners' reports

Retained under `review-artifacts/gottlieb.surf-n-safari.1991/photos-2026-12-25/` with a manifest (SHA-256
`abb268c92916a3c77d1d4e9b961246a5def1b5cef976551f75e88bb3eb819ba6`); `sources.json` there gives each picture's topic, post, address and time.
Three machines: B is Pinside ad 59675, E ad 79431, F ad 166195. A is the bare board of `underside-legends.md`. Positions are
measured in the photo register, not here; "at (x, y)" below only says where to look, in the table's units (952 by 2162).

| Photograph | SHA-256 | Machine and view |
| --- | --- | --- |
| `59675_ba506d54f643.jpeg` | `c8484b93473aad27a439318491b86cafcd5300d0ced5b3beb6af5bc8cbbfd80c` | B, the whole stripped playfield from above: drop targets, both kicking targets and the slingshot studs still in place |
| `59675_8fa9ec4968cc.jpeg` | `5377d2b3073d4f07e6c638b9e268a8463781ee3f7e95a40dfc4dd7203e98213a` | B, the rear from above |
| `59675_e12aa646d3db.jpeg` | `5d24b3551019d77fbe9149a247ffe000f7e748f6b1ce07b7ca92e5d4f1ad8ba6` | B, the player's end from above, with the switch at the end of the drain chute |
| `59675_2cef0cd16e25.jpeg` | `1e188c928e84ebb9bf7fc66e91ebde8875d11758cc52257e881085fca1afcd09` | B, the wired underside, rear half |
| `59675_694f1510d00a.jpeg` | `b9bf5f1d3ed73f20ee526adaca45ad0260e2cfeccfb21171be5f0cf7335832ac` | B, the wired underside, front half |
| `79431_24_97ca040651d4.jpeg` | `439261d25047c271c8fa1a482a96cb298c59b252dce4bc86b7e12a61fdcfbb17` | E, the whole wired underside |
| `79431_22_a16d5dc411d5.jpeg` | `31b4662e3f20ae1ca74fff80b93686fbaa00edcd15c6fe7a5fe604849269f333` | E, the back of the coin door |
| `79431_23_fb50fa6333cf.jpeg` | `668190aa70bd8a2b336a3349f8f4121cec178f730f87e749d35c42f78b09b9a6` | E, the open cabinet |
| `166195_5_7f77e565bada.jpg` | `f9eec985fd481a612e555d8751fbb9786e211a427c8c5ba8e80222b2fbd16644` | F, the whole wired underside |

## Switches under the board

Counted on the undersides of B, E and F. Every switch seen is one the ROM's Switch Matrix Test names, or the tilt:

| Switches | Seen |
| --- | --- |
| 10, 11, 12 | one on each pop bumper |
| 13, 14 | two leaf switches at each kicking rubber, one at each end of its coil, on two outlines the factory printed on the board; so four in all, each pair wired together |
| 15, 22 | the stack behind the Souvenirs kicking target; the leaf switch at the Arcade target |
| 16, 26, 36 and 17, 27, 37 | on the two drop banks |
| 20 | a long leaf whose wire arm goes up through a small hole beside the spinner |
| 21, 35 | on the two up-kicker assemblies |
| 23, 33, 34, 24, 30, 31 | six rollover switches with a wire in a slot |
| 25 | a leaf switch on an L-shaped plate at the slanted trough slot's end |
| 5 | a leaf switch at the far end of the metal chute in the big cut-out |
| 32 | behind the standing target |
| 50, 51, 52 | three small boards, two marked MA1558 and one MA1718 |
| no matrix number | the contact on each flipper, across a capacitor (the schematic's ON LEFT and ON RIGHT FLIPPER SW) |
| -7 | a long weighted leaf in the printed two-hole box beside the text GAME #731: an inertia tilt. Its two wires are violet with two yellow stripes, and plain white |

No other switch, and no empty outline of one, is on the undersides. E's coin door has two chutes, each with a wire-operated
microswitch, and a weighted leaf switch, the slam tilt.

## Lamp sockets under the board without a lamp-matrix diode

A matrix lamp's socket has a small board with a diode, or a printed letter D beside its outline. These have neither:

| Sockets | Seen |
| --- | --- |
| 13 | One over each of 13 drilled holes, with a printed square outline for its foot, on A, B and F. On B, where the harness leaves them visible, a pair of white wires with black stripes and a pair of violet and gray ones are soldered to them: 000 and 788 of the schematic. |
| 1 | At the left edge below the hole at (52, 1156), its bulb leaning into the triangular opening of the Souvenirs target (B, F; its glass shows on B from above). A yellowish pair joins it to the sockets above it. |
| 2 | Long sockets side by side, their feet at (49, 1126) and (91, 1120), the bulbs reaching under the Pipeline hole (B, E, F). A bare wire joins them, and on B a jumper runs from it to the foot of the socket at (52, 1156), where the violet and gray pair ends. |
| 2 | Under the clear insert between the pop bumpers, a tube socket from the rear and one from the side (B, F; feet printed on A). |
| 1 | Beside the 250,000 insert at the spinner (B, F; foot printed on A). |
| 1 | At the hole beside the Arcade target. |

So the harness 000/788 feeds 16 sockets under the board. The schematic prints 13.

## Owners' reports

- `topic-surf-n-safari-opto-board-issues.html`, post 1: "It's labeled to have 2 MA -1558s and 1 MA -1718. Th left ramp opto is
  supposed to have the 1558 ... The whirlpool stays closed unless I put the 1718 on it." Post 5, on the same machine: "a
  factory recommended resistor change that we did right after getting this machine back in the day. It will increase the
  brightness of the sender to get across the long distance across the bowl."
- `topic-3rd-ball-for-multiball-wont-kick-out-surf-n-safari-1991.html`, post 2: "The trough switch for 3rd-ball position was
  bent up just slightly, which caused the 3rd ball to sometimes just stay in 3rd position when the other balls were released to
  the shooting lane."
- `topic-surf-n-safari-balls-not-loading-correctly.html`, posts 2 to 5: "That wire sticking across should prevent more than one
  ball from feeding to the shooter lane at a time"; "There shouldn't be be four balls, just three"; "yup 3 balls only".
- `topic-text-vertical-up-kicker-problem.json`, post 3700837, on the up-kicker at the back: "the coil in VUK is a A-16570, but the
  manual calls for A-5195."
