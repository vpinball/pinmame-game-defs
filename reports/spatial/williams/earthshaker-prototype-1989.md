# Earthshaker (Williams, 1989) with the sinking building spatial review

Status: partial.

Geometry comes from the retained known-working VPW-Lite v006 table (SHA-256 `7df82a9ab3196214bc03df98a0b2669bf49b27cee91814f341bb4bc1c27d9522`), whose embedded script (SHA-256 `0c2bb47c3469e9b04d28a44f94469c3935050aa4975d31ee12e6fb344392eb72`) is the runtime authority. Exact bounds are `left=0 top=0 right=964 bottom=2162`; every coordinate is x/964 and y/2162. The Williams operations manual is the physical authority; its location drawings check positions and order. Photographs of eight machines place what the table or the drawings leave open.

## Evidence decisions

- Jet-bumper switches follow the manual's drawing (54 top, 53 right, 52 left), the ROM's names, and the lamp and coil drawings, not the retained script, whose Bumper1/Bumper3 handlers swap 52 and 54.
- Coin chutes follow the switches list and the ROM (4 right, 6 left) over the matrix table's reversed pair.
- Right-ramp flashers follow the coil drawing (08C twice at the top, then 07C, then 06C down the right side), which agrees with the retained script's dome bindings.
- Flasher 14's second lamp is under the sun insert, as the undersides of two machines and the retained table show; the coil drawing's second leader ends on the lock arrow.
- The table light GI_26 is no G.I. bulb: two photographs show circuit 32's flash lamp, with orange and black wires, over that hole.
- Speaker-panel jackpot lamps 58-64, the insert-board G.I. (11), the knocker (7), and the quake shaker (22) take controlled `cabinet_or_service` records.
- G.I. strings 10 and 15 are the retained GIU and GI collections, corrected on photographs to 12 and 19 bulbs; the manual prints no G.I. bulb count.

## Blocking gaps

- pinmame.input.switch 25, 26: observed only. The building-height optos were read on one photograph, off the plane of the playfield, and one of them is hidden.
- all other located addresses: observed only. Measured on production machines. Only the rear underside of one machine with the motor-driven building has been photographed.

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

- Placements: 161
- Located input addresses: 43
- Located output bindings: 81
- Unresolved records: 0
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `internal_nonvisual` record: 1
- Inputs with a controlled `unused` record: 16
- Outputs with a controlled `cabinet_or_service` record: 10
- Outputs with a controlled `internal_nonvisual` record: 2
- Outputs with a controlled `unused` record: 1
- Outputs with a controlled `virtual` record: 20

The measurements themselves are in the production machine's report, `reports/spatial/williams/earthshaker-1989.md`.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/earthshaker-1989/extracted-vpxtool.manifest.json`, SHA-256 `cc52978345233ac0650ea8e54173b18494e19d1e75d57a88c95941c295159f76`, 2447 files, 258155460 bytes.
- Manual SHA-256 `94ad82c16f1ae72fd7b71cdadf4616c8166fd545a2740efe5cda2cc9b1a8db3b`; committed excerpts under `evidence/excerpts/williams.earthshaker.1989/`.
- Runtime evidence `evidence/runtime/system-11/earthshaker-la3-service-and-mechanisms.json` and `evidence/runtime/system-11/earthshaker-pa1-prototype-service.json`.
