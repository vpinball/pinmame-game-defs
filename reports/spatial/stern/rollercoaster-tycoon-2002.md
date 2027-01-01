# RollerCoaster Tycoon (Stern, 2002) spatial audit

- Rollercoaster Tycoon (Stern 2002).vpx: table `8926b171d431e00f5c00270039f693c26c290ccfa986ba1e9fab02c1e2b6da54`, script `e80d1c1b4dc1a87db73c4b7ca521ecb8bba2dd565cc49ce668eb8901d8e91962`, 1048-file extraction manifest `7b165d528069e504be093ec8a2b2b94209df2519eafcffa4b73a780debcf1330`.
- Rollercoaster Tycoon (Stern 2002) VPW v1.0.vpx: table `db50466deabccae265b5d8eec1fd48ffbc42d44d74f7e625a0cf27ea5cb8809e`, script `68c08c19eb6f14f255207c28d0a60d05c8efd40d580889264ec517cc1e4a3d1d`, 3180-file extraction manifest `df91693141f7801b06ced98f44777bc06e86d079968d9277ca823c061f10a5a1`.
- Manual `2fcf62dff01fccc9eb167afa63dd8dcbd4a7c8354802c6b1e6c5084148a9291e`.

Both tables have the bounds `left=0 top=0 right=952 bottom=2115`. Table coordinates are x/952 and y/2115, rounded to at most six places.

163 devices have 191 placements; 54 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part agrees with its check within 0.025 of the playfield and lies inside the controls of its page. The register is `tools/seeds/stern/rollercoaster-tycoon-2002-register.json`, the tool `tools/rollercoaster_tycoon_register.py`.

- **board:** The playfield picture of JPSalas's table, a scan of the bare production board that fills the table's frame and shows every hole, slot and insert.
- **drill:** Service manual, PDF page 125, 'Playfield Terminal Strips, Fuses & Misc.', which shows the drilled board, the switches and the assemblies from below, rendered at 300 dpi. 143 controls; leaving each out in turn misses by at most 0.0044.
- **underside:** Photograph of the underside of an unused bare playfield, Pinside market ad 213025. 85 controls; leaving each out in turn misses by at most 0.0054.
- **wiring:** Service manual, PDF page 123, the general illumination wiring with the circuit letter of each socket, the board seen from below, rendered at 300 dpi. 76 controls; leaving each out in turn misses by at most 0.0043.
- **map:** Service manual, PDF pages 31 and 33, switch, coil and flash locations seen from above; the drawing's own image, which both pages use. 49 controls; leaving each out in turn misses by at most 0.0047.
- **below:** Service manual, PDF page 84, the parts below the playfield seen from below; the drawing's own image. 31 controls; leaving each out in turn misses by at most 0.0030.

These parts rest on one drawing alone: `ghost-latch-switch`, `ghost-latch-coil`, `wheel-opto`, `left-eos`, `right-eos`, `aux-1`, `aux-2`, `aux-3`, `dummy-coil`, `flash-27`.

## Photographs

The ten back-panel lamps and the small display stand above the board. Each is located on photographs of one machine and again on photographs of a second one (`tools/seeds/stern/rollercoaster-tycoon-2002-cameras.json`). Every photograph is solved again with every lens that its own controls allow. mixed takes every mixture of the two readers' reads and decides; worst moves all reads at once in the worst directions and is only stated.

The bulbs in the three G.I. reflectors are turnable parts: `tools/seeds/stern/rollercoaster-tycoon-2002-aimed-lamps.json` keeps what photographs of several machines show of them.

## Promotion decision

author_ready: every used or optional playfield device and the playfield display have a validated placement, and every other device has a controlled not-applicable record.
