# Rollergames spatial audit

Coverage is partial: 155 of 166 placements are validated and 11 stay observed. Positions use x=0 at left and y=0 at the rear.

VPX `RollerGames (Drop Target Mod) - (Williams 1990) 1.2.vpx` SHA-256 `6386aabd86b326a2cd2f60ca22247d4881bab9f0e2242b116e2bbbcb15507be2`.
Embedded script SHA-256 `253b1e2c88d69cb3dfb2fceaae682f39b481eb3d9a24d4bbe56ec2fa7abdc57e`.
Operations manual SHA-256 `02d97cdc76cdfff50c58dffa6ba7873fef620116f5f08e5ab42150e361a6d880`.
vpxtool git:v0.33.3 extracted 917 files and 173704155 bytes.
Full manifest SHA-256 `39392e9b5c6c71e438d3846c890003de3a013a1d011c3ecc68a259d8877850bd`. The manifest uses case-sensitive relative POSIX paths, file sizes and SHA-256, serialized as compact sorted-key JSON plus a final LF.

VPX bounds are (0, 0) to (952, 2162). The normalization subtracts the left/top bounds and divides by width/height, rounded to six places.

- `williams.rollergames.1990/photos`: `28c4e012c5743d6cb88991ee94d558af77ad808d6cb4a568a393ef79e2bfddc3` (retained folder under the review-artifacts root, manifest SHA-256)
- `williams.rollergames.1990/placement-reads`: `27c5993c631843e046489b13a4f90e006e7ab4fb0bde5270dc164f20041797c8` (retained folder under the review-artifacts root, manifest SHA-256)
- `tools/seeds/williams/rollergames-1990-photo-register.json`: `e6a17df3218d1fe4b403db3f737caa97f877e310a00034251d20031ebaa7b473`
- `tools/seeds/williams/rollergames-1990-callouts.json`: `66e1d19849db256ce99c367133bf78106431d49347dcafb4cf832593ea1b8524`
- `tools/seeds/williams/rollergames-1990-open-places.json`: `a6b02ff7406d6d2ebbbfc11302ac487d15d718a5f1fae341fa566034fa232273`

## Blockers

- `device.flash-1.placement-4`: Flash 1's fourth socket: two wired boards show it .029 apart, and no bare board has an opening there. A flat photograph of a third underside, with the bracket screws of the ball popper as controls, would settle it.
- `switch.ball-trough-3-right.placement-1`: Trough switch 13: the wired and the stripped underside show it .027 apart, because the trough plate stands off the board at the front edge. A photograph straight over the trough of a mounted plate would settle it.
- `switch.ramp-diverter-1.placement-1`: Ramp switch 38: only one photograph of the ramps from above shows its gate, .063 from the table's object. A second photograph from above, of another machine's ramps, would settle it.
- `switch.ramp-diverter-2.placement-1`: Ramp switch 39: the same single photograph puts its gate within .006 of the table's object, but the manual prints no callout for it and the photograph is tied to that table. A second photograph from above would settle it.
- `switch.ramp-lock-entry.placement-1`: Ramp switch 52: the table's object is a stand-in .14 away; only the single ramp photograph shows the gate. A second photograph from above would settle it.
- `switch.ball-lock-1.placement-1`: Lock switch 53: only the manual's solenoid drawing shows the switch body, at the edge of the drawing's controls. A flat photograph of the lock at the right side rail would settle it.
- `switch.ball-lock-2.placement-1`: Lock switch 54: as switch 53.
- `device.lock-diverter.placement-1`: Lock diverter coil 8: the table's diverter object alone; the manual's drawing prints no callout 8. A photograph of the diverter on the board would settle it.
- `device.lock-kickback.placement-1`: Lock kickback coil 14: the drawn coil lies .11 in front of the table's kicker and no photograph confirms either. A flat photograph of the lock at the right side rail would settle it.
- `device.ramp-diverter.placement-1`: Ramp diverter coil 18: the manual's drawing shows it at the rear edge, on the border of the drawing's controls. A second photograph of the ramps from above with the coil fitted would settle it.
- `device.left-outlane-kickback.placement-1`: Left outlane kickback coil 20: the table's kicker lies .078 from the end of the drawing's callout, more than the .07 allowed. A bare board with the bracket's screw holes, traced as those of the other coils, would settle it.

## How the places were settled

- The table's flat picture of the playfield is the frame. Four photographs of undersides of three boards are tied to it by insert outlines, round openings and bracket-screw holes: a bare board (Pinside 8337905) and the same board wired (8369069), a second, partly stripped board (3322846) and the rear half of a third, wired board (7842592). A place counts when it lies inside the controls of a photograph and shows within 0.02 there, or meets the rule for points outside the controls with two different boards.
- Lamps 9-64 stand at the inserts, measured on the picture and on the undersides. Lamp 40 lights an insert at each return lane, 45 one at each outlane and 55 the ball popper insert and the DEEP FREEZE insert at the magnet. The manual's lamp drawing confirms them except 25-29, whose numbers it prints in the opposite order.
- The general illumination was traced by its white-violet and yellow wires on the wired undersides: 28 sockets under the board, two behind targets A and C and three in the jet bumpers. Eight of the table's 17 bulbs have no G.I. socket and are retired; the 24 sockets that the table lacks are new placements 18 to 41.
- The flashlamps were identified by wire count and stripe colour on the wired undersides and at the ramps. The seven domes on the ramps lie at the table's dome lights, which the domes drawn on the manual's solenoid page confirm within 0.07. The table's object numbers run one ahead of the manual's.
- Coils and switches keep the table's object where a callout, a slot or an opening confirms it. Of the slots of 18, 21 and 22 the photographs show one end; that end is compared, and the table's trigger lies within 0.004 of the slot's middle on the picture. The upper kickback's switch sits at the front end of its long slot.
- The table keeps the balls of the trough and of the lock in virtual stacks. The trough switches 11-13 are measured on the undersides, the lock switches 53 and 54 on the manual's drawing. The outhole kicker is projected onto the outhole and the bank's reset coil onto the middle target; both work there and their coils lie beside under the board.
- Photographs taken at an angle were tried for the domes, ramp switch 52 and coil 18 and rejected. Each camera was solved with its own lens and with one common lens for each machine, with and without distortion, at 95, 97, 100, 103 and 105 % of the best focal length. The places move by .02 to .11 with the lens alone, before any reading error, so no position rests on such a picture; the trials are kept in `placement-reads/camera-trials.txt`.
- One photograph of the detached ramps from above (Pinside 7984627) is tied to the table by the seven domes and to the manual's drawing by the coil and the pivots of the diverter rod. It gives the gates of ramp switches 38, 39 and 52, observed only, as no second picture confirms them.
- SKATE targets 25-29 are standup targets, as on production machines (addendum; IPDB photograph 38883).

## Pages of the photo register

Limit 0.02. Independent readers, who saw gridded crops without coordinates, for the bracket holes, slots, sockets, trough switches and edge openings; outlines traced on the images for the inserts and round openings.

| Page | Picture | Controls | Largest residual | Locator |
| --- | --- | ---: | ---: | --- |
| bare underside | `williams.rollergames.1990/photos/rg-8337905-204ad9a2b9.jpg` | 85 | 0.0089 | Pinside post 8337905: underside of the first board with everything taken off |
| picture | `williams/rollergames-1990/extracted/images/Playfield.bmp` | 0 | - | The playfield picture that the retained table lies on, 1273 by 3000 pixels |
| stripped underside | `williams.rollergames.1990/photos/rg-3322846-2bf6b86222.jpg` | 43 | 0.0059 | Pinside post 3322846: underside of a second board, partly stripped, with the ball trough and its switches in place |
| wired rear half | `williams.rollergames.1990/photos/rg-7842592-a2fe884e4f.jpg` | 13 | 0.0022 | Pinside post 7842592: rear half of the underside of a third board with every part in place |
| wired underside | `williams.rollergames.1990/photos/rg-8369069-c7e1636b27.jpg` | 23 | 0.0047 | Pinside post 8369069: underside of the first board with every part in place |

## Measured placements

"Outside" gives, for a point outside its controls, how far it lies outside, how far the held-out controls lie from the rest and how well they are predicted.

