# The Party Zone (Bally, 1991) spatial review

Machine `bally.the-party-zone.1991`. Status: partial. Every switch, coil, motor, lamp, flasher and G.I. bulb of the playfield is placed, the back popper (switch 41 and coil 1) and the Comic's mouth (coil 6) `observed` only; the other devices carry a controlled `not_applicable` record.

The geometry source is the retained table (SHA-256 `845c85bdbea1dbe526f992e17770da0d480d5a757a4ed090d16e9771bb67a649`), with playfield bounds 952 by 2024. Its object places are rounded to six digits, measured places to three.

## Evidence decisions

- **Bulbs under the wood.** The table's playfield picture is a flat scan of a real bare board, and an unused board in a sale advertisement checks it. The 64 G.I. and flash bulbs sit in its holes; the two boards differ by at most 0.0061. `gi-sockets-and-wires.md` gives the wires and glass colours that assign the 54 G.I. bulbs to their strings.
- **Location drawings.** 128 of 128 callouts of the manual's three drawings agree with the published places within 0.07.
- **Parts above the wood.** 13 photographs of assembled machines carry cameras fitted on the printed artwork. Four parts were located by two groups of machines apart, which differ by at most 0.017. Parts whose place is known otherwise come out within 0.011. These are the figures of the best lens of each photograph. Another lens that the controls allow, with reads one pixel off, sets the two groups 0.022 apart for lamp 83 at the Comic's top and 0.026 for lamp 84 at its left ear; the callouts of both agree as well. For the Comic's mouth it is 0.032, more than the limit of 0.03, and the drawing disagrees, so the mouth is observed only.
- **Trough switches 76-78** come from the Switch Locations drawing. The three labels have no leaders, but they lie in the bare board's trough opening, one ball apart, and a switch wire is visible at 78.
- **The table's own places are not used** for the switches 41, 71, 72 and 75, the coils 1 and 6 and the flashers other than the rocket's. The table puts the cottage switch 71 about 0.07 from the real one.

## Weaker points

- One photograph, of a stripped playfield, shows the body of switch 71. It is taken at the height of the Comic's flasher socket beside it; callout 71 ends 0.03 away.
- Switch 72 rests on three photographs of one machine. Callout 72 agrees with it.
- The drawing puts the back-panel parts about 0.04 further right (the Comic) or left (switch 31) than photographs and table do.
- The back popper hangs behind the wood's rear edge, where neither the drawings nor the photographs have a control; see the blockers. The focal lengths tried, in lengths of each photograph's long side: `U` 1.043 to 2.145; `X` 0.5 to 0.721. A range ends where the residual of the controls has grown by 10 %, but for the short end of `X`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.
- Holes 33 and 44 show no bulb on any picture. Their sockets have wires of the red string, and the parts list counts 54 sockets for the 45 holes and nine bracket bulbs.

## Blockers

- `placement.switch.41`, `placement.solenoid.1`: The popper hangs behind the wood's rear edge. Its place is the ring that the Switch Locations drawing draws there; the Solenoid/Flasher Locations drawing puts the ring 0.003 away. The controls of both drawings are openings of the wood and end 0.1 in front of the ring, so they do not enclose it. Two photographs from below show the popper, but every lens that their controls allow and a read one pixel off can put it 0.124 from the ring, against a limit of 0.03, and the table's kicker lies 0.045 from the ring. Resolution path: a photograph of the back panel from above, or an underside with known points of the cabinet behind the wood, that shows the popper and marks on both sides of it.
- `placement.solenoid.6`: The Comic's mouth is measured on photographs of two groups of machines. With the best lens of each photograph the two groups put it 0.017 apart, but another lens that the photographs' controls allow, with reads one pixel off, puts them 0.032 apart, more than the limit of 0.03. Nothing else holds the place: the drawing's callout ends 0.08 away, on the box behind the Comic, and the table sets its whole Comic apart from the photographs, the mouth by 0.025 and the ears and the top by 0.02 to 0.03. Resolution path: a photograph of the back panel square on, or two photographs of one machine from above taken with one lens, that show the mouth and marks of the playfield on both sides of the Comic.

## Second measurements

### Published place against the bare board's opening (normalized)

