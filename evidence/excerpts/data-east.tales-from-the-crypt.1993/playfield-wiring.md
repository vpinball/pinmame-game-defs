# Tales from the Crypt (Data East 1993) - Playfield Coil/Flashlamp Wiring Diagram

Transcribed by hand from 150 and 300 dpi renders of printed pages 64 and 65 (PDF 77 and 78) of `Data_East_1993_Tales_from_the_Crypt_Manual.pdf`, two halves of one sheet.

## Coils at the PPB board

| Coil | Printed number | Type | Supply bus | Wire at the coil | Path to the drive |
| --- | --- | --- | --- | --- | --- |
| LASER KICK | (8L, misprint) | 23-800, 50 V | +50 VDC PPB J7-3 (VIO/YEL) | BLU/BLK | booster on J8-11 and J8-12 |
| KNOCKER | 8L | 23-800 | +32VL PPB J6-2/1 (BRN) | VIO/GRY | J2-2 |
| TOP VUK | 7L | 23-800 | +50VDCL PPB J7-8/9 (YEL/VIO) | WHT/VIO | booster Q2 (TIP 36C) on J8-9 and J8-10, VIO/BLK to J2-3 |
| LEFT VUK 50V | 6L | 23-800 | +50VDCL PPB J7-8/9 (YEL/VIO) | VIO/BLU | booster Q3 (TIP 36C) on J8-6 and J8-7, WHT/BLU to J2-5 |
| SCOOP | 5L | 23-800 | +50VDCL PPB J7-8/9 (YEL/VIO) | VIO/GRN | J2-6, no booster |
| DROP TARGET | 4L | 23-800 | +32VL (BRN) | VIO/YEL | J2-7 |
| BALL LAUNCH | 3L | 23-800 | +50VDCL PPB J7-8/9 (YEL/VIO) | VIO/ORG | booster Q5 (TIP 36C) on J8-1 and J8-2, WHT/ORG to J2-8 |
| BALL RELEASE | 2L | 23-800 | +32VL (BRN) | VIO/RED | J2-9 |
| 6 BALL LOCKOUT | 1L | 25-1240 | +32VL (BRN) | VIO/BRN | J2-10 |

The Special Coil Wiring Diagram (excerpt `coil-drivers`) gives drives 5 and 7 a BRN return to +32 VL and no booster.

## Flash lamps

Every drive has four No. 89 lamps on ORG, +32VDCR PPB J6-4/5.

| Drive | Lamps as printed | Return |
| --- | --- | --- |
| 1R | (2) PLFD (1) BACK PANEL (1) INSERT | BLK/BRN |
| 2R | (3) PLFD (1) INSERT | BLK/RED |
| 3R | (2) PLFD (2) INSERT | BLK/ORG |
| 4R | (2) PLFD (1) BACK PANEL (1) INSERT | BLK/YEL |
| 5R | (3) PLFD (1) INSERT | BLK/GRN |
| 6R | (2) PLFD (1) BACK PANEL (1) INSERT | BLK/BLU |
| 7R | (3) PLFD (1) BACK PANEL | BLK/VIO |
| 8R | (2) PLFD (1) BACK PANEL (1) INSERT | BLK/GRY |

## General illumination lines

Four 6.3 VAC lines leave the PPB board's fuses for the bulbs: F1 WHT/VIO, F2 WHT/GRN, F3 WHT/YEL and F4 WHT/BRN, with returns VIO, GRN, YEL and BRN from the power supply board. The sheet does not say which bulbs hang on which line.

## Drives on CN12

DIVERTER: RED from +32 VDC PS CN3-7/6, BRN/BLK to CN12-1 (Q30). Drive 15: RED and BRN/VIO (CN12-8, Q24) to the coil of a RELAY BOARD 520-5010-00, whose normally open contact feeds a 28 VAC motor.
