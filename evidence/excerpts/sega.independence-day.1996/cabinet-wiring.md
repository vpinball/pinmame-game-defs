# Independence Day — Cabinet and Coin Door Wiring

Transcribed from `Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf` (Sega *Independence Day* game manual, 151 scanned pages), PDF page 110, printed page 96, "Cabinet/Coin Door Wiring Diagram", with the switches and buttons of the parts list on
PDF page 85, printed page 55, "Cabinet - General Parts". The crop `cabinet-wiring.webp` shows its upper
half.

| Switch | Return | Drive |
| --- | --- | --- |
| Plum Tilt | WHT/GRY CN7-1 (SW RETURN 8) | GRN/VIO CN5-8 (SW DRIVE 7) |
| Start Button | WHT/BLU CN7-3 (SW RETURN 6) | GRN/VIO CN5-8 |
| Slam Tilt | WHT/VIO CN7-2 (SW RETURN 7) | GRN/VIO CN5-8 |
| 5th Coin | WHT/VIO CN7-2 | GRN/BRN CN5-1 (SW DRIVE 1) |
| Left Coin | WHT/BLU CN7-3 | GRN/BRN CN5-1 |
| (U.S. Bill Acceptor) Center Coin | WHT/GRN CN7-5 (SW RETURN 5) | GRN/BRN CN5-1 |
| Right Coin | WHT/YEL CN7-6 (SW RETURN 4) | GRN/BRN CN5-1 |
| 6th Coin | WHT/ORG CN7-7 (SW RETURN 3) | GRN/BRN CN5-1 |
| (European Use) 4th Coin | WHT/RED CN7-8 (SW RETURN 2) | GRN/BRN CN5-1 |

| Dedicated switch | Wire | CN6 pin |
| --- | --- | --- |
| Mem Protect Switch | BLK/RED | 12 |
| BEGIN TEST/ENTER (BLACK) | GRY/BLK | 10 |
| SERVICE CREDITS/RIGHT (GREEN) | GRY/VIO | 9 |
| VOLUME/LEFT (RED) | GRY/BLU | 8 |
| Right flipper | GRY/ORG | 4 |
| Left flipper | GRY/BRN | 2 |

- The dedicated switches of cabinet and coin door return over BLK to CN7 pin 10. The page draws no upper flipper switch and no launch button.
- `TO COIN METER`: J16-7 +5VDC, 22 RED; J7-10 Q24, 78 VIO/GRY.
- Two coin door lamps on `GI 6.3VAC`: GRN and WHT/GRN. The page prints their connector as J15-8 pins 3 and 7, where the board's page has J15 pin 3 WHT/GRN and pin 8 GRN.

## PDF page 85

| Nº | Part Name | SPI Part Nº |
| --- | --- | --- |
| 1 | Large Round Auto Launch Assy. (Yellow) | 500-6121-06 |
| 2 | Flipper Button Assembly Red (Qty. 2) | 500-5026-32 |
| 3 | Flipper Cabinet Switch, Left | 180-5048-01 |
| 4* | Flipper Cabinet Switch, Right | 180-5151-00 |
| 11 | Service Switch Set (RED, GRN, BLK BUTTONS) | 180-5012-03 |
| 12A | Memory Protect Switch | 180-5000-00 |
| 12B | Interlock Switch | 180-5136-00 |
| 14B | Tilt Hanger Wire (Attached to "16A") | 535-5319-00 |
| 14D | Tilt Contact Wire | 535-7563-01 |
| 32 | USA ¢ Coin Switch | 180-5024-00 |
| 32 | JAPAN ¥ Coin Switch | 180-5091-00 |
| 36 | Start Button Switch Assy. (Red) (Flip. Style) | 500-6090-02 |

- `* An asterisk (*) indicates items are not noted in the pictorial.`
