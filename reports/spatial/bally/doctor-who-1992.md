# Doctor Who (Bally, 1992) spatial blockers

Retained VPX SHA-256 `99e92c977f98bfc129bfa3ab63fdfe803d37d0033198b475d518eb387f89a503`; script `6c31324ab557a70e4caa1920c6f4be3b96c4d97d7306bf96243584f80518e232`; 1888-file extraction manifest `ea94e6d690dc96a37a0a05091147eda8824189cc51ea0346072a9e7d03149550`; manual `2f430808b59050a5814f3c1671c6de1a993cabc6b0366810f73e3dc2995f9235`.

Bounds: `left=0 top=0 right=952.965 bottom=2162`. Every canonical coordinate is x/952.965 and y/2162.0 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 131 devices
- `observed`: 11 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 65
- used devices with no placement record: 0

## Projection classes

- **switch:** Exact-name VPX collision object centre for the matrix switch, observed, and validated where the factory drawing's own callout agrees within the limit or photographs do. The three trough switches and the outhole switch are measured on photographs of the underside, where the wire crosses the ball slot. Switches 32 (the Home Opto, which the table models in software) and 36 are measured on the drawing instead.
- **lamp:** Exact VPX Light centre for each lamp's playfield bulb, observed, validated where the lamp drawing's callout agrees. Lamp 67 has no table Light and is measured on the drawing. Second bulbs on the speaker panel and back panel are not placed.
- **solenoid:** Named VPX mechanism anchor or visible effect projection, observed, validated where the solenoid/flasher drawing's own callout agrees; coils 27 and 28 have no table object and the bulbs of flashers 20 and 21 no usable one, so they are measured on the drawing. Flipper windings are validated by the shaft holes on photographs. The outhole, trough-release and shooter coils take the place of the switch at which they act on the ball.
- **gi:** Per-string collections of table GI lights, collapsed where bulbs are stacked, each compared with its socket hole on the picture of the playfield and on a photograph of a bare board on which an owner ringed the sockets of each string. One socket of string 3 has no table light and is measured.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.04 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 118 of the 118 table placements it checks ([seed](../../../tools/seeds/bally/doctor-who-1992-callouts.json)).


## Photographs

- Flat pictures: 46 positions on 8 pictures, limit 0.02 ([seed](../../../tools/seeds/bally/doctor-who-1992-photo-register.json)).
- Pictures at an angle, escape targets: 6 parts on 3 pictures, limit 0.025 ([seed](../../../tools/seeds/bally/doctor-who-1992-cameras.json)).
- Pictures at an angle, mini-playfield: 8 parts on 2 pictures, limit 0.02 ([seed](../../../tools/seeds/bally/doctor-who-1992-cameras.json)).

### Parts on pictures at an angle

| Part | Offset from its place | Farthest from its place | With the readers' own points | Read twice |
| --- | ---: | ---: | ---: | --- |
| target 1 | 0.02 | 0.03 | 0.026 | no |
| target 2 | 0.022 | 0.032 | 0.028 | no |
| target 3 | 0.009 | 0.028 | 0.014 | yes |
| target 4 | 0.021 | 0.029 | 0.025 | no |
| target 5 | 0.018 | 0.024 | 0.021 | no |
| target 6 | 0.012 | 0.035 | 0.015 | yes |
| button 1 | 0.012 | 0.013 | 0.013 | no |
| button 2 | 0.008 | 0.01 | 0.009 | no |
| button 3 | 0.004 | 0.006 | 0.005 | no |
| button 4 | 0.002 | 0.005 | 0.004 | no |
| button 5 | 0.008 | 0.012 | 0.011 | no |
| arch left | - | 0.002 | 0.001 | no |
| arch middle | - | 0.002 | 0.001 | no |
| arch right | - | 0.003 | 0.002 | no |

The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses.

The photographs alone do not settle ESCAPE targets 1, 2, 3, 4, 6: the first figure is beyond the limit of 0.025. All six keep the table's places. The callouts of the Switch Locations drawing confirm targets 1 to 5 (switches 41 to 45). Target 6 (switch 46) has no callout that can be followed, so beside the table's object only the photographs show it.

Escape targets: The focal lengths tried, in lengths of each photograph's long side: `E1` 0.806 to 0.842; `E2` 0.804 to 0.831; `B3` 0.703 to 1.041. A range ends where the residual of the controls has grown by 10 %.

