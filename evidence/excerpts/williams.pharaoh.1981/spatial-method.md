# Pharaoh (Williams, 1981) — Spatial Method and Retained Table

- Retained table: `Pharaoh (Williams 1981) w VR Room v2.0.3.vpx` (Uncle Paulie v2.0.3, September 2022, originally by 32assassin), SHA-256 `a1b6622a73d9d5164c1a3c7f1891e7e198d78c468d75a34a354a7057233d8737`, 94449664 bytes.
- Extraction: `vpxtool git:v0.33.3` into `extracted-vpxtool`, 2099 files, 126482772 bytes, canonical manifest SHA-256 `7f39b6ab5f11063bd344a7ec5d5aed7a011f10b54478e4016231e0060b47851c`.
- Embedded `script.vbs` SHA-256 `a90ef335d6c998c887b7fa5ad92bca0cad0a5d3bffdfe472e2907e3058d39c7b` matches the pinned `vpx-standalone-scripts` `.original` script (LF-normalized).
- Table bounds (`gamedata.json`): left `0.0`, top `0.0`, right `952.0`, bottom `1974.0` (952 x 1974 VPX units).
- Placed devices (all `observed`, no drawing callout check yet):
  - 30 playfield switches (`13-36`, `38-41`, `43-44`): direct trigger/kicker centers, drop-target primitive positions (`sw17p-19p`, `sw21p-23p`, `sw25p-27p`, `sw29p-31p`), standup HitTarget positions (`sw28`, `sw32`), and active slingshot edge midpoints (`sw20`, `LeftSlingShot`, `RightSlingShot`).
  - 15 playfield solenoids (`1, 2, 6, 7, 9-14, 17-19, 21, 22`): projected onto their localized playfield effect objects (`Drain`, `BallRelease`, `Kicker33`, `Kicker34`, `Kicker35`, `sw20`, `LeftSlingShot`, `RightSlingShot`) or 3-bank target centroids (`9-12`); relays `7`, `21`, and `22` are projected onto the single localized actuator each switches (`8L30` at `Kicker43`, `8L28` at `MagnetL`, `8L29` at `MagnetR`).
- Unplaced devices (53):
  - `switch-42` (Playfield Tilt): no playfield object in table.
  - `solenoid-4`, `solenoid-5` (Upper and Lower Playfield G.I. Relays): switch distributed multi-bulb 6.3 VAC G.I. strings rather than a single localized actuator, and have no relay object in the retained table.
  - 50 playfield matrix lamps (`8-35`, `43-64`): no matrix light in the retained VR Room v2.0.3 table models a bulb mesh (`show_bulb_mesh` is false on all 392 lights), lamps `44` and `45` are unbound in VR Room v2.0.3, and the retained manual/booklet has no lamp-location drawing.
- Not-applicable devices: service switches (`-7..-3`), cabinet switches (`1-10`), unused switches (`11-12, 37, 45-64`), flipper-column virtual inputs (`81-88`), DIP switches (`1-2, 9-24`), backbox lamps (`1-7, 36-42`), unused auxiliary lamps (`65-96`), backbox/cabinet solenoids (`3, 15, 16`), unused solenoids (`8, 20, 23-24, 51-60`), game-on relay (`25`), synthetic flipper states (`45-48`), and backbox segment displays.
