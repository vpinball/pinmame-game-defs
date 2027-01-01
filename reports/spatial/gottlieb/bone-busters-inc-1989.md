# Bone Busters Inc. (Gottlieb 1989) — Spatial Audit

- Machine ID: `gottlieb.bone-busters-inc.1989`
- Promotion decision: `keep_partial`
- Coordinate space: `x = raw_x / 952; y = raw_y / 1974` (`retained VPX table bounds`)
- Located observations: 129
- Validated placements: 0
- Used devices missing spatial placement (1): `switch.tilt`

## Retained Artifacts

| Role | Environment | Relative Path | SHA-256 |
| --- | --- | --- | --- |
| `retained table` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/bone-busters-inc-1989/Bone Busters Inc. (Gottlieb 1989).vpx` | `297a4a6faf2803fdd435986e1a1f637c9ba1e6d91a6c98c903835f38a51bd67f` |
| `table extraction` | `PINMAME_VPX_SOURCES_ROOT` | `gottlieb/bone-busters-inc-1989/extracted` | `a3923dfd1a5d860a07cf894a83e6782b69c8ec50d01de1358c665e2f0e22fcb0` |
| `harness runs` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `bone-busters-inc-1989/harness` | `0b13122e0da4e49cba078a649dd3612d9407ea587b4692816dd20b47b9f4f5fe` |
| `sound ROM scan` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `bone-busters-inc-1989/sound-dip-scan` | `a90c3a8553c3ebf57e8ae6ad27c378e66de03030a45e5bdd6bd7ddb3c01210e6` |
| `video frames` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `bone-busters-inc-1989/video` | `f8913bf4fe1429339ce79b2090ff100b17c8af68d0324ad28fa1dcdf7109d438` |
| `IPDB page and pictures` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `bone-busters-inc-1989/ipdb` | `7866e3d7be798c4f5beacfde7830882293647f3245b6f9d5cfef893eb790679c` |
| `owner pictures` | `PINMAME_REVIEW_ARTIFACTS_ROOT` | `bone-busters-inc-1989/pinside` | `f3beb9b91776ef46e66377ad3e1090005fc1795771296695798d2e111153bdef` |

## Blockers

- Solenoids 4 and 7: no available page names their load. The solenoid test chart prints only the transistors of the board A16 that they drive. The playboard wiring sheet, whose lower part no picture shows, would settle it, or a look at the plug A16P1 of a machine.
- Lamp driver 48: no insert is left for it, but the page that would call it not used is not available.
- Every placement comes from the table's objects. They were looked at on the picture of a bare board in the table and lie on their inserts and openings, but they were not measured against a second picture with controls of its own, so they stay observed.
- Flash lamps: which two of the three large holes at the right rear have the domes of solenoid 1 is open, and the lamp of solenoid 3 at the left shooter has no place.
- General illumination: the bulbs were not counted. Two lights of the table stand beside the holes of the board.
- The contacts 4, 5, 25 and 44 are mounted above the board at ramps and a gate; the board has no opening below them that could check the table.
- The tilt contact on the playboard has no known place, and the second contact of bank scoring has none either.
