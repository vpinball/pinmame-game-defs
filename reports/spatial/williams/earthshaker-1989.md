# Earthshaker (Williams, 1989) spatial review

Status: author_ready.

Geometry comes from the retained known-working VPW-Lite v006 table (SHA-256 `7df82a9ab3196214bc03df98a0b2669bf49b27cee91814f341bb4bc1c27d9522`), whose embedded script (SHA-256 `0c2bb47c3469e9b04d28a44f94469c3935050aa4975d31ee12e6fb344392eb72`) is the runtime authority. Exact bounds are `left=0 top=0 right=964 bottom=2162`; every coordinate is x/964 and y/2162. The Williams operations manual is the physical authority; its location drawings check positions and order. Photographs of eight machines place what the table or the drawings leave open.

## Evidence decisions

- Jet-bumper switches follow the manual's drawing (54 top, 53 right, 52 left), the ROM's names, and the lamp and coil drawings, not the retained script, whose Bumper1/Bumper3 handlers swap 52 and 54.
- Coin chutes follow the switches list and the ROM (4 right, 6 left) over the matrix table's reversed pair.
- Right-ramp flashers follow the coil drawing (08C twice at the top, then 07C, then 06C down the right side), which agrees with the retained script's dome bindings.
- Flasher 14's second lamp is under the sun insert, as the undersides of two machines and the retained table show; the coil drawing's second leader ends on the lock arrow.
- The table light GI_26 is no G.I. bulb: two photographs show circuit 32's flash lamp, with orange and black wires, over that hole.
- Speaker-panel jackpot lamps 58-64, the insert-board G.I. (11), the knocker (7), and the quake shaker (22) take controlled `cabinet_or_service` records.
- G.I. strings 10 and 15 are the retained GIU and GI collections, corrected on photographs to 12 and 19 bulbs; the manual prints no G.I. bulb count.

## Explicit projections

- pinmame.input.switch 10: Placed at the retained table object Kicker.sw10, the drain. On four photographs of the underside the switch's lever bends over the closed end of the outhole slot, about 0.055 to the right of it.
- pinmame.input.switch 37: The Top Ball Popper switch (A-11658) sits in the popper assembly under its cap; anchored at the retained TopVUK kicker, which the script closes 37 from.
- pinmame.input.switch 38: A micro-switch on a bent bracket on the clear plastic subway, wired WHT-BLU and GRN-BLK on two photographed machines; its lever reaches into a slot of the subway. The position is where the lever leaves the switch, from four photographs of the underside, about 70 table units below the playfield. The retained trigger sw38 stands at the hole the ball drops through, 0.14 to the left.
- pinmame.input.switch 39: A micro-switch of the same kind on the subway, just before the bottom popper and half hidden by the popper's bracket, wired WHT-VIO and GRN-BLK. The position is the middle of its body, from photographs of three machines, about 85 table units below the playfield. The retained trigger sw39 stands 0.08 to the left.
- pinmame.input.switch 40: The Bottom Ball Popper switch (A-11658) sits in the popper assembly; anchored at the retained BottomVuk kicker, which the script closes 40 from.
- pinmame.input.switch 42: Fault Open is the roller micro-switch (item 12, 5647-12073-06) on the upright plate of the Zone Opener Assembly (C-12429), below the rear of the playfield. The retained table has no object for it. Two cameras of one owner's stripped underside and one of another owner's give the same switch body, about 85 table units below the playfield.
- pinmame.input.switch 55: The slingshot has two leaf switches (A-4834-H; B-8734-1) wired in parallel, one near each end of the rubber; each placement is the playfield hole its switch stands in.
- pinmame.input.switch 56: The slingshot has two leaf switches wired in parallel, one near each end of the rubber; each placement is the playfield hole its switch stands in.
- pinmame.output.solenoid 3: Drop Target Reset placed on the middle target (sw28) of the bank it resets.
- pinmame.output.solenoid 4: California Fault placed at the cut-out through which the zone opener moves the California map.
- pinmame.output.lamp 17: Building windows 17-25 are placed at their window meshes' centres (one point per column, rows differ only in height); the bulbs stand behind them.

## Counts

- Placements: 159
- Located input addresses: 41
- Located output bindings: 81
- Unresolved records: 0
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `internal_nonvisual` record: 1
- Inputs with a controlled `unused` record: 18
- Outputs with a controlled `cabinet_or_service` record: 10
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 20

## Factory drawing check

Seed `tools/seeds/williams/earthshaker-1989-callouts.json`, SHA-256 `76d04e3cc541d4615ca423fef30a35b652da25904179239e9811bfcf387f0fce`. 102 of 102 checked placements agree with their own callout.


