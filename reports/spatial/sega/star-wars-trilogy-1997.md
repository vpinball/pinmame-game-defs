# Star Wars Trilogy (Sega, 1997) spatial review

Retained VPX SHA-256 `d326bcdf2695b66af80d45d1e9e6e16464b8cc40989f7fd1a54e0f1d10937227`; script `0bb91109471a7c035d563db0c7ef1964681a3ae10d246315d483c826193ab81c`; 814-file extraction manifest `e9fddbe54f23ec9727e47a252b89a60a07ec17840afbcbadea63db2fd4368fb6`; manual `e8f6a95b744c7375213c7f6e8a1080f1ad186e35db2d31386354964320a4dc1d`.

Bounds: `left=0 top=0 right=952 bottom=2162`. Coordinates from table objects are x/952 and y/2162 rounded to at most six places. The measured points are pixels of the table's flat board scan, or go through the fit of a photograph or drawing to that scan.

## Placement status

- `validated`: 145 devices
- `observed`: 1 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 69
- used devices with no placement record: 0


## Projection classes

- **switch:** The part that carries the switch: trigger slot, target, trough switch, reed or roller switch. Projected: the bumper switches 49-52 onto the bumper the ball hits (the location drawing marks their brackets 0.08 to 0.13 away), and the end-of-stroke contacts 81 and 83 onto the flipper shafts.
- **lamp:** The insert light the script drives for each lamp, checked with the lamp location drawing. The table draws no bulb under an insert, so each point is the insert. Lamp 59 is placed in the bumper's opening, 0.03 to the right of the table's light. The four LEDs of each Han Solo board stand one above another, so 49-52 and 53-56 are placed at the foot of their board; the photographs do not settle the places of the single LEDs, and no placement rests on them. The green LEDs 63 and 64 are the ends of the gun barrels at rest.
- **solenoid:** The coil or magnet itself, the bumper's opening, the slingshot's kicker slot, the flipper's shaft or the flasher's insert. Projected: the trip coils 20-23 onto the slot of the target each one drops, and the reset coil 3 onto the middle of the bank it lifts. Q18 is the relay board, not the motor it switches.
- **gi:** The socket holes of the board and the bulbs of the three spotlights; no socket is assigned to a circuit.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 100 of the 100 table placements it checks ([seed](../../../tools/seeds/sega/star-wars-trilogy-1997-callouts.json)); the rest keep their observed status:


## Photo register

[Seed](../../../tools/seeds/sega/star-wars-trilogy-1997-photo-register.json). A position is read on one page and found again on another within 0.025; controls enclose it there and on at least one page that checks it.

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | ---: | ---: | ---: |
| scan | the retained table's own playfield picture: a flat scan of a bare board with its holes cut out | frame |  |  |
| pdf-71 | PDF page 71, printed page 68, bottom view of the playfield with its G.I. sockets | 46 | 0.0085 | 0.0127 |
| under-a | underside of the rear and middle of a playfield; https://pinside.com/pinball/forum/topic/star-wars-trilogy-my-first-restoration-project#post-5717438, photograph by RhinoPins | 21 | 0.0063 | 0.0089 |
| under-b | underside of a whole playfield; https://pinside.com/pinball/market/classifieds/archive/167879, photograph by conester | 23 | 0.0081 | 0.0129 |
| bench | a playfield on a bench, its slingshot plastics off; https://pinside.com/pinball/forum/topic/star-wars-trilogy-complete-tear-down-and-rebuild#post-7597017, photograph by Slashed_Ace | 38 | 0.0104 | 0.0111 |
| strip | the right side of a stripped playfield in its cabinet; https://pinside.com/pinball/forum/topic/sega-star-wars-trilogy-mylar-removal#post-3379093, photograph by debaser | 26 | 0.007 | 0.0088 |
| pdf-72 | PDF page 72, printed page 69, Assemblies Mounted Above (top view) | 13 | 0.0068 | 0.014 |
| pdf-63 | PDF page 63, printed page 60, Playfield & Cabinet - General Switches (top view) | 10 | 0.0069 | 0.0154 |
| pdf-26 | PDF page 26, printed page 21, Switch Matrix Grid Locations | 16 | 0.0153 | 0.0168 |
| pdf-7 | PDF page 7, printed DR. 7, coil locations | 17 | 0.0142 | 0.0252 |

