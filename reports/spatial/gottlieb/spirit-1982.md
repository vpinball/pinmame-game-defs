# Spirit (Gottlieb 1982) — Spatial Audit

- Machine ID: `gottlieb.spirit.1982`
- Promotion decision: `remain_partial`
- Coordinate space: `x_norm = x / 1116; y_norm = y / 2186 (rounded to 6 decimal places)` (`vpx-sources/gottlieb/spirit-1982/Spirit (Gottlieb 1982)_DOZER_1.4/gamedata.json`)
- Located observations: 83
- Validated placements: 0
- Used devices missing spatial placement (3): `switch.trough-full`, `switch.lane-change`, `display.bonus`

## Retained Artifacts

| Role | Environment | Relative Path | SHA-256 |
| --- | --- | --- | --- |
| `retained_vpx_table` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/spirit-1982/Spirit (Gottlieb 1982)_DOZER_1.4.vpx` | `7ad2fa17f9f94ee78c136b228411ffc6d38ae2626faeadc738f6785896fe41e0` |
| `vpxtool_extraction` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/spirit-1982/Spirit (Gottlieb 1982)_DOZER_1.4` | `a2cdfc5f973b0b78c83122491dfb70ab9480f4d2fb4487749c92ea6db4e35c9b` |
| `ipdb_machine_page` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb/machine-2292.html` | `bec125d761b1f5c6239b1ac4713491336a1e9804d95d152e0507f88d3f3ca00c` |
| `ipdb_instruction_cards` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-instruction-cards/Gottlieb_Spirit_instruction_cards.zip` | `10e63e3ade5ba10edc3f36f698426b0bef81430425884c0b59f432444ac2b019` |
| `main_playfield_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-1.jpg` | `5a405a23e65b7e10fce6eacf7fbd9f7f217e4117d560eb9c548f2210f2440d11` |
| `underside_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-2.jpg` | `f2eb850ec5ee5c699d41c702c4deeddf737bbe36566863a46fe86e567d3d4070` |
| `lit_playfield_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-24.jpg` | `46cd3e43d825ad7624c132e4d484af17db55075e4bac9678731ff22a357c9e08` |
| `backbox_front_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-30.jpg` | `94efee62c7c7ce18f02717effcaf17f2b98959f8686851208cc1c637627fabe6` |
| `backbox_rear_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-31.jpg` | `d320fc9b0f0c3fe3d9fc306d36fca4c3bc299a983599501b87a623963153e5bd` |
| `cabinet_button_photo` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/image-32.jpg` | `8420d61921eb32f827cdf1c1377a21bec92aee63a12f69eadeafaa06db204362` |
| `flyer` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/ipdb-photos/2292f2.jpg` | `9eceee2c7b3c51dfb32414437a1374f369aaeaeb90919b8f088bedcb3c94c695` |
| `prom_article` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/flipprojets/PromSpirit_EN.html` | `5ff50d38603e409ab2ba369ae109abf2ca362ab7e8b12f4c970cca5e1aaf5725` |
| `manual_quote_spot_targets` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/flipprojets/flipprojets-PromSpirit_2-canvas.png` | `fcf7d1f983b9a4fab8d648ea52d0be7208914f00347a2bf31f420871a91347f4` |
| `manual_quote_ball_targets` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/flipprojets/flipprojets-PromSpirit_4-canvas.png` | `e01e94bdb0242140463e831a3a62ba4fa476de7a9e15e12f53c28482f69b6a9e` |
| `vpm_platform_library` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `vpm-script-libs/sys80.vbs` | `5e14a206222039389c220aac40bf410e35fd7c730786bb6686d1b8ab6494de8c` |
| `lightbox_schematic` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/sources-2027-01-02/lightbox-schematic-e-21903.png` | `5b3f7284c70d255df25e4963447bfcb4d17a555fb719826591a8b214d9fa5e23` |
| `switch_chart` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/sources-2027-01-02/pinitech-switch-chart.html` | `9b38f2d382742d1190518cf4a5b1bd1901cbd273804479bb6656dc1089a37ec7` |
| `magazine_page` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/sources-2027-01-02/electronic-games-1982-12-page-124.pdf` | `faa323d6baa7ee57f2f1fb185e8ceb5df4ea8762641d0004d2bf107b530819d8` |
| `rom_trace_script` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/rom-trace-2027-01-02/trace_spirit_roms.py` | `ae95ed3639c613b8d6736eb8030ad46de120fc8cf6f4eeb31aab2ba5a96689d8` |
| `rom_trace_output` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `spirit-1982/rom-trace-2027-01-02/trace-output.json` | `fc79749c1060813132b09e9056a211dc953a11bd508fc549a627e1a0e84c802a` |

## Blockers

- Of the factory manual for Spirit (model 673) only the lightbox schematic is public, so no placement can be checked against a location drawing. IPDB lists the manual but does not serve it.
- All playfield positions come from one table. A stripped-playfield photograph agrees with 50 main-playfield objects to within 0.022 in leave-one-out checks; the same person read the photograph and compared it, so this does not raise any placement to validated. The table's author may have used similar photographs.
- The upper playfield is missing from that photograph. Switches 05, 06, 15, 16, 25 and 26, lamps 16 and 17, the upper lamp 44 insert and solenoid 5 rest on the table alone.
- No light in the table has a bulb mesh. Every lamp position is the centre of an insert light, and lamp 25 is the centre of the bumper body.
- Coil positions are those of the parts they move: the middle target of each drop bank, each kick-out hole, the outhole, the ball release point and the centre of the movable ramp.
- Switch 43 has one placement for each of the five slingshots the table binds to it, at the midpoint of the kicking edge. The switch chart also counts five contacts; where on each rubber a contact sits is not known.
- Switch 44 (trough) and switch 64 (on the right flipper) have no object in the table, and no drawing gives their place.
- The bonus display sits in the middle of the main playfield. The table's six digits centre on x 0.461128, y 0.585379 and the photographed window on x 0.455, y 0.588, but a located display needs a manual source, so the definition gives it no position.
- General illumination has no placement: the table's G.I. lights are render helpers and no socket list exists. PinMAME's G.I. output is a relay model.
- Solenoids 3, 4 and 7 and lamps 2, 6, 7, 8, 47, 48 and 51 have no proven load, so they carry no position. None of these lamps is in the lightbox.
