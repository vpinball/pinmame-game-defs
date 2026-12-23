# Star Wars Trilogy (Sega, 1997) spatial blockers

Retained VPX SHA-256 `d326bcdf2695b66af80d45d1e9e6e16464b8cc40989f7fd1a54e0f1d10937227`; script `0bb91109471a7c035d563db0c7ef1964681a3ae10d246315d483c826193ab81c`; 814-file extraction manifest `e9fddbe54f23ec9727e47a252b89a60a07ec17840afbcbadea63db2fd4368fb6`; manual `e8f6a95b744c7375213c7f6e8a1080f1ad186e35db2d31386354964320a4dc1d`.

Bounds: `left=0 top=0 right=952 bottom=2162`. Coordinates from table objects are x/952 and y/2162 rounded to at most six places. The points measured on a drawing go through that page's affine control fit instead, which maps pixels to the same normalized frame.

## Placement status

- `validated`: 93 devices
- `observed`: 53 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 69
- used devices with no placement record: 0


## Projection classes

- **switch:** The centre of the table object for each switch (trigger, target, bumper). The end-of-stroke contacts 81 and 83 are projected onto the flippers. The trough switches 12-15, the drop target hole 21, the special lane and X-Wing switches 34-37, the bottom VUK 46 and both switches of each slingshot (59, 62) are measured on the switch location drawing.
- **lamp:** The insert light the script drives for each lamp. The table draws no bulb under an insert, so each point is the insert, not a measured socket. The Han Solo LEDs 49-56 come from the table's lights beside the figure, which the drawing only boxes in a grid. The green LEDs 63 and 64 are measured at the barrel tips on DR. 7.
- **solenoid:** The bumper, slingshot wall or flipper the script fires, and each flasher's light at its insert. The other coils and magnets are measured on DR. 7, which marks the coil itself or points an arrow at it. Q18 is placed at the motor it runs: the page draws the relay board only in a detail circle that shows no mounting place.
- **gi:** The lights of the table's GI collection that draw a bulb; observed only, with no circuit assigned.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 100 of the 105 table placements it checks ([seed](../../../tools/seeds/sega/star-wars-trilogy-1997-callouts.json)); the rest keep their observed status:

- `switch.43-right-orbit-top.sensor`: callout 43 on pdf-26, 0.074 normalized away.
- `switch.49-top-turbo-bumper.sensor`: callout 49 on pdf-26, 0.114 normalized away.
- `switch.50-left-turbo-bumper.sensor`: callout 50 on pdf-26, 0.110 normalized away.
- `switch.51-right-turbo-bumper.sensor`: callout 51 on pdf-26, 0.089 normalized away.
- `switch.52-bottom-turbo-bumper.sensor`: callout 52 on pdf-26, 0.122 normalized away.

## Unresolved physical geometry

- 28 devices are measured on the drawings rather than placed from the table: device.q1-trough-up-kicker, device.q17-x-wing-diverter-magnet, device.q18-x-wing-motor-relay, device.q2-auto-launch, device.q20-4-bank-target-1-top-down, device.q21-4-bank-target-2-down, device.q22-4-bank-target-3-down, device.q23-4-bank-target-4-bottom-down, device.q25-magnet-slide, device.q26-tie-fighter-shake, device.q3-4-bank-drop-target-reset, device.q5-x-wing-cannon, device.q6-bottom-vuk, device.q7-ramp-magnet, lamp.63-ramp-diverter-left, lamp.64-ramp-diverter-right, switch.12-4-ball-trough-1-left, switch.13-4-ball-trough-2, switch.14-4-ball-trough-3, switch.15-4-ball-trough-vuk-opto, switch.21-drop-target-hole-under-trough, switch.34-special-lane-under-x-wing, switch.35-x-wing-home, switch.36-x-wing-enable, switch.37-x-wing-loaded, switch.46-bottom-vuk, switch.59-left-slingshot, switch.62-right-slingshot. They stay observed. 3 of the 30 points lie inside the hull of their page's controls (device.q18-x-wing-motor-relay.effect, switch.62-right-slingshot.sensor.1, switch.62-right-slingshot.sensor.2); the fit extrapolates to the others.
- The bumper switches 49-52 are placed on the bumper centre, while the drawing marks each stack switch on its bracket 0.08 to 0.13 away.
- The right orbit top switch 43 is drawn as a long rollover, and the point read on it lies 0.074 from the table's trigger, just over the 0.07 limit.
- The bumper coils 9-11 and 14, the top VUK coil 4 and the slingshot coils 12 and 13 keep their table positions unconfirmed: DR. 7 prints the bumper numbers in boxes that mark no part, and the three callouts left are too few to fit the page.
- The Han Solo LEDs 49-56 and the end-of-stroke contacts 81 and 83 cannot be checked on a drawing; 81 and 83 are projections. The flipper coils 46 and 48 sit on the flipper pivots, which are controls on DR. 7, so nothing there checks them.
- The 32 G.I. sockets come from the table alone. The manual has no G.I. location drawing and no bulb count per circuit, so neither their positions nor their number is confirmed; that needs a factory socket drawing or photographs of a lamp-side playfield.

## Promotion decision

partial: coils and switches measured rather than confirmed, projected flipper coils and end-of-stroke contacts, unconfirmed LED positions and an uncounted G.I. keep spatial_placement in coverage.missing.