Left out of the check on purpose:

- device.jackpot-and-sun-flashers.emitter.2: the second leader of callout 14 ends on the lock arrow of lamp 45, where neither photographed machine has a flash lamp; both have it under the sun insert, which the parts list's own name, Jackpot / Sun Flashers, confirms.
- device.outhole-kicker.effect: the effect is projected onto the outhole, which callout 10 on PDF page 70 confirms; callout 01A ends on the kicker's arm, 0.07 to the left.
- switch.matrix-11.sensor: the drawing has no callout 11.
- switch.matrix-12.sensor: the drawing has no callout 12.
- switch.matrix-13.sensor: the drawing has no callout 13.
- switch.matrix-36.sensor: the drawing has no callout 36.
- switch.matrix-38.sensor: the drawing has no callout 38.
- switch.matrix-39.sensor: the drawing has no callout 39.
- switch.matrix-40.sensor: the balloon at the bottom popper is misprinted 48 and the balloon 40 stands at the top popper, whose own balloon is 37; the bottom popper is confirmed by callout 06A on PDF page 69.
- switch.matrix-42.sensor: the drawing has no callout 42.

## Photographs

Seed `tools/seeds/williams/earthshaker-1989-photo-register.json`, SHA-256 `c5b6d182190531b05e772a08026602310ea6d725d7cbb3097732e4f8fe0b4fce`. The scan is the frame; each photograph is registered to it by a homography.

| Image | Controls | Largest residual |
| --- | --- | --- |
| board-1-rear-first-view | 10 | 0.0041 |
| board-1-rear-second-view | 14 | 0.0042 |
| board-1-top | 28 | 0.0055 |
| board-1-underside-front | 21 | 0.0058 |
| board-1-underside-middle | 28 | 0.0055 |
| board-1-underside-rear | 18 | 0.0048 |
| board-2-underside-front | 20 | 0.0041 |
| board-2-underside-middle | 26 | 0.0057 |
| board-2-underside-right | 13 | 0.0037 |
| board-3-rear | 8 | 0.0015 |
| board-4-underside-rear | 10 | 0.0008 |
| board-6-underside | 52 | 0.0099 |
| board-6-underside-rear | 21 | 0.0076 |
| scan | 0 | frame |