| Placement | Address | Published | Page | Seen on (distance) | From the table's object | Outside |
| --- | --- | --- | --- | --- | --- | --- |
| `device.ball-popper.placement-1` | 4 | 0.301212, 0.344918 | picture | bare underside (0.0024) | 0.0009, table kept | - |
| `device.deep-freeze-magnet.placement-1` | 22 | 0.798225, 0.426969 | picture | bare underside (0.0036) | 0.0027, table kept | - |
| `device.flash-1.placement-1` | 25 | 0.449, 0.781 | picture | bare underside (0.0018), stripped underside (0.002), wired underside (0.0016) | - | - |
| `device.flash-1.placement-2` | 25 | 0.392, 0.644 | picture | bare underside (0.0026), stripped underside (0.0022) | - | - |
| `device.flash-1.placement-3` | 25 | 0.507, 0.645 | picture | stripped underside (0.0026) | - | - |
| `device.flash-5.placement-2` | 29 | 0.12, 0.434 | picture | bare underside (0.0026), stripped underside (0.0066), wired rear half (0.0013) | - | - |
| `device.flash-8.placement-1` | 32 | 0.917, 0.34 | picture | bare underside (0.0018), stripped underside (0.0017), wired underside (0.003) | - | - |
| `device.flash-8.placement-2` | 32 | 0.757, 0.811 | picture | bare underside (0.0017), stripped underside (0.0067), wired underside (0.0023) | - | bare underside: 0.007 / 0.0568 / 0.0044; stripped underside: 0.0266 / 0.0625 / 0.0042 |
| `device.flash-8.placement-3` | 32 | 0.143, 0.81 | picture | bare underside (0.0039) | - | - |
| `device.flash-9.placement-1` | 9 | 0.051, 0.45 | picture | bare underside (0.0022), stripped underside (0.0037) | - | - |
| `device.left-jet-bumper.placement-1` | 17 | 0.585688, 0.170921 | picture | bare underside (0.0019) | 0.0003, table kept | - |
| `device.lower-jet-bumper.placement-1` | 21 | 0.63518, 0.263148 | picture | bare underside (0.0018) | 0.0032, table kept | - |
| `device.playfield-g-i-relay.placement-1` | 11 | 0.905347, 0.024693 | picture | bare underside (0.0036), wired rear half (0.0013) | 0.0044, table kept | bare underside: 0.0198 / 0.1016 / 0.0046; wired rear half: 0.0795 / 0.2537 / 0.0049 |
| `device.playfield-g-i-relay.placement-12` | 11 | 0.205766, 0.773772 | picture | bare underside (0.0015), stripped underside (0.001) | 0.0008, table kept | - |
| `device.playfield-g-i-relay.placement-13` | 11 | 0.691946, 0.774413 | picture | bare underside (0.0018), stripped underside (0.0022), wired underside (0.003) | 0.0011, table kept | - |
| `device.playfield-g-i-relay.placement-16` | 11 | 0.687491, 0.83008 | picture | bare underside (0.0039), stripped underside (0.0036), wired underside (0.0031) | 0.0018, table kept | bare underside: 0.0068 / 0.0749 / 0.0046; stripped underside: 0.0061 / 0.0615 / 0.0067 |
| `device.playfield-g-i-relay.placement-17` | 11 | 0.211622, 0.830187 | picture | bare underside (0.0038) | 0.0016, table kept | - |
| `device.playfield-g-i-relay.placement-18` | 11 | 0.417, 0.079 | picture | bare underside (0.0029), wired rear half (0.002) | - | - |
| `device.playfield-g-i-relay.placement-19` | 11 | 0.81, 0.082 | picture | bare underside (0.0035) | - | - |
| `device.playfield-g-i-relay.placement-2` | 11 | 0.950595, 0.0457 | picture | bare underside (0.0043), wired rear half (0.0097) | 0.0007, table kept | bare underside: 0.0398 / 0.1078 / 0.0112; wired rear half: 0.0491 / 0.405 / 0.0035 |
| `device.playfield-g-i-relay.placement-20` | 11 | 0.857, 0.091 | picture | bare underside (0.0026), wired rear half (0.0013) | - | - |
| `device.playfield-g-i-relay.placement-21` | 11 | 0.319, 0.144 | picture | bare underside (0.0015) | - | - |
| `device.playfield-g-i-relay.placement-22` | 11 | 0.267, 0.163 | picture | bare underside (0.0006), wired underside (0.0023), wired rear half (0.0013) | - | - |
| `device.playfield-g-i-relay.placement-23` | 11 | 0.326, 0.181 | picture | bare underside (0.0018), wired underside (0.0004), wired rear half (0.0005) | - | - |
| `device.playfield-g-i-relay.placement-24` | 11 | 0.237, 0.192 | picture | bare underside (0.0017), wired underside (0.0038), wired rear half (0.0018) | - | - |
| `device.playfield-g-i-relay.placement-25` | 11 | 0.319, 0.222 | picture | bare underside (0.0022) | - | - |
| `device.playfield-g-i-relay.placement-26` | 11 | 0.223, 0.244 | picture | bare underside (0.0005), stripped underside (0.0041) | - | - |
| `device.playfield-g-i-relay.placement-27` | 11 | 0.861, 0.165 | picture | bare underside (0.0027), stripped underside (0.0034) | - | - |
| `device.playfield-g-i-relay.placement-28` | 11 | 0.106, 0.308 | picture | bare underside (0.001), wired underside (0.0037) | - | - |
| `device.playfield-g-i-relay.placement-29` | 11 | 0.946, 0.298 | bare underside | wired underside (0.0066), wired rear half (0.0027) | - | wired rear half: 0.0042 / 0.405 / 0.0035 |
| `device.playfield-g-i-relay.placement-3` | 11 | 0.598338, 0.081334 | picture | bare underside (0.0014), wired underside (0.0029) | 0.0007, table kept | - |
| `device.playfield-g-i-relay.placement-30` | 11 | 0.947, 0.325 | picture | bare underside (0.0023) | - | - |
| `device.playfield-g-i-relay.placement-31` | 11 | 0.948, 0.353 | picture | bare underside (0.0013), stripped underside (0.0063) | - | - |
| `device.playfield-g-i-relay.placement-32` | 11 | 0.103, 0.467 | picture | bare underside (0.0011), stripped underside (0.0018) | - | - |
| `device.playfield-g-i-relay.placement-33` | 11 | 0.102, 0.522 | picture | bare underside (0.0012), stripped underside (0.0016) | - | - |
| `device.playfield-g-i-relay.placement-34` | 11 | 0.103, 0.577 | picture | bare underside (0.0028) | - | - |
| `device.playfield-g-i-relay.placement-35` | 11 | 0.168, 0.713 | picture | bare underside (0.0012) | - | - |
| `device.playfield-g-i-relay.placement-36` | 11 | 0.73, 0.714 | picture | bare underside (0.0032) | - | - |
| `device.playfield-g-i-relay.placement-37` | 11 | 0.844, 0.536 | picture | bare underside (0.0037) | - | - |
| `device.playfield-g-i-relay.placement-38` | 11 | 0.875, 0.563 | picture | bare underside (0.0036) | - | - |
| `device.playfield-g-i-relay.placement-39` | 11 | 0.586, 0.171 | picture | bare underside (0.0019) | - | - |
| `device.playfield-g-i-relay.placement-4` | 11 | 0.701966, 0.081334 | picture | bare underside (0.0021) | 0.0012, table kept | - |
| `device.playfield-g-i-relay.placement-40` | 11 | 0.787, 0.2 | picture | bare underside (0.0016) | - | - |
| `device.playfield-g-i-relay.placement-41` | 11 | 0.632, 0.263 | picture | bare underside (0.0018) | - | - |
| `device.playfield-g-i-relay.placement-5` | 11 | 0.495746, 0.08179 | picture | bare underside (0.0029) | 0.0018, table kept | - |
| `device.right-jet-bumper.placement-1` | 19 | 0.787175, 0.199399 | picture | bare underside (0.0016) | 0.0006, table kept | - |
| `lamp.atomic-whip.placement-1` | 56 | 0.051, 0.76 | picture | bare underside (0.0031), stripped underside (0.003) | - | - |
| `lamp.bad-attitude.placement-1` | 33 | 0.366, 0.504 | picture | bare underside (0.0006) | - | - |
| `lamp.bonus-1x.placement-1` | 14 | 0.449, 0.781 | picture | bare underside (0.0018), stripped underside (0.002), wired underside (0.0016) | - | - |
| `lamp.bonus-2x.placement-1` | 12 | 0.392, 0.644 | picture | bare underside (0.0026), stripped underside (0.0022) | - | - |
| `lamp.bonus-4x.placement-1` | 15 | 0.507, 0.645 | picture | stripped underside (0.0026) | - | - |
| `lamp.deep-freeze-magnet.placement-1` | 55 | 0.325, 0.403 | picture | bare underside (0.0029) | - | - |
| `lamp.deep-freeze-magnet.placement-2` | 55 | 0.746, 0.384 | picture | stripped underside (0.0041) | - | - |
| `lamp.drop-target-a.placement-1` | 50 | 0.58, 0.335 | picture | bare underside (0.0014) | - | - |
| `lamp.drop-target-r.placement-1` | 51 | 0.635, 0.346 | picture | bare underside (0.0036), stripped underside (0.0059) | - | - |
| `lamp.drop-target-w.placement-1` | 49 | 0.528, 0.323 | picture | bare underside (0.0011), stripped underside (0.0059) | - | - |
| `lamp.extra-ball.placement-1` | 44 | 0.43, 0.138 | picture | bare underside (0.0027), stripped underside (0.0036) | - | - |
| `lamp.hot-flash.placement-1` | 37 | 0.528, 0.557 | picture | bare underside (0.0022), stripped underside (0.001) | - | - |
| `lamp.jackpot.placement-1` | 52 | 0.678, 0.427 | picture | bare underside (0.0047) | - | - |
| `lamp.jet-lane-e.placement-1` | 47 | 0.652, 0.039 | picture | bare underside (0.003) | - | - |
| `lamp.jet-lane-j.placement-1` | 46 | 0.544, 0.04 | picture | bare underside (0.0046), stripped underside (0.0029) | - | - |
| `lamp.jet-lane-t.placement-1` | 48 | 0.756, 0.039 | picture | wired underside (0.0035), wired rear half (0.0036) | - | wired underside: 0.1322 / 0.4192 / 0.0044; wired rear half: 0.0032 / 0.0795 / 0.0018 |
| `lamp.left-jetway.placement-1` | 22 | 0.201, 0.374 | picture | bare underside (0.0011), stripped underside (0.0026) | - | - |
| `lamp.lites-jetway.placement-1` | 40 | 0.118, 0.678 | picture | wired underside (0.005) | - | - |
| `lamp.lites-jetway.placement-2` | 40 | 0.777, 0.678 | picture | bare underside (0.0017), stripped underside (0.0028) | - | - |
| `lamp.lock.placement-1` | 53 | 0.56, 0.38 | picture | bare underside (0.0026) | - | - |
| `lamp.maniacs.placement-1` | 34 | 0.527, 0.504 | picture | bare underside (0.0014), stripped underside (0.0019) | - | - |
| `lamp.million.placement-1` | 54 | 0.443, 0.335 | picture | bare underside (0.0035) | - | - |
| `lamp.outlane-specials.placement-1` | 45 | 0.047, 0.71 | picture | bare underside (0.0047), stripped underside (0.0028), wired underside (0.005) | - | - |
| `lamp.outlane-specials.placement-2` | 45 | 0.846, 0.711 | picture | bare underside (0.0002), stripped underside (0.0029) | - | - |
| `lamp.right-jetway.placement-1` | 24 | 0.819, 0.349 | picture | bare underside (0.0016), stripped underside (0.0056) | - | - |
| `lamp.rockers.placement-1` | 36 | 0.366, 0.557 | picture | bare underside (0.0014) | - | - |
| `lamp.roller-motion.placement-1` | 23 | 0.32, 0.461 | picture | bare underside (0.0032) | - | - |
| `lamp.skate-a.placement-1` | 27 | 0.235, 0.542 | picture | bare underside (0.0025) | - | - |
| `lamp.skate-again.placement-1` | 21 | 0.445, 0.884 | picture | bare underside (0.0041), stripped underside (0.0043) | - | bare underside: 0.0571 / 0.1157 / 0.0073; stripped underside: 0.0631 / 0.23 / 0.0081 |
| `lamp.skate-e.placement-1` | 29 | 0.23, 0.597 | picture | bare underside (0.0026) | - | - |
| `lamp.skate-k.placement-1` | 26 | 0.239, 0.515 | picture | bare underside (0.0014) | - | - |
| `lamp.skate-s.placement-1` | 25 | 0.242, 0.487 | picture | bare underside (0.0011), wired underside (0.0051), wired rear half (0.0023) | - | - |
| `lamp.skate-t.placement-1` | 28 | 0.233, 0.569 | picture | bare underside (0.0025) | - | - |
| `lamp.standup-a.placement-1` | 30 | 0.72, 0.597 | picture | bare underside (0.0055), stripped underside (0.0045) | - | - |
| `lamp.standup-b.placement-1` | 31 | 0.732, 0.618 | picture | bare underside (0.0059) | - | - |
| `lamp.standup-c.placement-1` | 32 | 0.743, 0.641 | picture | bare underside (0.0043) | - | - |
| `lamp.t-birds.placement-1` | 38 | 0.69, 0.557 | picture | bare underside (0.0043), stripped underside (0.0033) | - | - |
| `lamp.track-1.placement-1` | 57 | 0.366, 0.609 | picture | bare underside (0.0023), stripped underside (0.0036) | - | - |
| `lamp.track-10.placement-1` | 18 | 0.449, 0.721 | picture | bare underside (0.0015), stripped underside (0.0017), wired underside (0.0018) | - | - |
| `lamp.track-11.placement-1` | 10 | 0.389, 0.746 | picture | bare underside (0.0004), stripped underside (0.0015) | - | - |
| `lamp.track-12.placement-1` | 16 | 0.509, 0.746 | picture | bare underside (0.0024), stripped underside (0.0013) | - | - |
| `lamp.track-13.placement-1` | 9 | 0.35, 0.776 | picture | stripped underside (0.0026), wired underside (0.0015) | - | - |
| `lamp.track-14.placement-1` | 61 | 0.548, 0.777 | picture | bare underside (0.003), stripped underside (0.0027) | - | - |
| `lamp.track-15.placement-1` | 62 | 0.377, 0.809 | picture | stripped underside (0.0012) | - | - |
| `lamp.track-16.placement-1` | 63 | 0.523, 0.809 | picture | stripped underside (0.0018), wired underside (0.0039) | - | - |
| `lamp.track-17.placement-1` | 64 | 0.449, 0.823 | picture | stripped underside (0.0016), wired underside (0.0015) | - | - |
| `lamp.track-2.placement-1` | 58 | 0.447, 0.608 | picture | bare underside (0.0015), stripped underside (0.002) | - | - |
| `lamp.track-3.placement-1` | 59 | 0.531, 0.609 | picture | bare underside (0.0028), stripped underside (0.0018) | - | - |
| `lamp.track-4.placement-1` | 11 | 0.311, 0.634 | picture | bare underside (0.0015) | - | - |
| `lamp.track-5.placement-1` | 60 | 0.588, 0.634 | picture | bare underside (0.003), stripped underside (0.002), wired underside (0.0008) | - | - |
| `lamp.track-6.placement-1` | 19 | 0.33, 0.669 | picture | bare underside (0.0018) | - | - |
| `lamp.track-7.placement-1` | 13 | 0.568, 0.669 | picture | bare underside (0.004), stripped underside (0.0021), wired underside (0.0019) | - | - |
| `lamp.track-8.placement-1` | 17 | 0.388, 0.695 | picture | bare underside (0.0015), stripped underside (0.0029) | - | - |
| `lamp.track-9.placement-1` | 20 | 0.508, 0.695 | picture | bare underside (0.0024), stripped underside (0.0016) | - | - |
| `lamp.upper-standup-1.placement-1` | 43 | 0.436, 0.176 | picture | bare underside (0.0015) | - | - |
| `lamp.upper-standup-2.placement-1` | 42 | 0.433, 0.201 | picture | bare underside (0.0018), stripped underside (0.0046) | - | - |
| `lamp.upper-standup-3.placement-1` | 41 | 0.432, 0.227 | picture | stripped underside (0.0046) | - | - |
| `lamp.violators.placement-1` | 35 | 0.69, 0.504 | picture | bare underside (0.003), stripped underside (0.0025) | - | - |
| `lamp.williams-bonus.placement-1` | 39 | 0.384, 0.456 | picture | bare underside (0.0011), stripped underside (0.0033) | - | - |
| `switch.ball-popper.placement-1` | 16 | 0.301212, 0.344918 | picture | bare underside (0.0024) | 0.0009, table kept | - |
| `switch.ball-trough-1-left.placement-1` | 11 | 0.756, 0.909 | wired underside | stripped underside (0.0111) | - | wired underside: 0.1052 / 0.2182 / 0.0051; stripped underside: 0.1029 / 0.2229 / 0.0084 |
| `switch.ball-trough-2-middle.placement-1` | 12 | 0.751, 0.883 | wired underside | stripped underside (0.0124) | - | wired underside: 0.084 / 0.2366 / 0.0044; stripped underside: 0.0744 / 0.1744 / 0.0076 |
| `switch.extra-ball-lane.placement-1` | 44 | 0.229319, 0.133835 | picture | bare underside (0.0024) | 0.0013, table kept | - |
| `switch.jet-lane-e.placement-1` | 47 | 0.651171, 0.083982 | picture | bare underside (0.0021) | 0.001, table kept | - |
| `switch.jet-lane-j.placement-1` | 46 | 0.5461, 0.081694 | picture | bare underside (0.0033) | 0.0007, table kept | - |
| `switch.jet-lane-t.placement-1` | 48 | 0.757637, 0.081894 | picture | bare underside (0.0037) | 0.0011, table kept | - |
| `switch.left-jet-bumper.placement-1` | 35 | 0.585688, 0.170921 | picture | bare underside (0.0019) | 0.0003, table kept | - |
| `switch.left-jetway-top.placement-1` | 21 | 0.165514, 0.073701 | picture | bare underside (0.0102) | 0.0026, table kept | - |
| `switch.left-outlane-kickback.placement-1` | 40 | 0.050779, 0.80517 | picture | bare underside (0.0042) | 0.0047, table kept | - |
| `switch.left-return-lane.placement-1` | 56 | 0.119814, 0.748947 | picture | bare underside (0.0038) | 0.002, table kept | - |
| `switch.lower-jet-bumper.placement-1` | 37 | 0.63518, 0.263148 | picture | bare underside (0.0018) | 0.0032, table kept | - |
| `switch.right-jet-bumper.placement-1` | 36 | 0.787175, 0.199399 | picture | bare underside (0.0016) | 0.0006, table kept | - |
| `switch.right-jetway-top.placement-1` | 22 | 0.887177, 0.05622 | picture | bare underside (0.0112), wired rear half (0.017) | 0.0039, table kept | - |
| `switch.right-outlane.placement-1` | 19 | 0.847656, 0.773287 | picture | bare underside (0.0028) | 0.0007, table kept | - |
| `switch.right-return-lane.placement-1` | 18 | 0.777558, 0.749621 | picture | bare underside (0.0058), stripped underside (0.0057), wired underside (0.0113) | 0.0008, table kept | - |
| `switch.upper-kickback.placement-1` | 14 | 0.053872, 0.363744 | picture | bare underside (0.0049), wired rear half (0.0107) | 0.0033, table kept | - |

