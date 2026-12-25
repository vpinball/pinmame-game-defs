# Safe Cracker (Bally, 1996) spatial blockers

Retained VPX SHA-256 `3f1e77be9e64dc202576dec9c07681e40b19c3e666824b0d3b85267358ac645b`; script `e224e815280ce8e74ec1d2dfe1562dee9e5675b3f379cb5031ff69c39007fa0a`; 825-file extraction manifest `1746e58c6a386940c6692454ecbadc149c694bd64a25b8bac07a1b93d5a007a3`; manual `a51dd1611ff135878d082f124aafa215907ff0f13b4dd105f9e6c4864de01c04`.

Bounds: `left=0 top=0 right=862 bottom=1875`. Every canonical coordinate is x/862 and y/1875 rounded to at most six places.

## Placement status

- `validated`: 125 devices
- `observed`: 23 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 108
- used devices with no placement record: 0

## Projection classes

- **switch:** The retained table's object for the switch (trigger, target, kicker, bumper or slingshot wall), chosen by what the script binds, validated where the switch drawing's own callout agrees. Switches 11, 12 and 77 of the trough under the board, 42 and 73 are measured on photographs and drawings instead, and 36, 37, 78 and 83 are read on the switch drawing alone. The trough optos 31-35 are the trough slot kickers; the moving-target optos 56-58 onto the target's pivot and the spin-disc optos 85/86 onto the disc centre, because the table derives those switches from the mechanism's motion.
- **lamp:** The middle of the insert on the bare boards for 11-78, the jet bumper's centre on the location drawings for 81-83, all validated; the world-space mesh centres of the table's baked lamp primitives for 84-87, observed only. The 48 backbox lamps are not applicable (backbox).
- **solenoid:** The object the solenoid callback moves (kicker, flipper, plunger, lock pin, diverter pivot, moving target) or, for the slingshots and jet bumpers, the object that fires the coil, the middle target of each drop bank for its reset coil (validated, because the coil is part of that bank under the board), and the Flupper dome base each flasher callback lights (two bulbs for 18); validated where the solenoid drawing's callout agrees. The bank kick coil (5) is measured on the undersides, the big kick (1) and popper eject (25) at the slots they work through, and the auto plunger (35) is read on the solenoid drawing alone.
- **gi:** The socket holes of the bare boards whose string the wires on the undersides name (evidence/excerpts/bally.safe-cracker.1996/gi-sockets-and-wires.md): five for string 1, four for string 3. The table drives all its GI bulbs from public GI 0 and cannot tell the strings apart. Strings 2, 4 and 5 power the backbox lamps only and are not applicable.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 61 of the 64 table placements it checks ([seed](../../../tools/seeds/bally/safe-cracker-1996-callouts.json)); the rest keep their observed status:

- `device.ramp-diverter.effect`: callout 7 on 2-45, 0.081 normalized away.
- `device.trough-eject.effect`: callout 9 on 2-45, 0.090 normalized away.
- `switch.matrix-11.sensor`: callout 11 on 2-43, 0.093 normalized away.

## Photo register

The [register](../../../tools/seeds/bally/safe-cracker-1996-photo-register.json) fits photographs and the location drawings to the retained table's playfield picture. Largest fitted error and largest leave-one-out error of each page:

- `bare-top-front`: 44 controls, 0.0039 and 0.0044
- `bare-top-rear`: 53 controls, 0.0031 and 0.0038
- `bare-underside`: 65 controls, 0.0045 and 0.0049
- `drawing-2-43`: 66 controls, 0.0108 and 0.0117
- `drawing-2-45`: 64 controls, 0.0089 and 0.0096
- `drawing-2-47`: 44 controls, 0.0024 and 0.0030
- `reproduction-top`: 61 controls, 0.0048 and 0.0053
- `second-board-top`: 108 controls, 0.0074 and 0.0080
- `underside-146462`: 17 controls, 0.0112 and 0.0260
- `underside-155192`: 25 controls, 0.0115 and 0.0128
- `underside-186655`: 27 controls, 0.0114 and 0.0137
- `underside-5942029`: 28 controls, 0.0163 and 0.0174

It places 75 parts. Each has a check on another picture within 0.02. The controls enclose all of them but `G.I. 3 inlane socket hole, right front` and `switch 11 actuator`.

Five more parts are read on one drawing alone, through that drawing's own fit:

- switch 36, drawing-2-43: (0.874, 0.099), observed: outside the controls.
- switch 37, drawing-2-43: (0.874, 0.077), observed: outside the controls.
- switch 78, drawing-2-43: (0.758, 0.088), validated: the controls enclose it and the table agrees.
- switch 83, drawing-2-43: (0.293, 0.189), observed: the table's trigger stands elsewhere.
- solenoid 35, drawing-2-45: (0.923, 0.853), observed: outside the controls.

## Unresolved physical geometry

- General illumination strings 1 and 3 (public GI 0 and 2): nine sockets are placed, four of them validated. Thirteen more holes of a socket's size stand at the rear, behind the drop targets and at the right edge, with no wire of a string's colours in view; the excerpt lists them. Resolution path: photographs of an underside with the opto boards and the lamp cable moved aside, or a machine photographed in T.6 with one string dimmed at a time.
- Switches 36, 37 and 83 and the auto plunger coil (35) are read on one drawing alone. 36, 37 and 35 lie outside the holes that fit it, and the table's trigger disagrees with the reading of 83 by 0.07. Resolution path: a photograph of the ramps and the shooter lane that shows them with several board features around them.
- Switch 11 is read on two undersides, but no control encloses the rear left corner there. Resolution path: a flat photograph of that corner of the underside with the edge of the board in view.
- The ramp diverter coil (7), the trough eject coil (9), the trough optos (31-35), the moving target's optos (56-58) and the spin disc's optos (85, 86) stand at the table's objects for the mechanism, not at the parts. The lamps 84-87 stand at the table's modelled signs. Resolution path: photographs of the assemblies on the board.
- Placements the switch and solenoid drawings do not confirm keep their observed status; the drawing callout check lists them with the distance or reason.

## Promotion decision

partial: every fitted playfield device has a placement or a controlled not-applicable record, but the placements listed under the unresolved geometry are only observed, and thirteen holes that may carry general illumination have no known string.