| Placement | Measured | Published off by | Checks (offset) | Enclosed |
| --- | --- | --- | --- | --- |
| device.california-fault.effect | 0.542, 0.066 | 0.0 | board-1-rear-first-view 0.0014, board-1-rear-second-view 0.0023, board-6-underside 0.0025 | yes |
| device.captive-ball-flasher.emitter.2 | 0.707, 0.577 | 0.0 | board-1-top 0.0042, board-1-underside-middle 0.0095, board-6-underside 0.0057 | yes |
| device.center-ramp-1-and-building-flashers.emitter.2 | 0.599, 0.173 | 0.0 | board-1-rear-first-view 0.0171, board-3-rear 0.0108 | yes |
| device.center-ramp-2-and-spinner-flashers.emitter.2 | 0.291, 0.223 | 0.0 | board-1-top 0.0008, board-1-underside-rear 0.0072 | yes |
| device.jackpot-and-sun-flashers.emitter | 0.482, 0.469 | 0.004 | board-1-top 0.0067, board-1-underside-middle 0.0133, board-2-underside-middle 0.0125, board-6-underside 0.0082 | yes |
| device.jackpot-and-sun-flashers.emitter.2 | 0.458, 0.536 | 0.0 | board-1-top 0.0025, board-1-underside-rear 0.0057, board-2-underside-right 0.0055, board-6-underside 0.003 | yes |
| device.lower-playfield-g-i-relay.emitter.1 | 0.73, 0.492 | 0.003 | board-1-top 0.0011, board-1-underside-rear 0.0027 | yes |
| device.lower-playfield-g-i-relay.emitter.10 | 0.839, 0.641 | 0.001 | board-1-top 0.0018, board-2-underside-front 0.0037, board-2-underside-middle 0.0122, board-2-underside-right 0.0089, board-6-underside 0.0012 | yes |
| device.lower-playfield-g-i-relay.emitter.11 | 0.842, 0.502 | 0.001 | board-1-top 0.0006, board-1-underside-middle 0.0025, board-1-underside-rear 0.003, board-6-underside 0.0012 | yes |
| device.lower-playfield-g-i-relay.emitter.12 | 0.757, 0.462 | 0.0 | board-1-top 0.0018, board-1-underside-middle 0.0035, board-1-underside-rear 0.0015 | yes |
| device.lower-playfield-g-i-relay.emitter.13 | 0.694, 0.822 | 0.004 | board-1-top 0.0019, board-1-underside-front 0.0014, board-1-underside-middle 0.0032, board-2-underside-front 0.0017, board-2-underside-middle 0.0096, board-6-underside 0.0008 | no |
| device.lower-playfield-g-i-relay.emitter.14 | 0.221, 0.824 | 0.0 | board-1-top 0.0011, board-1-underside-front 0.0023, board-1-underside-middle 0.0021, board-2-underside-front 0.0002, board-2-underside-middle 0.004 | no |
| device.lower-playfield-g-i-relay.emitter.15 | 0.221, 0.448 | 0.001 | board-1-top 0.0024, board-1-underside-middle 0.0039, board-1-underside-rear 0.0034, board-6-underside-rear 0.0039 | yes |
| device.lower-playfield-g-i-relay.emitter.16 | 0.062, 0.408 | 0.001 | board-1-top 0.0016, board-1-underside-middle 0.0008, board-1-underside-rear 0.0071, board-2-underside-middle 0.0039, board-6-underside-rear 0.0014 | no |
| device.lower-playfield-g-i-relay.emitter.17 | 0.226, 0.427 | 0.001 | board-1-top 0.0059, board-1-underside-middle 0.0026, board-1-underside-rear 0.0008, board-6-underside-rear 0.0022 | yes |
| device.lower-playfield-g-i-relay.emitter.18 | 0.062, 0.461 | 0.001 | board-1-top 0.0012, board-1-underside-middle 0.001, board-1-underside-rear 0.0064, board-2-underside-middle 0.0016, board-2-underside-right 0.0098 | no |
| device.lower-playfield-g-i-relay.emitter.19 | 0.113, 0.762 | 0.0 | board-1-top 0.0006, board-1-underside-front 0.0059, board-1-underside-middle 0.0012, board-2-underside-front 0.0062, board-2-underside-middle 0.0019, board-6-underside 0.001 | yes |
| device.lower-playfield-g-i-relay.emitter.2 | 0.863, 0.653 | 0.001 | board-1-top 0.0036, board-1-underside-front 0.011, board-1-underside-middle 0.0023, board-2-underside-front 0.004, board-6-underside 0.0005 | yes |
| device.lower-playfield-g-i-relay.emitter.3 | 0.769, 0.798 | 0.008 | board-1-top 0.0018, board-1-underside-front 0.0052, board-1-underside-middle 0.0024, board-2-underside-front 0.0042, board-2-underside-middle 0.0134, board-6-underside 0.0008 | no |
| device.lower-playfield-g-i-relay.emitter.4 | 0.156, 0.804 | 0.001 | board-1-top 0.0018, board-1-underside-front 0.0022, board-1-underside-middle 0.0017, board-2-underside-middle 0.0017, board-6-underside 0.0024 | no |
| device.lower-playfield-g-i-relay.emitter.5 | 0.089, 0.634 | 0.001 | board-1-top 0.0013, board-1-underside-front 0.0144, board-1-underside-middle 0.0051, board-2-underside-front 0.0137, board-2-underside-middle 0.0046, board-2-underside-right 0.0093 | yes |
| device.lower-playfield-g-i-relay.emitter.6 | 0.244, 0.77 | 0.002 | board-1-top 0.002, board-1-underside-front 0.0049, board-1-underside-middle 0.0023, board-2-underside-front 0.0009, board-2-underside-middle 0.0014, board-6-underside 0.0024 | yes |
| device.lower-playfield-g-i-relay.emitter.7 | 0.668, 0.77 | 0.001 | board-1-top 0.0028, board-1-underside-front 0.0028, board-1-underside-middle 0.0006, board-2-underside-front 0.0011, board-2-underside-middle 0.008, board-6-underside 0.0014 | yes |
| device.lower-playfield-g-i-relay.emitter.8 | 0.092, 0.575 | 0.001 | board-1-top 0.0011, board-1-underside-middle 0.0022, board-2-underside-middle 0.0024, board-2-underside-right 0.0023 | yes |
| device.lower-playfield-g-i-relay.emitter.9 | 0.108, 0.622 | 0.001 | board-1-top 0.0021, board-1-underside-front 0.0103, board-1-underside-middle 0.0015, board-2-underside-middle 0.0013, board-2-underside-right 0.0029 | yes |
| device.on-ramp-and-jet-bumper-flashers.emitter.2 | 0.189, 0.295 | 0.0 | board-1-top 0.0016, board-1-underside-rear 0.0183, board-4-underside-rear 0.0183, board-6-underside 0.0091, board-6-underside-rear 0.0029 | yes |
| device.upper-playfield-g-i-relay.emitter.1 | 0.846, 0.423 | 0.0 | board-1-top 0.0018, board-1-underside-middle 0.0009, board-1-underside-rear 0.0018, board-6-underside-rear 0.004 | yes |
| device.upper-playfield-g-i-relay.emitter.10 | 0.487, 0.251 | 0.001 | board-1-top 0.0007 | yes |
| device.upper-playfield-g-i-relay.emitter.11 | 0.712, 0.174 | 0.001 | board-1-top 0.0026, board-1-underside-rear 0.0021, board-1-rear-first-view 0.0016, board-1-rear-second-view 0.0022, board-6-underside-rear 0.0022 | yes |
| device.upper-playfield-g-i-relay.emitter.12 | 0.681, 0.022 | 0.0 | board-1-rear-first-view 0.0022, board-1-rear-second-view 0.0045 | yes |
| device.upper-playfield-g-i-relay.emitter.13 | 0.053, 0.13 | 0.001 | board-1-top 0.0016, board-1-rear-first-view 0.0045, board-1-rear-second-view 0.0015, board-6-underside 0.002 | no |
| device.upper-playfield-g-i-relay.emitter.2 | 0.67, 0.253 | 0.001 | board-1-top 0.0019, board-1-underside-rear 0.0111, board-1-rear-second-view 0.0045, board-6-underside 0.0024, board-6-underside-rear 0.0028 | yes |
| device.upper-playfield-g-i-relay.emitter.3 | 0.698, 0.085 | 0.001 | board-1-underside-rear 0.0013, board-1-rear-first-view 0.0016, board-1-rear-second-view 0.0009, board-6-underside 0.003, board-6-underside-rear 0.0023 | yes |
| device.upper-playfield-g-i-relay.emitter.5 | 0.196, 0.098 | 0.0 | board-1-top 0.001, board-1-underside-rear 0.0012, board-6-underside 0.0111, board-6-underside-rear 0.0095 | yes |
| device.upper-playfield-g-i-relay.emitter.6 | 0.511, 0.266 | 0.001 | board-1-top 0.0002 | yes |
| device.upper-playfield-g-i-relay.emitter.7 | 0.324, 0.078 | 0.0 | board-1-underside-rear 0.0019, board-6-underside 0.0083, board-6-underside-rear 0.0075 | yes |
| device.upper-playfield-g-i-relay.emitter.8 | 0.94, 0.13 | 0.001 | board-1-underside-rear 0.0053, board-1-rear-first-view 0.0007, board-1-rear-second-view 0.0034, board-6-underside 0.004, board-6-underside-rear 0.0034 | no |
| device.upper-playfield-g-i-relay.emitter.9 | 0.824, 0.339 | 0.001 | board-1-top 0.0012, board-1-underside-middle 0.0036, board-1-underside-rear 0.0029, board-6-underside-rear 0.0036 | yes |
| lamp.matrix-1.emitter | 0.539, 0.73 | 0.004 | board-1-top 0.0016, board-1-underside-front 0.0051, board-1-underside-middle 0.0019, board-2-underside-front 0.0071, board-2-underside-middle 0.0082 | yes |
| lamp.matrix-10.emitter | 0.385, 0.803 | 0.004 | board-1-top 0.0006, board-1-underside-front 0.0018, board-1-underside-middle 0.0022, board-2-underside-front 0.001, board-2-underside-middle 0.002 | yes |
| lamp.matrix-11.emitter | 0.456, 0.807 | 0.007 | board-1-top 0.0012, board-1-underside-front 0.0037, board-1-underside-middle 0.0028, board-2-underside-front 0.0031, board-2-underside-middle 0.0015 | yes |
| lamp.matrix-12.emitter | 0.528, 0.803 | 0.005 | board-1-top 0.0019, board-1-underside-front 0.0015, board-1-underside-middle 0.0005, board-2-underside-front 0.0009, board-2-underside-middle 0.0026 | yes |
| lamp.matrix-13.emitter | 0.592, 0.786 | 0.004 | board-1-top 0.0012, board-1-underside-front 0.0035, board-1-underside-middle 0.0057, board-2-underside-front 0.0012, board-2-underside-middle 0.0011 | yes |
| lamp.matrix-14.emitter | 0.455, 0.777 | 0.003 | board-1-top 0.0015, board-1-underside-front 0.0028, board-1-underside-middle 0.0011, board-2-underside-front 0.0031, board-2-underside-middle 0.0025 | yes |
| lamp.matrix-15.emitter | 0.213, 0.668 | 0.012 | board-1-top 0.0068, board-6-underside 0.0057 | yes |
| lamp.matrix-16.emitter | 0.065, 0.688 | 0.003 | board-1-top 0.0017, board-6-underside 0.0006 | yes |
| lamp.matrix-2.emitter | 0.571, 0.701 | 0.002 | board-1-top 0.0025, board-1-underside-middle 0.0036 | yes |
| lamp.matrix-26.emitter | 0.651, 0.518 | 0.001 | board-1-top 0.0089, board-6-underside 0.0052 | yes |
| lamp.matrix-27.emitter | 0.671, 0.54 | 0.002 | board-1-top 0.0061, board-6-underside 0.0047 | yes |
| lamp.matrix-28.emitter | 0.773, 0.583 | 0.004 | board-1-top 0.0076 | yes |
| lamp.matrix-29.emitter | 0.681, 0.668 | 0.013 | board-1-top 0.0081, board-6-underside 0.005 | yes |
| lamp.matrix-3.emitter | 0.603, 0.671 | 0.003 | board-1-top 0.0025, board-1-underside-front 0.0035, board-1-underside-middle 0.009, board-2-underside-front 0.001, board-2-underside-middle 0.0016, board-2-underside-right 0.0039 | yes |
| lamp.matrix-30.emitter | 0.799, 0.676 | 0.002 | board-1-top 0.0026, board-6-underside 0.0008 | yes |
| lamp.matrix-31.emitter | 0.865, 0.704 | 0.003 | board-1-top 0.0024, board-6-underside 0.0009 | yes |
| lamp.matrix-33.emitter | 0.383, 0.729 | 0.004 | board-1-top 0.0021, board-1-underside-front 0.0063, board-1-underside-middle 0.0093, board-2-underside-front 0.0071, board-2-underside-middle 0.0072 | yes |
| lamp.matrix-34.emitter | 0.36, 0.703 | 0.003 | board-1-top 0.0029, board-1-underside-front 0.0101, board-1-underside-middle 0.0126, board-2-underside-front 0.008, board-2-underside-middle 0.0068, board-2-underside-right 0.0049 | yes |
| lamp.matrix-35.emitter | 0.334, 0.677 | 0.003 | board-1-top 0.0024, board-1-underside-front 0.0085, board-1-underside-middle 0.0059, board-2-underside-front 0.0044, board-2-underside-middle 0.0058, board-2-underside-right 0.0011 | yes |
| lamp.matrix-36.emitter | 0.309, 0.65 | 0.001 | board-1-top 0.0017, board-1-underside-front 0.0029, board-1-underside-middle 0.0025, board-2-underside-front 0.0027, board-2-underside-middle 0.0034, board-2-underside-right 0.0019 | yes |
| lamp.matrix-37.emitter | 0.284, 0.622 | 0.003 | board-1-top 0.0006, board-1-underside-front 0.0018, board-1-underside-middle 0.0021, board-2-underside-front 0.0027, board-2-underside-middle 0.0023, board-2-underside-right 0.0029 | yes |
| lamp.matrix-38.emitter | 0.218, 0.619 | 0.004 | board-1-top 0.0007, board-1-underside-front 0.0058, board-1-underside-middle 0.0046, board-2-underside-front 0.0016, board-2-underside-middle 0.0041, board-2-underside-right 0.0092, board-6-underside 0.0069 | yes |
| lamp.matrix-39.emitter | 0.254, 0.593 | 0.005 | board-1-top 0.0014, board-1-underside-middle 0.0041, board-2-underside-front 0.0071, board-2-underside-middle 0.0048, board-2-underside-right 0.004 | yes |
| lamp.matrix-4.emitter | 0.635, 0.642 | 0.003 | board-1-top 0.0011, board-1-underside-front 0.0043, board-1-underside-middle 0.0102, board-2-underside-front 0.0054, board-2-underside-middle 0.0023, board-2-underside-right 0.001 | yes |
| lamp.matrix-40.emitter | 0.326, 0.599 | 0.004 | board-1-top 0.0015, board-1-underside-middle 0.0052, board-2-underside-front 0.0078, board-2-underside-middle 0.0064, board-2-underside-right 0.0007 | yes |
| lamp.matrix-44.emitter | 0.482, 0.469 | 0.005 | board-1-top 0.0067, board-6-underside 0.0082 | yes |
| lamp.matrix-45.emitter | 0.584, 0.444 | 0.005 | board-1-top 0.0039, board-1-underside-middle 0.0143 | yes |
| lamp.matrix-46.emitter | 0.671, 0.421 | 0.002 | board-1-top 0.0066, board-1-underside-middle 0.0072, board-1-underside-rear 0.0138 | yes |
| lamp.matrix-47.emitter | 0.54, 0.4 | 0.006 | board-1-top 0.0091, board-1-underside-middle 0.0058, board-1-underside-rear 0.0087, board-2-underside-middle 0.0108 | yes |
| lamp.matrix-48.emitter | 0.559, 0.35 | 0.006 | board-1-top 0.0059, board-1-underside-middle 0.0114, board-1-underside-rear 0.0096 | yes |
| lamp.matrix-5.emitter | 0.667, 0.613 | 0.002 | board-1-top 0.0053, board-1-underside-front 0.0046, board-1-underside-middle 0.0106, board-2-underside-front 0.0063, board-2-underside-middle 0.0043, board-2-underside-right 0.004 | yes |
| lamp.matrix-50.emitter | 0.292, 0.522 | 0.004 | board-1-top 0.0043, board-6-underside 0.003 | yes |
| lamp.matrix-51.emitter | 0.347, 0.489 | 0.004 | board-1-top 0.0022, board-6-underside 0.0017 | yes |
| lamp.matrix-52.emitter | 0.326, 0.444 | 0.006 | board-1-top 0.0017, board-6-underside 0.0077 | yes |
| lamp.matrix-53.emitter | 0.623, 0.358 | 0.003 | board-1-top 0.0073, board-1-underside-middle 0.0104, board-1-underside-rear 0.0014, board-2-underside-middle 0.0056 | yes |
| lamp.matrix-54.emitter | 0.689, 0.322 | 0.004 | board-1-top 0.005, board-6-underside 0.0008, board-6-underside-rear 0.0051 | yes |
| lamp.matrix-55.emitter | 0.715, 0.278 | 0.004 | board-1-top 0.0016, board-6-underside 0.0018, board-6-underside-rear 0.0059 | yes |
| lamp.matrix-56.emitter | 0.667, 0.366 | 0.005 | board-1-top 0.0065, board-1-underside-rear 0.0123, board-2-underside-middle 0.0045 | yes |
| lamp.matrix-6.emitter | 0.707, 0.577 | 0.004 | board-1-top 0.0042, board-6-underside 0.0057 | yes |
| lamp.matrix-7.emitter | 0.291, 0.223 | 0.002 | board-1-top 0.0008, board-1-rear-second-view 0.0083 | yes |
| lamp.matrix-8.emitter | 0.189, 0.295 | 0.004 | board-1-top 0.0016, board-1-rear-second-view 0.0017, board-6-underside 0.0091, board-6-underside-rear 0.0029 | yes |
| lamp.matrix-9.emitter | 0.319, 0.786 | 0.005 | board-1-top 0.0136, board-1-underside-front 0.0033, board-1-underside-middle 0.0034, board-2-underside-front 0.0025, board-2-underside-middle 0.0035 | yes |
| switch.matrix-14.sensor | 0.733, 0.743 | 0.001 | board-1-top 0.0004, board-6-underside 0.0006 | yes |
| switch.matrix-15.sensor | 0.799, 0.735 | 0.001 | board-1-top 0.0006, board-6-underside 0.0014 | yes |
| switch.matrix-16.sensor | 0.864, 0.757 | 0.001 | board-1-top 0.0049, board-6-underside 0.0027 | no |
| switch.matrix-17.sensor | 0.065, 0.774 | 0.0 | board-1-top 0.0021, board-6-underside 0.0029 | no |
| switch.matrix-18.sensor | 0.165, 0.744 | 0.001 | board-1-top 0.0019, board-6-underside 0.0015 | yes |
| switch.matrix-33.sensor | 0.142, 0.145 | 0.001 | board-1-rear-first-view 0.0063, board-1-rear-second-view 0.0034 | yes |
| switch.matrix-34.sensor | 0.246, 0.113 | 0.001 | board-1-rear-second-view 0.0076 | yes |
| switch.matrix-35.sensor | 0.142, 0.085 | 0.001 | board-1-top 0.0012, board-1-rear-second-view 0.0035 | yes |
| switch.matrix-36.sensor | 0.374, 0.091 | 0.001 | board-1-rear-second-view 0.0021 | yes |
| switch.matrix-55.sensor | 0.235, 0.719 | 0.0 | board-1-top 0.0014, board-6-underside 0.0017 | yes |
| switch.matrix-55.sensor.2 | 0.262, 0.761 | 0.0 | board-1-top 0.0008, board-6-underside 0.0021 | yes |
| switch.matrix-56.sensor | 0.673, 0.719 | 0.0 | board-1-top 0.0021, board-6-underside 0.0009 | yes |
| switch.matrix-56.sensor.2 | 0.647, 0.76 | 0.0 | board-1-top 0.0037, board-6-underside 0.0009 | yes |