- placement.lamp.12: 0.0032
- placement.lamp.13: 0.0028
- placement.lamp.14: 0.0018
- placement.lamp.15: 0.0035
- placement.lamp.21: 0.0059
- placement.lamp.22: 0.0019
- placement.lamp.23: 0.0045
- placement.lamp.24: 0.0024
- placement.lamp.25: 0.0023
- placement.lamp.26: 0.0035
- placement.lamp.27: 0.0036
- placement.lamp.28: 0.0035
- placement.lamp.34: 0.0025
- placement.lamp.35: 0.003
- placement.lamp.36: 0.0023
- placement.lamp.37: 0.0041
- placement.lamp.38: 0.0018
- placement.lamp.41: 0.0011
- placement.lamp.42: 0.0038
- placement.lamp.43: 0.0037
- placement.lamp.44: 0.0033
- placement.lamp.45: 0.0027
- placement.lamp.46: 0.0036
- placement.lamp.47: 0.0032
- placement.lamp.48: 0.004
- placement.lamp.52: 0.0037
- placement.lamp.55: 0.0082
- placement.lamp.56: 0.0026
- placement.lamp.57: 0.0044
- placement.lamp.58: 0.0018
- placement.lamp.61: 0.0037
- placement.lamp.62: 0.0043
- placement.lamp.63: 0.0035
- placement.lamp.64: 0.0005
- placement.lamp.65: 0.0034
- placement.lamp.66: 0.003
- placement.lamp.67: 0.0035
- placement.lamp.68: 0.0052
- placement.lamp.71: 0.0034
- placement.lamp.74: 0.0028
- placement.lamp.75: 0.0006
- placement.lamp.76: 0.0031
- placement.lamp.77: 0.0006
- placement.lamp.81: 0.0027
- placement.lamp.82: 0.0028
- placement.solenoid.11: 0.0006
- placement.solenoid.12: 0.0031
- placement.solenoid.13: 0.0006
- placement.solenoid.2: 0.0002
- placement.solenoid.4: 0.002
- placement.solenoid.45: 0.0008
- placement.solenoid.46: 0.0008
- placement.solenoid.47: 0.001
- placement.solenoid.48: 0.001
- placement.switch.26: 0.0016
- placement.switch.27: 0.0018
- placement.switch.28: 0.0018
- placement.switch.42: 0.0002
- placement.switch.43: 0.0006
- placement.switch.44: 0.0031
- placement.switch.45: 0.0006
- placement.switch.54: 0.0031
- placement.switch.55: 0.0025
- placement.switch.56: 0.0033
- placement.switch.57: 0.0027
- placement.switch.58: 0.0023
- placement.switch.61: 0.0033
- placement.switch.62: 0.0021
- placement.switch.63: 0.0034
- placement.switch.64: 0.0059
- placement.switch.65: 0.0053
- placement.switch.66: 0.0036
- placement.switch.67: 0.002
- placement.switch.68: 0.0032
- placement.switch.73: 0.0085
- placement.switch.74: 0.01
- placement.switch.85: 0.0027

### Trough

- switch 76, units from the middle of the trough opening: 16.9
- switch 77, units from the middle of the trough opening: 9.9
- switch 78, units from the middle of the trough opening: 3.3
- switches 76 and 77, units apart: 48.2
- switches 77 and 78, units apart: 49.0
- switch 78, normalized distance to the switch wire seen in the trough: 0.0188

### Published place against a part located on photographs (normalized)

- comic flasher socket: 0.0
- comic left ear: 0.004
- comic left ear, other machines: 0.005
- comic mouth: 0.008
- comic mouth, other machines: 0.009
- comic right ear: 0.0
- comic top: 0.003
- comic top, other machines: 0.002
- cottage foot: 0.0
- cottage foot, other machines: 0.0
- cottage switch body: 0.0
- ozone lamp: 0.0
- ramp switch body: 0.0
- rocket tail root: 0.026

## Callouts that were not checked

- `placement.solenoid.45`: The page prints no callout for the flipper coils; the flipper shaft holes of two bare boards check them.
- `placement.solenoid.46`: The page prints no callout for the flipper coils; the flipper shaft holes of two bare boards check them.
- `placement.solenoid.47`: The page prints no callout for the flipper coils; the flipper shaft holes of two bare boards check them.
- `placement.solenoid.48`: The page prints no callout for the flipper coils; the flipper shaft holes of two bare boards check them.
- `placement.solenoid.6`: The drawing sets the whole Comic about 0.04 further right than photographs of two groups of machines do, and ends this callout on the box behind it, 0.08 from the mouth.
- `placement.switch.52`: Printed behind the head without a leader of its own; the three optos sit on one board, A-14766, where callout 51 ends.
- `placement.switch.53`: Printed behind the head without a leader of its own; the three optos sit on one board, A-14766, where callout 51 ends.

## Explicit projections

- pinmame.input.switch 51: The three optos of board A-14766 read a disc on the head's shaft below the playfield; they are placed at the head's axis.
- pinmame.input.switch 52: The three optos of board A-14766 read a disc on the head's shaft below the playfield; they are placed at the head's axis.
- pinmame.input.switch 53: The three optos of board A-14766 read a disc on the head's shaft below the playfield; they are placed at the head's axis.
- pinmame.output.solenoid 3: The jaw's coil turns with the head and is placed at the head's axis.
- pinmame.output.solenoid 23: The head's motor hangs below the playfield and is placed at the head's axis.

## Counts

- Placements: 193
- Input addresses with a validated place: 45
- Input addresses with an observed place: 1
- Outputs with a validated place: 90
- Outputs with an observed place: 2
- Inputs with a controlled `cabinet_or_service` record: 17
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `internal_nonvisual` record: 2
- Inputs with a controlled `unused` record: 14
- Outputs with a controlled `cabinet_or_service` record: 4
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 8
- Outputs with a controlled `virtual` record: 14

## Retained evidence

- Table extraction `external:pinmame-vpx-sources/bally/the-party-zone-1991/2090989069_PartyZone(1991)SG1bsoNMod/manifest.json`, SHA-256 `6d94999ab4c5c5e3810008f54c641f55fda70a7790cdc60d878e3264e95db43e`, 827 files.
- Photographs and pixel reads `external:pinmame-review-artifacts/the-party-zone-1991/photographs`, manifest SHA-256 `8bd05dec943903a56dd199ce8a1c5015ef636435f01eff655aa1c1e96b271225`.