| Placement | x | y | Measured on | Found again on (offset) |
| --- | ---: | ---: | --- | --- |
| `gi.relay.emitter.2` | 0.19 | 0.024 | scan | pdf-71 (0.0018), under-a (0.002) |
| `gi.relay.emitter.33` | 0.122 | 0.057 | scan | pdf-71 (0.0009) |
| `gi.relay.emitter.5` | 0.275 | 0.065 | scan | pdf-71 (0.0049) |
| `gi.relay.emitter.8` | 0.201 | 0.086 | scan | pdf-71 (0.0026) |
| `gi.relay.emitter.9` | 0.038 | 0.107 | scan | pdf-71 (0.0042) |
| `gi.relay.emitter.34` | 0.224 | 0.117 | scan | pdf-71 (0.0006), under-a (0.0058) |
| `gi.relay.emitter.12` | 0.115 | 0.153 | scan | strip (0.0012), under-a (0.0026) |
| `gi.relay.emitter.13` | 0.212 | 0.179 | scan | pdf-71 (0.0002), under-a (0.0031) |
| `gi.relay.emitter.14` | 0.109 | 0.225 | scan | pdf-71 (0.0008) |
| `gi.relay.emitter.1` | 0.793 | 0.019 | scan | pdf-71 (0.002) |
| `gi.relay.emitter.3` | 0.921 | 0.026 | scan | pdf-71 (0.0016) |
| `gi.relay.emitter.4` | 0.879 | 0.045 | scan | pdf-71 (0.0033) |
| `gi.relay.emitter.7` | 0.947 | 0.083 | scan | pdf-71 (0.0013) |
| `gi.relay.emitter.6` | 0.788 | 0.074 | scan | pdf-71 (0.0023), under-a (0.0126) |
| `gi.relay.emitter.10` | 0.768 | 0.111 | scan | pdf-71 (0.0011) |
| `gi.relay.emitter.11` | 0.867 | 0.112 | scan | pdf-71 (0.0006), under-a (0.0175) |
| `gi.relay.emitter.17` | 0.042 | 0.375 | scan | pdf-71 (0.0029), under-a (0.0011) |
| `gi.relay.emitter.19` | 0.053 | 0.405 | scan | pdf-71 (0.0032) |
| `gi.relay.emitter.20` | 0.942 | 0.551 | scan | strip (0.0014) |
| `gi.relay.emitter.21` | 0.931 | 0.567 | scan | strip (0.0023) |
| `gi.relay.emitter.23` | 0.959 | 0.609 | scan | strip (0.0031), under-b (0.0073), pdf-71 (0.0016) |
| `gi.relay.emitter.22` | 0.041 | 0.606 | scan | under-b (0.0027) |
| `gi.relay.emitter.24` | 0.038 | 0.622 | scan | under-b (0.004) |
| `gi.relay.emitter.26` | 0.187 | 0.721 | scan | bench (0.0033) |
| `gi.relay.emitter.28` | 0.213 | 0.759 | scan | bench (0.0029) |
| `gi.relay.emitter.25` | 0.728 | 0.718 | scan | bench (0.0044) |
| `gi.relay.emitter.27` | 0.702 | 0.756 | scan | bench (0.0041) |
| `gi.relay.emitter.30` | 0.156 | 0.806 | scan | bench (0.0027), strip (0.0005) |
| `gi.relay.emitter.32` | 0.22 | 0.826 | scan | bench (0.0028), strip (0.0006) |
| `gi.relay.emitter.29` | 0.76 | 0.803 | scan | bench (0.0028), under-b (0.0038) |
| `gi.relay.emitter.31` | 0.692 | 0.825 | scan | bench (0.0026), under-b (0.0019) |
| `switch.49-top-turbo-bumper.sensor` | 0.395 | 0.081 | scan | pdf-71 (0.0025), under-a (0.011) |
| `device.q9-top-turbo-bumper.effect` | 0.395 | 0.081 | scan | pdf-71 (0.0025), under-a (0.011) |
| `switch.50-left-turbo-bumper.sensor` | 0.289 | 0.163 | scan | pdf-71 (0.0009) |
| `device.q10-left-turbo-bumper.effect` | 0.289 | 0.163 | scan | pdf-71 (0.0009) |
| `switch.51-right-turbo-bumper.sensor` | 0.502 | 0.162 | scan | pdf-71 (0.0029) |
| `device.q11-right-turbo-bumper.effect` | 0.502 | 0.162 | scan | pdf-71 (0.0029) |
| `lamp.59-right-turbo-bumper.emitter` | 0.502 | 0.162 | scan | pdf-71 (0.0029) |
| `switch.52-bottom-turbo-bumper.sensor` | 0.395 | 0.247 | scan | pdf-71 (0.0008) |
| `device.q14-bottom-turbo-bumper.effect` | 0.395 | 0.247 | scan | pdf-71 (0.0008) |
| `switch.59-left-slingshot.sensor.1` | 0.206 | 0.705 | scan | bench (0.0043), pdf-63 (0.0024) |
| `switch.59-left-slingshot.sensor.2` | 0.242 | 0.75 | scan | bench (0.0032), pdf-63 (0.0024) |
| `switch.62-right-slingshot.sensor.1` | 0.708 | 0.705 | scan | bench (0.0036), pdf-63 (0.0015) |
| `switch.62-right-slingshot.sensor.2` | 0.674 | 0.745 | scan | bench (0.0073), pdf-63 (0.0055) |
| `device.q12-left-slingshot.effect` | 0.217 | 0.73 | scan | bench (0.0037) |
| `device.q13-right-slingshot.effect` | 0.697 | 0.729 | scan | bench (0.0033) |
| `device.q20-4-bank-target-1-top-down.effect` | 0.713 | 0.244 | scan | strip (0.0025) |
| `device.q21-4-bank-target-2-down.effect` | 0.74 | 0.275 | scan | strip (0.0008) |
| `device.q22-4-bank-target-3-down.effect` | 0.767 | 0.306 | scan | strip (0.0045) |
| `device.q23-4-bank-target-4-bottom-down.effect` | 0.793 | 0.336 | scan | strip (0.0023) |
| `device.q3-4-bank-drop-target-reset.effect` | 0.754 | 0.291 | scan | strip (0.0019) |
| `switch.12-4-ball-trough-1-left.sensor` | 0.675 | 0.926 | pdf-71 | pdf-63 (0.0036), pdf-26 (0.0064) |
| `switch.13-4-ball-trough-2.sensor` | 0.728 | 0.912 | pdf-71 | pdf-63 (0.0029), pdf-26 (0.0062) |
| `switch.14-4-ball-trough-3.sensor` | 0.781 | 0.898 | pdf-71 | pdf-63 (0.0017), pdf-26 (0.0079) |
| `switch.15-4-ball-trough-vuk-opto.sensor` | 0.857 | 0.873 | pdf-71 | pdf-63 (0.0037), under-b (0.0131), pdf-26 (0.0239) |
| `device.q1-trough-up-kicker.effect` | 0.857 | 0.873 | pdf-71 | under-b (0.0131), pdf-7 (0.0131) |
| `device.q2-auto-launch.effect` | 0.95 | 0.937 | pdf-71 | pdf-7 (0.0076), under-b (0.017) |
| `switch.21-drop-target-hole-under-trough.sensor` | 0.881 | 0.293 | pdf-71 | pdf-63 (0.003), pdf-26 (0.0074) |
| `switch.46-bottom-vuk.sensor` | 0.927 | 0.431 | pdf-71 | pdf-63 (0.0181), pdf-26 (0.0072) |
| `device.q6-bottom-vuk.effect` | 0.927 | 0.431 | pdf-71 | pdf-7 (0.005), pdf-63 (0.0181) |
| `device.q4-top-vuk.effect` | 0.675 | 0.102 | scan | pdf-71 (0.0017), pdf-7 (0.0039) |
| `switch.43-right-orbit-top.sensor` | 0.812 | 0.049 | scan | pdf-71 (0.023) |
| `device.q5-x-wing-cannon.effect` | 0.145 | 0.583 | scan | pdf-71 (0.0024), pdf-72 (0.0008) |
| `switch.35-x-wing-home.sensor` | 0.147 | 0.559 | pdf-71 | pdf-63 (0.0051), pdf-26 (0.0135) |
| `switch.36-x-wing-enable.sensor` | 0.107 | 0.586 | pdf-71 | pdf-63 (0.0009) |
| `switch.37-x-wing-loaded.sensor` | 0.132 | 0.543 | pdf-63 | pdf-26 (0.0151) |
| `switch.34-special-lane-under-x-wing.sensor` | 0.106 | 0.609 | scan | pdf-71 (0.0113), under-b (0.0031) |
| `device.q18-x-wing-motor-relay.effect` | 0.526 | 0.609 | pdf-71 | under-b (0.0099), pdf-7 (0.0094) |
| `device.q7-ramp-magnet.effect` | 0.275 | 0.095 | pdf-7 | pdf-72 (0.0029) |
| `switch.83-left-flipper-end-of-stroke.sensor` | 0.292 | 0.848 | scan | bench (0.0021), pdf-72 (0.0014) |
| `switch.81-right-flipper-end-of-stroke.sensor` | 0.624 | 0.847 | scan | bench (0.0024), pdf-72 (0.0022) |
| `device.q15-left-flipper.effect` | 0.292 | 0.848 | scan | bench (0.0021), pdf-72 (0.0014) |
| `device.q16-right-flipper.effect` | 0.624 | 0.847 | scan | bench (0.0024), pdf-72 (0.0022) |

