# Creature from the Black Lagoon (Bally, 1992) spatial blockers

Retained VPW v1.0 VPX SHA-256 `960ebdd19b1a0f6d88822add16bbaf8a05d11bd5f1b8b26dc387a6db21705def`; script `110d85325e33cbaf465f5a60f3aeeb2069329c55719435e7b76380748ba70ea6`; 3345-file extraction manifest `bd06526a5fd2c0327964545403eb276fc7be4e982c2b7f1f1e5b065be5752cf9`; manual `d84d28a807505339f57676e0222adc6cc6fe7bef7371d31f9a9076ec33021d97`.

Bounds: `left=0 top=0 right=964 bottom=2162`. Every canonical coordinate is x/964 and y/2162 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 99 devices
- `observed`: 21 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 85
- used devices with no placement record: 10 (`gi.string-0`, `gi.string-3`, `lamp.chase-91`, `lamp.chase-92`, `lamp.chase-93`, `lamp.chase-94`, `lamp.chase-95`, `lamp.chase-96`, `lamp.chase-97`, `lamp.chase-98`)

## Projection classes

- **switch:** The VPX collision object the retained script binds to each matrix switch (trigger, kicker, target, bumper or slingshot wall), observed and validated where the switch drawing's own callout agrees within the limit. Switches 16 and 17, whose callouts the drawing transposes, keep the table object without a check. The trough switches 55-58 are measured on the undersides of three boards, and the drawing's balloons agree. The lift ramp switch 38 is projected onto the assembly's opening in the board, measured on three bare boards. The switches 18, 35, 36, 61, 62 and 64 on the ramps and the centre lane's wall, whose table triggers sit 0.08 or more from the drawn switches or are swapped (62/64), are measured on the switch drawing and stay observed.
- **lamp:** The Light each lamp's TimerInterval binds, observed and validated where the lamp drawing's callout agrees; 28, 37 and 44 place both bulbs. Lamps 25 and 26, which the drawing does not label, and 51 are measured on three bare boards. The sockets of the A-14305 and C-12709 boards (55-58, 63-68), which the table models only as placeholders, are measured on the lamp drawing and stay observed: the boards belong to signs that stand above the playfield, and the drawing lays them flat. The Admit One lamp 18 on the back panel takes the drawing's x at the playfield's rear edge. The backbox letters 71-78 and the Start button lamp 88 are controlled not-applicable records.
- **solenoid:** The script-driven flasher Light, the popper kicker, the slingshot wall or the jet bumper for each solenoid, observed and validated where the solenoid drawing's own symbol agrees. The ball release takes its lever, measured on two undersides; the outhole kicker projects onto the roller of switch 55, and the lift ramp coils onto the assembly's opening in the board. The flipper windings project onto the flipper pivots, without a check. The hologram push motor is measured on the drawing and stays observed.
- **gi:** The nineteen sockets of strings 1, 2 and 4 at the holes that hold them, measured on bare boards; photographs of the undersides show the sockets. Six are validated because their wires show the string; the string of the other thirteen is inferred and they stay observed.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 96 of the 96 placements it checks ([seed](../../../tools/seeds/bally/creature-from-the-black-lagoon-1992-callouts.json)).


## Photographs of the boards

`tools/creature_register.py` measures 28 positions on pictures of the boards with a limit of 0.02: board-a (15 controls, largest residual 0.0034), board-b (14 controls, largest residual 0.0035), board-c (16 controls, largest residual 0.0029), underside-a (16 controls, largest residual 0.0042), underside-b (12 controls, largest residual 0.0033), underside-c (9 controls, largest residual 0.0042). Two boards disagree by at most 0.006. Every position lies inside the controls of its page and of one more, except:

- `device.trough-ball-release.effect`: underside-b: 0 beyond its controls, largest leave-one-out error 0.0164; underside-c: 0.0483 beyond its controls, 2 controls held out over 0.159, worst error 0.0131; the two boards agree within 0.0055.
- `gi.string-1.emitter.10`: board-c: 0 beyond its controls, largest leave-one-out error 0.0036; board-a: 0.0172 beyond its controls, 2 controls held out over 0.2561, worst error 0.0036; the two boards agree within 0.0014.
- `gi.string-1.emitter.9`: board-c: 0 beyond its controls, largest leave-one-out error 0.0036; board-b: 0.0061 beyond its controls, 2 controls held out over 0.0439, worst error 0.0037; the two boards agree within 0.0006.
- `gi.string-4.emitter.3`: board-c: 0 beyond its controls, largest leave-one-out error 0.0036; board-a: 0.0406 beyond its controls, 2 controls held out over 0.0968, worst error 0.0029; the two boards agree within 0.0013.

Landmarks, measured on the bare boards and used as controls of the undersides:

- `landmark.coin-hole` (0.804, 0.958): board-c: 0.1498 beyond its controls, 7 controls held out over 0.3106, worst error 0.003; board-a: 0.2057 beyond its controls, 7 controls held out over 0.4967, worst error 0.0145; the two boards agree within 0.002.
- `landmark.cut-out-corner` (0.909, 0.909): board-c: 0.1325 beyond its controls, 6 controls held out over 0.4005, worst error 0.0035; board-b: 0.1325 beyond its controls, 6 controls held out over 0.4005, worst error 0.0056; the two boards agree within 0.0088.
- `landmark.h10` (0.202, 0.717): enclosed.
- `landmark.h11` (0.708, 0.717): enclosed.
- `landmark.h7` (0.433, 0.295): enclosed.
- `landmark.left-edge-hole` (0.057, 0.761): enclosed.
- `landmark.oblong-hole` (0.724, 0.977): board-c: 0.1473 beyond its controls, 7 controls held out over 0.3106, worst error 0.003; board-a: 0.1589 beyond its controls, 5 controls held out over 0.3241, worst error 0.0046; the two boards agree within 0.0015.
- `landmark.rear-left-hole` (0.076, 0.057): enclosed.
- `landmark.red-window` (0.175, 0.947): board-a: 0.1208 beyond its controls, 5 controls held out over 0.2782, worst error 0.0055; board-b: 0.1208 beyond its controls, 6 controls held out over 0.4128, worst error 0.0082; the two boards agree within 0.0049.
- `landmark.slot-13` (0.779, 0.761): enclosed.
- `landmark.slot-14` (0.853, 0.761): enclosed.
- `landmark.slot-15` (0.236, 0.758): enclosed.
- `landmark.t-nut-1` (0.247, 0.778): enclosed.
- `landmark.t-nut-2` (0.663, 0.778): enclosed.
- `landmark.t-nut-3` (0.185, 0.82): enclosed.
- `landmark.t-nut-4` (0.725, 0.82): enclosed.
- `landmark.t-nut-5` (0.124, 0.802): enclosed.
- `landmark.t-nut-6` (0.786, 0.801): enclosed.
- `landmark.t-nut-7` (0.664, 0.839): enclosed.

## Unresolved physical geometry

- The 32 #86 chase bulbs on the swirl ramp's three boards and the bowl's board: their strings are known, but no source measures the sockets on the bent boards, so lamps 91-98 and G.I. 0 and 3 have no placement. Photographs of a fitted ramp and bowl from clearly different directions, with twelve controls each, would settle them.
- Thirteen G.I. sockets are measured but their string is inferred from yellow chain wires that run into the loom: 2 and 10 of string 1, all seven of string 2 and 3-6 of string 4. A picture of the G.I. with one string dead or unplugged, or a continuity check, would settle them.
- Drawing measurements stay observed: the ramp and lane switches 18, 35, 36, 61, 62 and 64, the sign lamps 55-58 and 63-68, the back-panel lamp 18 and the hologram push motor 21 rest on the location drawings alone. A picture of the same parts on a machine would settle them.

## Promotion decision

partial: the factory drawings and pictures of the boards validate most placements on the playfield itself, but the 32 chase bulbs have no position, the string of thirteen G.I. sockets is inferred, and the parts on the ramps, the signs, the back panel and the hologram assembly rest on one drawing alone.