A position marked `no` was measured on the scan but lies outside the controls of the photographs that show it. Two photographs of different boards carry each:

- device.lower-playfield-g-i-relay.emitter.13: two boards agree within 0.0004; board-1-top: 0.0036 beyond its controls, 2 controls held out over 0.1125, worst error 0.0053; board-2-underside-front: 0.0204 beyond its controls, 2 controls held out over 0.0755, worst error 0.0052.
- device.lower-playfield-g-i-relay.emitter.14: two boards agree within 0.0054; board-1-underside-middle: 0.0197 beyond its controls, 6 controls held out over 0.0755, worst error 0.0047; board-2-underside-middle: 0.0191 beyond its controls, 5 controls held out over 0.0389, worst error 0.0038.
- device.lower-playfield-g-i-relay.emitter.16: two boards agree within 0.0054; board-1-top: 0.0041 beyond its controls, 2 controls held out over 0.1031, worst error 0.0037; board-2-underside-middle: 0.0523 beyond its controls, 2 controls held out over 0.1174, worst error 0.0063.
- device.lower-playfield-g-i-relay.emitter.18: two boards agree within 0.002; board-1-top: 0.0004 beyond its controls, 2 controls held out over 0.1015, worst error 0.002; board-2-underside-middle: 0.0067 beyond its controls, 2 controls held out over 0.1661, worst error 0.0051.
- device.lower-playfield-g-i-relay.emitter.3: two boards agree within 0.0019; board-1-top: 0.0061 beyond its controls, 2 controls held out over 0.1125, worst error 0.0053; board-6-underside: 0.004 beyond its controls, 2 controls held out over 0.0568, worst error 0.0029.
- device.lower-playfield-g-i-relay.emitter.4: two boards agree within 0.0015; board-1-top: 0.0012 beyond its controls, 2 controls held out over 0.1486, worst error 0.0029; board-2-underside-middle: 0.0163 beyond its controls, 2 controls held out over 0.0809, worst error 0.0042.
- device.upper-playfield-g-i-relay.emitter.13: two boards agree within 0.0009; board-1-top: 0.0139 beyond its controls, 2 controls held out over 0.1031, worst error 0.0036; board-6-underside: 0.0148 beyond its controls, 2 controls held out over 0.1031, worst error 0.005.
- device.upper-playfield-g-i-relay.emitter.8: two boards agree within 0.0049; board-1-rear-second-view: 0.0907 beyond its controls, 2 controls held out over 0.1926, worst error 0.0035; board-6-underside: 0.0368 beyond its controls, 2 controls held out over 0.2103, worst error 0.0035.
- switch.matrix-16.sensor: two boards agree within 0.0038; board-1-top: 0.1161 beyond its controls, 7 controls held out over 0.2783, worst error 0.0046; board-6-underside: 0.0376 beyond its controls, 7 controls held out over 0.0813, worst error 0.0021.
- switch.matrix-17.sensor: two boards agree within 0.004; board-1-top: 0.103 beyond its controls, 6 controls held out over 0.275, worst error 0.004; board-6-underside: 0.0477 beyond its controls, 5 controls held out over 0.1484, worst error 0.0036.

