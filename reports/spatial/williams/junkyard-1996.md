# Junk Yard (Williams, 1996) spatial review

124 of 169 positions are validated and 45 are observed. The definition stays partial.

## Blockers

- G.I. strings 1 and 2: The string of 18 of the 31 general-illumination sockets is not settled: their wires are hidden, blurred, or seen on the re-used harness of one machine only. They are listed with the string of the settled sockets on their half of the board. Resolution path: photograph the playfield in the ROM's T.6 G.I. test with one string lit at a time, or follow the brown and the orange wire pairs from J105 on a machine.
- The other observed positions have no check that could have failed: their drawing callout ends beside the part, the drawing gives the position itself, or the photograph's control points do not enclose them. Resolution path: a photograph of the wired underside of the front and rear ends of the playfield, square to the board.

## Evidence

- Table: `Junk Yard (Williams 1996).vpx` v1.3 by mfuegemann, SHA-256 `8ff2c1c8ae3457a4b88ff2207bc506d07435b049343301ded4dbf8e855bef07f`, bounds `left=0 top=0 right=952 bottom=2162`. Its extraction has 1008 files, manifest SHA-256 `bb9b127b90d2e892f18707933288e15a080819e7d27cefaf787ee04379adbdbc`. It is the only retained table; a newer script is a rework of the same one.
- Location drawings, manual pages 2-35, 2-37 and 2-39: an independent reader read every callout. The three pages print the same drawing, so 46 lamp inserts of page 2-37 are the controls of all three. 96 of 114 checked positions agree within 0.07.
- Underside photograph, Pinside post 3651580: 17 control points, largest leave-one-out offset 0.0139. A read validates a position only inside the outline of the control points.
- Bare boards: 8 photographs show the holes that the board picture inside the table shows. Each hole used here agrees within 0.012 on at least one photograph whose control points enclose it. The close photograph of the rear underside also shows the sockets of lamps 11-16 on their boards; they stand above the wood, so they confirm the lamps only within 0.05 and in the right order.

## Observed positions

- `device.auto-plunger.effect`
- `device.back-right-flashers.emitter`
- `device.dog-face-flasher.emitter`
- `device.scoop-down.effect`
- `device.scoop-flashers.emitter`
- `device.scoop-up.effect`
- `device.shooter-flasher.emitter`
- `device.trough.effect`
- `switch.generic-115.sensor`
- `switch.matrix-28.sensor`
- `switch.matrix-31.sensor`
- `switch.matrix-32.sensor`
- `switch.matrix-33.sensor`
- `switch.matrix-34.sensor`
- `switch.matrix-35.sensor`
- `switch.matrix-36.sensor`
- `switch.matrix-37.sensor`
- `switch.matrix-46.sensor`
- `switch.matrix-47.sensor`
- `switch.matrix-48.sensor`
- `switch.matrix-53.sensor`
- `switch.matrix-54.sensor`
- `switch.matrix-66.sensor`
- `switch.matrix-71.sensor`
- `switch.matrix-72.sensor`
- `switch.matrix-73.sensor`
- `switch.matrix-76.sensor`
- the G.I. sockets marked open below

## Positions read off a drawing

The table has no usable object for these parts, so the end of the printed callout line is the position. Those marked extrapolated lie outside the outline of the page's control points, where the fit is only an estimate. A second drawing or photograph with control points around them would confirm them.

- `device.shooter-flasher.emitter`: page 2-39, extrapolated
- `switch.matrix-28.sensor`: page 2-35, extrapolated
- `switch.matrix-31.sensor`: page 2-35, extrapolated
- `switch.matrix-32.sensor`: page 2-35, extrapolated
- `switch.matrix-33.sensor`: page 2-35, extrapolated
- `switch.matrix-34.sensor`: page 2-35, extrapolated
- `switch.matrix-35.sensor`: page 2-35, extrapolated
- `switch.matrix-36.sensor`: page 2-35, extrapolated
- `switch.matrix-37.sensor`: page 2-35, extrapolated

## General illumination

The holes are certain; only the string of a socket can be open. A string is settled where two separate readings agree on the feed, or on a jumper to such a socket, and a machine with its factory wiring shows every step. What each photograph shows is in the excerpt `general-illumination-wires.md`.