Mini-playfield: The focal lengths tried, in lengths of each photograph's long side: `B1` 0.943 to 1.065; `B2` 1.078 to 1.236. A range ends where the residual of the controls has grown by 10 %.

### Bulbs at the panel behind the playfield

| Photograph | Machine | Controls | rms, pixels | Edge beyond the controls | Worst held-out error |
| --- | --- | ---: | ---: | ---: | --- |
| A1 | machine of post 5196126 | 11 | 11.6 | 0.027 | too few controls |
| A2 | machine of post 5196126 | 32 | 5.0 | 0.066 | 0.0217 over 2 controls |
| A4 | machine of post 5233919 | 54 | 3.4 | 0.027 | 0.0074 over 12 controls |

The place along the panel if the bulb is assumed to stand at the rear edge, and where two lines of sight cross without that assumption:

| Bulb | At the edge | Crossed |
| --- | --- | --- |
| `device.jet-bumpers-doctor-5-flasher.emitter.1` | A1: x 0.708, height 119; A2: x 0.768, height 135; A4: x 0.74, height 157 | machine of post 5196126: (0.723, 0.058), off by 24.5 pixels; one photograph of each machine: (0.765, -0.03), off by 14.6 pixels |
| `device.jet-bumpers-doctor-5-flasher.emitter.2` | A1: x 0.779, height 103; A2: x 0.858, height 116; A4: x 0.84, height 125 | machine of post 5196126: (0.792, 0.069), off by 36.4 pixels; one photograph of each machine: (0.855, -0.013), off by 9.5 pixels |
| `lamp.matrix-67.emitter` | A1: x 0.873, height 118; A2: x 0.971, height 136; A4: x 0.97, height 112 | machine of post 5196126: (0.881, 0.084), off by 43.0 pixels; one photograph of each machine: (0.948, 0.026), off by 4.8 pixels |

## Unresolved physical geometry

- device.jet-bumpers-doctor-5-flasher.emitter.1, device.jet-bumpers-doctor-5-flasher.emitter.2, lamp.matrix-67.emitter: Three bulbs at the panel behind the playfield, read on the factory drawing. Three photographs of two machines show them, but neither machine gives their full position by itself; the figures are under photo_measurements. Closes with: two photographs of one machine that show the panel from clearly different sides, each with at least twelve recognizable holes or inserts of the rear playfield.
- device.repair-doctor-4-flasher.emitter.1, device.repair-doctor-4-flasher.emitter.2: Two bulbs end to end at the left edge, read on the factory drawing. An owner describes them as being in the left ramp. Closes with: two photographs of the installed left ramp that show both bulbs and at least twelve recognizable points of the board.
- switch.matrix-36.sensor: The middle of the gate bar on the factory drawing. Two photographs place the gate's wire 0.026 from it, outside their controls. Closes with: two photographs of the lower ramp's entry with recognizable points of the board on both sides of it.
- switch.matrix-38.sensor, switch.matrix-68.sensor, switch.matrix-88.sensor: The table's doors; the drawing shows them only on its front view of the mini-playfield. Closes with: photographs of the raised mini-playfield from behind or below that show the lever of each door's switch.
- switch.matrix-32.sensor, device.mini-playfield-motor-direction.effect, device.mini-playfield-motor-on-off.effect: Labels of the home opto and the motor on the factory drawings, beside the parts and without a leader. Closes with: photographs of the motor and cam assembly from below, in the playfield, with recognizable holes around it.
- gi.string-4.emitter.11, gi.string-4.emitter.12: Two sockets at the rear of the mini-playfield, measured on a scan and on a photograph of another one, 0.012 from the table's lights but outside the parts that tie the scan to the playfield. Closes with: a photograph from above that shows the mini-playfield's lamps together with holes of the playfield behind it.
- The mini-playfield is modelled at a fixed playfield position; its lamps 56-58, the Doctor 7 flasher and the lock-hole switches 76-77 travel with it, so a playfield coordinate describes the lowest-level position only.
- The trap-door switch has a whole-mechanism projection, not a contact centre.

## Promotion decision

partial: every used device has a placement or a controlled not-applicable record, and the factory drawings and owners' photographs validate all but fourteen placements. Those are parts above or below the board that no retained photograph locates.
