# Johnny Mnemonic (Williams, 1995) spatial review

Status: partial. Every switch, coil, magnet and lamp that has a playfield location is placed; the others carry a controlled `not_applicable` record. Two of the places, the Clear Matrix coil and flasher 27, are only observed. The table's objects place the switches, coils and controlled lamps. The G.I. sockets are the holes of a bare playfield. The flashers, the Clear Matrix coil and the spotlight of G.I. string 4, which the table models nowhere near their place, come from the manual's location drawing, photographs of real machines and the table's baked mesh.

The geometry source is the retained known-working `Johnny Mnemonic (Williams 1995) VPW v1.2.2.vpx` (SHA-256 `234c81299f3bff614fee39f9fa5594f060dbc06f49d96f8e68673fb07c03acf8`); its embedded script (SHA-256 `1a70a6128f293072261657597b4b62c404d16d5e88e50080a3bc163b2fe1d5ef`) is the runtime binding authority. Exact playfield bounds are `left=0 top=0 right=964 bottom=2162`; every table coordinate is x/964 and y/2162 rounded to six places.

## Evidence decisions

- The embedded script is the runtime authority; the September 1995 operations manual and its service bulletins are the physical inventory, construction and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry for named objects.
- Manual reconciliation: The switch-location drawing (printed 2-35) was compared by eye: every placed switch's callout reaches the feature its table object stands on, and the drawing's Cyber Space Assy. inset puts 51/52/53 on the rear row and 71/72/73 at the front, as the script binds the Matrix kickers. The drawing's callout 33 ends about 0.06 from the table's left diverter walls, which the script swings.
- Location drawing (printed 2-37): 16 controls, each missing by at most 0.0045 when left out. All 13 checked callouts agree with their placements.
- Bare playfield: 32 holes and inserts measured on one view and checked on another; the largest disagreement is 0.0019.
- A photograph's wires decide which string a socket belongs to; the excerpt `gi-sockets-and-wires.md` has one row per bulb.
- The hand's home switches and encoders are placed where the switch-location drawing shows them with the hand parked at the left. The hand magnet and its Ball In Hand switch are placed where the retained table's hand catches the popper ball.
- Flashers 18, 20, 25 and 28 also light a backbox insert-panel bulb, which is not placed; G.I. strings 1-3 also feed #555 backbox bulbs, and string 5 is backbox and cabinet only.

## Second measurements

Distance between each published place and the other measurement of the same part:

- jets flasher, insert on the bare underside: 0.0014
- dome 19 base: 0.001
- dome 19 top: 0.002
- dome 20 base: 0.002
- dome 20 top: 0.004
- dome 25 top: 0.004
- dome 26 base: 0.002

Dome 26, the rivet of flasher 18 and the spotlight's bolt and bulb were read again on all their photographs by second readers who had not seen the first reads. Every lens that the photographs' controls allow was tried. "Mixed" takes every mixture of the two readers' reads and decides; "worst" moves all reads in the worst directions at once. The limit is 0.0125.

- Dome 26 lies at most 0.008 from the table's dome (mixed), 0.027 (worst).
- The rivet beside flasher 18 moves by at most 0.001 (mixed), 0.001 (worst), on eight photographs.
- The spotlight can be turned, and its bulb shows on one machine only, so its place is the bolt that holds its bracket to the ramp. On that machine the bolt lies at most 0.003 from the bolt in the table's mesh (mixed), 0.009 (worst). A second machine puts it at (0.146, 0.27), at most 0.006 from the first (mixed), 0.012 (worst). Each machine measures the bolt's height itself: 158 to 170 and 154 to 170 units. Two more machines show the bolt on one photograph each, which can't give its height, so they don't count.
- The ramp hides the artwork beside it, so every artwork control lies to the right of the spotlight's bolt. The check on its left is dome 25, further left on the same ramp: photographs of both machines show it, and it lies 0.007 from the dome in the table's mesh.
- The spotlight's bulb at (0.161, 0.249) lies 0.029 from that placement. It moves by at most 0.002 (mixed), 0.003 (worst).

The focal lengths tried, in lengths of each photograph's long side: `1023` 0.762 to 0.782; `1027` 0.589 to 0.647; `105` 0.704 to 0.722; `106` 0.718 to 0.73; `108` 0.643 to 0.671; `109` 0.692 to 0.733; `111` 0.655 to 0.679; `13` 0.771 to 0.808; `14` 0.77 to 0.804; `15` 0.767 to 0.801; `17` 0.75 to 0.783; `21` 0.807 to 0.84; `22` 0.771 to 0.79; `24` 0.765 to 0.781; `71` 0.722 to 0.743; `72` 0.712 to 0.745; `9` 0.777 to 0.791; `93` 0.629 to 0.672. A range ends where the residual of the controls has grown by 10 %.

Flashers 18 and 27 are placed by the photographs themselves, and so was the Clear Matrix coil; the drawing's callouts are their only second measurement, and a callout only tells which part is meant.

## Weaker points