## Parts above the board

[Seed](../../../tools/seeds/sega/star-wars-trilogy-1997-cameras.json). Each photograph is solved as a camera from 32 printed features; the largest miss of a control is 4.5 pixels. A checked part lies within 0.03 of its place on the board or a drawing.

| Part | x | y | Height | Photographs | Largest miss (px) | Compared with | Offset |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| barrel left | 0.376 | 0.184 | 262 | 4 | 6.6 | drawn lamp 63 | 0.007 |
| barrel right | 0.46 | 0.145 | 259 | 4 | 8.0 | drawn lamp 64 | 0.006 |
| bumper rear | 0.404 | 0.091 | 83 | 4 | 4.3 | scan s26 | 0.014 |
| bumper left | 0.298 | 0.169 | 76 | 4 | 6.1 | scan s27 | 0.01 |
| bumper right | 0.5 | 0.168 | 77 | 4 | 0.9 | scan s49 | 0.006 |
| bumper front | 0.396 | 0.249 | 72 | 4 | 4.7 | scan s61 | 0.003 |
| target 1 | 0.699 | 0.249 | 55 | 3 | 1.4 | scan s70 | 0.015 |
| target 2 | 0.727 | 0.278 | 51 | 3 | 4.1 | scan s71 | 0.013 |
| target 3 | 0.758 | 0.303 | 40 | 3 | 2.7 | scan s72 | 0.01 |
| target 4 | 0.77 | 0.348 | 61 | 3 | 9.0 | scan s73 | 0.026 |
| plate screw 1 | 0.786 | 0.272 | 150 | 5 | 11.2 |  |  |
| plate screw 2 | 0.787 | 0.271 | 126 | 5 | 8.6 |  |  |
| shake coil | 0.799 | 0.239 | 126 | 1 | 0.0 | drawn q26 | 0.017 |
| ramp magnet coil | 0.116 | 0.359 | 136 | 3 | 6.2 | drawn q17 | 0.01 |
| spotlight 1 bulb | 0.196 | 0.261 | 161 | 3 | 2.8 |  |  |
| spotlight 2 bulb | 0.679 | 0.188 | 140 | 4 | 10.6 |  |  |
| spotlight 3 bulb | 0.907 | 0.369 | 201 | 2 | 5.4 |  |  |
| rail screw rear | 0.979 | 0.559 | 81 | 3 | 2.3 | screw6 | 0.012 |
| rail screw front | 0.987 | 0.656 | 76 | 3 | 5.6 | screw15 | 0.006 |
| left LED board base | 0.862 | 0.48 | 81 | 3 | 3.6 | drawn board left | 0.016 |
| right LED board base | 0.961 | 0.489 | 89 | 3 | 2.1 | drawn board right | 0.012 |

