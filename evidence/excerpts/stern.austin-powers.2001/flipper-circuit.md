# Austin Powers — 2-Flipper Circuit Wiring Diagram

Transcribed from `Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf`, PDF page 110 (printed page 96,
"2-Flipper Circuit Wiring Diagram"). Accompanied by `flipper-circuit.webp` (born-digital 139 dpi grayscale crop).

## Dedicated Switch Inputs (CPU/Sound Board CN6)

- `CN6-2` (`GRY-BRN`): Left Flipper Cabinet Switch — **N.O. (Normally Open)** to `BLK` (Ground).
- `CN6-3` (`GRY-RED`): Left EOS Switch — **N.C. (Normally Closed)** to `BLK` (Ground).
- `CN6-4` (`GRY-ORG`): Right Flipper Cabinet Switch — **N.O. (Normally Open)** to `BLK` (Ground).
- `CN6-5` / `CN6-6` (`GRY-YEL`): Right EOS Switch — **N.C. (Normally Closed)** to `BLK` (Ground). (Note: Switch Matrix Grid on PDF p. 30 prints `CN6-P5`, whereas this diagram's CN6 header skips pin 5 as key and lands `GRY-YEL` on pin 6.)
- `CN6-7` (`GRY-GRN`): Upper Flipper Cabinet Switch — **NOT USED**.

## Flipper Coils (I/O Power Driver Board J9 / J10)

- Left Flipper Coil: `23-900 GRN` (`090-5020-30T`), 50v DC `RED-YEL` via 3A Slo-Blo fuse (under playfield) -> `GRY-YEL`, driven by `Q15` (`STP20N10L`) via `J9-8` (`ORG-GRY`).
- Right Flipper Coil: `23-1100 ORG` (`090-5030-00T`), 50v DC `RED-YEL` via 3A Slo-Blo fuse (under playfield) -> `BLU-YEL`, driven by `Q16` (`STP20N10L`) via `J9-9` (`ORG-VIO`).
- Technical Overview: single 50v DC supply for kick & hold; 40 ms kick pulse followed by 1 ms every 12 ms hold cycle; EOS is normally closed and opens ~1/16" when energized so the CPU detects a forced-back bat and reapplies a 40 ms pulse.