Tried as checks and left out because they miss by more than 0.02: none.

## Raised parts from cameras

Seed `tools/seeds/williams/earthshaker-1989-photo-cameras.json`, SHA-256 `ed1a2eb64cab0e51bb0c1f9f852863a3312c0197e931d9b65fa1a4738e691e62`. Reads moved by the distance between the two readers' reads, at least one pixel, all at once in the worst directions, with every photograph's lens as short and as long as its own controls allow, with and without distortion, in every combination; mixed takes every mixture of the two readings instead. A part without a table object has to stay within 0.02, one that checks a table object within 0.07. The focal lengths tried, in lengths of each photograph's long side: `board-1-assembled-front` 0.747 to 0.824; `board-1-assembled-side` 0.714 to 0.863; `board-1-underside-rear` 0.73 to 1.045; `board-5-assembled` 0.746 to 1.051; `board-6-underside` 0.676 to 0.764; `board-6-underside-rear` 0.713 to 0.756; `board-6-underside-wired` 0.53 to 0.713; `board-7-underside` 0.5 to 1.006; `board-8-underside` 0.566 to 0.918. A range ends where the residual of the controls has grown by 10 %, but for the short end of `board-7-underside`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0. One lens for all photographs of one owner moves no part farther.

| Part | Place | Height | Largest miss in pixels | Published off by | Read error in pixels | Worst move | Mixed reads |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bottom popper entry switch | 0.908, 0.569 | -86 | 7.8 | 0.0 | 3.0 | 0.02 | 0.015 |
| fault switch | 0.668, 0.058 | -85 | 4.4 | 0.0 | 2.2 | 0.008 | 0.006 |
| outhole switch lever | 0.554, 0.947 | 23 | 13.0 | 0.055 | 1.0 | 0.057 | 0.056 |
| shooter lane switch foot screw | 0.966, 0.865 | 14 | 6.9 | 0.042 | 1.0 | 0.049 | 0.048 |
| subway switch lever | 0.881, 0.276 | -71 | 10.4 | 0.0 | 2.2 | 0.007 | 0.004 |
| trough switch 1 wire | 0.866, 0.868 | 14 | 4.1 | 0.003 | 2.2 | 0.012 | 0.009 |
| trough switch 2 wire | 0.805, 0.88 | 16 | 3.8 | 0.005 | 1.0 | 0.009 | 0.007 |
| trough switch 3 wire | 0.749, 0.897 | 17 | 2.7 | 0.003 | 1.0 | 0.008 | 0.007 |
| window 1 | 0.394, 0.217 | 73 | 2.3 | 0.009 | 1.9 | 0.014 | 0.012 |
| window 2 | 0.438, 0.226 | 76 | 1.3 | 0.014 | 1.5 | 0.018 | 0.017 |
| window 3 | 0.482, 0.235 | 78 | 1.5 | 0.017 | 1.0 | 0.02 | 0.019 |
| window 4 | 0.393, 0.217 | 116 | 2.3 | 0.01 | 1.1 | 0.014 | 0.014 |
| window 5 | 0.438, 0.226 | 118 | 1.6 | 0.014 | 1.5 | 0.018 | 0.017 |
| window 6 | 0.483, 0.234 | 119 | 2.0 | 0.015 | 1.0 | 0.019 | 0.018 |
| window 7 | 0.393, 0.217 | 159 | 2.6 | 0.01 | 1.2 | 0.016 | 0.015 |
| window 8 | 0.439, 0.225 | 159 | 3.0 | 0.012 | 1.2 | 0.018 | 0.017 |
| window 9 | 0.484, 0.234 | 159 | 3.2 | 0.015 | 1.2 | 0.019 | 0.018 |