The feet of the two Han Solo boards carry lamps 49-56. A second reader read them again on every photograph, without the first reads, and every lens that the controls of each photograph allow was tried. The left LED board then lies up to 0.026 from its end on the drawing with every mixture of the two readers' reads, which decides, and up to 0.055 with all reads moved in the worst directions at once, which is beyond the limit. The right LED board then lies up to 0.017 from its end on the drawing with every mixture of the two readers' reads, which decides, and up to 0.023 with all reads moved in the worst directions at once. The limit is 0.03. The focal lengths tried, in lengths of each photograph's long side: `sale-2` 0.838 to 0.88; `137859-11` 0.771 to 0.8; `137859-6` 0.832 to 0.866; `167879-7` 0.793 to 0.855; `167879-28` 0.785 to 0.804; `212814-7` 0.856 to 0.893; `212814-6` 0.864 to 0.894; `bench` 0.814 to 0.863; `212814-10` 0.888 to 0.916; `212814-5` 0.797 to 0.88; `167879-6` 0.999 to 1.07; `sale-10` 0.85 to 0.878; `sale-5` 0.824 to 0.932; `167879-5` 0.865 to 0.964; `212814-8` 0.743 to 0.806. A range ends where the residual of the controls has grown by 10 %.

The PDF page 81, printed page 78, Magna-Diverter Assembly, plan view, laid over the two photographed gun barrels, predicts `device.q7-ramp-magnet.effect` at 0.269, 0.101 (0.009 away) and `device.q25-magnet-slide.effect` at 0.147, 0.05 (0.011 away).