## Callouts of the manual's drawings

Limit 0.07. Two independent readers, who saw gridded tiles of the page renders and no table coordinate; the leader ends they agreed on are recorded. The controls at the edges of the solenoid page and the four measured parts were read by the curator. Labels that start with DOME are drawn domes, not callouts.

- PDF 79: Lamp locations: 6 controls, RMS 0.0099, `williams.rollergames.1990/placement-reads/manual-pdf-page-79-lamps.png`.
- PDF 75: Solenoid and flasher locations: 16 controls, RMS 0.008, `williams.rollergames.1990/placement-reads/manual-pdf-page-75-solenoids.png`.
- PDF 76: Switch locations: 6 controls, RMS 0.0104, `williams.rollergames.1990/placement-reads/manual-pdf-page-76-switches.png`.
- Not used, switches 11, 12, 13: The numbers stand in a row without leaders, and the drawing does not show the switches.
- Not used, lamps 25 to 29: The page prints the five numbers in the opposite order; the ROM names lamp 25 S and lamp 29 E.
- Not used, solenoids 14: The leader ends at the drawn coil, .11 in front of the table's kicker, so the coil itself is measured.
- Not used, switches 53, 54: The table has no object for them; the drawn switches themselves are measured.

| Placement | Address | Published | Page | Label | Offset by the controls | Offset by the callouts | Agrees |
| --- | --- | --- | --- | --- | ---: | ---: | --- |
| `device.ball-popper.placement-1` | 4 | 0.301212, 0.344918 | solenoids | 04A | 0.0138 | 0.022 | yes |
| `device.deep-freeze-magnet.placement-1` | 22 | 0.798225, 0.426969 | solenoids | 22 | 0.0133 | 0.0293 | yes |
| `device.left-jet-bumper.placement-1` | 17 | 0.585688, 0.170921 | solenoids | 17 | 0.0155 | 0.0247 | yes |
| `device.lower-jet-bumper.placement-1` | 21 | 0.63518, 0.263148 | solenoids | 21 | 0.0129 | 0.0047 | yes |
| `device.right-jet-bumper.placement-1` | 19 | 0.787175, 0.199399 | solenoids | 19 | 0.0057 | 0.0166 | yes |
| `lamp.atomic-whip.placement-1` | 56 | 0.051, 0.76 | lamps | 56 | 0.0125 | 0.0084 | yes |
| `lamp.bad-attitude.placement-1` | 33 | 0.366, 0.504 | lamps | 33 | 0.0093 | 0.0061 | yes |
| `lamp.bonus-1x.placement-1` | 14 | 0.449, 0.781 | lamps | 14 | 0.0059 | 0.0036 | yes |
| `lamp.bonus-2x.placement-1` | 12 | 0.392, 0.644 | lamps | 12 | 0.0024 | 0.002 | yes |
| `lamp.bonus-4x.placement-1` | 15 | 0.507, 0.645 | lamps | 15 | 0.0069 | 0.0055 | yes |
| `lamp.deep-freeze-magnet.placement-1` | 55 | 0.325, 0.403 | lamps | 55 | 0.0111 | 0.0071 | yes |
| `lamp.drop-target-a.placement-1` | 50 | 0.58, 0.335 | lamps | 50 | 0.0083 | 0.0088 | yes |
| `lamp.drop-target-r.placement-1` | 51 | 0.635, 0.346 | lamps | 51 | 0.0137 | 0.0131 | yes |
| `lamp.drop-target-w.placement-1` | 49 | 0.528, 0.323 | lamps | 49 | 0.0102 | 0.007 | yes |
| `lamp.extra-ball.placement-1` | 44 | 0.43, 0.138 | lamps | 44 | 0.0041 | 0.0075 | yes |
| `lamp.hot-flash.placement-1` | 37 | 0.528, 0.557 | lamps | 37 | 0.0081 | 0.0087 | yes |
| `lamp.jackpot.placement-1` | 52 | 0.678, 0.427 | lamps | 52 | 0.0512 | 0.0528 | yes |
| `lamp.jet-lane-e.placement-1` | 47 | 0.652, 0.039 | lamps | 47 | 0.0042 | 0.0107 | yes |
| `lamp.jet-lane-j.placement-1` | 46 | 0.544, 0.04 | lamps | 46 | 0.0024 | 0.0079 | yes |
| `lamp.jet-lane-t.placement-1` | 48 | 0.756, 0.039 | lamps | 48 | 0.0108 | 0.0164 | yes |
| `lamp.left-jetway.placement-1` | 22 | 0.201, 0.374 | lamps | 22 | 0.0113 | 0.0052 | yes |
| `lamp.lites-jetway.placement-1` | 40 | 0.118, 0.678 | lamps | 40 | 0.0046 | 0.0042 | yes |
| `lamp.lites-jetway.placement-2` | 40 | 0.777, 0.678 | lamps | 40 | 0.0131 | 0.007 | yes |
| `lamp.lock.placement-1` | 53 | 0.56, 0.38 | lamps | 53 | 0.0293 | 0.0275 | yes |
| `lamp.maniacs.placement-1` | 34 | 0.527, 0.504 | lamps | 34 | 0.0067 | 0.0061 | yes |
| `lamp.million.placement-1` | 54 | 0.443, 0.335 | lamps | 54 | 0.0165 | 0.0175 | yes |
| `lamp.outlane-specials.placement-1` | 45 | 0.047, 0.71 | lamps | 45 | 0.0108 | 0.0071 | yes |
| `lamp.outlane-specials.placement-2` | 45 | 0.846, 0.711 | lamps | 45 | 0.021 | 0.0229 | yes |
| `lamp.right-jetway.placement-1` | 24 | 0.819, 0.349 | lamps | 24 | 0.0092 | 0.0114 | yes |
| `lamp.rockers.placement-1` | 36 | 0.366, 0.557 | lamps | 36 | 0.0105 | 0.0087 | yes |
| `lamp.roller-motion.placement-1` | 23 | 0.32, 0.461 | lamps | 23 | 0.0096 | 0.0098 | yes |
| `lamp.skate-again.placement-1` | 21 | 0.445, 0.884 | lamps | 21 | 0.0085 | 0.0102 | yes |
| `lamp.standup-a.placement-1` | 30 | 0.72, 0.597 | lamps | 30 | 0.0056 | 0.0091 | yes |
| `lamp.standup-b.placement-1` | 31 | 0.732, 0.618 | lamps | 31 | 0.0034 | 0.0087 | yes |
| `lamp.standup-c.placement-1` | 32 | 0.743, 0.641 | lamps | 32 | 0.0012 | 0.005 | yes |
| `lamp.t-birds.placement-1` | 38 | 0.69, 0.557 | lamps | 38 | 0.0006 | 0.0034 | yes |
| `lamp.track-1.placement-1` | 57 | 0.366, 0.609 | lamps | 57 | 0.0062 | 0.0078 | yes |
| `lamp.track-10.placement-1` | 18 | 0.449, 0.721 | lamps | 18 | 0.0041 | 0.003 | yes |
| `lamp.track-11.placement-1` | 10 | 0.389, 0.746 | lamps | 10 | 0.0049 | 0.004 | yes |
| `lamp.track-12.placement-1` | 16 | 0.509, 0.746 | lamps | 16 | 0.0174 | 0.0149 | yes |
| `lamp.track-13.placement-1` | 9 | 0.35, 0.776 | lamps | 9 | 0.0062 | 0.0055 | yes |
| `lamp.track-14.placement-1` | 61 | 0.548, 0.777 | lamps | 61 | 0.0072 | 0.004 | yes |
| `lamp.track-15.placement-1` | 62 | 0.377, 0.809 | lamps | 62 | 0.0046 | 0.0031 | yes |
| `lamp.track-16.placement-1` | 63 | 0.523, 0.809 | lamps | 63 | 0.0076 | 0.004 | yes |
| `lamp.track-17.placement-1` | 64 | 0.449, 0.823 | lamps | 64 | 0.0088 | 0.0061 | yes |
| `lamp.track-2.placement-1` | 58 | 0.447, 0.608 | lamps | 58 | 0.0065 | 0.0066 | yes |
| `lamp.track-3.placement-1` | 59 | 0.531, 0.609 | lamps | 59 | 0.0142 | 0.013 | yes |
| `lamp.track-4.placement-1` | 11 | 0.311, 0.634 | lamps | 11 | 0.0024 | 0.0041 | yes |
| `lamp.track-5.placement-1` | 60 | 0.588, 0.634 | lamps | 60 | 0.0071 | 0.0044 | yes |
| `lamp.track-6.placement-1` | 19 | 0.33, 0.669 | lamps | 19 | 0.0044 | 0.0044 | yes |
| `lamp.track-7.placement-1` | 13 | 0.568, 0.669 | lamps | 13 | 0.0096 | 0.0067 | yes |
| `lamp.track-8.placement-1` | 17 | 0.388, 0.695 | lamps | 17 | 0.0052 | 0.004 | yes |
| `lamp.track-9.placement-1` | 20 | 0.508, 0.695 | lamps | 20 | 0.0097 | 0.0074 | yes |
| `lamp.upper-standup-1.placement-1` | 43 | 0.436, 0.176 | lamps | 43 | 0.0059 | 0.0017 | yes |
| `lamp.upper-standup-2.placement-1` | 42 | 0.433, 0.201 | lamps | 42 | 0.0037 | 0.0038 | yes |
| `lamp.upper-standup-3.placement-1` | 41 | 0.432, 0.227 | lamps | 41 | 0.0034 | 0.0057 | yes |
| `lamp.violators.placement-1` | 35 | 0.69, 0.504 | lamps | 35 | 0.0022 | 0.0013 | yes |
| `lamp.williams-bonus.placement-1` | 39 | 0.384, 0.456 | lamps | 39 | 0.0081 | 0.0089 | yes |
| `switch.jet-lane-e.placement-1` | 47 | 0.651171, 0.083982 | switches | 47 | 0.0124 | 0.0078 | yes |
| `switch.jet-lane-j.placement-1` | 46 | 0.5461, 0.081694 | switches | 46 | 0.0088 | 0.0051 | yes |
| `switch.jet-lane-t.placement-1` | 48 | 0.757637, 0.081894 | switches | 48 | 0.0157 | 0.0074 | yes |
| `switch.left-jet-bumper.placement-1` | 35 | 0.585688, 0.170921 | switches | 35 | 0.0129 | 0.0193 | yes |
| `switch.left-outlane-kickback.placement-1` | 40 | 0.050779, 0.80517 | switches | 40 | 0.0159 | 0.0199 | yes |
| `switch.left-return-lane.placement-1` | 56 | 0.119814, 0.748947 | switches | 56 | 0.0211 | 0.0046 | yes |
| `switch.lower-jet-bumper.placement-1` | 37 | 0.63518, 0.263148 | switches | 37 | 0.0188 | 0.0152 | yes |
| `switch.right-jet-bumper.placement-1` | 36 | 0.787175, 0.199399 | switches | 36 | 0.0033 | 0.0061 | yes |
| `switch.right-outlane.placement-1` | 19 | 0.847656, 0.773287 | switches | 19 | 0.0169 | 0.0143 | yes |
| `switch.right-return-lane.placement-1` | 18 | 0.777558, 0.749621 | switches | 18 | 0.0216 | 0.0178 | yes |
| `switch.outhole.placement-1` | 9 | 0.532463, 0.950939 | switches | 9 | 0.0273 | 0.0416 | yes |
| `switch.ball-shooter-lane.placement-1` | 20 | 0.93766, 0.907434 | switches | 20 | 0.0168 | 0.0198 | yes |
| `switch.left-spinner.placement-1` | 23 | 0.167444, 0.314696 | switches | 23 | 0.0368 | 0.0431 | yes |
| `switch.right-spinner.placement-1` | 24 | 0.883407, 0.24837 | switches | 24 | 0.0324 | 0.0237 | yes |
| `switch.skate-target-s.placement-1` | 25 | 0.173044, 0.485957 | switches | 25 | 0.027 | 0.0172 | yes |
| `switch.skate-target-k.placement-1` | 26 | 0.170427, 0.514053 | switches | 26 | 0.0219 | 0.0067 | yes |
| `switch.skate-target-a.placement-1` | 27 | 0.168464, 0.542004 | switches | 27 | 0.0224 | 0.0072 | yes |
| `switch.skate-target-t.placement-1` | 28 | 0.164537, 0.568514 | switches | 28 | 0.0222 | 0.008 | yes |
| `switch.skate-target-e.placement-1` | 29 | 0.161592, 0.595601 | switches | 29 | 0.0157 | 0.0017 | yes |
| `switch.standup-a.placement-1` | 30 | 0.806375, 0.533889 | switches | 30 | 0.0217 | 0.0296 | yes |
| `switch.standup-b.placement-1` | 31 | 0.830562, 0.554946 | switches | 31 | 0.0152 | 0.0233 | yes |
| `switch.standup-c.placement-1` | 32 | 0.853437, 0.576183 | switches | 32 | 0.0057 | 0.012 | yes |
| `switch.left-slingshot.placement-1` | 33 | 0.21567, 0.737497 | switches | 33 | 0.0334 | 0.0186 | yes |
| `switch.right-slingshot.placement-1` | 34 | 0.678412, 0.73892 | switches | 34 | 0.04 | 0.0379 | yes |
| `switch.upper-standup-1.placement-1` | 41 | 0.370304, 0.170611 | switches | 41 | 0.0167 | 0.0137 | yes |
| `switch.upper-standup-2.placement-1` | 42 | 0.367687, 0.198707 | switches | 42 | 0.0138 | 0.0109 | yes |
| `switch.upper-standup-3.placement-1` | 43 | 0.365724, 0.226658 | switches | 43 | 0.0254 | 0.026 | yes |
| `switch.drop-target-w.placement-1` | 49 | 0.544251, 0.294494 | switches | 49 | 0.0151 | 0.0169 | yes |
| `switch.drop-target-a.placement-1` | 50 | 0.59893, 0.307045 | switches | 50 | 0.0094 | 0.013 | yes |
| `switch.drop-target-r.placement-1` | 51 | 0.655936, 0.319852 | switches | 51 | 0.0064 | 0.0099 | yes |
| `device.outhole-kicker.placement-1` | 1 | 0.532463, 0.950939 | solenoids | 01A | 0.1319 | 0.1171 | no |
| `device.shooter-lane-feeder.placement-1` | 2 | 0.863202, 0.87151 | solenoids | 02A | 0.0359 | 0.0314 | yes |
| `device.3-bank-drop-target-reset.placement-1` | 6 | 0.59893, 0.307045 | solenoids | 06A | 0.102 | 0.0923 | no |
| `device.upper-kickback.placement-1` | 13 | 0.053872, 0.363744 | solenoids | 13 | 0.0172 | 0.0257 | yes |
| `device.left-slingshot.placement-1` | 15 | 0.21567, 0.737497 | solenoids | 15 | 0.0239 | 0.0202 | yes |
| `device.right-slingshot.placement-1` | 16 | 0.678412, 0.73892 | solenoids | 16 | 0.0033 | 0.0192 | yes |
| `device.left-outlane-kickback.placement-1` | 20 | 0.050578, 0.829875 | solenoids | 20 | 0.0681 | 0.0775 | no |
| `device.flash-2.placement-1` | 26 | 0.196423, 0.14221 | solenoids | DOME ul-frontleft | 0.0142 | 0.015 | yes |
| `device.flash-2.placement-2` | 26 | 0.100923, 0.243254 | solenoids | DOME far-left | 0.0361 | 0.0387 | yes |
| `device.flash-3.placement-1` | 27 | 0.20575, 0.094297 | solenoids | DOME ul-rearleft | 0.0231 | 0.0301 | yes |
| `device.flash-4.placement-1` | 28 | 0.319514, 0.101955 | solenoids | DOME ul-rearright | 0.0187 | 0.0198 | yes |
| `device.flash-5.placement-1` | 29 | 0.305524, 0.157396 | solenoids | DOME ul-frontright | 0.0168 | 0.0157 | yes |
| `device.flash-6.placement-1` | 30 | 0.557468, 0.096591 | solenoids | DOME middle | 0.0271 | 0.0244 | yes |
| `device.flash-7.placement-1` | 31 | 0.816538, 0.110736 | solenoids | DOME right | 0.0334 | 0.0343 | yes |