Heights are in table units above the playfield; a negative height is below it.

Placements that rest on the table and the factory drawing, without a photograph: device.3-bank-drop-target-reset.effect, device.ball-release-shooter-lane-feeder.effect, device.bottom-ball-popper.effect, device.captive-ball-flasher.emitter, device.center-ramp-1-and-building-flashers.emitter, device.center-ramp-2-and-spinner-flashers.emitter, device.center-ramp-3-flasher.emitter, device.center-ramp-4-flasher.emitter, device.eject-hole.effect, device.left-jet-bumper.effect, device.left-slingshot.effect, device.on-ramp-and-jet-bumper-flashers.emitter, device.right-jet-bumper.effect, device.right-ramp-1-flasher.emitter, device.right-ramp-2-flasher.emitter, device.right-ramp-3-flashers.emitter.1, device.right-ramp-3-flashers.emitter.2, device.right-slingshot.effect, device.top-ball-popper.effect, device.top-jet-bumper.effect, lamp.matrix-32.emitter, lamp.matrix-41.emitter, lamp.matrix-42.emitter, lamp.matrix-43.emitter, lamp.matrix-49.emitter, lamp.matrix-57.emitter, switch.matrix-19.sensor, switch.matrix-20.sensor, switch.matrix-21.sensor, switch.matrix-22.sensor, switch.matrix-23.sensor, switch.matrix-24.sensor, switch.matrix-27.sensor, switch.matrix-28.sensor, switch.matrix-29.sensor, switch.matrix-30.sensor, switch.matrix-31.sensor, switch.matrix-32.sensor, switch.matrix-37.sensor, switch.matrix-41.sensor, switch.matrix-43.sensor, switch.matrix-44.sensor, switch.matrix-45.sensor, switch.matrix-46.sensor, switch.matrix-52.sensor, switch.matrix-53.sensor, switch.matrix-54.sensor.

Placed with another device of the same assembly: switch.matrix-40.sensor with device.bottom-ball-popper.effect; device.outhole-kicker.effect with switch.matrix-10.sensor.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/earthshaker-1989/extracted-vpxtool.manifest.json`, SHA-256 `cc52978345233ac0650ea8e54173b18494e19d1e75d57a88c95941c295159f76`, 2447 files, 258155460 bytes.
- Manual SHA-256 `94ad82c16f1ae72fd7b71cdadf4616c8166fd545a2740efe5cda2cc9b1a8db3b`; committed excerpts under `evidence/excerpts/williams.earthshaker.1989/`.
- Runtime evidence `evidence/runtime/system-11/earthshaker-la3-service-and-mechanisms.json` and `evidence/runtime/system-11/earthshaker-pa1-prototype-service.json`.
