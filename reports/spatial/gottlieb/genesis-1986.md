# Genesis (Gottlieb 1986) — Spatial Audit

- Machine ID: `gottlieb.genesis.1986`
- Promotion decision: `remain_partial`
- Coordinate space: `x_norm = x / 952.0; y_norm = y / 1974.0 (rounded to 6 decimal places)` (`vpx-sources/gottlieb/genesis-1986/extracted-vpxtool/gamedata.json`)
- Located observations: 65
- Validated placements: 0
- Used devices missing spatial placement (20): `switch.trough-ball-2`, `switch.flipper-lane-change`, `lamp.arms-a`, `lamp.arms-r`, `lamp.arms-m`, `lamp.arms-s`, `lamp.brain-b`, `lamp.brain-r`, `lamp.brain-a`, `lamp.brain-i`, `lamp.brain-n`, `lamp.body-b`, `lamp.body-o`, `lamp.body-d`, `lamp.body-y`, `lamp.legs-l`, `lamp.legs-e`, `lamp.legs-g`, `lamp.legs-s`, `gi.playboard-illumination`

## Retained Artifacts

| Role | Environment | Relative Path | SHA-256 |
| --- | --- | --- | --- |
| `retained_vpx_table` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/genesis-1986/source/Genesis (Gottlieb 1986) 1.0.vpx` | `100bd3b4f600b0bf905310fd499a94d751defdb361b245e09c483fb3d6f686fb` |
| `vpxtool_extraction` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/genesis-1986/extracted-vpxtool` | `2a25a32413a9cd5178f65e6b7aeec0dee9873204d48d08d3d656ec706b9b5e15` |
| `ipdb_wayback_capture` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `genesis-1986/ipdb-996.html` | `d6618618711b0243e4a4924e2126be0b5fb844750f3e6aeab78bcab35ce846a1` |
| `vpm_platform_library` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `vpm-script-libs/sys80.vbs` | `5e14a206222039389c220aac40bf410e35fd7c730786bb6686d1b8ab6494de8c` |

## Blockers

- No factory instruction manual or playboard location drawing for Genesis (#705) is retained (Gottlieb manuals are absent from open archives and Cloudflare-gated on pintech.app and pinside.com), so no drawing callout check can validate table placements.
- Trough switch 74 and flipper lane-change switch 75 have no dedicated VPX objects (the table uses cvpmBallStack and sets Switch(75) in SolLFlipper/SolRFlipper), so both omit spatial placements.
- GI 0 (playboard illumination via Tilt Relay T) has no factory socket list and the VPX GI objects are render helpers, so GI 0 omits spatial placements.
- The 17 body-part letter lamps (L28-L44: A-R-M-S, B-R-A-I-N, B-O-D-Y, L-E-G-S) are bound in the retained VPX table only to upright Flasher decal sprites at y=414.09, which are not sockets (excluded per docs/SPATIAL.md); all 17 omit spatial placements until the factory manual locates them.
- No insert light or Regenerator lamp in the retained VPX table models a bulb mesh; insert lamps are projected onto insert centers (l20a-l23a render doubles collapsed; l25F/l25F2-l27f/l27F2 glow helpers excluded), mid-playfield Regenerator lamps L15/L17 and L16/L18 are co-located light pairs at y~0.515, and ramp flashers on Solenoids 4 and 7 are taken from script-bound lights fl2/fl3 and fr2/fr3, all remaining observed.
- Coil placements (Solenoids 1, 2, 5, 6, 9 and Lamp 14 Ball Release) are effect anchors on their mechanism objects rather than measured coil centers.
- Solenoid 3, complement lamp drivers 48-50, and 32 unmapped switch matrix addresses remain unknown pending the factory manual.
