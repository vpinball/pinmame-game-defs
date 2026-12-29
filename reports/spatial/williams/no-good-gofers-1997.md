# No Good Gofers (Williams, 1997) spatial review

Status: partial. Every playfield device has a position for each of its parts, and each position rests on at least one check named under evidence. The recordings settle the two questions that kept the record partial: which string lights each G.I. socket, and that flasher circuit 21 has two bulbs. Not promoted: the five spotlights can be turned and stand differently from machine to machine, so their places are observed only.

Positions are object centres of the table with SHA-256 `4bee526048a464ae4fab05dc52e6de5963788c9e089f5171dcf3824f76fdbced`, normalized as x/952.941 and y/2164.706 from the rear left corner, unless the evidence below names a measurement.

## Evidence

208 placements. One placement can rest on several checks:

- manual drawing, described in the seed: 2
- own callout on a location drawing: 139
- flash seen in a recording: 1
- string seen in recordings of a light show: 25
- owner photograph, described in the seed: 20
- part found in the underside photograph: 16
- measured in the underside photograph: 8
- socket found in the underside photograph: 59
- projection: 10
- routed hole in the playfield scan: 19
- older table within 0.025: 145
- two sockets on either side of the older table's light: 1

## G.I. strings

Share of the light around each socket that string 1 (public 0) gives, per machine. A socket takes a string where the share is at most 0.25 or at least 0.75 on two machines, or on one machine and its wire agrees.

| Socket | String | Wire | machine-1 | machine-2 | machine-3 | machine-4 |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| `output.gi-0-left-side-string.emitter.1` | 1 |  | 0.97 | 0.97 | 0.99 | 0.96 |
| `output.gi-0-left-side-string.emitter.10` | 1 | string 1 | 0.95 | 0.91 | 0.99 | 0.99 |
| `output.gi-0-left-side-string.emitter.2` | 1 |  | 0.96 | 0.98 | 0.99 | 0.96 |
| `output.gi-0-left-side-string.emitter.3` | 1 |  | 0.95 | 0.97 | 0.99 | 0.96 |
| `output.gi-0-left-side-string.emitter.4` | 1 | string 1 | 0.94 | 0.93 | 0.90 | 0.97 |
| `output.gi-0-left-side-string.emitter.5` | 1 |  | 0.95 | 0.95 | 0.94 | 1.00 (too little) |
| `output.gi-0-left-side-string.emitter.6` | 1 |  | 0.93 | 0.99 | 0.99 | 0.99 |
| `output.gi-0-left-side-string.emitter.7` | 1 |  | 0.94 | 0.99 | 1.00 | 0.99 |
| `output.gi-0-left-side-string.emitter.8` | 1 |  | 0.94 | 0.99 |  | 0.99 (too little) |
| `output.gi-0-left-side-string.emitter.9` | 1 | string 1 | 0.97 | 0.95 | 0.99 | 0.99 |
| `output.gi-1-right-side-string.emitter.1` | 2 |  | 0.01 | 0.01 | 0.01 | 0.02 |
| `output.gi-1-right-side-string.emitter.10` | 2 |  |  | 0.00 |  | 0.03 |
| `output.gi-1-right-side-string.emitter.11` | 2 |  | 0.02 | 0.00 | 0.04 | 0.04 |
| `output.gi-1-right-side-string.emitter.12` | 2 |  | 0.04 | 0.02 | 0.02 | 0.05 (too little) |
| `output.gi-1-right-side-string.emitter.13` | 2 |  | 0.01 | 0.02 | 0.02 | 0.03 |
| `output.gi-1-right-side-string.emitter.14` | 2 |  | 0.03 | 0.04 | 0.05 | 0.02 |
| `output.gi-1-right-side-string.emitter.15` | 2 |  | 0.00 | 0.03 | 0.07 | 0.04 |
| `output.gi-1-right-side-string.emitter.2` | 2 |  | 0.01 | 0.01 | 0.01 | 0.01 |
| `output.gi-1-right-side-string.emitter.3` | 2 |  | 0.09 | 0.02 | 0.04 | 0.03 |
| `output.gi-1-right-side-string.emitter.4` | 2 | string 2 |  | 0.05 | 0.24 (too little) |  |
| `output.gi-1-right-side-string.emitter.5` | 2 | string 2 | 0.03 | 0.01 | 0.09 | 0.04 |
| `output.gi-1-right-side-string.emitter.6` | 2 |  | 0.01 | 0.01 | 0.13 | 0.03 |
| `output.gi-1-right-side-string.emitter.7` | 2 |  | 0.02 | 0.02 | 0.11 | 0.04 (too little) |
| `output.gi-1-right-side-string.emitter.8` | 2 |  |  | 0.01 | 0.15 | 0.06 (too little) |
| `output.gi-1-right-side-string.emitter.9` | 2 |  | 0.05 (too little) | 0.01 | 0.14 | 0.05 |

## Location drawings

139 of 152 checked placements lie within 0.07 of their own callout. The others:

- `output.solenoid-02-kickback.emitter`: 0.080 away. The callout line on the location drawing ends inside the outline of the left instruction card, below the coil.
- `output.solenoid-08-upper-right-eject.emitter`: 0.157 away. The callout line on the location drawing ends on the hole-in-one drop chute, not on the popper coil the photograph shows.
- `output.solenoid-21-lower-right-flasher.emitter`: 0.090 away. The callout line on the location drawing ends on the ring of the SPECIAL insert, where the photograph shows no flasher socket.
- `output.solenoid-24-underground-pass.emitter`: 0.130 away. The callout line on the location drawing ends on the cover at the front of the same assembly; the photographed coil body lies behind it, at the rear edge of the board.
- `output.solenoid-37-wheel-spin-counter-clock-wise.emitter`: 0.104 away. The callout line on the location drawing ends just inside the rim of the wheel, so it names the wheel and not the motor below it.
- `output.solenoid-38-wheel-spin-clock-wise.emitter`: 0.104 away. The callout line on the location drawing ends just inside the rim of the wheel, so it names the wheel and not the motor below it.
- `switch.matrix-25.sensor`: 0.076 away. The callout line on the location drawing ends short of the switch.
- `switch.matrix-44.sensor`: 0.101 away. The callout line on the location drawing ends at the edge of the upper playfield above the popper.
- `switch.matrix-45.sensor`: 0.074 away. One callout line on the location drawing serves switches 45 and 46 and ends between them and the ramp.
- `switch.matrix-46.sensor`: 0.075 away. One callout line on the location drawing serves switches 45 and 46 and ends between them and the ramp.
- `switch.matrix-63.sensor`: 0.144 away. The callout line on the location drawing ends just inside the rim of the wheel, so it names the wheel and not the board below it.
- `switch.matrix-64.sensor`: 0.144 away. The callout line on the location drawing ends just inside the rim of the wheel, so it names the wheel and not the board below it.
- `switch.matrix-73.sensor`: 0.197 away. The callout line on the location drawing ends at the rear end of the right ramp, away from the microswitch the photograph shows.

## Underside photograph

The fit uses 61 controls: lamp and G.I. sockets and the two rear corners of the board. Each one, predicted from the others, lands within 0.0146 of its known position.

## Projections

- trough: Switches 31 to 37 sit on the opto boards on both sides of the trough. They are projected onto the ball rest positions of the table's trough.
- second bulbs: Lamps 13 and 68 and flasher 25 have two bulbs under one insert, and the table lights the insert once. Both bulbs are projected onto the insert centre.
- coils of ball kickers and slingshots: Solenoids 3 and 6 to 8 are placed where the ball rests on the kicker, the centre of the table's switch 44, 38, 78 or 46 there, because that is where they act. The coil bodies stand below and beside it: in the underside photograph the yellow coil of solenoid 3 lies 0.039 from its point and the green coil of solenoid 8 lies 0.018 from its own. Solenoids 10 and 11 are placed at the centre of the slingshot arm they drive.
- shared mechanisms: The up and down coils, the down opto and the two hit switches of each gofer are placed at that gofer. The ramp coils and the ramp-down switches are placed at the centre of their drop ramp.
- flippers: Coils and end-of-stroke switches of a flipper are placed at its pivot.
- wheel: Both motor directions share the motor, and switches 63 and 64 share the two-opto board.

## Open

- `output.gi-2-gofer-spotlight.emitter.1`: Left spotlight: its socket is clipped to a bracket, so it can be turned. It stands differently on 3 machines, up to 0.064 apart; the limit is 0.025. The machines stand 0.016 (machine 224124), 0.045 (machine 225173), 0.065 (machine 226749) from the place (0.116901, 0.299856). Its place is therefore observed only. The rivet in its holder is at (0.121, 0.314), up to 0.049 apart on 3 machines. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `output.gi-2-gofer-spotlight.emitter.5`: Right spotlight: its socket is clipped to a bracket, so it can be turned. It stands differently on 4 machines, up to 0.070 apart; the limit is 0.025. The place (0.841, 0.442) is the middle of these machines, and they stand 0.050 (machine 224124), 0.020 (machine 226749), 0.013 (machine 225173), 0.019 (machine 225805) from it. The place that the record had before is 0.035 from it. Its place is therefore observed only. The rivet in its holder is at (0.874, 0.467), up to 0.024 apart on 3 machines. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `output.gi-2-gofer-spotlight.emitter.2`: Upper left spotlight of the stack: its socket is clipped to a bracket, so it can be turned. It was measured on 2 machines, up to 0.025 apart by the second reader and 0.023 by the first; the limit is 0.025. The machines stand 0.016 (machine 224124), 0.031 (machine 225173) from the place (0.241568, 0.286829). Its place is therefore observed only. The top of the post is at (0.264, 0.306), up to 0.010 apart on 2 machines. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `output.gi-2-gofer-spotlight.emitter.4`: Upper right spotlight of the stack: its socket is clipped to a bracket, so it can be turned. It was measured on 2 machines, up to 0.018 apart by the second reader and 0.015 by the first; the limit is 0.025. The place (0.326, 0.283) is the middle of these machines, and they stand 0.007 (machine 224124), 0.008 (machine 225173) from it. The place that the record had before is 0.034 from it. The upper left one on the same post points differently on the same two machines, 0.023 across and 76 VPX units in height, so their agreement doesn't settle this one. Its place is therefore observed only. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `output.gi-2-gofer-spotlight.emitter.3`: Lower spotlight of the stack: its socket is clipped to a bracket, so it can be turned. One machine alone shows it, at the place (0.323, 0.302). It was read once on each photograph. The place that the record had before is 0.061 from it. The two others on the same post don't stand where the table has them, so one machine can't settle this one. Its place is therefore observed only. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.

## Objects left out

- Older table Light25 and Light30, two extra G.I. lights on the upper playfield: photographs archive-936-ce43d1bd899f and 6739579-18 show only screw holes there.
