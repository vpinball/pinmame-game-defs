# Corvette (Bally, 1994) spatial blockers

Retained VPX SHA-256 `4b500c6b33b280b0076e49b2e817fad2d1131095efeb57fd58bd160b7d8a010c`; script `d30534b6664ed214a3c8b33597ab1021bcc66e979363611e218d4fccb35e5bb5`; 1390-file extraction manifest `4ea1e9978b46256fc5ed1f8776dabb543cc5a78ecbd578c7546f29125ee74b89`; manual `60a87faf6ef22fec895f5c5adde5a92bff731e34d54fb838af1b29d3bd428e34`; Manual Amendment 16-9890 `7f37f597ef259c9da3a976eeb22a9321ac287e1abe6c536415a666fbc5ee9d42`.

Bounds: `left=0 top=0 right=979 bottom=2162`. Every canonical coordinate is x/979 and y/2162 rounded to at most six places.

## Placement status

- `validated`: 110 devices
- `observed`: 30 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 65
- used devices with no placement record: 6 (`lamp.matrix-81`, `lamp.matrix-82`, `lamp.matrix-83`, `lamp.matrix-84`, `lamp.matrix-85`, `lamp.matrix-86`)

## Projection classes

- **switch:** The retained table's object for the switch (trigger, gate, target, bumper, slingshot wall or rubber wall), chosen by what the script binds, validated where the switch drawing's own callout agrees. The pit stop popper (36) is measured at its cut-out on the bare boards. The left standups 47 and 48 are read at the targets that the switch drawing draws, validated on that drawing and the table's targets. Read on the switch drawing alone and only observed: the trough balls 31-34 and 37 at the drawn balls, the engine's full-stroke optos 71 and 72 and the lock switches 76-78 at their callouts' arrow ends. Projections: the race start optos 51/52 onto each car primitive's start point and the encoders 55/56 onto each lane's finish end (the script's finish constants).
- **lamp:** The script-bound Light's own centre, validated where the lamp drawing's callout agrees. 53 and 68, which the script draws only on glow sprites, sit on the table's stacked pair of bulb meshes L81P1 and L81P4 (the colour-to-lamp pairing is unsourced and moves neither by more than 0.0005). The side pipe lamps 76-78 are read at their callouts' ends on the lamp drawing alone and only observed. The race tree lamps 81-86 have no placement: the script draws them on hidden sprites, and the lamp drawing shows the tree only in a separate inset. The cabinet button lamps 87 and 88 are not applicable.
- **solenoid:** The object the solenoid callback moves or lights (trough kicker, gates, kickback plunger, kickout kicker, lock eject kicker Kicker3, diverter wall, flasher Lights) or, for the slingshots and jet bumpers, the object that fires the coil; the race motors 18/19 are projected onto each car's lane start. The flasher circuits 22-25 and 27 carry a backbox bulb as well; only the playfield bulb is placed. The flipper coils stand at the shaft holes and the popper coil (4) at its cut-out, measured on the bare boards. 26 is read at its callout's arrow end on the solenoid drawing alone and only observed. The rest is validated where the solenoid drawing's callout agrees.
- **gi:** The socket holes of the bare boards whose string the wires on six machines' undersides name (evidence/excerpts/bally.corvette.1994/gi-sockets-and-wires.md): six for string 1, seven for string 2, six for string 3 and four for string 4. A socket is validated where a wire of the string's own colours reaches it on two machines. The table swaps the front and rear halves of the strings, a defect of that table. String 5 (public G.I. 4) lights the backbox title only and is not applicable.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 101 of the 107 table placements it checks ([seed](../../../tools/seeds/bally/corvette-1994-callouts.json)); the rest keep their observed status:

- `device.loop-gate.effect`: callout 16 on 2-49, 0.149 normalized away.
- `device.right-rear-panel-flasher.emitter`: callout 27 on 2-49, 0.077 normalized away.
- `device.route-66-kickout.effect`: callout 8 on 2-49, 0.182 normalized away.
- `device.zr-1-up-rev-gate.effect`: callout 5 on 2-49, 0.139 normalized away.
- `switch.matrix-57.sensor`: callout 57 on 2-47, 0.125 normalized away.
- `switch.matrix-61.sensor`: callout 61 on 2-47, 0.070 normalized away.