## Units under the board

[Seed](../../../tools/seeds/sega/star-wars-trilogy-1997-cameras-below.json). 4 undersides are solved as cameras in the same way, from holes, sockets and corners of the board (23, 25, 14, 14 controls, largest miss 19.2 pixels). A height below zero is a depth under the board.

| Part | x | y | Height | Photographs | Largest miss (px) | Compared with |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| first trough switch lead | 0.673 | 0.92 | -79 | 3 | 6.8 |  |
| second trough switch lead | 0.72 | 0.909 | -95 | 2 | 5.5 |  |
| first trough switch | 0.695 | 0.914 | -79 | 1 | 0.0 | `switch.12-4-ball-trough-1-left.sensor` |
| second trough switch | 0.742 | 0.903 | -95 | 1 | 0.0 | `switch.13-4-ball-trough-2.sensor` |
| third trough switch | 0.794 | 0.89 | -79 | 1 | 0.0 | `switch.14-4-ball-trough-3.sensor` |
| rubber bumper of the trough up-kicker | 0.819 | 0.886 | -266 | 2 | 3.3 |  |
| rubber bumper of the bottom VUK | 0.942 | 0.428 | -320 | 3 | 10.1 | `switch.46-bottom-vuk.sensor`, `device.q6-bottom-vuk.effect` |
| reed switch of the under-trough | 0.897 | 0.296 | -73 | 3 | 7.4 | `switch.21-drop-target-hole-under-trough.sensor` |
| bushing of the cannon's shaft | 0.142 | 0.585 | -115 | 4 | 4.6 | `device.q5-x-wing-cannon.effect` |
| upper screw of the cannon's motor | 0.246 | 0.615 | -116 | 3 | 5.8 |  |
| end of the cannon motor's output shaft | 0.276 | 0.595 | -126 | 4 | 5.7 |  |
| terminal block of the cannon's home switch | 0.148 | 0.565 | -106 | 4 | 8.6 | `switch.35-x-wing-home.sensor` |

Assembly drawings laid over the photographed parts:

- PDF page 74, printed page 71, 4-Ball Trough (OPTO) Assembly 500-6119-14, side view: `switch.14-4-ball-trough-3.sensor` at 0.788, 0.892 (0.009 away).
- PDF page 84, printed page 81, X-Wing Drive (Motor) Assembly 500-6175-00-56, plan view: `switch.35-x-wing-home.sensor` at 0.155, 0.565 (0.01 away), `switch.36-x-wing-enable.sensor` at 0.103, 0.589 (0.005 away).
- PDF page 83, printed page 80, Complete X-Wing Assembly 515-6651-00-56, plan view: `switch.37-x-wing-loaded.sensor` at 0.151, 0.541 (0.019 away).

## Open

- `gi.relay.emitter.15`: Left spotlight: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.073 apart; the limit is 0.03. The machines stand 0.006 (machine 137859), 0.001 (machine 167879), 0.074 (machine 212814) from the place (0.196, 0.261). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only. The screw of its bracket is at (0.125, 0.264), up to 0.018 apart on 3 machines. Over every lens that the photographs' controls allow the machines put it up to 0.032 apart, beyond the limit, so the screw doesn't settle the lamp. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `gi.relay.emitter.35`: Spotlight right of the top centre: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.060 apart; the limit is 0.03. The machines stand 0.064 (machine 137859), 0.023 (machine 167879), 0.004 (machine 212814) from the place (0.679, 0.188). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only. The screw of its bracket is at (0.711, 0.219), up to 0.033 apart on 3 machines. That is beyond the limit, so the screw doesn't settle the lamp. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.
- `gi.relay.emitter.18`: Right spotlight: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.073 apart by the second reader and 0.049 by the first; the limit is 0.03. The machines stand 0.055 (machine 137859), 0.006 (machine 167879), 0.016 (machine 212814) from the place (0.907, 0.369). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only. Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit.

## Promotion decision

partial: the three spotlights can be turned and stand differently on three machines, so their places are observed only. Every other placement is confirmed by a second source. The table objects agree with their callouts on the location drawings; every other position is measured on one picture and found again on another, or located on several photographs, and none rests on the manual's drawings alone.
