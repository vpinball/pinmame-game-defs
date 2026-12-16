# NASCAR (Stern, 2005) spatial blockers

Retained VPX SHA-256 `1bb18772126a5a64fc5e67eaca9d33a09c465485323271ecbde9ac802d8d41d3`; script `e78c4ee663dcfaf65bf4324193f6178097a0b396402a5d394474b5bd7f3aad59`; 925-file extraction manifest `7d720108756dcfa5397e14680c4c61cbdfb443e2f8157450ba68e71499412376`; world-space OBJ export `external:pinmame-vpx-sources/stern/nascar-2005/export-zedonius-1.01-vpu/Nascar (Stern 2005) 1.01_PMDsurround 1.02.obj` (`751b57e7b646add77d62fc182391eead4b55a622819f7c0542d418d38060ddbb`, verified against table bumper controls: sw49/sw49Ring offset 0.000004, sw50/sw50Ring offset 0.000003, sw51/sw51Ring offset 0.000004); manual `fdde9eedbd684f972413c14e724dc39a96107e205c737bc68594561988fa8c30`.

Bounds: `left=0 top=0 right=952 bottom=2180`. Every canonical coordinate is x/952 and y/2180 rounded to at most six places.

## Placement status

- `validated`: 119 devices
- `observed`: 36 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 56
- used/optional devices with no placement record: 4

  - `device.aux1-uk-left-up-down-post-left-outlane-ball-deflector`
  - `device.aux2-uk-center-up-down-post`
  - `device.aux3-uk-right-up-down-post-right-outlane-ball-deflector`
  - `device.q32-test-car-flashers-x2`

## Projection classes

- **switch:** The centre of the VPX object the embedded script binds to each switch (trigger, gate, spinner, wall target, kicker, slingshot wall, bumper). Trough switches 11-15 are projected onto BallRelease, Track Exit Popper 30 onto Drain, Windmill Motor Opto 20 onto Rotor, Car Mech Down 39 onto TestCar, and EOS contacts 81/83 onto their flippers.
- **lamp:** The centre of the insert Light each lamp's NFadeL call drives (all 80 playfield bulb placements across lamps 1-78, including l8a/l8b and l60a/l60b).
- **solenoid:** The kicker, plunger, bumper, slingshot wall, flipper, diverter, magnet trigger, post wall, primitive or modelled flasher dome the script binds. Garage Release (Q5) and Garage Raise (Q14) project onto TestCar, 3-Bank Reset (Q12) onto sw18, Track Exit Popper (Q7) onto Drain, and Midway Sign (Q29) onto the transformed world-space mesh bounds center of Primitive Flag (from the retained vpxtool export obj --units vpu export). For Q30/Q31 only the modelled Mini-Mars domes (FlasherT1/FlasherT2) are placed; table render lights f30a/f31a have is_bulb_light=false and show_bulb_mesh=false (withheld), the third Q30/Q31 bulbs and upper Q32 Test Car flasher lie outside DR. 7's 5-control bumper/flipper convex hull, and the lower Q32 bulb (inside the hull) is withheld together with its pair so Q32 carries no partial unmodelled placement.
- **gi:** The 19 gi2-gi20 Light members of aGILights with show_bulb_mesh=true (excluding Opto1 and bulb-less render lights gi1 and gi21); observed only. Reconciling all 33 standard US GI bulbs (physical.quantity = 33): 19 placed playfield bulbs + 2 unlocated playfield sockets (21 playfield total) + 10 unlocated rear-panel sockets on F27 + 2 US coin-door cabinet bulbs on F26.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 122 of the 140 table placements it checks ([seed](../../../tools/seeds/stern/nascar-2005-callouts.json)); the rest keep their observed status:

