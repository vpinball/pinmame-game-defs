# The Party Zone (Bally 1991) — Pinned PinMAME Source Contract (`46e1a01a`)

Source: `vpinball/pinmame` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/sims/wpc/full/pz.c` (SHA-256 `ebd8693b75dd771cdfceb074fc0303f2e77f4d9be659351a7565c327b7629034`) and `src/wpc/wpc.c`.

## Drivers (`pz.c:591-602`)

- `pz_f4` (root): `"Party Zone, The (F-4 Fliptronic)"`, 1991, Bally, `wpc_mFliptronS`, `pzonef_4.rom` (SHA-1 `d40e7010caa3bc664dc985c748309fe84ae17dac`).
- `pz_f4pfx` (clone of `pz_f4`): `"Party Zone, The (F-4 Pinball FX)"`, 2018, Zen Studios, `wpc_mFliptronS`, `pzonef_4_pfx.rom`.
- `pz_f5` (clone of `pz_f4`): `"Party Zone, The (F-5 LED Ghost Fix)"`, 1991, Bally, `wpc_mFliptronS`, `pzonef_5.rom`.
- `pz_l1` (clone of `pz_f4`): `"Party Zone, The (L-1)"`, 1991, Bally, `wpc_mDMDS`, `u6-l1.rom` (SHA-1 `0c14f5902c6c0b3466fb4265a2e1fc6a1050f8d7`).
- `pz_d1` (clone of `pz_f4`): `"Party Zone, The (D-1 LED Ghost Fix)"`, 1991, Bally, `wpc_mDMDS`, `u6-d1.rom`.
- `pz_l2` (clone of `pz_f4`): `"Party Zone, The (L-2)"`, 1991, Bally, `wpc_mDMDS`, `pz_u6.l2` (SHA-1 `d0f9a2227c67ddc73111a120a6a19dc5ac218baa`).
- `pz_d2` (clone of `pz_f4`): `"Party Zone, The (D-2 LED Ghost Fix)"`, 1991, Bally, `wpc_mDMDS`, `pz_u6.d2`.
- `pz_l3` (clone of `pz_f4`): `"Party Zone, The (L-3)"`, 1991, Bally, `wpc_mDMDS`, `pzonel_3.rom` (SHA-1 `73a31deee6b299e5f5479b43210a822009e116d0`).
- `pz_d3` (clone of `pz_f4`): `"Party Zone, The (D-3 LED Ghost Fix)"`, 1991, Bally, `wpc_mDMDS`, `pzoned_3.rom`.

All nine drivers share the same three sound ROMs (`pz_u18.l1`, `pz_u15.l1`, `pz_u14.l1`) and call `init_pz()`, which assigns `core_gameData = &pzGameData`.

## `pzGameData` (`pz.c:622-641`)

- Generation: `GEN_WPCFLIPTRON` (`0x8`), display: `wpc_dispDMD` (128x32).
- Flippers: `FLIP_SWNO(12,11) | FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)` — `core_updateSw` copies lower-left button 114 into matrix 12 and lower-right button 112 into matrix 11, and synthesizes lower EOS 111/113 from coils 45/47 after `CORE_FLIPSTROKETIME`.
- `invSw`: `{ 0x00, 0x00, 0x00, 0x00, 0x00, 0x07, 0x00, 0x00, 0x00, 0x00, 0x00, 0x05 }` — column 5 mask `0x07` inverts switches `51`, `52`, `53` (Head Optos 1-3); column 11 (`CORE_FLIPPERSWCOL`) mask `0x05` inverts bits 0 and 2 (public `111` and `113`, lower EOS).
- `pz_handleMech` (`pz.c:654-689`, active when `HandleMechanics & 0x01`): integrates `trick` (`0..95`, initial `44`) from Sol 23 (`sHeadOnOff`) and Sol 24 (`sHeadDirection`, 1 = left / increment, 0 = right / decrement) and drives `swHeadOpto1..3` (`51..53`) through an 8-band Gray-like code.
- `wpc.c:1447-1451`: types solenoids `17, 18, 19, 20, 21, 22, 25, 26, 27, 28` as `CORE_MODOUT_BULB_89_20V_DC_WPC`.