- Flasher 18's bulb is hidden behind its sign, so its place is that of the sign's rivet beside its leads.
- The spotlight of G.I. string 4 can be turned. It is placed at the bolt of its bracket, and on the one machine that shows its bulb the bulb lies 0.029 from it.
- Flasher 28 rests on the table's modelled dome and the drawing's callout; photographs from the front put its base about 0.02 away, outside their controls.
- Reads that disagreed most with the others were left out of the camera seed, which lists them under `omitted_reads`. With them every place moves by at most 0.003. For the spotlight's bolt they are the single photographs of two more machines.
- The switch-location drawing prints the callouts of the two hand encoder pairs at each other's drive. They are placed by the Hand Assembly drawing's mechanics instead (74/75 on the fixed X motor, 76/77 on the travelling Y motor). The solenoid location drawing exchanges the two motors' lines the same way, so both location drawings speak against this reading; the retained script's X mechanism speaks for it. No photograph shows the boards.
- Switches 37, 76, 77 and 115 travel with the hand, so their places hold only for the drawn or projected position.
- Bulb 8 of G.I. string 1 is assigned by elimination.
- The jet bumper bulbs are assigned to their strings by the table; the photographs do not settle their wires independently.
- The lead of G.I. string 4 is hidden for a short stretch between the cable passage and the ramp's edge.

## Explicit projections

- pinmame.input.switch 31: Projected onto the trough eject kicker (Kicker sw32, the Trough Ball 1 position): the retained table models no Trough Jam object and its SolRelease pulses 31 on every eject, while the manual's switch drawing puts callout 31 at the shooter end of the trough beyond callout 32.
- pinmame.input.switch 115: Ball In Hand projected onto Kicker GloveMag with the Hand Magnet: the leaf switch sits inside the magnet can, which rides the moving hand. The switch-location drawing gives F5 no callout.
- pinmame.output.solenoid 6: Hand Magnet projected onto Kicker GloveMag, where the retained table's hand catches the ball the popper (Kicker KickToGlove) shoots up: the magnet rides the moving hand. Service Bulletin SB 85's troubleshooting asks the technician to verify that the magnet is positioned approximately over the ball popper when it fails to catch.
- pinmame.output.solenoid 18: The bulb is hidden behind the Crazy Bob's sign; placed at the sign's rivet beside which its leads enter.
- pinmame.output.gi 1: Bulb 11 stands in the right jet bumper and is placed at its centre.
- pinmame.output.gi 2: Bulbs 11 and 12 stand in the bottom and left jet bumpers and are placed at their centres.
- pinmame.output.gi 3: The spotlight can be turned, so it is placed at the bolt that holds its bracket to the left ramp, not at its bulb.

## Unsettled places

- device.hand-popper-flasher.emitter: Two photographs of wired undersides show the globe. Over every lens their controls allow and both sets of reads its place moves by up to 0.027 (0.014 with the two readers' own points instead of the worst direction); the limit is 0.0125. The bulb hangs in the popper's frame inside a large cutout, so the bare playfield has no hole for it, and the location drawing (printed 2-37) ends callout 27 in the popper's linework without drawing the bulb. Resolution path: a photograph of the underside from another direction that shows the globe of flasher 27 and holes on all sides of it, or a measurement on a machine.
- device.clear-matrix.effect: The coil sits in its own rectangular cutout, whose middle on the bare playfield is the recorded place. Three photographs, read once and with four assumed focal lengths, had put its centre within 0.001 of that. One of them is a crop whose lens centre is unknown and is left out now, the controls allow more lenses than those four, and a second reader took another point of the body for its centre, because each photograph shows a different part of it. Together that moves the centre by up to 0.113 (0.039 with the readers' own points); the limit is 0.0125. The round pin in the coil's end plate is one definite point. It lies at (0.851, 0.03), but wires hide half of it and three readers differ by up to 7.9 pixels, so it moves by up to 0.031 (0.007 with the readers' own points). The coil's bracket A-20446 belongs to the Cyber Space Assembly on top of the wood, and no underside shows a screw that holds it to the playfield, so the bare board has no holes for it. The location drawing (printed 2-37) draws the cutout, not the coil. Resolution path: a photograph of the cutout that shows the whole end plate without wires in front of it, or a measurement on a machine.

The focal lengths tried, in lengths of each photograph's long side: `1059` 0.668 to 0.805; `27` 0.657 to 0.74; `57` 0.554 to 1.077. A range ends where the residual of the controls has grown by 10 %.

## Counts

- Placements: 172
- Validated input addresses: 48
- Validated output bindings: 91
- Observed output bindings: 2
- Inputs with a controlled `cabinet_or_service` record: 18
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 2
- Inputs with a controlled `unused` record: 9
- Inputs with a controlled `virtual` record: 2
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `internal_nonvisual` record: 4
- Outputs with a controlled `unused` record: 3
- Outputs with a controlled `virtual` record: 14

## Promotion decision

Not promoted. The record stays partial for `spatial_placement` until the two unsettled places above are measured; every other playfield device has a placement from a measurement or a disclosed projection.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/johnny-mnemonic-1995/extracted-vpxtool.manifest.json`, SHA-256 `4cd4fe13f56c9400a0bc7aef22ea70256af35bae8d8ec41937a23b459ef40809`, 3281 files, 729809766 bytes.
- Operations manual SHA-256 `5dfa8c788011a3e1177668eb0815ed081dbd2c96ca4859f3525bf040b9f01519`.
- Photographs and drawing renders `external:pinmame-review-artifacts/johnny-mnemonic/photographs`, manifest SHA-256 `e9d167367ab8f3bd65bda3c07e1d8a4e2645d01141adc80408fecc490a523cf1`.
