# No Fear: Dangerous Sports (Williams, 1995) spatial blockers

Retained VPX SHA-256 `3523285c6829c44068f8d81c5d886af8ab89156ed0e5aac18fbcfbf7a918d14f`; script `580749d770efe2e887fd92f7d05b3afa7f848f64e9f2736204986353b00817c5`; 1703-file extraction manifest `a5595fa7a8200924cf77ff843d6f6c88d21b3d8acb5a53e4198b9c84544264a9`; manual `176d5c887bf89ca35c0a6d558a757a1939da7145814f477ce099a16d50e2752b`.

Bounds: `left=0 top=0 right=964 bottom=2162`. Every canonical coordinate is x/964 and y/2162 rounded to at most six places.

## Placement status

- `validated`: 102 devices
- `observed`: 15 devices
- `candidate`: 6 devices
- controlled `not_applicable` records: 85
- used devices with no placement record: 0

## Projection classes

- **switch:** The retained table's object for the switch (trigger, spinner, target, kicker or slingshot wall), chosen by what the script binds, validated where the switch drawing's own callout agrees. One projection: the trough-stack (jam) opto 31, which the table does not model, sits on the trough kicker sw32 at the eject end, where the manual's trough boards put the jam position.
- **lamp:** The light the script maps through vpmMapLights AllLamps (TimerInterval = lamp number), at its own centre, validated where the lamp drawing's callout agrees. An insert lamp's light sits on its insert, over the socket; the raised sign lights 38, 83 and 84 and the skull's eye lights 82 and 85 are invisible light-map sources. The two bulbs of 37 and of 48 are placed at their sockets on photographed undersides. 58 is not fitted and the cabinet button lamps 86-88 are not applicable.
- **solenoid:** The object the solenoid callback moves or lights: the popper, eject and trough kickers, the impulse-plunger triggers of the auto plunger and kickback, the magnet triggers, the drop target wall, the slingshot walls and the skull jaw primitive at its stored position, validated where the solenoid drawing's callout agrees. The flipper windings are placed at their shafts and the flashers 17, 19, 20, 23, 25 and 28 at their sockets or bulbs on photographed undersides. The flasher lights 18, 21 and 24 are light-map sources, and the skull flasher 21's one light stands for its two playfield bulbs. The flasher circuits 20, 21 and 23 carry insert-panel bulbs as well; only their playfield bulbs are placed. The backbox flashers 22, 26 and 27 and the knocker are not applicable.
- **gi:** The sockets that photographed undersides show in the holes of the bare board. A socket is validated in its string where the table lights it with that string and two independent readings find the string's feed wires at it; the others hang on yellow jumpers and stay observed, or candidate where no link was traced. Three emitters keep the place of the table's light. The insert-panel strings 3 and 4 are not applicable.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it.

89 of 98 checked placements agree. The others:

- `device.auto-plunger.effect`: callout 2 on pdf-112, 0.094 away.
- `device.kickback.effect`: callout 4 on pdf-112, 0.076 away.
- `device.top-left-flasher.emitter`: callout 24 on pdf-112, 0.114 away.
- `device.trough-eject.effect`: callout 14 on pdf-112, 0.078 away.
- `lamp.matrix-38.emitter`: callout 38 on pdf-108, 0.113 away.
- `lamp.matrix-83.emitter`: callout 83 on pdf-108, 0.093 away.
- `lamp.matrix-84.emitter`: callout 84 on pdf-108, 0.072 away.
- `switch.matrix-55.sensor`: callout 55 on pdf-110, 0.073 away.
- `switch.matrix-61.sensor`: callout 61 on pdf-110, 0.089 away.

## Photographed undersides

Photographs of four wired playfields are fitted to a scan of the bare board ([seed](../../../tools/seeds/williams/no-fear-dangerous-sports-1995-photo-register.json)). The controls of at least one photograph enclose each position; for the five sockets behind the rearmost controls, two photographs of different machines each predict controls that were held out over a longer distance.

| Page | Controls | Largest leave-one-out error |
| --- | ---: | ---: |
| underside-169130 | 30 | 0.0030 |
| underside-171874 | 25 | 0.0052 |
| underside-188052 | 27 | 0.0060 |
| underside-214331 | 29 | 0.0060 |