- `device.q13-right-ramp-diverter.effect`: callout 13 on pdf-9, 0.075 normalized away.
- `device.q15-left-flipper.effect`: callout 15 on pdf-9, 0.125 normalized away.
- `device.q16-right-flipper.effect`: callout 16 on pdf-9, 0.136 normalized away.
- `device.q2-auto-launch.effect`: callout 2 on pdf-9, 0.129 normalized away.
- `device.q20-upper-accelerator-magnet.effect`: callout 20 on pdf-9, 0.110 normalized away.
- `device.q21-right-track-exit-diverter.effect`: callout 21 on pdf-9, 0.089 normalized away.
- `device.q22-left-track-exit-diverter.effect`: callout 22 on pdf-9, 0.082 normalized away.
- `device.q3-truck-ramp-kicker.effect`: callout 3 on pdf-9, 0.117 normalized away.
- `device.q4-truck-motor-drive.effect`: callout 4 on pdf-9, 0.103 normalized away.
- `switch.16-shooter-lane.sensor`: callout 16 on pdf-6, 0.096 normalized away.
- `switch.21-left-ramp-make-opto.sensor`: callout 21 on pdf-6, 0.083 normalized away.
- `switch.34-lower-accelerator-right-opto.sensor`: callout 34 on pdf-6, 0.106 normalized away.
- `switch.35-lower-accelerator-middle-opto.sensor`: callout 35 on pdf-6, 0.146 normalized away.
- `switch.36-test-car-standup-x2.sensor.2`: callout 36 on pdf-6, 0.104 normalized away.
- `switch.37-lower-accelerator-left-opto.sensor`: callout 37 on pdf-6, 0.121 normalized away.
- `switch.47-upper-accelerator-top-opto.sensor`: callout 47 on pdf-6, 0.073 normalized away.
- `switch.49-left-bumper.sensor`: callout 49 on pdf-6, 0.103 normalized away.
- `switch.51-bottom-bumper.sensor`: callout 51 on pdf-6, 0.075 normalized away.

## Unresolved physical geometry

- Lower accelerator magnets Q25 and Q26 carry open conflict conflict.lower-accelerator-magnets-25-26-swap against DR. 7 and stay observed.
- Trough switches 11-15, Windmill Motor Opto 20, Track Exit Popper 30/Q7, Car Mech Down 39, EOS 81/83, Garage Raise/Release Q14/Q5, 3-Bank Reset Q12 and Midway Sign Q29 are projections onto mechanism objects and stay observed.
- Six flasher bulbs remain unlocated while preserving physical.quantity (Q30: 3, Q31: 3, Q32: 2): Q30/Q31 second bulbs (table lights f30a/f31a have is_bulb_light=false and show_bulb_mesh=false, lacking physical socket geometry), Q30/Q31 third bulbs and the upper Q32 Test Car bulb (outside DR. 7's 5-control bumper/flipper hull without distinct light objects in Zedonius 1.01), and the lower Q32 bulb (inside the hull, withheld together with its upper pair so Q32 has no spatial record).
- Optional UK AUX posts 33-35 are absent from DR. 7 and the US table (only uncalibrated thumbnails appear on Page 104) and carry no placement record.
- Flipper coils, Auto Launch, Upper Accelerator Magnet, lower accelerator optos 34/35/37 and other placements listed in the drawing callout check exceed 0.07 normalized on DR. 4/DR. 7 and stay observed.
- General Illumination (33 standard US bulbs total): Page 109 is a mirrored bottom wiring layout without calibrated controls, so the 19 bulb-mesh playfield GI placements (gi2-gi20) stay observed while 2 of the 21 playfield sockets remain unlocated (table lights gi1 and gi21 have show_bulb_mesh=false and lack socket evidence), 10 rear-panel GI bulbs on F27 (6 Clear + 4 Yellow #44) remain unlocated (no calibrated back-panel elevation coordinates), and 2 US coin-door bulbs on F26 are cabinet/service bulbs outside the playfield plane.

## Promotion decision

partial: every used device except Q32 Test Car Flashers (X2) has a placement or a controlled not-applicable record (while Q32 and the three optional UK AUX posts omit spatial records, bulbs 2-3 of Q30/Q31 remain unlocated, and GI leaves 2 playfield sockets and 10 rear-panel sockets unlocated alongside 2 coin-door bulbs); conflict.lower-accelerator-magnets-25-26-swap, mechanism projections, unlocated flasher/GI bulbs, unvalidated offsets and observed GI keep spatial_placement and unresolved_conflicts in coverage.missing.
