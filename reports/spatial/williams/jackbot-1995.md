# Jack•Bot (Williams, 1995) spatial blockers

Retained VPX SHA-256 `31b827ba75dc7bc9fab1b3df5c9ff0708b235eb46e64666a781d4721fce4260f`; script `8edd32cea57460f1d76b864e39b742bb3bc77c0c201816a72094e4476c516c8b`; 1603-file extraction manifest `8c76313b82c0c5850c94c5e1eab0f3f478091422a8f2fe7a4c1dcdb9b75bbea7`; manual `8295268601bbd4379917de2003b44ab56abc260b334f83c345d75ed50fe2ff94`.

Bounds: `left=0 top=0 right=952 bottom=1974`. Every canonical coordinate is x/952 and y/1974 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 115 devices
- `observed`: 25 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 68
- used devices with no placement record: 0

## Projection classes

- **switch:** The retained table's collision object for the switch (trigger, target, drop-target wall, saucer kicker, bumper or slingshot wall), chosen by what the script binds, observed and validated where the switch drawing's own callout agrees. The trough optos 31-35 are projected onto the trough's BallRelease kicker because the script derives them from a ball count. The rubber switches 11, 12 and 66 and the two contacts of each slingshot are placed at the holes in which photographs show their leaf contacts, the ramp-down switch 15 at the slot of the ramp's lift lever. The visor switches 115 and 117 are measured on the switch drawing.
- **lamp:** The script-driven Light's own centre (the smaller-falloff member of each render double), validated where the lamp drawing marks the same insert; the drawing's chest-matrix inset is not at playfield scale and checks nothing, so the 30 chest lamps and lamps 67 and 85 are placed at the centres of their inserts, measured on two bare boards. The mini-playfield lamps 71-74 and the lamps 75 and 76, which the table draws without a Light, take the bulb or sign object the script drives.
- **solenoid:** The object the solenoid callback moves (saucer kicker, drop-target wall, flipper, bumper, slingshot), the flasher dome primitive or the Light the script fades, validated where the solenoid drawing's callout agrees. The flashers 15-17 and 20-22 are placed at their holes and the flippers at their shaft holes, measured on two bare boards. The ramp coils 6 and 14 are projected onto the slot in which their lever works. The visor motor 28 is placed at the middle of its bracket, whose outline the solenoid drawing draws; the back-panel flashers 23-27 sit on the table's back-panel domes and the drawing's back-panel strip is not at playfield scale.
- **gi:** The sockets seen on the wired undersides of three machines, at their holes in two bare boards, by the string their wires name; the three jet-bumper lamps are the table's bumper lights. String 5 lights the backbox insert panel and is not placed.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 70 of the 73 table placements it checks ([seed](../../../tools/seeds/williams/jackbot-1995-callouts.json)); the rest keep their observed status:

- `lamp.matrix-75.emitter`: callout 75 on 2-35, 0.111 normalized away.
- `lamp.matrix-76.emitter`: callout 76 on 2-35, 0.123 normalized away.
- `switch.matrix-36.sensor`: callout 36 on 2-37, 0.074 normalized away.

## Photo register

The [register](../../../tools/seeds/williams/jackbot-1995-photo-register.json) fits photographs and drawings to the retained table's playfield picture. Largest fitted error and largest leave-one-out error of each page:

- `bare-top-front`: 22 controls, 0.0017 and 0.0025
- `bare-top-lower`: 30 controls, 0.0023 and 0.0029
- `bare-top-middle`: 31 controls, 0.0023 and 0.0033
- `bare-top-rear`: 26 controls, 0.0026 and 0.0039
- `bare-top-whole`: 79 controls, 0.0042 and 0.0045
- `bare-underside-front`: 16 controls, 0.0022 and 0.0035
- `bare-underside-lower`: 28 controls, 0.0014 and 0.0016
- `bare-underside-middle`: 29 controls, 0.0024 and 0.0032
- `bare-underside-rear`: 26 controls, 0.0025 and 0.0052
- `solenoid-drawing-2-39`: 30 controls, 0.0036 and 0.0044
- `switch-drawing-2-37`: 32 controls, 0.0058 and 0.0070
- `underside-123865-front`: 9 controls, 0.0098 and 0.0147
- `underside-123865-rear`: 14 controls, 0.0089 and 0.0116
- `underside-123865-right`: 9 controls, 0.0081 and 0.0210
- `underside-72937`: 10 controls, 0.0102 and 0.0163

It places 82 parts. Each has a check on another picture within 0.02, and all but G.I. string 3 hole 3 lie inside the controls of a photograph that confirms them. The visor motor's bracket rests on the drawing of page 2-39 alone; page 2-37 repeats that drawing.

The unused board differs from the board of the table's picture: it has a socket hole beside the Hit Me target and one in front of flasher 22, whose hole is a rounded triangle, and the holes of flashers 20 and 21 lie up to 0.02 nearer the middle. The wired machines follow the unused board, so these five places come from it.

## Unresolved physical geometry

- G.I.: 32 holes are placed, as many as the factory parts list has sockets; string 2 hole 7 is covered on every wired machine. String 3 hole 3 lies outside the controls of every photograph. The sockets at which fewer than two machines show a wire of the string's own colours stay observed until another underside shows it, and so do the three jet-bumper lamps.
- The trough optos 31-35 are projected onto the trough's exit; no picture shows them singly.
- The back-panel flashers 23-27, the mini-playfield lamps 71-74 and the sign lamps 75 and 76 stand above the playfield and rest on the table alone.
- The ramp exit switch 36 lies 0.074 from its callout. The visor switches 115 and 117 are read at leader ends on the motor bracket, and the ramp-down switch 15 and the ramp coils 6 and 14 are projected onto the lift lever's slot.
- The solenoid table counts two lamps each on the visor flashers 15 and 16. One flash-lamp board stands under each hole; the second lamp has not been found.

## Promotion decision

partial: every fitted device has a placement or a controlled not-applicable record, but the placements listed under the unresolved geometry are only observed, and nothing settles how the 0.4A sample machine differs.
