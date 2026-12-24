# NBA Fastbreak (Bally, 1997) spatial blockers

Retained VPX SHA-256 `d4d242abc77c106d195310d6d8a66cd2d8c1ffadf9ec8ac8aacc588cc87cb912`; script `69537260b7bc976a136a8ea1a4bd63ce7e0c09f81c766eafcbb765e9cb0b1a31`; 2237-file extraction manifest `37bb4b83816dfdbd700b116035f026d71346292dda861b37bdb6057bab906ac1`; manual `c901d3301766fec9c55dea8d8be22e08cbdf1edfd1dee5c67716fa3f728ad551`.

Bounds: `left=0 top=0 right=964 bottom=2162`. Every canonical coordinate is x/964 and y/2162 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 111 devices
- `observed`: 34 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 62
- used devices with no placement record: 2 (`gi.string-1`, `gi.string-5`)

## Projection classes

- **switch:** The retained table's collision object for the switch (trigger, target, kicker, bumper or slingshot wall), chosen by what the script binds, observed and validated where the switch drawing's own callout agrees. The trough optos 31-35 are projected onto the trough's BallRelease kicker because the script derives them from a ball count; the five defender optos 51-55, which the table derives from its cvpmMech, are measured on the switch drawing, where each has its own leader.
- **lamp:** The script-driven Light's own centre (render doubles collapsed by the smallest falloff), validated where the lamp drawing marks the same insert; the In The Paint lamps 67, 68, 77 and 78, which the table draws only as Flupper domes, take the dome base. Lamp 61's two bulbs are both placed.
- **solenoid:** The object the solenoid callback moves (wall, gate, saucer kicker, magnet trigger, flipper, bumper, slingshot) or the Flupper dome base it lights, validated where the solenoid drawing's callout agrees. The defender motor lines 37/38 and the shot clock lines 39/40 have no table object and are measured on the drawing; the trophy insert flasher 22 has none either and is measured in the underside photograph.
- **gi:** The table's UpdateGI lights, collapsed where bulbs are stacked, observed only: the manual prints no per-string bulb count and no drawing locates GI bulbs. Strings 2 and 3 take the collection the table switches for them; string 4 provisionally takes the slingshot and inlane lights, which the table switches with string 1.
- **display:** The shot clock display at the midpoint of the table's two digit sprites on the backboard, observed.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 107 of the 120 placements it checks ([seed](../../../tools/seeds/bally/nba-fastbreak-1997-callouts.json)); the rest keep their observed status:

- `device.left-ramp-diverter.effect`: callout 03 on 2-41, 0.079 normalized away.
- `device.loop-gate.effect`: callout 06 on 2-41, 0.101 normalized away.
- `device.pass-left-2.effect`: callout 16 on 2-41, 0.076 normalized away.
- `device.pass-left-3.effect`: callout 26 on 2-41, 0.087 normalized away.
- `device.pass-right-3.effect`: callout 27 on 2-41, 0.079 normalized away.
- `lamp.matrix-61.emitter.1`: callout 61 on 2-45, every callout of this label marks a nearer placement.
- `lamp.matrix-67.emitter`: callout 67 on 2-45, 0.108 normalized away.
- `lamp.matrix-77.emitter`: callout 77 on 2-45, 0.079 normalized away.
- `switch.matrix-25.sensor`: callout 25 on 2-43, 0.170 normalized away.
- `switch.matrix-41.sensor`: callout 41 on 2-43, 0.079 normalized away.
- `switch.matrix-42.sensor`: callout 42 on 2-43, 0.243 normalized away.
- `switch.matrix-64.sensor`: callout 64 on 2-43, 0.169 normalized away.
- `switch.matrix-67.sensor`: callout 67 on 2-43, 0.262 normalized away.

## Underside photograph check

Pinside post 8353888, picture 4: 46 lamp-board sockets of inserts the lamp drawing validates are the controls, largest leave-one-out offset 0.0201. Table positions validated by a socket inside their outline:

- `lamp.matrix-28.emitter`: 0.0122
- `lamp.matrix-25.emitter`: 0.0024
- `lamp.matrix-27.emitter`: 0.0008
- `lamp.matrix-23.emitter`: 0.0023
- `lamp.matrix-22.emitter`: 0.0035
- `lamp.matrix-61.emitter.1`: 0.0023

Measured from a socket inside the outline, as the retained table has no object for it. The drawing's own callout confirms it:

- `device.trophy-insert-flasher.emitter`: (0.453, 0.743)

Sockets outside the outline, compared but not validated:

- `gi.string-4.emitter.1`: 0.0068
- `gi.string-4.emitter.2`: 0.0039
- `gi.string-4.emitter.3`: 0.0024
- `gi.string-4.emitter.4`: 0.0022
- `gi.string-4.emitter.5`: 0.0009
- `gi.string-4.emitter.6`: 0.0019
- `gi.string-4.emitter.7`: 0.0074
- `gi.string-4.emitter.8`: 0.0105

## Blockers

- General illumination strings 1 and 5 (public GI 0 and 4) are wired to playfield #44 bulbs, but nothing retained locates them, so they have no placement.
- Which sockets strings 1, 2, 3 and 5 feed is open. Strings 2 and 3 rest on the retained table's grouping, which already fails for the slingshot and inlane lights: the table dims them with string 1, and owners see them on at power-up. The photographs show the sockets, but the thin yellow jumpers between them look the same for every string and the feeds disappear in the harness. Resolution path, strings 1 to 3: photograph the playfield while the ROM's T.6 G.I. test steps the brightness of each string. Strings 4 and 5 stay on throughout that test: follow their wire pairs (white-green and green, white-violet and violet) from J106, the playfield connector, on a machine.
- String 4 is proven only for the right inlane socket. The other seven slingshot and inlane sockets are grouped with it because they are always on, which string 5 is too, and the string may have more sockets. Tracing the two pairs from J106 settles both.
- Placements the drawings do not confirm keep their observed status; each such device's note says what the drawing showed.

## Promotion decision

partial: every fitted device has an observed or validated placement or a controlled not-applicable record except GI strings 1 and 5, and no general-illumination placement can be validated from any retained drawing, count or photograph.
