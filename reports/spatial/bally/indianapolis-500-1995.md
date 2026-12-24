# Indianapolis 500 (Bally, 1995) spatial review

Status: observed. Every switch, coil, flasher, motor and lamp is placed from the retained table or carries a controlled `not_applicable` record. The playfield general-illumination sockets are measured on photographs but `observed`, because their strings are not proven, switch 75 is `observed`, and the race track's four G.I. bulbs are not placed, which keeps the record at `machines/partial/bally/indianapolis-500-1995.json`.

The geometry source is the retained known-working `Indianapolis_500_VPX_1.1_RTM.vpx` (SHA-256 `a009c201fa4956ee086243486465e08917540c9a5044f5f14b88e24e704e2aeb`); its embedded script (SHA-256 `bbb957330598291fbd8be3d89e6de2c6f4c541f417f66d443809ff2fe8302f72`) is the runtime binding authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=2162`; every table coordinate is x/952 and y/2162 rounded to six places. The G.I. sockets are read on the table's 1024 x 2048 playfield picture, which spans the same frame: x/1024 and y/2048, rounded to three places.

## Evidence decisions

- The embedded script is the runtime authority; the July 1995 Operators Handbook and the 152-page operations manual are the physical inventory, construction and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry, and photographs of real playfields supply the G.I. sockets.
- Manual reconciliation (`external:pinmame-review-artifacts/indianapolis-500/manual-reconciliation.md`): All 28 callouts on the handbook's solenoid/flasher location drawing (printed 7) were measured through a least-squares refit; every one reaches its table object within 0.07 normalized (largest 18 at 0.064 and the lower 27 socket at 0.065) except 01, the documented auto-plunger projection. Every placed switch was overlaid on the handbook's switch-location drawing (printed 5) through a seven-point fit and ends on or within about a marker width of its marker; the four closest calls (25, 35, 54, 75) were re-measured through a ten-point least-squares refit, which leaves 54 (0.075) and 75 (0.064-0.078) over the limit. The photo register settles 54; 75 stays observed. The other switches were not re-measured through the refit. The documented projections (trough optos 41-45, turbo optos 63/66) are exempt from the distance rule; their callouts reach the trough and the turbo.
- Sensors inside a mechanism (the trough optos, the turbo's ball-sense and index optos) and the Lightup LEDs are documented projections onto the mechanism or target that carries them.
- Left Side Flasher 27 has two sockets and two placements; every other flasher has one.
- G.I. strings 4 and 5 and the backbox bulbs of strings 1 and 3 are backbox devices and are not placed.

## Blockers

- No source traces each playfield G.I. socket to its string. The manuals print only the string names, connectors and bulb types; the table groups its lights by region and contradicts the wires seen at the right edge; and in the underside photographs most sockets show only the thin yellow jumpers every string uses. All 37 sockets are measured but stay observed. Promotion needs the feeds of each socket traced on a real machine, or photographs of the playfield with one string lit at a time.
- The four bulbs of the race track's two reflector fixtures belong to G.I. string 2 and are known, but not placed: they stand above the playfield, their sockets swivel, and no photograph found shows them inside enough controls.
- Switch 75 (Right Ramp Enter) stays observed: through the refitted handbook switch drawing its callout ends 0.064-0.078 from its trigger, above the 0.07 limit on one of three reads, and no photograph found shows the switch.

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
| `gi.string-3.emitter.12` | 0.045 | 0.459 | bare 0.009, lit 0.0079 |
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

- Placements: 172
- Validated input addresses: 41
- Observed-only input addresses: 1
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

Refused. `coverage.missing` is `["spatial_placement"]`: no source traces the 37 playfield G.I. sockets to their strings, the four race-track bulbs are not placed, and switch 75 fails the factory switch-drawing check.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/indianapolis-500-1995/extracted-vpxtool.manifest.json`, SHA-256 `1febbab77b92e2cd5d2f0ad4cfedb2d8eb6768e38aeefb3bf1f087af8b44dba1`, 1031 files, 152451195 bytes.
- Handbook SHA-256 `537bf77824588e57e34b58a995611b850b25a0445ea2d8b9401a2fd9c50ffdda`; operations manual SHA-256 `89d0cb19701e21b6136d073a270d774c2304775655fe29e70e6b802f657df808`.
