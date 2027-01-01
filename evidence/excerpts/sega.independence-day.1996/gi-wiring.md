# Independence Day — General Illumination Circuit

Transcribed from `Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf` (Sega *Independence Day* game manual, 151 scanned pages), PDF page 102 (printed page 88), the lower left corner of the "Backbox I/O Power Driver Board Detailed Wiring
Diagram". The crop `gi-wiring.webp` shows it.

- I/O Power Driver Board 520-5137-01. Relay drive: transistor Q200, diode D229 1N4004, `20 VDC`.
- `G.I. FROM X'FORMER`: J14 pins 1 to 3 YEL, pins 4 to 6 YEL/WHT. The relay switches the YEL leg, the fuses follow it. `Above 3 fuses 5A S/B 6.3V AC`.
- J15, `TO PLFD G.I.`:

| Fuse | Supply | Return |
| --- | --- | --- |
| F24 `N/U` | pin 1 WHT/BRN | pin 6 BRN |
| F25 | pin 2 WHT/YEL | pin 7 YEL |
| F26 | pin 3 WHT/GRN | pin 8 GRN |
| F27 | pin 4 WHT/VIO | pin 9 VIO |

- Pin 5 is the key.
- The page gives no bulb counts and no places for the circuits.
