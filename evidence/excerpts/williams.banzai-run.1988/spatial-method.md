# Banzai Run (Williams, 1988) - spatial method

Sources:

- Retained table `Banzai Run (Williams 1988).vpx` by arconovum, SHA-256 `38812fc9b06d46aa57583733631156a82a27400370ebf1f338fc9c16dc88c1b1`, 112873472 bytes.
- Its `vpxtool git:v0.33.3` extraction `extracted-vpxtool`: 1436 files, 125449993 bytes, manifest SHA-256 `7d4dd6d394cb029200164cff7e3040a66e49de564edf05c61b6917b168269deb`. `gamedata.json` gives table bounds left 0, top 0, right 1024, bottom 2260.
- The table's pictures of the two bare playfields. The table draws the lower one edge to edge over its playfield.
- The photographs of `photographs.md` and the drawings of `location-lists.md`.

The machine has two playfields. The upper one stands upright at the rear edge of the lower one and is as wide. The repository has one
coordinate space, so a part of the upper board keeps its fraction of the width as `x` and gets `y` 0. How far down that board it
is, as a fraction of the board's height from its top edge, stands in the device's note and in the spatial report.

Three ways of measuring:

1. **Flat parts of the lower board** come from the photo register `banzai-run-1988-photo-register.json`: every part is measured on one page and
   checked on others.
2. **Flat parts of the upper board** come from a register of their own, `banzai-run-1988-upper-photo-register.json`. Its frame is the
   picture of the bare upper board. `banzai-run-1988-upright.json` checks, on photographs of two machines that show both boards, that the upper
   board is as wide as the lower one and stands over it without an offset.
3. **Parts above the lower board** (spinners, the ramp's switches, gate and flashers, three targets behind plastics) come from
   cameras fitted to photographs, `banzai-run-1988-cameras.json`.

No coordinate is taken from a table object. Table objects are used as further checks.