| Socket | Position | String |
| --- | --- | --- |
| `gi.string-1.emitter.1` | 0.806, 0.770 | settled |
| `gi.string-1.emitter.2` | 0.690, 0.815 | settled |
| `gi.string-1.emitter.4` | 0.755, 0.795 | settled |
| `gi.string-1.emitter.14` | 0.853, 0.599 | open |
| `gi.string-1.emitter.29` | 0.610, 0.029 | open, wires seen on one re-used harness |
| `gi.string-1.emitter.30` | 0.562, 0.057 | open, wires seen on one re-used harness |
| `gi.string-1.emitter.31` | 0.558, 0.096 | open, wires seen on one re-used harness |
| `gi.string-1.emitter.32` | 0.516, 0.042 | open |
| `gi.string-1.emitter.33` | 0.683, 0.157 | settled |
| `gi.string-1.emitter.34` | 0.935, 0.155 | settled |
| `gi.string-1.emitter.35` | 0.882, 0.179 | open, wires seen on one re-used harness |
| `gi.string-1.emitter.36` | 0.974, 0.412 | settled |
| `gi.string-1.emitter.37` | 0.876, 0.524 | open |
| `gi.string-1.emitter.38` | 0.865, 0.567 | open |
| `gi.string-1.emitter.39` | 0.828, 0.392 | open, wires seen on one re-used harness |
| `gi.string-1.emitter.40` | 0.942, 0.018 | settled |
| `gi.string-2.emitter.1` | 0.268, 0.129 | open |
| `gi.string-2.emitter.5` | 0.366, 0.067 | open |
| `gi.string-2.emitter.6` | 0.323, 0.103 | open |
| `gi.string-2.emitter.7` | 0.075, 0.133 | open |
| `gi.string-2.emitter.8` | 0.217, 0.168 | open |
| `gi.string-2.emitter.9` | 0.194, 0.216 | open |
| `gi.string-2.emitter.10` | 0.072, 0.238 | open |
| `gi.string-2.emitter.11` | 0.061, 0.370 | open |
| `gi.string-2.emitter.12` | 0.048, 0.410 | open |
| `gi.string-2.emitter.13` | 0.081, 0.515 | settled |
| `gi.string-2.emitter.14` | 0.079, 0.539 | settled |
| `gi.string-2.emitter.15` | 0.074, 0.569 | settled |
| `gi.string-2.emitter.16` | 0.105, 0.769 | settled |
| `gi.string-2.emitter.17` | 0.154, 0.793 | settled |
| `gi.string-2.emitter.18` | 0.220, 0.813 | settled |

Retired numbers, never to be used again: `gi.string-1.emitter.3`, `gi.string-1.emitter.5`, `gi.string-1.emitter.6`, `gi.string-1.emitter.7`, `gi.string-1.emitter.8`, `gi.string-1.emitter.9`, `gi.string-1.emitter.10`, `gi.string-1.emitter.11`, `gi.string-1.emitter.12`, `gi.string-1.emitter.13`, `gi.string-1.emitter.15`, `gi.string-1.emitter.16`, `gi.string-1.emitter.17`, `gi.string-1.emitter.18`, `gi.string-1.emitter.19`, `gi.string-1.emitter.20`, `gi.string-1.emitter.21`, `gi.string-1.emitter.22`, `gi.string-1.emitter.23`, `gi.string-1.emitter.24`, `gi.string-1.emitter.25`, `gi.string-1.emitter.26`, `gi.string-1.emitter.27`, `gi.string-1.emitter.28`, `gi.string-2.emitter.2`, `gi.string-2.emitter.3`, `gi.string-2.emitter.4`. They stood at lights of the table.

## Projections

- `device.auto-plunger.effect`: Projected onto the auto plunger object of the table.
- `device.bus-diverter.effect`: Projected onto the diverter flap (Wall Sol6) that the coil turns.
- `device.dog-face-flasher.emitter`: Projected onto the dog-house kicker (Kicker DogHole). The table has no object for this bulb.
- `device.left-slingshot.effect`: Projected onto the slingshot rubber (Wall LeftSlingShot), beside the slot of the kicker arm.
- `device.move-dog.effect`: Projected onto the dog (Primitive Spike) that the coil moves.
- `device.power-crane.effect`: Projected onto the crane arm's mount (Primitive PCraneArm). The coil is the A-20099 Coil Assembly of the Moving Crane Assembly A-21523, which also carries the mount, arm and plunger (2-20).
- `device.refrigerator-popper.effect`: Projected onto the popper opening (Kicker Sol2). The coil hangs on a bracket below it.
- `device.right-slingshot.effect`: Projected onto the slingshot rubber (Wall RightSlingShot), beside the slot of the kicker arm.
- `device.scoop-down.effect`: Projected onto the left fork of the scoop (Primitive P_Fork1), which the script's ScoopDown handler moves.
- `device.scoop-up.effect`: Projected onto the left fork of the scoop (Primitive P_Fork1), which solenoid 21 raises again.
- `device.trough.effect`: Projected onto the release kicker (Kicker BallRelease) at the front of the shooter lane, where the ejected ball arrives.
- `switch.matrix-42.sensor`: Projected onto the sewer kicker (Kicker Sewer) at the sewer opening. The opto pair sits below the playfield.
- `switch.matrix-43.sensor`: Projected onto the refrigerator popper (Kicker Sol2), which the opto pair watches.
- `device.hold-crane.effect`: Shares the point of device.power-crane.effect: the same assembly.
- `device.lower-left-flipper-hold.effect`: Shares the point of device.lower-left-flipper-power.effect: the same assembly.
- `device.lower-right-flipper-hold.effect`: Shares the point of device.lower-right-flipper-power.effect: the same assembly.
- `switch.generic-111.sensor`: Shares the point of device.lower-right-flipper-power.effect: the same assembly.
- `switch.generic-113.sensor`: Shares the point of device.lower-left-flipper-power.effect: the same assembly.
