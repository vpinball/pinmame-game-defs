# Pharaoh — Cabinet Wiring and Power Wiring (`16P-504-101`)

## Cabinet Wiring Diagram (PDF pages 35-36 / printed 23)
- Matrix switches (all drawn normally open with diodes):
  - `7SW1` PLUMB BOB TILT (`7D1`), `7SW2` BALL ROLL TILT (`7D2`), `7SW3` CREDIT BUTTON (`7D3`), `7SW4` RIGHT COIN CHUTE (`7D4`), `7SW5` CENTER COIN CHUTE (`7D5`), `7SW6` LEFT COIN CHUTE (`7D6`), `7SW7` SLAM TILT (`7D7`), `7SW8` HIGH SCORE RESET (`7D8`) — Column 1 (`GRN-BRN` `7P1-19`).
  - `7SW9` LEFT MAGNET BUTTON (`7D9`), `7SW10` RIGHT MAGNET BUTTON (`7D10`) — Column 2 (`GRN-RED` `7P1-20`), Rows 1-2 (`WHT-BRN` `7P1-21`, `WHT-RED` `7P1-22`).
- Flipper buttons (dual-contact, not in switch matrix):
  - `7SW72` RIGHT FLIPPER (`ORN-VIO` `7P1-7` common to `BLU-VIO` `7P1-8` lower right and `BLK-YEL` `7P1-31` upper right).
  - `7SW73` LEFT FLIPPER (`ORN-GRY` `7P1-9` common to `BLU-GRY` `7P1-10` lower left and `BLK-BLU` `7P1-30` upper left).
- Service switches:
  - `7SW75` ADVANCE (`GRN` `7P1-5` -> `1J4-3`, `7P2-14`).
  - `7SW74` AUTO-UP / MANUAL-DOWN (`BLU` `7P1-6` -> `1J4-4`, `7P2-15`).
  - `7SW76` MEMORY PROTECT INTERLOCK (`BLK-RED` `7P1-34` -> `1J4-1`, `WHT` `7P1-4` -> `7P2-13`; no PinMAME input).
- Cabinet coils:
  - `7L15` BELL (`7D15`, series contact shunted by `7C1 0.1UF`, `BRN-VIO` `7P1-17`).
  - `7L16` COIN LOCKOUT (`7D10`, `BRN-GRY` `7P1-18`, `7P2-4`).
  - Note: `2P9-4` (`BRN-BLU`) also runs to `7P1-3` printed `NC` on the cabinet side (Solenoid 14 is on the playfield at `8P3-14`).
- Cabinet G.I.: 3 bulbs drawn across `7P2-1,2` (from `7P1-1,2`, `YEL`/`WHT-YEL` on `3P8`).

## Power Wiring Diagram (PDF page 20 / printed 15)
- Fuses: `F1` 0.25A SB (+100/-100 VDC), `F2` 2.5A SB (Solenoid B+ +38V), `F3` 8A SB (+18 VDC), `F4` 20A (Flipper B+ and magnets; Foreword prints `20A SB`), `F5` 7A SB (+5/+12/-12 VDC), `F6` 7A SB (logic) and `F6` 20A (6.3 VAC G.I. on `3P9-2`).
- `K1 SPECIAL RELAY` coil pins `1, 2, 3` are all printed `N.C.`; its switch contact is drawn closed.
- `3P8` 6.3 VAC G.I. distribution: `WHT-VIO`/`VIO` and `WHT-YEL`/`YEL` to `8J8/8P8` (playfield) and `7P1-1,2` (cabinet); `WHT-BRN`/`BRN` and `WHT-GRN`/`GRN` to `9P1-1..4` (insert board).
