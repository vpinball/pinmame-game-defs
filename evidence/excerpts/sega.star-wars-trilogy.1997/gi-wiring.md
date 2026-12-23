# Star Wars Trilogy — General Illumination supply

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054) from 300 dpi renders. The manual has no G.I. location drawing,
no G.I. string diagram and no bulb count per circuit. The crop `gi-wiring.webp` renders the G.I. relay corner of PDF page 91.

## Relay and connector (PDF page 91, printed page 88)

- "Q200 RELAY DRIVER" grounds the GI RELAY coil (pins 7 and 8), fed from 20 VDC with a 1N4004 diode D229 across it.
- "G.I. FROM XFRMER": J14 pins 1-3 YEL and pins 4-6 YEL/WHT. The two relay contact sets switch the YEL side.
- "TO PLFD G.I.": J15, below.
- "Above 4 fuses: 5A Slo-Blo's".

| J15 pin | Wire | Fuse |
| --- | --- | --- |
| 9 | VIO | |
| 8 | GRN | |
| 7 | YEL | |
| 6 | BRN | |
| 5 | KEY | |
| 4 | WHT/VIO | F27 |
| 3 | WHT/GRN | F26 |
| 2 | WHT/YEL | F25 |
| 1 | WHT/BRN | F24 |

## Fuse chart rows (PDF page 3, printed DR. 1, "QUICK REFERENCE FUSE CHART")

| Fuse | Rating | Supply | Load as printed |
| --- | --- | --- | --- |
| F1 | 3/4A 250v S.B. | 90v DC | High Voltage Display |
| F6 | 7A 250v S.B. | 50v DC | Primary High Power Coils/Flippers |
| F7 | 5A 250v S.B. | 20v DC | Low Power Coils |
| F8 | 5A 250v S.B. | 12v DC | Logic Power |
| F9 | 5A 250v S.B. | 12v DC | Logic Power |
| F20 | 3A 250v S.B. | 50v DC | Magnet |
| F21 | 3A 250v S.B. | 50v DC | Coils |
| F22 | 8A 250v S.B. | 18v DC | Controlled Lamps |
| F23 | 4A 250v S.B. | 5v DC | Logic |
| F24 | 5A 250v S.B. | 6.3v AC | G.I. Lamp (Upper Left Playfield) |
| F25 | 5A 250v S.B. | 6.3v AC | G.I. Lamp (Lower Left Playfield) |
| F26 | 5A 250v S.B. | 6.3v AC | G.I. Lamp (Lwr. Rt. P/F & Coin Door) |
| F27 | 5A 250v S.B. | 6.3v AC | G.I. Lamp (Upper Right Playfield) |
| F28 | 3A 250v S.B. | 24v AC | Not Used / Spare |
| Under playfield | 3A 250v S.B. | 50v DC | Rt. Flipper (BLU/YEL to RED/YEL) |
| Under playfield | 3A 250v S.B. | 50v DC | Lt. Flipper (GRY/YEL to RED/YEL) |
| Under playfield | 3A 250v S.B. | 50v DC | Magna-Diverter (BRN/VIO to VIO/YEL) |

## Bulb totals

The Section 4 bulb parts pages total 64 #555 bulbs and 36 #44 bulbs. They do not separate G.I. bulbs from controlled lamps.
