# No Good Gofers (Williams, 1997) spatial review

Status: partial. Every playfield device has a position for each of its parts, and each position rests on at least one check named under evidence. 26 positions are only observed, because the blockers below decide which circuit lights them. The definition stays partial for that reason.

Positions are object centres of the table with SHA-256 `4bee526048a464ae4fab05dc52e6de5963788c9e089f5171dcf3824f76fdbced`, normalized as x/952.941 and y/2164.706 from the rear left corner, unless the evidence below names a measurement.

## Blockers

- Which G.I. sockets belong to string 0 and which to string 1. Wires readable in photographs put string 0 on the right and string 1 on the left at some sockets of each side; the split of 10 and 15 rests on the tables' light groups. Resolution path: photograph the playfield in the ROM's T.6 G.I. test with one string lit at a time, or trace the wires of the sockets whose ends are hidden.
- Whether solenoid 21 lights both the clear dome on the right ramp and the bulb in the playfield beside the right rail. The manual counts one #89, both tables light the dome, and photographs show a second flasher socket with wires that run on. Resolution path: run the ROM's T.5 flasher test on output 21 and see which bulbs flash, or check continuity from J111-5 to both sockets.

## Evidence

208 placements. One placement can rest on several checks:

- manual drawing, described in the seed: 2
- own callout on a location drawing: 139
- owner photograph, described in the seed: 20
- part found in the underside photograph: 16
- measured in the underside photograph: 8
- socket found in the underside photograph: 59
- projection: 10
- routed hole in the playfield scan: 19
- older table within 0.025: 145
- two sockets on either side of the older table's light: 1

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

## Objects left out

- Older table Light25 and Light30, two extra G.I. lights on the upper playfield: photographs archive-936-ce43d1bd899f and 6739579-18 show only screw holes there.
