# Junk Yard (Williams, 1996) spatial review

104 of 170 positions are validated and 66 are observed. The definition stays partial.

## Blockers

- G.I. strings 1 and 2: Which string a G.I. socket belongs to is not settled. The points are the lights the retained script switches with this string, not measured sockets. Owner photographs of the wired underside contradict that split: the socket beside one of the script's string-2 lights carries string 1's white-brown wire. Resolution path: photograph the playfield in the ROM's T.6 G.I. test with one string lit at a time, or follow the brown and the orange wire pairs from J105 on a machine.
- Flashers 27 and 28: the drawing fixes the area, but not which of the sockets there each circuit feeds. Resolution path: a photograph of the rear underside with the BLU-ORG and BLU-YEL drive wires readable, or the ROM's flasher test on a machine.
- The other observed positions have no check that could have failed: their drawing callout ends beside the part, the drawing gives the position itself, or the photograph's control points do not enclose them. Resolution path: a photograph of the wired underside of the front and rear ends of the playfield, square to the board.

## Evidence

- Table: `Junk Yard (Williams 1996).vpx` v1.3 by mfuegemann, SHA-256 `8ff2c1c8ae3457a4b88ff2207bc506d07435b049343301ded4dbf8e855bef07f`, bounds `left=0 top=0 right=952 bottom=2162`. Its extraction has 1008 files, manifest SHA-256 `bb9b127b90d2e892f18707933288e15a080819e7d27cefaf787ee04379adbdbc`. It is the only retained table; a newer script is a rework of the same one.
- Location drawings, manual pages 2-35, 2-37 and 2-39: an independent reader read every callout. The three pages print the same drawing, so 46 lamp inserts of page 2-37 are the controls of all three. 96 of 114 checked positions agree within 0.07.
- Underside photograph, Pinside post 3651580: 17 control points, largest leave-one-out offset 0.0139. A read validates a position only inside the outline of the control points.

## Observed positions

- `device.auto-plunger.effect`
- `device.back-right-flashers.emitter`
- `device.cars-flashers.emitter`
- `device.cars-flashers.emitter.2`
- `device.dog-face-flasher.emitter`
- `device.dog-house-flasher.emitter`
- `device.scoop-down.effect`
- `device.scoop-flashers.emitter`
- `device.scoop-up.effect`
- `device.shooter-flasher.emitter`
- `device.trough.effect`
- `lamp.matrix-12.emitter`
- `lamp.matrix-13.emitter`
- `lamp.matrix-14.emitter`
- `lamp.matrix-15.emitter`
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
- all G.I. positions

## Positions read off a drawing

The table has no usable object for these parts, so the end of the printed callout line is the position. Those marked extrapolated lie outside the outline of the page's control points, where the fit is only an estimate. A second drawing or photograph with control points around them would confirm them.

- `device.cars-flashers.emitter`: page 2-39, extrapolated
- `device.shooter-flasher.emitter`: page 2-39, extrapolated
- `switch.matrix-28.sensor`: page 2-35, extrapolated
- `switch.matrix-31.sensor`: page 2-35, extrapolated
- `switch.matrix-32.sensor`: page 2-35, extrapolated
- `switch.matrix-33.sensor`: page 2-35, extrapolated
- `switch.matrix-34.sensor`: page 2-35, extrapolated
- `switch.matrix-35.sensor`: page 2-35, extrapolated
- `switch.matrix-36.sensor`: page 2-35, extrapolated
- `switch.matrix-37.sensor`: page 2-35, extrapolated

## Sockets of the size G.I. uses, measured in the underside photograph

Wires are what independent readers saw in owner photographs of the wired playfield. String 1 is white-brown and brown at J105, string 2 white-orange and orange. One of the rear sockets near the crane belongs to flasher 28. Positions near the board's edges lie outside the control points and are good to about 0.02.

| Position | Wires |
| --- | --- |
| 0.615, 0.031 | white-brown |
| 0.566, 0.059 | not readable |
| 0.562, 0.094 | not readable |
| 0.517, 0.046 | not readable |
| 0.682, 0.157 | white-brown |
| 0.928, 0.156 | two dark and two pale grey-brown wires |
| 0.880, 0.178 | thin maroon and dark blue or black wires |
| 0.371, 0.069 | not readable |
| 0.328, 0.102 | not readable |
| 0.277, 0.127 | not readable |
| 0.088, 0.126 | not readable |
| 0.229, 0.167 | not readable |
| 0.204, 0.216 | not readable |
| 0.090, 0.234 | two red-brown wires, not orange |
| 0.070, 0.367 | not readable |
| 0.061, 0.403 | not readable |
| 0.095, 0.508 | not readable |
| 0.089, 0.536 | not readable |
| 0.082, 0.566 | not readable |
| 0.974, 0.409 | brown and white |
| 0.881, 0.521 | brown |
| 0.868, 0.563 | not readable |
| 0.862, 0.596 | not readable |
| 0.825, 0.393 | brown |
| 0.107, 0.772 | jumper from the socket beside it, which has the orange wire |
| 0.158, 0.798 | orange |
| 0.224, 0.820 | not readable |
| 0.821, 0.769 | not readable |
| 0.768, 0.797 | not readable |
| 0.701, 0.817 | not readable |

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