## Photo register

The [register](../../../tools/seeds/bally/corvette-1994-photo-register.json) fits photographs and the location drawings to the retained table's playfield picture. Largest fitted error and largest leave-one-out error of each page:

- `bare-top`: 59 controls, 0.0099 and 0.0111
- `bare-underside`: 57 controls, 0.0082 and 0.0092
- `drawing-2-45`: 25 controls, 0.0058 and 0.0099
- `drawing-2-47`: 23 controls, 0.0060 and 0.0085
- `drawing-2-49`: 24 controls, 0.0074 and 0.0082
- `second-board-top`: 66 controls, 0.0141 and 0.0157
- `underside-167047-22`: 19 controls, 0.0104 and 0.0124
- `underside-167047-28`: 12 controls, 0.0106 and 0.0163
- `underside-172814-20`: 9 controls, 0.0050 and 0.0155
- `underside-175014-26`: 14 controls, 0.0079 and 0.0194
- `underside-186698-16`: 18 controls, 0.0167 and 0.0247
- `underside-192390-00`: 13 controls, 0.0195 and 0.0280
- `underside-205805-35`: 26 controls, 0.0115 and 0.0144

It places 27 parts. Each has a check on another picture within 0.02. The controls enclose all of them but `G.I. 1 socket at the front end of the oval slot`.

16 more parts are read on one drawing alone, through that drawing's own fit:

- switch 31, drawing-2-47: (0.806, 0.89), observed.
- switch 32, drawing-2-47: (0.736, 0.905), observed.
- switch 33, drawing-2-47: (0.669, 0.924), observed.
- switch 34, drawing-2-47: (0.603, 0.943), observed, outside the controls.
- switch 37, drawing-2-47: (0.875, 0.872), observed, outside the controls.
- switch 47, drawing-2-47: (0.139, 0.565), validated: the drawing draws the part, the controls enclose it and the table agrees.
- switch 48, drawing-2-47: (0.127, 0.593), validated: the drawing draws the part, the controls enclose it and the table agrees.
- switch 71, drawing-2-47: (0.24, 0.196), observed.
- switch 72, drawing-2-47: (0.303, 0.192), observed.
- switch 76, drawing-2-47: (0.184, 0.293), observed.
- switch 77, drawing-2-47: (0.169, 0.263), observed.
- switch 78, drawing-2-47: (0.21, 0.236), observed.
- solenoid 26, drawing-2-49: (0.226, 0.077), observed, outside the controls.
- lamp 76, drawing-2-45: (0.051, 0.457), observed, outside the controls.
- lamp 77, drawing-2-45: (0.048, 0.41), observed, outside the controls.
- lamp 78, drawing-2-45: (0.056, 0.358), observed, outside the controls.

## Unresolved physical geometry

- General illumination strings 1-4 (public GI 0-3): twenty-three sockets are placed, seven of them validated. Four more sockets stand in the board and no picture shows their string, and the bulbs above the playfield, on the plastics and ramps, are not placed. Resolution path: a machine photographed from above in T.6 with one string dimmed at a time, or an underside with the cables moved aside.
- The trough balls 31-34 and 37 stand at the balls that the switch drawing draws; 31, 32 and 33 lie inside its controls, but nothing else shows the optos. The engine optos 71 and 72, the lock switches 76-78, the lamps 76-78 and the flasher bulb 26 stand where their callouts end on one drawing. Resolution path: photographs of the trough, the engine assembly and the side pipes on the board.
- The race start optos, the encoders and the race motors stand at the table's lanes. The race tree lamps 81-86 have no placement: the lamp drawing shows the tree only in an inset without a playfield frame. Resolution path: a photograph of the race track and the tree from above.
- The Route 66 kickout (switch 57 and coil 8) stands at the table's kicker; the drawings' callouts end 0.12 and 0.18 farther right. Resolution path: a photograph of the back panel's kick-out assembly.
- Placements the switch and solenoid drawings do not confirm keep their observed status; the drawing callout check lists them with the distance or reason.

## Promotion decision

partial: the race tree lamps have no placement, the placements listed under the unresolved geometry are only observed, and the general illumination list is not complete; every other fitted playfield device has a validated placement, an observed one that the drawings do not confirm, or a controlled not-applicable record.