| Position | x | y | Offset on each page or object that confirms it |
| --- | ---: | ---: | --- |
| NO FEAR flasher socket | 0.450 | 0.753 | underside-188052 0.0090, underside-214331 0.0023 |
| hole at x.038 y.646 | 0.038 | 0.646 | underside-169130 0.0073, underside-171874 0.0064, underside-188052 0.0050, underside-214331 0.0103 |
| hole at x.041 y.346 | 0.041 | 0.346 | underside-169130 0.0050, underside-171874 0.0006, underside-188052 0.0015 |
| hole at x.049 y.073 | 0.049 | 0.073 | underside-171874 0.0071, underside-188052 0.0069, underside-214331 0.0068 |
| hole at x.089 y.055 | 0.089 | 0.055 | underside-188052 0.0064, underside-171874 0.0057 (extrapolated: underside-171874: 0.0138 beyond its controls, 2 controls held out over 0.3589, worst error 0.0051; underside-188052: 0.0134 beyond its controls, 2 controls held out over 0.0647, worst error 0.0021; the photographs disagree by 0.0021) |
| hole at x.129 y.204 | 0.129 | 0.204 | underside-214331 0.0114 |
| hole at x.153 y.181 | 0.153 | 0.181 | underside-171874 0.0083, underside-188052 0.0038, underside-214331 0.0081 |
| hole at x.154 y.282 | 0.153 | 0.282 | underside-171874 0.0021, underside-188052 0.0020, underside-214331 0.0051 |
| hole at x.164 y.069 | 0.164 | 0.069 | underside-171874 0.0055, underside-188052 0.0044 |
| hole at x.178 y.703 | 0.177 | 0.703 | underside-169130 0.0010, underside-188052 0.0009, underside-214331 0.0026 |
| hole at x.179 y.330 | 0.179 | 0.329 | underside-171874 0.0018, underside-188052 0.0019, underside-214331 0.0042 |
| hole at x.181 y.034 | 0.181 | 0.034 | underside-171874 0.0064, underside-188052 0.0062 (extrapolated: underside-171874: 0.0276 beyond its controls, 2 controls held out over 0.3589, worst error 0.0051; underside-188052: 0.0312 beyond its controls, 2 controls held out over 0.0647, worst error 0.0021; the photographs disagree by 0.0076) |
| hole at x.195 y.171 | 0.195 | 0.171 | underside-171874 0.0043, underside-188052 0.0051, underside-214331 0.0049 |
| hole at x.214 y.823 | 0.214 | 0.823 | underside-169130 0.0026, underside-188052 0.0057, underside-214331 0.0020 |
| hole at x.216 y.764 | 0.215 | 0.764 | underside-169130 0.0064, underside-214331 0.0033 |
| hole at x.244 y.124 | 0.244 | 0.125 | underside-171874 0.0079, underside-188052 0.0073, underside-214331 0.0066 |
| hole at x.317 y.054 | 0.317 | 0.054 | underside-171874 0.0063, underside-188052 0.0054, underside-214331 0.0076 (extrapolated: underside-171874: 0.0053 beyond its controls, 2 controls held out over 0.3589, worst error 0.0051; underside-188052: 0.0043 beyond its controls, 2 controls held out over 0.0647, worst error 0.0021; the photographs disagree by 0.0015) |
| hole at x.423 y.188 | 0.423 | 0.188 | underside-171874 0.0056, underside-188052 0.0059, underside-214331 0.0047 |
| hole at x.525 y.027 | 0.525 | 0.027 | underside-171874 0.0077, underside-188052 0.0078 (extrapolated: underside-171874: 0.024 beyond its controls, 2 controls held out over 0.3589, worst error 0.0051; underside-188052: 0.0224 beyond its controls, 2 controls held out over 0.0647, worst error 0.0021; the photographs disagree by 0.003) |
| hole at x.690 y.763 | 0.690 | 0.763 | underside-171874 0.0026, underside-188052 0.0050, underside-214331 0.0012 |
| hole at x.692 y.822 | 0.692 | 0.822 | underside-169130 0.0028, underside-171874 0.0066, underside-188052 0.0063, underside-214331 0.0035 |
| hole at x.728 y.702 | 0.728 | 0.702 | underside-171874 0.0072, underside-188052 0.0067, underside-214331 0.0032 |
| hole at x.785 y.096 | 0.785 | 0.096 | underside-171874 0.0087, underside-188052 0.0097 |
| hole at x.800 y.166 | 0.800 | 0.166 | underside-171874 0.0097, underside-188052 0.0091, underside-214331 0.0059 |
| hole at x.815 y.190 | 0.815 | 0.189 | underside-171874 0.0064, underside-188052 0.0082 |
| hole at x.862 y.457 | 0.862 | 0.457 | underside-169130 0.0068, underside-171874 0.0067, underside-188052 0.0031, underside-214331 0.0041 |
| hole at x.891 y.408 | 0.891 | 0.408 | underside-171874 0.0084, underside-188052 0.0056, underside-214331 0.0056 |
| hole at x.902 y.019 | 0.902 | 0.019 | underside-171874 0.0132, underside-188052 0.0119 (extrapolated: underside-171874: 0.0164 beyond its controls, 2 controls held out over 0.3589, worst error 0.0051; underside-188052: 0.0123 beyond its controls, 2 controls held out over 0.0647, worst error 0.0021; the photographs disagree by 0.0043) |
| hole at x.947 y.387 | 0.947 | 0.387 | underside-169130 0.0058, underside-171874 0.0043, underside-188052 0.0065 |
| hole at x.948 y.042 | 0.948 | 0.042 | underside-171874 0.0085, underside-188052 0.0095, underside-214331 0.0073 |
| left autofire flasher bulb | 0.262 | 0.652 | underside-171874 0.0063, underside-214331 0.0133, table f125a 0.0064 |
| left autofire inner lamp socket | 0.286 | 0.632 | underside-171874 0.0007, underside-188052 0.0114, underside-214331 0.0106 |
| left autofire outer lamp socket | 0.208 | 0.663 | underside-214331 0.0147 |
| left ramp flasher hole | 0.211 | 0.196 | underside-169130 0.0025, underside-171874 0.0010, underside-188052 0.0017, underside-214331 0.0023, table f123 0.0066 |
| left return lane flasher hole | 0.143 | 0.801 | underside-214331 0.0075, underside-171874 0.0053, table f117a 0.0024 |
| lower left flipper shaft hole | 0.282 | 0.844 | underside-169130 0.0117, underside-171874 0.0119, underside-214331 0.0120, table LeftFlipper 0.0023 |
| lower right flipper shaft hole | 0.623 | 0.844 | underside-169130 0.0090, underside-171874 0.0113, underside-214331 0.0087, table RightFlipper 0.0008 |
| right autofire flasher bulb | 0.647 | 0.655 | underside-171874 0.0051, underside-214331 0.0084, table f125b 0.0061 |
| right autofire inner lamp socket | 0.616 | 0.632 | underside-188052 0.0131, underside-214331 0.0070 |
| right autofire outer lamp socket | 0.685 | 0.662 | underside-188052 0.0154, underside-214331 0.0110 |
| right popper flasher hole | 0.946 | 0.552 | underside-169130 0.0037, underside-171874 0.0109, table f128 0.0024 |
| right ramp flasher hole | 0.849 | 0.171 | underside-169130 0.0024, underside-171874 0.0044, underside-188052 0.0043, underside-214331 0.0012, table f120 0.0041 |
| right return lane flasher hole | 0.762 | 0.800 | underside-214331 0.0099, underside-188052 0.0051, table f117b 0.0027 |
| upper right flipper shaft hole | 0.945 | 0.327 | underside-214331 0.0187, underside-171874 0.0188, table RightUpFlipper 0.0003 |

