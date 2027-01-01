# The X Files — Cabinet and Coin Door Wiring

Transcribed from `Sega_1997_The_X_Files_Manual.pdf` (Sega *The X-Files* game manual, 148 scanned pages), PDF page 110, printed page 96, "Cabinet/Coin Door Wiring Diagram". The crop `cabinet-wiring.webp` shows its upper
half.

| Switch | Return | Drive |
| --- | --- | --- |
| Plumb Bob Tilt | WHT/GRY CN7-1 (SW RETURN 8) | GRN/VIO CN5-8 (SW DRIVE 7) |
| Start Button | WHT/BLU CN7-3 (SW RETURN 6) | GRN/VIO CN5-8 |
| Launch Button | WHT/GRN CN7-5 (SW RETURN 5) | GRN/VIO CN5-8 |
| Slam Tilt | WHT/VIO CN7-2 (SW RETURN 7) | GRN/VIO CN5-8 |
| 5th Coin Slot Future Use | WHT/VIO CN7-2 | GRN/BRN CN5-1 (SW DRIVE 1) |
| Left Coin Slot | WHT/BLU CN7-3 | GRN/BRN CN5-1 |
| U.S. Bill Acceptor Center Coin Slot | WHT/GRN CN7-5 | GRN/BRN CN5-1 |
| Right Coin Slot | WHT/YEL CN7-6 (SW RETURN 4) | GRN/BRN CN5-1 |
| 6th Coin Slot Future Use | WHT/ORG CN7-7 (SW RETURN 3) | GRN/BRN CN5-1 |
| 4th Coin Slot European Use | WHT/RED CN7-8 (SW RETURN 2) | GRN/BRN CN5-1 |

| Dedicated switch | Wire | CN6 pin |
| --- | --- | --- |
| Memory Protect Switch | BLK/RED | 12 |
| BEGIN TEST / ENTER: BLACK BUTTON | GRY/BLK | 10 |
| SERVICE CREDITS / RT.: GREEN BUTTON | GRY/VIO | 9 |
| VOLUME / LEFT: RED BUTTON | GRY/BLU | 8 |
| Right flipper button | GRY/ORG | 4 |
| Left flipper button | GRY/BRN | 2 |

- The dedicated switches of cabinet and coin door return over BLK to CN7 pin 10.
- Coin meter: J16-7 +5VDC, 22 RED; J7-10 Q24, 78 VIO/GRY.
- Launch button, `LAMP 65 ROW 9, COL 1`: RED/WHT at J12 pin 2, YEL/BRN at J13 pin 9.
- Two coin door lamps on the G.I. 6.3V AC: J15 pin 3 WHT/GRN and pin 8 GRN.
- Coil power interlock switch: `20v DC COILS` RED/WHT 16 VAC to J17 pin 7, `50v DC COILS` BLK/YEL 48 VAC to J11 pin 3, both normally open.
