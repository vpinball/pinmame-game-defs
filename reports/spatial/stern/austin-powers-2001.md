# Austin Powers (Stern, 2001) spatial blockers

Retained VPX SHA-256 `e590de940b46c12da36008518ed16df4f9b088dc373bf59643a42df881b9bfbf`; script `06c326502baef4d61e62b0b81d7aaa24ec3e70a935000300560167dd0bf463bc`; 856-file extraction manifest `7ddbc4a55cb80d4c146db07dc51932aca1ddc07bd84700cd75d786ac5ec9061e`; world-space OBJ SHA-256 `7d16f8a635142d27a87ef4e6b4c1d9d025d3c00aa9608935f69e80468105ec95`; manual `43b880eb23248d78eaddb8682100135df120150ba3fae3c2b83ccd4ed212e861`.

Bounds: `left=0 top=0 right=952 bottom=2115`. Normalized coordinates use `x/952` and `y/2115` rounded to 6 decimal places.

## Placement status

- `validated`: 140 devices
- `observed`: 9 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 66
- used/optional devices with no placement record: 0

## Pages

Every measured part agrees with its check within 0.025 of the playfield. The register is `tools/seeds/stern/austin-powers-2001-register.json`.

- **table:** The retained table's playfield picture, a redrawn board that fills the table's frame.
- **board:** Photograph of an unused bare playfield from above, Pinside market ad 78701. 80 controls; leaving each out in turn misses by at most 0.0132.
- **rear:** Photograph of the rear half of the same bare playfield, Pinside market ad 78701. 28 controls; leaving each out in turn misses by at most 0.0071.
- **drill:** Service manual, PDF page 109, 'Playfield Terminal Strips, Fuses & Misc.', which shows the drilled board and the assemblies from below, rendered at 300 dpi. 79 controls; leaving each out in turn misses by at most 0.0110.
- **wiring:** Service manual, PDF page 107, the general illumination wiring with the circuit letter of each socket, the board seen from below, rendered at 300 dpi. 26 controls; leaving each out in turn misses by at most 0.0054.
- **map:** Service manual, PDF pages 31 and 33, switch and coil locations seen from above; the drawing's own image, which both pages use. 65 controls; leaving each out in turn misses by at most 0.0186.
- **overview:** Service manual, PDF page 79, the assemblies below the playfield seen from below; the drawing's own image. 30 controls; leaving each out in turn misses by at most 0.0106.

These parts rest on one drawing or, for the trough, on its side view alone: `left-ramp-exit`, `right-ramp-enter`, `right-ramp-exit`, `dome-12`, `ramp-coil`, `dancing-switch`, `right-flipper-contact`, `aux-1`, `aux-3`, `flash-25`, `flash-26`, `flash-27`, `flash-28`, `flash-29`, `flash-30`, `flash-31-rear`, `flash-31-front`, `trough-1`, `trough-2`, `trough-3`, `trough-up-kicker`.

## Blockers

- `switch.43-laser-beam-home.sensor`: The place is the pair of microswitches on the cannon's trough. It is read on the location drawing, but outside that page's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `switch.44-laser-beam-enable.sensor`: The place is the microswitch at the turret. It is read on the location drawing, but outside that page's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `switch.45-laser-beam-loaded.sensor`: The place is the tip of the switch's lever in the cannon's trough. It is read on the location drawing, but outside that page's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `switch.83-left-flipper-end-of-stroke.sensor`: The place is the pair of contact points on the flipper assembly below the board, which lies just outside the drill drawing's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `device.q4-laser-beam-eject.effect`: The place is the pivot of the turret. It is read on the location drawing, but outside that page's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `device.q21-laser-beam-motor-relay-board.effect`: The place is the shaft of the motor's cam plate. It is read on the location drawing, but outside that page's controls. Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls.
- `device.aux2-uk-center-up-down-post.effect`: The place is the post's round hole on the drill drawing, which lies outside that page's controls. Resolution path: a photograph of a UK machine's fitted post, or of a board's underside with the pilot holes of its bracket.
- `lamp.54-dr-evil-spotlight-x2.emitter.1`, `lamp.54-dr-evil-spotlight-x2.emitter.2`: The drill drawing shows the reflector here, but it swivels on a bracket with one screw. Resolution path: matching photographs of two unaltered machines.
- `gi.relay.emitter.37`: The location drawing shows the reflector here, but the manual says of it that its location may differ from that of the drawings (PDF 100). Resolution path: matching photographs of two unaltered machines.

## Promotion decision

partial: the observed placements keep spatial_placement in coverage.missing.