Published general-illumination emitters that are retired:

- `gi.string-1.emitter.6`: its hole at x .294, y .223 is empty on all four photographed undersides.
- `gi.string-1.emitter.7`: its socket hangs on string 3's jumper chain and is that string's emitter 8.
- `gi.string-1.emitter.8`: its socket hangs on string 3's jumper chain and is that string's emitter 7.
- `gi.string-1.emitter.10`: its socket hangs on string 3's jumper chain and is that string's emitter 6.
- `gi.string-1.emitter.11`: the yellow and white-yellow wires of string 3 feed its socket, which is that string's emitter 5.

## Unresolved physical geometry

- The raised sign lamps 38, 83 and 84 and the top-left flasher 24 on the back panel: the drawings' callouts end more than 0.07 from the table's light-map lights, and the board has no hole for them. A photograph from above with the ramps in place, fitted with a camera over parts of known height, would place them.
- The skull flasher 21's playfield pair has one table light. A photograph into the opened skull would place both bulbs.
- The trough optos 31-35: their balloons stand above the trough. The table's trough kickers place them roughly, and the jam opto 31 is projected onto the eject-end kicker.
- The two entrance optos of the underground trough, 37 and 38: the ends of the switch drawing's callouts lie on neither entrance. The trough hangs below the board, so the photographed undersides do not place them either; the trough removed from the playfield would.
- The auto plunger (2), kickback (4) and trough (14) coils and the switches 55 and 61: their callouts end 0.07 to 0.09 from the table's objects.
- The playfield G.I.: sockets that hang on yellow jumpers have no feed wire of their own to name their string, emitter 4 of string 1 is hidden by the underground trough, and sleeved wires show that some bulbs may stand above the board. Tracing the harness on a stripped machine would settle all three.
- Flasher 19's bulb count: the Solenoid/Flashlamp Table, its two copies and the flashlamp wiring drawing print one #906 and three photographed undersides show one socket on its board; the locations list prints two.

## Promotion decision

partial: the flippers, the flashers under the board and every device whose callout agrees are validated; the raised sign lamps, the top-left flasher, the skull flasher's pair, the trough optos and most of the G.I. strings' membership are not.