## Table objects

The table objects behind the placements. A placement ID is numbered in this order within its device.

| Group | Address | VPX item | Raw x, y | Normalized x, y | Evidence role |
| --- | --- | --- | --- | --- | --- |
| pinmame.input.switch | 9 | `gameitems/Kicker.Drain.json` | 506.90436, 2055.9292 | 0.532463, 0.950939 | Projection of the trough stack's outhole switch onto the Drain kicker where the ball enters the trough |
| pinmame.input.switch | 14 | `gameitems/Kicker.UpperKickBack.json` | 51.2859, 786.41473 | 0.053872, 0.363744 | Script-bound bsULock saucer switch on the upper kickback kicker |
| pinmame.input.switch | 16 | `gameitems/Kicker.Sw16.json` | 286.7535, 745.7137 | 0.301212, 0.344918 | Script-bound bsVuk saucer switch on the ball popper kicker |
| pinmame.input.switch | 18 | `gameitems/Trigger.Sw18.json` | 740.2349, 1620.6807 | 0.777558, 0.749621 | Script-bound rollover trigger center |
| pinmame.input.switch | 19 | `gameitems/Trigger.Sw19.json` | 806.9685, 1671.8475 | 0.847656, 0.773287 | Script-bound rollover trigger center |
| pinmame.input.switch | 20 | `gameitems/Trigger.Sw20.json` | 892.6527, 1961.8727 | 0.93766, 0.907434 | Script-bound rollover trigger center |
| pinmame.input.switch | 21 | `gameitems/Trigger.Sw21.json` | 157.56967, 159.34218 | 0.165514, 0.073701 | Script-bound rollover trigger center |
| pinmame.input.switch | 22 | `gameitems/Trigger.Sw22.json` | 844.5925, 121.54733 | 0.887177, 0.05622 | Script-bound rollover trigger center |
| pinmame.input.switch | 40 | `gameitems/Trigger.Sw40.json` | 48.34145, 1740.7766 | 0.050779, 0.80517 | Script-bound rollover trigger center |
| pinmame.input.switch | 44 | `gameitems/Trigger.Sw44.json` | 218.31137, 289.3507 | 0.229319, 0.133835 | Script-bound rollover trigger center |
| pinmame.input.switch | 46 | `gameitems/Trigger.Sw46.json` | 519.8868, 176.62149 | 0.5461, 0.081694 | Script-bound rollover trigger center |
| pinmame.input.switch | 47 | `gameitems/Trigger.Sw47.json` | 619.9147, 181.56842 | 0.651171, 0.083982 | Script-bound rollover trigger center |
| pinmame.input.switch | 48 | `gameitems/Trigger.Sw48.json` | 721.2707, 177.05585 | 0.757637, 0.081894 | Script-bound rollover trigger center |
| pinmame.input.switch | 56 | `gameitems/Trigger.Sw56.json` | 114.062706, 1619.2233 | 0.119814, 0.748947 | Script-bound rollover trigger center |
| pinmame.input.switch | 52 | `gameitems/Trigger.sw52.json` | 656.948, 482.8228 | 0.690071, 0.223322 | Script-bound ramp entry trigger center |
| pinmame.input.switch | 38 | `gameitems/Trigger.Sw38.json` | 177.5204, 116.145164 | 0.186471, 0.053721 | Script-bound diverter ramp trigger center |
| pinmame.input.switch | 39 | `gameitems/Trigger.Sw39.json` | 468.50928, 102.482925 | 0.492132, 0.047402 | Script-bound diverter ramp trigger center |
| pinmame.input.switch | 23 | `gameitems/Spinner.Sw23.json` | 159.40712, 680.3727 | 0.167444, 0.314696 | Script-bound spinner center |
| pinmame.input.switch | 24 | `gameitems/Spinner.Sw24.json` | 841.003, 536.9769 | 0.883407, 0.24837 | Script-bound spinner center |
| pinmame.input.switch | 25 | `gameitems/HitTarget.sw25.json` | 164.73831, 1050.6396 | 0.173044, 0.485957 | Script-bound standup target center |
| pinmame.input.switch | 26 | `gameitems/HitTarget.sw26.json` | 162.24637, 1111.3817 | 0.170427, 0.514053 | Script-bound standup target center |
| pinmame.input.switch | 27 | `gameitems/HitTarget.sw27.json` | 160.3774, 1171.8121 | 0.168464, 0.542004 | Script-bound standup target center |
| pinmame.input.switch | 28 | `gameitems/HitTarget.sw28.json` | 156.63942, 1229.127 | 0.164537, 0.568514 | Script-bound standup target center |
| pinmame.input.switch | 29 | `gameitems/HitTarget.sw29.json` | 153.83598, 1287.6885 | 0.161592, 0.595601 | Script-bound standup target center |
| pinmame.input.switch | 30 | `gameitems/HitTarget.sw30.json` | 767.66925, 1154.2678 | 0.806375, 0.533889 | Script-bound standup target center |
| pinmame.input.switch | 31 | `gameitems/HitTarget.sw31.json` | 790.69543, 1199.7928 | 0.830562, 0.554946 | Script-bound standup target center |
| pinmame.input.switch | 32 | `gameitems/HitTarget.sw32.json` | 812.47174, 1245.7081 | 0.853437, 0.576183 | Script-bound standup target center |
| pinmame.input.switch | 41 | `gameitems/HitTarget.sw41.json` | 352.52985, 368.86157 | 0.370304, 0.170611 | Script-bound standup target center |
| pinmame.input.switch | 42 | `gameitems/HitTarget.sw42.json` | 350.0379, 429.60364 | 0.367687, 0.198707 | Script-bound standup target center |
| pinmame.input.switch | 43 | `gameitems/HitTarget.sw43.json` | 348.1689, 490.03406 | 0.365724, 0.226658 | Script-bound standup target center |
| pinmame.input.switch | 49 | `gameitems/HitTarget.Sw49.json` | 518.127, 636.6968 | 0.544251, 0.294494 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 50 | `gameitems/HitTarget.Sw50.json` | 570.1816, 663.8316 | 0.59893, 0.307045 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 51 | `gameitems/HitTarget.Sw51.json` | 624.45123, 691.5202 | 0.655936, 0.319852 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 33 | `gameitems/Wall.LeftSlingshot.json` | 205.318265, 1594.469525 | 0.21567, 0.737497 | Sling event wall centroid, projected to the paired contacts |
| pinmame.input.switch | 34 | `gameitems/Wall.RightSlingshot.json` | 645.8482725, 1597.544925 | 0.678412, 0.73892 | Sling event wall centroid, projected to the paired contacts |
| pinmame.input.switch | 35 | `gameitems/Bumper.Bumper1b.json` | 557.5748, 369.53076 | 0.585688, 0.170921 | Script-bound bumper center |
| pinmame.input.switch | 36 | `gameitems/Bumper.Bumper2b.json` | 749.3906, 431.1013 | 0.787175, 0.199399 | Script-bound bumper center |
| pinmame.input.switch | 37 | `gameitems/Bumper.Bumper3b.json` | 604.691, 568.92505 | 0.63518, 0.263148 | Script-bound bumper center |
| pinmame.output.solenoid | 1 | `gameitems/Kicker.Drain.json` | 506.90436, 2055.9292 | 0.532463, 0.950939 | Projection of the outhole kicker onto the Drain kicker (bsTrough.SolIn) |
| pinmame.output.solenoid | 2 | `gameitems/Kicker.BallRelease.json` | 821.76807, 1884.2036 | 0.863202, 0.87151 | Shooter lane feeder at the trough's BallRelease exit kicker (bsTrough.SolOut) |
| pinmame.output.solenoid | 4 | `gameitems/Kicker.Sw16.json` | 286.7535, 745.7137 | 0.301212, 0.344918 | Ball popper at its saucer kicker (bsVuk.SolOut) |
| pinmame.output.solenoid | 6 | `gameitems/HitTarget.Sw50.json` | 570.1816, 663.8316 | 0.59893, 0.307045 | Projection of the three-bank reset onto the middle drop target |
| pinmame.output.solenoid | 8 | `gameitems/Flipper.LockDiverter.json` | 857.1464, 1020.6331 | 0.900364, 0.472078 | Script-bound lock diverter pivot (vpmSolDiverter LockDiverter) |
| pinmame.output.solenoid | 13 | `gameitems/Kicker.UpperKickBack.json` | 51.2859, 786.41473 | 0.053872, 0.363744 | Upper kickback at its saucer kicker (bsULock.SolOut) |
| pinmame.output.solenoid | 14 | `gameitems/Kicker.KickBack.json` | 888.1242, 1113.6245 | 0.932904, 0.51509 | Lock kickback at the lock stack's exit kicker (bslLock.ExitSol_On) |
| pinmame.output.solenoid | 15 | `gameitems/Wall.LeftSlingshot.json` | 205.318265, 1594.469525 | 0.21567, 0.737497 | Sling event wall centroid, projected to the kicker arm |
| pinmame.output.solenoid | 16 | `gameitems/Wall.RightSlingshot.json` | 645.8482725, 1597.544925 | 0.678412, 0.73892 | Sling event wall centroid, projected to the kicker arm |
| pinmame.output.solenoid | 17 | `gameitems/Bumper.Bumper1b.json` | 557.5748, 369.53076 | 0.585688, 0.170921 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 19 | `gameitems/Bumper.Bumper2b.json` | 749.3906, 431.1013 | 0.787175, 0.199399 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 21 | `gameitems/Bumper.Bumper3b.json` | 604.691, 568.92505 | 0.63518, 0.263148 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 20 | `gameitems/Kicker.LaserKick.json` | 48.15025, 1794.1896 | 0.050578, 0.829875 | Left outlane kickback kicker enabled by SolAutoPlunge |
| pinmame.output.solenoid | 22 | `gameitems/Trigger.imanT.json` | 759.9098, 923.1072 | 0.798225, 0.426969 | cvpmMagnet field trigger (Iman.InitMagnet imanT; Iman.Solenoid = 22) |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi8.json` | 861.89014, 53.385254 | 0.905347, 0.024693 | Table G.I. bulb gi8 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi7.json` | 904.9665, 98.802734 | 0.950595, 0.0457 | Table G.I. bulb gi7 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi9.json` | 569.61786, 175.8435 | 0.598338, 0.081334 | Table G.I. bulb gi9 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi10.json` | 668.2719, 175.8435 | 0.701966, 0.081334 | Table G.I. bulb gi10 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi29.json` | 471.95038, 176.83005 | 0.495746, 0.08179 | Table G.I. bulb gi29 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi6.json` | 928.37756, 538.4626 | 0.975187, 0.249058 | Table G.I. bulb gi6 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi17.json` | 226.5766, 634.6477 | 0.238001, 0.293547 | Table G.I. bulb gi17 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi4.json` | 873.5957, 732.3064 | 0.917643, 0.338717 | Table G.I. bulb gi4 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi2.json` | 111.18518, 829.111 | 0.116791, 0.383493 | Table G.I. bulb gi2 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi5.json` | 122.444435, 938.4444 | 0.128618, 0.434063 | Table G.I. bulb gi5 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi18.json` | 123.26572, 1168.3771 | 0.129481, 0.540415 | Table G.I. bulb gi18 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi15.json` | 195.88959, 1672.8961 | 0.205766, 0.773772 | Table G.I. bulb gi15 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi16.json` | 658.73267, 1674.2819 | 0.691946, 0.774413 | Table G.I. bulb gi16 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi11.json` | 138.41177, 1747.7489 | 0.145391, 0.808394 | Table G.I. bulb gi11 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi14.json` | 721.23834, 1752.1368 | 0.757603, 0.810424 | Table G.I. bulb gi14 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi13.json` | 654.491, 1794.6334 | 0.687491, 0.83008 | Table G.I. bulb gi13 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi12.json` | 201.46379, 1794.8646 | 0.211622, 0.830187 | Table G.I. bulb gi12 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 26 | `gameitems/Light.Flasher6a.json` | 186.99493, 307.45786 | 0.196423, 0.14221 | Light of the front left dome on the ramps' island |
| pinmame.output.solenoid | 26 | `gameitems/Light.Flasher9a.json` | 96.07911, 525.91486 | 0.100923, 0.243254 | Light of the dome beside the left ramp |
| pinmame.output.solenoid | 27 | `gameitems/Light.Flasher3a.json` | 195.87381, 203.87111 | 0.20575, 0.094297 | Light of the rear left dome on the ramps' island |
| pinmame.output.solenoid | 28 | `gameitems/Light.Flasher4a.json` | 304.17743, 220.42648 | 0.319514, 0.101955 | Light of the rear right dome on the ramps' island |
| pinmame.output.solenoid | 29 | `gameitems/Light.Flasher5a.json` | 290.85913, 340.2911 | 0.305524, 0.157396 | Light of the front right dome on the ramps' island |
| pinmame.output.solenoid | 30 | `gameitems/Light.Flasher7a.json` | 530.7095, 208.82887 | 0.557468, 0.096591 | Light of the middle dome between the ramps |
| pinmame.output.solenoid | 31 | `gameitems/Light.Flasher8a.json` | 777.3445, 239.41162 | 0.816538, 0.110736 | Light of the right dome beside the right ramp |

Table lights without a socket, whose placement IDs are retired:

- `device.playfield-g-i-relay.placement-6`: gi6, at a screw of the right mounting bracket
- `device.playfield-g-i-relay.placement-7`: gi17, at a matrix lamp's board
- `device.playfield-g-i-relay.placement-8`: gi4, at the socket of Flash 8
- `device.playfield-g-i-relay.placement-9`: gi2, at the lamp of Track 1
- `device.playfield-g-i-relay.placement-10`: gi5, at the socket of Flash 5
- `device.playfield-g-i-relay.placement-11`: gi18, beside the SKATE targets without an opening
- `device.playfield-g-i-relay.placement-14`: gi11, at the socket of Flash 8
- `device.playfield-g-i-relay.placement-15`: gi14, at the socket of Flash 8

## Insert overlays, not used as positions (57)

The script binds each matrix lamp to these overlays. They mark the insert, not the bulb under it, so the lamps are measured at the inserts of the playfield picture and of the photographed boards instead.

| Group | Address | VPX item | Raw x, y | Normalized x, y | Binding |
| --- | --- | --- | --- | --- | --- |
| pinmame.output.lamp | 9 | `gameitems/Light.Light9.json` | 332.7143, 1679.4362 | 0.34949, 0.776798 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 10 | `gameitems/Light.Light10.json` | 370.34515, 1614.679 | 0.389018, 0.746845 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 11 | `gameitems/Light.Light11.json` | 294.80176, 1372.4144 | 0.309666, 0.634789 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 12 | `gameitems/Light.Light12.json` | 370.56805, 1393.3104 | 0.389252, 0.644454 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 13 | `gameitems/Light.Light13.json` | 539.16284, 1447.5798 | 0.566348, 0.669556 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 14 | `gameitems/Light.Light14.json` | 426.74652, 1689.5807 | 0.448263, 0.78149 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 15 | `gameitems/Light.Light15.json` | 485.07654, 1393.6226 | 0.509534, 0.644599 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 16 | `gameitems/Light.Light16.json` | 483.80508, 1614.3514 | 0.508199, 0.746694 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 17 | `gameitems/Light.Light17.json` | 368.7204, 1503.5676 | 0.387311, 0.695452 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 18 | `gameitems/Light.Light18.json` | 427.43945, 1559.1216 | 0.448991, 0.721148 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 19 | `gameitems/Light.Light19.json` | 313.36035, 1447.6926 | 0.32916, 0.669608 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 20 | `gameitems/Light.Light20.json` | 483.32526, 1503.17 | 0.507695, 0.695268 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 21 | `gameitems/Light.Light21.json` | 428.97507, 1905.249 | 0.450604, 0.881244 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 22 | `gameitems/Light.Light22.json` | 190.84616, 808.0787 | 0.200469, 0.373764 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 23 | `gameitems/Light.Light23.json` | 304.68848, 997.80743 | 0.320051, 0.461521 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 24 | `gameitems/Light.Light24.json` | 776.73254, 755.5893 | 0.815896, 0.349486 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 25 | `gameitems/Light.Light25.json` | 229.40775, 1053.1969 | 0.240975, 0.48714 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 26 | `gameitems/Light.Light26.json` | 227.17671, 1113.4642 | 0.238631, 0.515016 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 27 | `gameitems/Light.Light27.json` | 223.8422, 1172.4586 | 0.235128, 0.542303 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 28 | `gameitems/Light.Light28.json` | 221.17671, 1230.6836 | 0.232328, 0.569234 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 29 | `gameitems/Light.Light29.json` | 218.1537, 1290.6589 | 0.229153, 0.596975 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 30 | `gameitems/Light.Light30.json` | 685.0447, 1291.2094 | 0.719585, 0.597229 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 31 | `gameitems/Light.Light31.json` | 695.8143, 1337.269 | 0.730897, 0.618533 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 32 | `gameitems/Light.Light32.json` | 707.0831, 1385.116 | 0.742734, 0.640664 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 33 | `gameitems/Light.Light33.json` | 346.66223, 1091.0349 | 0.364141, 0.504641 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 34 | `gameitems/Light.Light34.json` | 501.48706, 1091.2612 | 0.526772, 0.504746 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 35 | `gameitems/Light.Light35.json` | 655.36633, 1090.7228 | 0.68841, 0.504497 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 36 | `gameitems/Light.Light36.json` | 347.4368, 1203.8811 | 0.364955, 0.556837 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 37 | `gameitems/Light.Light37.json` | 501.68848, 1207.4644 | 0.526984, 0.558494 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 38 | `gameitems/Light.Light38.json` | 655.11066, 1203.7551 | 0.688141, 0.556778 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 39 | `gameitems/Light.Light39.json` | 366.54373, 985.78107 | 0.385025, 0.455958 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 40 | `gameitems/Light.Light40.json` | 739.43896, 1466.2379 | 0.776722, 0.678186 | Script-bound insert overlay (NFadeLm 40); right return lane |
| pinmame.output.lamp | 40 | `gameitems/Light.Light40a.json` | 114.34484, 1466.1559 | 0.12011, 0.678148 | Script-bound insert overlay (NFadeLm 40); left return lane |
| pinmame.output.lamp | 41 | `gameitems/Light.Light41.json` | 409.15356, 487.80627 | 0.429783, 0.225627 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 42 | `gameitems/Light.Light42.json` | 411.6009, 434.37943 | 0.432354, 0.200916 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 43 | `gameitems/Light.Light43.json` | 414.85358, 380.91632 | 0.435771, 0.176187 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 44 | `gameitems/Light.Light44.json` | 408.6585, 299.1314 | 0.429263, 0.138359 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 45 | `gameitems/Light.Light45.json` | 805.58997, 1538.9592 | 0.846208, 0.711822 | Script-bound insert overlay (nFadeL); right outlane, the left outlane insert has no bound light |
| pinmame.output.lamp | 46 | `gameitems/Light.Light46.json` | 518.5681, 85.78609 | 0.544714, 0.039679 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 47 | `gameitems/Light.Light47.json` | 623.03394, 83.79837 | 0.654447, 0.03876 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 48 | `gameitems/Light.Light48.json` | 719.47656, 85.81712 | 0.755753, 0.039693 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 49 | `gameitems/Light.Light49.json` | 502.62833, 695.762 | 0.527971, 0.321814 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 50 | `gameitems/Light.Light50.json` | 552.2139, 723.6614 | 0.580057, 0.334719 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 51 | `gameitems/Light.Light51.json` | 604.5854, 748.8948 | 0.635069, 0.34639 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 52 | `gameitems/Light.Light52.json` | 644.82, 922.27655 | 0.677332, 0.426585 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 53 | `gameitems/Light.Light53.json` | 538.05164, 825.3922 | 0.56518, 0.381773 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 54 | `gameitems/Light.Light54.json` | 420.79745, 724.7052 | 0.442014, 0.335201 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 55 | `gameitems/Light.Light55.json` | 309.71545, 870.419 | 0.325331, 0.402599 | Script-bound insert overlay (nFadeL); the ball popper insert, the magnet insert has no bound light |
| pinmame.output.lamp | 56 | `gameitems/Light.Light56.json` | 48.221096, 1648.8341 | 0.050652, 0.762643 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 57 | `gameitems/Light.Light57.json` | 348.87247, 1317.849 | 0.366463, 0.609551 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 58 | `gameitems/Light.Light58.json` | 425.38693, 1313.8864 | 0.446835, 0.607718 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 59 | `gameitems/Light.Light59.json` | 505.09982, 1317.1239 | 0.530567, 0.609215 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 60 | `gameitems/Light.Light60.json` | 559.18616, 1369.8993 | 0.58738, 0.633626 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 61 | `gameitems/Light.Light61.json` | 521.6075, 1678.1537 | 0.547907, 0.776204 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 62 | `gameitems/Light.Light62.json` | 358.2785, 1749.1292 | 0.376343, 0.809033 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 63 | `gameitems/Light.Light63.json` | 496.63623, 1751.5905 | 0.521677, 0.810171 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 64 | `gameitems/Light.Light64.json` | 427.42816, 1779.8765 | 0.448979, 0.823255 | Script-bound insert overlay (nFadeL) |
