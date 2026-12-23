# Austin Powers — Cabinet Wiring, Country DIP SW300, and UK Auxiliary Solenoid Expander

Transcribed from `Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf`:
- PDF page 52 (printed page 38, "Standard Pricing Select Table - (Continued)", CPU DIP Switch SW300)
- PDF page 112 (printed page 98, "Cabinet / Coin Door Wiring Diagram")
- PDF page 131-132 (printed pages 114-115, I/O Power Driver Board Schematic Sheet 4 of 5: U206 & J3)
- PDF page 149 (printed page 132, "Solenoid Expander PC Board Schematic (UK Only)", SPI `520-5192-00`)

## Cabinet / Coin Door Wiring (PDF page 112)

- Memory Protect Switch: `CPU BD. CN6-12` (`BLK-RED`) to `BLK` (Ground), N.C. when coin door closed (opens when door opened to allow adjustments).
- Portals Service Buttons (Dedicated Switches on `CN6`):
  - `CN6-8` (`GRY-BLU`): Volume / Left Red Button (public `-2`)
  - `CN6-9` (`GRY-VIO`): Service Credits / Rt. Green Button (public `-1`)
  - `CN6-10` (`GRY-BLK`): Begin Test / Enter Black Button (public `0`)
- Coil Power Interlock Switch: dual-pole N.O. switch interrupting 16v AC (`RED-WHT`, `J17`) for 20v DC coils and 48v AC (`BLK-YEL`, `J11`) for 50v DC coils when coin door opens.
- Optional Coin Meter: `J16-7` (+5v DC, `RED`) and `J7-10` (`Q24`, `VIO-GRY`).
- UK ONLY Extra Cabinet Buttons: "2 Extra Cabinet Buttons for the Post Save Feature are used. The Left Button operates the Left Outlane Ball Deflector. The Right Button operates the Right Outlane Ball Deflector. Both buttons pushed together operate the Center Up/Down Post. Both buttons are located under the Flipper Buttons." Wired N.O. on `CN5-1` (`GRN-BRN`) to `CN7-9` (`WHT-BRN`, Sw. 1) and `CN7-1` (`WHT-GRY`, Sw. 8).

## Country DIP Switch SW300 (PDF page 52)

CPU/Sound Board `SW300` is an 8-position DIP bank; positions 1-5 select the country/pricing table (all OFF = USA; UK 1-6 = pos 2, 3, 4 ON; positions 6-8 are not used by the country table).

## UK Solenoid Expander Board 520-5192-00 & U206/J3 Bit Mapping (PDF pages 131, 132, 149)

On I/O Power Driver Board `520-5137-01` (`U206`, `74HCT273`, PDF pp. 131-132):
- `D0` -> `1Q` (pin 2) -> `Q200` -> `RLYDRV` (GI Relay)
- `D3` (bit 3, `0x08`) -> `4Q` (pin 9) = `BSTB` -> `J3-P9` (`BRN-WHT`) -> PinMAME public solenoid **33** (`(data & 0x38) >> 3`, bit 0, high = coil on)
- `D4` (bit 4, `0x10`) -> `5Q` (pin 12) = `CSTB` -> `J3-P10` (`GRN-WHT`) -> PinMAME public solenoid **34** (`(data & 0x38) >> 3`, bit 1, high = coil on)
- `D5` (bit 5, `0x20`) -> `6Q` (pin 15) = `DSTB` -> `J3-P11` (`BLU-WHT`) -> PinMAME public solenoid **35** (`(data & 0x38) >> 3`, bit 2, high = coil on)

On the Solenoid Expander PC Board `520-5192-00` schematic (PDF p. 149, cropped in `cabinet-wiring.webp`), `CN1` pins are ordered 1 (top) to 4 (bottom):
- `CN1-1` (`BRN-WHT to J3-P9`) -> `D1` -> `R1` -> `Q1` (`TIP122`) -> `CN2-5` (`WHT`, **Left Up/Down Post, Aux. 1**)
- `CN1-2` (`GRN-WHT to J3-P10`) -> `D2` -> `R2` -> `Q2` (`TIP122`) -> `CN2-4` (`RED`, **Center Up/Down Post, Aux. 2**)
- `CN1-3` (`KEY`)
- `CN1-4` (`BLU-WHT to J3-P11`) -> `D3` -> `R3` -> `Q3` (`TIP122`) -> `CN2-3` (`ORG`, **Right Up/Down Post, Aux. 3**)

Note the internal manual contradiction: PDF p. 34 (Coils Detailed Chart Table) and PDF p. 35 (Backbox I/O Power Driver Board Detailed Wiring Diagram) map `J3-P11` (`BLU-WHT` -> `CN1-4`) to `Q1` / `AUX 1` (Left) and `J3-P9` (`BRN-WHT` -> `CN1-1`) to `Q3` / `AUX 3` (Right), swapping Left and Right relative to the p. 149 schematic. On non-UK games without `520-5192-00`, `BSTB`/`CSTB`/`DSTB` idle high, so PinMAME public solenoids `33-35` read active (`1`) continuously.
