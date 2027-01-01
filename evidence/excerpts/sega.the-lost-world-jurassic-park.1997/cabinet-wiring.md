# The Lost World: Jurassic Park — Cabinet and Coin Door Wiring

Transcribed from `Sega_Jurassic_Park_The_Lost_World_manual.pdf` (Sega *The Lost World: Jurassic Park* game manual, 146 scanned pages), PDF page 111, printed page 96, "Cabinet/Coin Door Wiring Diagram", with the parts of PDF page 71, printed page 56, "Cabinet -
General Parts". The crop `cabinet-wiring.webp` shows its upper half.

| Switch | Return | Drive |
| --- | --- | --- |
| PLUMB BOB TILT | WHT/GRY CN7-1 (SW RETURN 8) | GRN/VIO CN5-8 (SW DRIVE 7) |
| START BUTTON | WHT/BLU CN7-3 (SW RETURN 6) | GRN/VIO CN5-8 |
| LAUNCH BUTTON | WHT/GRN CN7-5 (SW RETURN 5) | GRN/VIO CN5-8 |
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
| BEGIN TEST / ENTER BLACK BUTTON | GRY/BLK | 10 |
| SERVICE CREDITS / RT. GREEN BUTTON | GRY/VIO | 9 |
| VOLUME / LEFT RED BUTTON | GRY/BLU | 8 |
| RIGHT FLIPPER BUTTON | GRY/ORG | 4 |
| LEFT FLIPPER BUTTON | GRY/BRN | 2 |

- The dedicated switches of cabinet and coin door return over BLK to CN7 pin 10.
- `AUTO LAUNCH BUTTON LAMP`: RED/VIO, I/O DRVR BD J12 pin 8, and YEL/GRY, J13 pin 1.
- `TO COIN METER`: J16-7 +5VDC, 22 RED; J7-10 Q24, 78 VIO/GRY.
- `COIN DOOR LAMPS`: two bulbs on `G.I. 6.3V AC`, J15 pin 3 WHT/GRN and pin 8 GRN.
- `+12V DC Shaker Motor Cabinet`: Q6, J8-P7, BRN/BLU, to the `Shaker Motor Board 520-5065-00 (located in Cabinet)`, fed by RED/WHT `+16V AC +12V DC` from J17-P7.

## PDF page 71

| Nº | Part Name | SPI Part Nº |
| --- | --- | --- |
| 3 | Flipper Button Assembly Red (Qty. 2) | 500-5026-32 |
| 32 | Shaker Motor (Vibrator) Assembly | 515-5893-00 |
| 32A | Shaker Motor 10.5v DC 2950 RPM CW | 041-5029-00 |
| 32D | Shaker Motor Weight (Qty. 2) | 535-6727-00 |
| 33 | Shaker Motor P.C. Board | 520-5065-00 |
