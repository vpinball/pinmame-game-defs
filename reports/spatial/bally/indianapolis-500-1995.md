# Indianapolis 500 (Bally, 1995) spatial review

Status: observed. Every switch, coil, flasher, motor and lamp is placed from the retained table or from photographs, or carries a controlled `not_applicable` record. The playfield general-illumination bulbs are all placed, but the string of 11 of the 37 sockets in the playfield is not proven, and neither is the place of 3 race-track bulbs. They are `observed`, which keeps the record at `machines/partial/bally/indianapolis-500-1995.json`.

The geometry source is the retained known-working `Indianapolis_500_VPX_1.1_RTM.vpx` (SHA-256 `a009c201fa4956ee086243486465e08917540c9a5044f5f14b88e24e704e2aeb`); its embedded script (SHA-256 `bbb957330598291fbd8be3d89e6de2c6f4c541f417f66d443809ff2fe8302f72`) is the runtime binding authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=2162`; every table coordinate is x/952 and y/2162 rounded to six places. The G.I. sockets are read on the table's 1024 x 2048 playfield picture, which spans the same frame: x/1024 and y/2048, rounded to three places.

## Evidence decisions

- The embedded script is the runtime authority; the July 1995 Operators Handbook and the 152-page operations manual are the physical inventory, construction and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry, and photographs of real playfields supply the G.I. sockets; recordings of the light show give them their strings.
- Manual reconciliation (`external:pinmame-review-artifacts/indianapolis-500/manual-reconciliation.md`): All 28 callouts on the handbook's solenoid/flasher location drawing (printed 7) were measured through a least-squares refit; every one reaches its table object within 0.07 normalized (largest the lower 27 socket at 0.065) except 01, the documented auto-plunger projection. Callout 18 was 0.064 from the table's car and ends 0.021 from the hub measured since. Every placed switch was overlaid on the handbook's switch-location drawing (printed 5) through a seven-point fit and ends on or within about a marker width of its marker; the four closest calls (25, 35, 54, 75) were re-measured through a ten-point least-squares refit, which leaves 54 (0.075) and 75 (0.064-0.078) over the limit. The photo register settles 54. Photographs settle 75: they place the gate's axle 0.024 from the table's trigger, and the three reads of callout 75 end 0.051, 0.052 and 0.072 from it. The other switches were not re-measured through the refit. The documented projections (trough optos 41-45, turbo optos 63/66) are exempt from the distance rule; their callouts reach the trough and the turbo.
- Sensors inside a mechanism (the trough optos, the turbo's ball-sense and index optos) and the Lightup LEDs are documented projections onto the mechanism or target that carries them.
- Left Side Flasher 27 has two sockets and two placements; every other flasher has one.
- G.I. strings 4 and 5 and the backbox bulbs of strings 1 and 3 are backbox devices and are not placed.

## Blockers

- 11 of the 37 G.I. sockets in the playfield have no proven string: gi.string-1.emitter.1, gi.string-1.emitter.3, gi.string-1.emitter.4, gi.string-1.emitter.7, gi.string-1.emitter.8, gi.string-1.emitter.9, gi.string-1.emitter.10, gi.string-2.emitter.13, gi.string-2.emitter.14, gi.string-2.emitter.15, gi.string-3.emitter.20. In the recordings of the ROM's light show on two machines the strings mix there, a ramp or plastic hides the socket, only one machine reads it clearly, or the two contradict each other (emitter 1 of string 1). In the underside photographs these sockets show only the thin yellow jumpers every string uses. Promotion needs a photograph from above of the playfield without ramps and plastics in a dark room for each of the strings 1, 2 and 3 lit alone (test T.6 lights them one by one), on two machines, or the feeds of these sockets traced on one machine that a recording confirms.
- 3 of the race track's four bulbs have an unconfirmed position: gi.string-2.emitter.20 (The sockets swivel, and the pictures of three machines miss one place by 48 pixels, over the limit of 20), gi.string-2.emitter.21 (The controls do not enclose it), gi.string-2.emitter.22 (The controls do not enclose it). Promotion needs two photographs of one machine from different sides that show both fixtures and the playfield's artwork up to the right edge and the rear wall.

## Photo register

`tools/seeds/bally/indianapolis-500-1995-photo-register.json` holds the pixel reads and `tools/playfield_register.py` fits them. A separate reader, who saw only gridded crops and no table coordinates, read the points on the three photographs, except seven controls. The curator read the flat picture: each hole is the centre of its dark area, each control part is read by eye. The seven controls the curator read lie around the Ten Point switch on the rear-right photograph: the corners of the yellow arrow, the corner of the right wood island and the outline of the lane switch slot. The curator matched each photographed hole and bulb to a hole of the flat picture. The bulbs in holes h10 and h45 show only as glow behind a post; their reads L07 and L31 lie 0.014 and 0.016 from the holes, beyond the limit, so the bare playfield alone checks those two holes. The bulbs in h5, h15 and h21 are also read from their glow and are marked low. The bulbs in h6, h8, h9 and h14 are seen lit in Pinside forum image 606c00f2e2b4 but have no pixel read. The front left corner of the blue field, whose photographed edge is unclear, is not used as a control. Every check must land within 0.0125 of the playfield, controls within 0.02 of a position take no part in checking it, and every position lies inside its controls on a photograph that checks it.

| Image | Controls | Largest residual | Largest leave-one-out |
| --- | ---: | ---: | ---: |
| bare | 59 | 0.0123 | 0.0133 |
| lit | 34 | 0.0082 | 0.0095 |
| rear-right | 15 | 0.0056 | 0.01 |
| scan | the frame itself | - | - |

| Position | x | y | Checks |
| --- | ---: | ---: | --- |
| `gi.string-1.emitter.1` | 0.219 | 0.064 | bare 0.0019, lit 0.0036 |
| `gi.string-1.emitter.10` | 0.128 | 0.356 | bare 0.0092, lit 0.0036 |
| `gi.string-1.emitter.11` | 0.291 | 0.375 | bare 0.0068, lit 0.0042 |
| `gi.string-1.emitter.12` | 0.166 | 0.422 | bare 0.0091, lit 0.0074 |
| `gi.string-1.emitter.13` | 0.045 | 0.459 | bare 0.009, lit 0.0079 |
| `gi.string-1.emitter.2` | 0.076 | 0.113 | bare 0.002, lit 0.0081 |
| `gi.string-1.emitter.3` | 0.393 | 0.108 | bare 0.0044, lit 0.0063 |
| `gi.string-1.emitter.4` | 0.114 | 0.271 | bare 0.0082, lit 0.0054 |
| `gi.string-1.emitter.7` | 0.124 | 0.087 | bare 0.0014, lit 0.0049 |
| `gi.string-1.emitter.8` | 0.406 | 0.153 | bare 0.0049 |
| `gi.string-1.emitter.9` | 0.196 | 0.303 | bare 0.0084, lit 0.001 |
| `gi.string-2.emitter.10` | 0.859 | 0.41 | bare 0.012, lit 0.0093 |
| `gi.string-2.emitter.12` | 0.929 | 0.027 | bare 0.0045 |
| `gi.string-2.emitter.13` | 0.522 | 0.134 | bare 0.0048 |
| `gi.string-2.emitter.14` | 0.568 | 0.151 | bare 0.0049 |
| `gi.string-2.emitter.15` | 0.663 | 0.264 | bare 0.0077, rear-right 0.0016, lit 0.0101 |
| `gi.string-2.emitter.16` | 0.815 | 0.352 | bare 0.0115, rear-right 0.0039, lit 0.0008 |
| `gi.string-2.emitter.17` | 0.958 | 0.458 | bare 0.0122, lit 0.003 |
| `gi.string-2.emitter.18` | 0.929 | 0.501 | bare 0.0112, lit 0.0012 |
| `gi.string-2.emitter.4` | 0.59 | 0.126 | bare 0.0044 |
| `gi.string-2.emitter.5` | 0.866 | 0.126 | bare 0.0029, rear-right 0.0041, lit 0.0049 |
| `gi.string-2.emitter.6` | 0.774 | 0.126 | bare 0.0046, rear-right 0.0026, lit 0.0076 |
| `gi.string-2.emitter.7` | 0.682 | 0.126 | bare 0.0053, rear-right 0.0042, lit 0.0037 |
| `gi.string-2.emitter.8` | 0.723 | 0.347 | bare 0.009, rear-right 0.0039, lit 0.0095 |
| `gi.string-3.emitter.1` | 0.051 | 0.562 | bare 0.0074, lit 0.0017 |
| `gi.string-3.emitter.10` | 0.689 | 0.816 | bare 0.0029, lit 0.003 |
| `gi.string-3.emitter.11` | 0.697 | 0.878 | bare 0.003, lit 0.0005 |
| `gi.string-3.emitter.20` | 0.087 | 0.614 | bare 0.0067, lit 0.0028 |
| `gi.string-3.emitter.22` | 0.865 | 0.618 | bare 0.0088, lit 0.0001 |
| `gi.string-3.emitter.26` | 0.852 | 0.666 | bare 0.0074 |
| `gi.string-3.emitter.3` | 0.071 | 0.656 | bare 0.0047, lit 0.0002 |
| `gi.string-3.emitter.4` | 0.224 | 0.816 | bare 0.0017, lit 0.0009 |
| `gi.string-3.emitter.5` | 0.148 | 0.856 | bare 0.0061, lit 0.0025 |
| `gi.string-3.emitter.6` | 0.216 | 0.878 | bare 0.0047, lit 0.003 |
| `gi.string-3.emitter.7` | 0.189 | 0.775 | bare 0.0007, lit 0.0051 |
| `gi.string-3.emitter.8` | 0.725 | 0.775 | bare 0.0037, lit 0.0067 |
| `gi.string-3.emitter.9` | 0.764 | 0.856 | bare 0.0041, lit 0.0013 |
| `switch.matrix-54.sensor` | 0.838 | 0.334 | bare 0.0102, rear-right 0.0021, sw54 0.0024 |

Every other large hole on the flat picture:

- (0.078, 0.086): rear left corner, large hole; no G.I. socket.
- (0.343, 0.13): rear island, large hole; no G.I. socket.
- (0.398, 0.201): small fitted ring by the laptop artwork; no socket.
- (0.17, 0.393): left strip, large hole; no G.I. socket.
- (0.851, 0.387): right wood island, large hole; no G.I. socket.
- (0.911, 0.547): bushing of the upper right flipper.
- (0.054, 0.633): left edge, large hole; the lower bulb of flasher 27.
- (0.074, 0.683): small fitted ring at the left edge; no socket.
- (0.215, 0.763): left slingshot, rear switch hole.
- (0.251, 0.806): left slingshot, front switch hole.
- (0.286, 0.901): bushing of the lower left flipper.
- (0.912, 0.644): right edge, large hole; the bulb of flasher 26.
- (0.701, 0.762): right slingshot, rear switch hole.
- (0.663, 0.807): right slingshot, front switch hole.
- (0.627, 0.901): bushing of the lower right flipper.

## Strings of the G.I. sockets

`tools/seeds/bally/indianapolis-500-1995-gi-video.json` holds the reads of the recordings and `tools/gi_video.py` measures them. Each figure is the share of the light around the socket that comes from strings 1, 2 and 3 (public 0, 1 and 2), then the part of that area the strings light clearly. A string needs 0.75 of the light and 0.06 of the area, on both machines or on one and by the wire. Emitter 15 of string 2 sits on that limit on machine-1, so that reading is not counted.

| Socket | machine-1 | machine-2 | Wire | String |
| --- | --- | --- | --- | --- |
| `gi.string-1.emitter.1` | 0.00 / 1.00 / 0.00, 0.31 | 0.84 / 0.12 / 0.04, 0.45 |  | open |
| `gi.string-1.emitter.10` | 0.95 / 0.03 / 0.01, 0.92 | 0.82 / 0.17 / 0.01, 0.03 |  | open |
| `gi.string-1.emitter.11` | 0.83 / 0.16 / 0.00, 0.71 | 0.86 / 0.12 / 0.03, 0.27 |  | 1 |
| `gi.string-1.emitter.12` | 0.87 / 0.13 / 0.00, 0.63 | 0.94 / 0.05 / 0.01, 0.34 |  | 1 |
| `gi.string-1.emitter.13` | 0.91 / 0.07 / 0.02, 0.75 | 0.96 / 0.02 / 0.02, 0.19 |  | 1 |
| `gi.string-1.emitter.2` | 0.91 / 0.08 / 0.02, 0.32 | 0.92 / 0.06 / 0.02, 0.46 |  | 1 |
| `gi.string-1.emitter.3` | 0.44 / 0.56 / 0.00, 0.88 | 0.68 / 0.30 / 0.02, 0.55 |  | open |
| `gi.string-1.emitter.4` | 0.94 / 0.02 / 0.04, 0.93 | - |  | open |
| `gi.string-1.emitter.7` | - | 0.84 / 0.06 / 0.10, 0.51 |  | open |
| `gi.string-1.emitter.8` | 0.74 / 0.26 / 0.00, 0.62 | 0.90 / 0.08 / 0.02, 0.53 |  | open |
| `gi.string-1.emitter.9` | 0.89 / 0.10 / 0.01, 0.98 | 0.79 / 0.21 / 0.00, 0.03 |  | open |
| `gi.string-2.emitter.10` | 0.08 / 0.89 / 0.03, 0.84 | 0.08 / 0.88 / 0.05, 0.73 | 2 | 2 |
| `gi.string-2.emitter.12` | 0.03 / 0.96 / 0.01, 0.97 | 0.00 / 0.93 / 0.07, 0.96 |  | 2 |
| `gi.string-2.emitter.13` | 0.34 / 0.66 / 0.01, 0.92 | 0.20 / 0.70 / 0.09, 0.41 |  | open |
| `gi.string-2.emitter.14` | 0.34 / 0.63 / 0.03, 0.58 | 0.13 / 0.83 / 0.04, 0.47 |  | open |
| `gi.string-2.emitter.15` | 0.23 / 0.75 / 0.02, 0.25 | 0.18 / 0.82 / 0.01, 0.73 |  | open |
| `gi.string-2.emitter.16` | 0.09 / 0.89 / 0.02, 0.92 | 0.00 / 0.93 / 0.07, 0.63 |  | 2 |
| `gi.string-2.emitter.17` | 0.05 / 0.92 / 0.04, 0.83 | 0.05 / 0.89 / 0.06, 0.59 | 2 | 2 |
| `gi.string-2.emitter.18` | 0.07 / 0.87 / 0.06, 0.75 | 0.10 / 0.75 / 0.15, 0.53 | 2 | 2 |
| `gi.string-2.emitter.4` | 0.09 / 0.90 / 0.02, 0.97 | 0.04 / 0.90 / 0.06, 0.92 |  | 2 |
| `gi.string-2.emitter.5` | 0.05 / 0.91 / 0.03, 0.80 | 0.12 / 0.85 / 0.03, 0.72 |  | 2 |
| `gi.string-2.emitter.6` | 0.07 / 0.92 / 0.01, 0.92 | 0.15 / 0.84 / 0.02, 0.85 |  | 2 |
| `gi.string-2.emitter.7` | 0.12 / 0.86 / 0.02, 0.90 | 0.18 / 0.81 / 0.01, 0.86 |  | 2 |
| `gi.string-2.emitter.8` | 0.12 / 0.86 / 0.02, 0.50 | 0.00 / 0.92 / 0.08, 0.28 |  | 2 |
| `gi.string-3.emitter.1` | 0.09 / 0.01 / 0.90, 0.33 | 0.00 / 0.09 / 0.90, 0.26 |  | 3 |
| `gi.string-3.emitter.10` | 0.03 / 0.00 / 0.97, 0.76 | 0.01 / 0.12 / 0.87, 0.77 |  | 3 |
| `gi.string-3.emitter.11` | 0.04 / 0.00 / 0.96, 0.78 | 0.01 / 0.12 / 0.88, 0.88 |  | 3 |
| `gi.string-3.emitter.20` | 0.27 / 0.00 / 0.73, 0.03 | 0.00 / 0.04 / 0.96, 0.02 |  | open |
| `gi.string-3.emitter.22` | 0.09 / 0.00 / 0.90, 0.72 | 0.05 / 0.18 / 0.77, 0.82 |  | 3 |
| `gi.string-3.emitter.26` | 0.05 / 0.00 / 0.95, 0.76 | 0.02 / 0.15 / 0.83, 0.57 |  | 3 |
| `gi.string-3.emitter.3` | 0.23 / 0.01 / 0.77, 0.29 | 0.02 / 0.10 / 0.88, 0.33 |  | 3 |
| `gi.string-3.emitter.4` | 0.01 / 0.00 / 0.98, 0.63 | 0.01 / 0.16 / 0.82, 0.80 |  | 3 |
| `gi.string-3.emitter.5` | 0.02 / 0.01 / 0.97, 0.83 | 0.00 / 0.15 / 0.85, 0.95 |  | 3 |
| `gi.string-3.emitter.6` | 0.01 / 0.01 / 0.98, 0.77 | 0.00 / 0.15 / 0.85, 0.92 |  | 3 |
| `gi.string-3.emitter.7` | 0.01 / 0.01 / 0.98, 0.83 | 0.04 / 0.08 / 0.89, 0.80 |  | 3 |
| `gi.string-3.emitter.8` | 0.04 / 0.00 / 0.96, 0.78 | 0.04 / 0.12 / 0.84, 0.16 |  | 3 |
| `gi.string-3.emitter.9` | 0.04 / 0.00 / 0.96, 0.64 | 0.01 / 0.09 / 0.90, 0.90 |  | 3 |

## Raised parts from photographs

`tools/seeds/bally/indianapolis-500-1995-cameras.json` holds the reads; `tools/photo_cameras.py` solves one camera per picture and places the parts. A separate reader, who saw only gridded crops and no table coordinates, read the bulbs, the ends of the gate axle, the bumper caps, the lane slots and the two lane inserts. The curator read the hub. The artwork controls are patches of the table's playfield picture found again on each picture by feature matching (find_artwork.py in the retained folder). The cameras miss their worst control by 3.0 pixels (overview, 32 controls), 4.6 pixels (lit, 33 controls), 0.9 pixels (video, 30 controls). The caps of two jet bumpers and the gate check the cameras: they must come out within 0.03 of the table's objects.

| Part | x | y | Height in inches | Pictures | Largest miss in pixels | From the table's object |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| right jet bumper, top of its cap | 0.833 | 0.217 | 2.7 | 2 | 4.9 | 0.008 (Bumper Bumper2) |
| front jet bumper, top of its cap | 0.727 | 0.311 | 3.0 | 2 | 2.5 | 0.014 (Bumper Bumper3) |
| ramp gate, axle | 0.804 | 0.37 | 3.0 | 2 | 12.1 | 0.024 (Trigger sw75) |
| race track, middle of the hub ring | 0.735 | 0.086 | 5.6 | 3 | 15.2 |  |
| left fixture, left bulb | 0.437 | 0.186 | 4.7 | 2 | 1.2 |  |

These bulbs fail a term of the check, so their placements stay `observed`:

| Part | x | y | Height in inches | Largest miss in pixels | Beyond the controls | Reason |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| left fixture, right bulb | 0.511 | 0.193 | 6.7 | 48.5 | 0.0 | The sockets swivel, and the pictures of three machines miss one place by 48 pixels, over the limit of 20. |
| right fixture, left bulb | 0.876 | 0.218 | 5.8 | 6.3 | 0.025 | The controls do not enclose it. |
| right fixture, right bulb | 0.937 | 0.187 | 5.8 | 6.5 | 0.092 | The controls do not enclose it. |

## Explicit projections

- pinmame.input.switch 41: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmTrough keeps the balls virtually and pulses Top Trough on each Trough (solenoid 13) eject, so no table object represents the individual trough opto positions; the manual draws 41-45 along the A-19963 outhole ball trough at the lower right.
- pinmame.input.switch 42: Projected onto the trough eject kicker (Kicker BallRelease); the retained script's cvpmTrough.InitSwitches Array(42, 43, 44, 45) models the four ball positions virtually.
- pinmame.input.switch 43: Projected onto the trough eject kicker (Kicker BallRelease); see switch 42.
- pinmame.input.switch 44: Projected onto the trough eject kicker (Kicker BallRelease); see switch 42.
- pinmame.input.switch 45: Projected onto the trough eject kicker (Kicker BallRelease); see switch 42.
- pinmame.input.switch 63: Projected onto the turbo housing (Primitive Turbo_Bottom, table object center): the sensor is the A-14231/A-14232 LED/phototransistor pair mounted through the A-20065 turbo housing wall, and the retained script sets public 63 from its own turbo simulator (CloseBallSense/OpenBallSense) rather than from a playfield object.
- pinmame.input.switch 66: Projected onto the turbo housing (Primitive Turbo_Bottom, table object center): the sensor is the A-20047 Turbo Opto PCB mounted under the impeller inside the A-20038 Turbo Motor Assembly, and the retained script sets public 66 from its own turbo simulator (CloseTurboIndex/OpenTurboIndex).
- pinmame.output.lamp 71: Lightup LED projected onto its target face, Wall sw56.
- pinmame.output.lamp 72: Lightup LED projected onto its target face, Wall sw56.
- pinmame.output.lamp 73: Lightup LED projected onto its target face, Wall sw56.
- pinmame.output.lamp 74: Lightup LED projected onto its target face, Wall sw56.
- pinmame.output.lamp 75: Lightup LED projected onto its target face, Wall sw57.
- pinmame.output.lamp 76: Lightup LED projected onto its target face, Wall sw57.
- pinmame.output.lamp 77: Lightup LED projected onto its target face, Wall sw57.
- pinmame.output.lamp 78: Lightup LED projected onto its target face, Wall sw57.
- pinmame.output.lamp 81: Lightup LED projected onto its target face, Wall sw58.
- pinmame.output.lamp 82: Lightup LED projected onto its target face, Wall sw58.
- pinmame.output.lamp 83: Lightup LED projected onto its target face, Wall sw58.
- pinmame.output.lamp 84: Lightup LED projected onto its target face, Wall sw58.
- pinmame.output.solenoid 1: Auto plunger projected onto shooter-lane switch SW25; the Plunger1 object lies below the playfield bounds.

## Counts

- Placements: 176
- Validated input addresses: 42
- Observed-only input addresses: 0
- Validated output bindings: 92
- Observed-only output bindings: 3
- Inputs with a controlled `cabinet_or_service` record: 17
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 3
- Inputs with a controlled `unused` record: 17
- Outputs with a controlled `cabinet_or_service` record: 6
- Outputs with a controlled `unused` record: 4
- Outputs with a controlled `virtual` record: 14

## Promotion decision

Refused. `coverage.missing` is `["spatial_placement"]`: the string of 11 playfield G.I. sockets and the place of 3 race-track bulbs are not proven.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/indianapolis-500-1995/extracted-vpxtool.manifest.json`, SHA-256 `1febbab77b92e2cd5d2f0ad4cfedb2d8eb6768e38aeefb3bf1f087af8b44dba1`, 1031 files, 152451195 bytes.
- Handbook SHA-256 `537bf77824588e57e34b58a995611b850b25a0445ea2d8b9401a2fd9c50ffdda`; operations manual SHA-256 `89d0cb19701e21b6136d073a270d774c2304775655fe29e70e6b802f657df808`.
