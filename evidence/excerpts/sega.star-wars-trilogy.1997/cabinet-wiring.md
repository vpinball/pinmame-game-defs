# Star Wars Trilogy — Cabinet/Coin Door Wiring Diagram

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054), PDF page 99, printed Section 5, Chapter 3 page 96, from a 300
dpi render.

Matrix switches (every one drawn as a normally open contact):

| Switch as printed | Return | Return wire | Drive | Drive wire |
| --- | --- | --- | --- | --- |
| PLUM TILT (sic) | SW RETURN 8, CPU BD CN7 pin 1 | WHT/GRY | SW DRIVE 7, CPU BD CN5 pin 8 | GRN/VIO |
| START BUTTON | SW RETURN 6, CN7 pin 3 | WHT/BLU | SW DRIVE 7 | GRN/VIO |
| SLAM TILT | SW RETURN 7, CN7 pin 2 | WHT/VIO | SW DRIVE 7 | GRN/VIO |
| 5TH COIN | SW RETURN 7 | WHT/VIO | SW DRIVE 1, CN5 pin 1 | GRN/BRN |
| LEFT COIN | SW RETURN 6 | WHT/BLU | SW DRIVE 1 | GRN/BRN |
| (U.S. BILL ACCEPTOR) CENTER COIN | SW RETURN 5, CN7 pin 5 | WHT/GRN | SW DRIVE 1 | GRN/BRN |
| RIGHT COIN | SW RETURN 4, CN7 pin 6 | WHT/YEL | SW DRIVE 1 | GRN/BRN |
| 6TH COIN | SW RETURN 3, CN7 pin 7 | WHT/ORG | SW DRIVE 1 | GRN/BRN |
| (EUROPEAN USE) 4TH COIN | SW RETURN 2, CN7 pin 8 | WHT/RED | SW DRIVE 1 | GRN/BRN |

The Launch button switch is not on this page.

Dedicated and service inputs on CPU BD CN6, all to BLK (CPU BD CN7 pin 10):

- LEFT FLIPPER on pin 2 GRY/BRN and RIGHT FLIPPER on pin 4 GRY/ORG.
- PORTALS SERVICE BUTTONS: "VOLUME / LEFT (RED)" pin 8 GRY/BLU, "SERVICE CREDITS / RIGHT (GREEN)" pin 9 GRY/VIO, "BEGIN TEST /
  ENTER (BLACK)" pin 10 GRY/BLK.
- MEM PROTECT SWITCH: pin 12 BLK/RED.

Lamps and outputs:

- COIN DOOR LAMPS: two bulbs, GI 6.3V AC from I/O DRVR BD J15, on GRN and WHT/GRN.
- AUTO LAUNCH BUTTON LAMP: J12 pin 2 RED/BLK and J13 pin 9 YEL/BRN. The Lamp Matrix Grid and the ROM's Single Lamp Test put the
  launch button lamp (10) on YEL-RED, J13-P8.
- TO COIN METER: J16-7 +5VDC RED to pin 1, J7-10 Q24 VIO/GRY to pin 2, pin 3 N.C.
- CABINET SPEAKER MONO: CPU BD CN4 pin 7 CENTER - on YEL/WHT and pin 6 CENTER + on YEL/BLK.
- The page draws no Start-button lamp and no knocker.
- The boxes "FOR USA 2 SLOT COIN DOOR ONLY", "FOR USE ONLY IN SENTINEL COIN DOOR", "FOR THE PRINTER SUB-ASSEMBLY" and "PRINTER
  INTERFACE OPTIONAL" carry no playfield device.
