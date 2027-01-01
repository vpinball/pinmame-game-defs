# Literal transcription - Gilligan's Island solenoid circuits

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-01.
Source: `manual.bally.gilligan-s-island.1991`, `Bally_1991_Gilligan_s_Island_Manual.pdf`, operations manual 16-20003-101, PDF 43 (printed 1-30), 98 (2-39), 104 (3-4), 106 (3-6), 108 (3-8) and 109 (3-9).

## Solenoid Table (PDF 43, printed 1-30)

| Sol. No. | Function | Solenoid Type | Wire Color | Connections | Driver Trnstr | Solenoid Part Number / Flashlamp Type |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Left Lock | High Power | Vio-Brn | J130-1 | Q82 | AE-23-800 |
| 02 | Island Lock | High Power | Vio-Red | J130-2 | Q80 | A-14701 |
| 03 | Outhole | High Power | Vio-Orn | J130-4 | Q78 | AE-26-1200 |
| 04 | Ball Popper | High Power | Vio-Yel | J130-5 | Q76 | AE-26-1200 |
| 05 | Right Sling | High Power | Vio-Grn | J130-6 | Q64 | AE-26-1500 |
| 06 | Left Sling | High Power | Vio-Blu | J130-7 | Q66 | AE-26-1500 |
| 07 | Knocker | High Power | Vio-Blk | J130-8 | Q68 | AE-23-800 |
| 08 | Kickback | High Power | Vio-Gry | J130-9 | Q70 | AE-23-800 |
| 09 | Island Motor | Low Power | Brn-Blk | J127-1 | Q58 | 14-7964-1 |
| 10 | Trough | Low Power | Brn-Red | J127-3 | Q56 | AE-26-1200 |
| 11 | Hold Lock | Low Power | Brn-Orn | J127-4 | Q54 | A-14701 |
| 12 | Island Light | Low Power | Brn-Yel | J127-5 | Q52 | 24-8802 #906 |
| 13 | Left Jet | Low Power | Brn-Grn | J127-6 | Q50 | AE-26-1200 |
| 14 | Right Jet | Low Power | Brn-Blu | J127-7 | Q48 | AE-26-1200 |
| 15 | Bottom Jet | Low Power | Brn-Vio | J127-8 | Q46 | AE-26-1200 |
| 16 | Top Eject | Low Power | Brn-Gry | J127-9 | Q44 | AE-28-1500 |
| 17 | Head 1 Flasher | Flasher | Blk-Brn | J125-1 | Q42 | #906 Plfd, #906 Ins |
| 18 | Island Flasher | Flasher | Blk-Red | J126-2, J125-2 | Q40 | #89 Plfd, #906 Ins |
| 19 | Left Bank Flasher | Flasher | Blk-Orn | J126-3, J125-3 | Q38 | #89 Plfd, #906 Ins |
| 20 | Left Flipper Flasher | Flasher | Blk-Yel | J126-4 | Q36 | #89 Plfd, #906 Ins |
| 21 | Right Flipper Flasher | Flasher | Blu-Grn | J126-6, J125-6 | Q28 | #89 Plfd, #906 Ins |
| 22 | Head 2 Flasher | Flasher | Blu-Blk | J126-7, J125-7 | Q30 | #906 Plfd, #906 Ins |
| 23 | Ramp Up Coil | Low Power | Blu-Vio | J126-8, J125-8 | Q34 | AE-26-1200 |
| 24 | Ramp Down Coil | Low Power | Blu-Gry | J126-9, J125-9 | Q32 | SM1-26-600 |
| 25 | Right Bank Flasher | Flasher | Blu-Brn | J122-1 | Q26 | #89 Plfd, #906 Ins |
| 26 | Treasure Flasher | Flasher | Blu-Red | J122-2 | Q24 | #906 Plfd, #906 Ins |
| 27 | Title Flasher | Flasher | Blu-Orn | J122-3 | Q22 | #906 Ins (2) |
| 28 | Professor Flasher | Flasher | Blu-Yel | J122-4 | Q20 | #906 Ins |

`General Illumination Circuits`:

| No. | Function | Type | Wire Color | Connections | Driver | Bulb |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Left Insert String 1 | G.I. | Wht-Brn | J121-7 | Q18 | #555 |
| 02 | Playfield Bottom String 2 | G.I. | Wht-Org | J120-8 | Q10 | #555 |
| 03 | Playfield Middle String 3 | G.I. | Wht-Yel | J120-9 | Q14 | #555 |
| 04 | Right Insert String 4 | G.I. | Wht-Grn | J121-11 | Q16 | #555 |
| 05 | Playfield Top String 5 | G.I. | Wht-Vio | J120-11 | Q12 | #555 |
|  | Lower Right Flipper |  | Blu-Yel | J109-7 |  | FL-11630 |
|  | Lower Left Flipper |  | Gry-Yel | J109-5 |  | FL-11630 |

## Solenoid/Flasher Locations (PDF 98, printed 2-39)

The same part numbers. It prints 08 as `Kick Back` and 10 as `Ball Shooter`. 24-8802 is `#906`: 12, 17, 22, 26, 27 and 28. 24-8704 is `#89`: 18 to 21 and
25. 27 and 28 are `*Not Shown`. The drawing has no number for 07 and 26.

## Solenoid wiring (PDF 106, printed 3-6)

| Supply wire | Connection | Solenoids |
| --- | --- | --- |
| Violet-Yellow | J107-3 | 1 to 8 |
| Violet-Orange | J107-2 | 9 to 16 |
| Violet-Green | J107-1 | 23 and 24, with tieback diodes at J126-10 and J126-11 |
| Red-White | J107-6 | 17 to 22 and 25 to 28 |

Drive pins: 17 to 24 at J126-1 to J126-8; 25 at J122-1 and J123-1; 26 at J122-2 and J123-3; 27 at J123-4; 28 at J123-5.

## Interboard wiring, flashers and special drives (PDF 108, printed 3-8)

| Solenoid | Wire | Pin in the left column | Pin in the right column |
| --- | --- | --- | --- |
| 17 | Black-Brown | J126-1 | J125-1 |
| 18 | Black-Red | J126-2 | J125-2 |
| 19 | Black-Orange | J126-3 | J125-3 |
| 20 | Black-Yellow | J126-4 | J125-5 |
| 21 | Blue-Green | J126-5 | J125-6 |
| 22 | Blue-Black | J126-6 | J125-7 |
| 23 | Blue-Violet | J126-7 |  |
| 24 | Blue-Gray | J126-8 |  |
| 25 | Blue-Brown | J122-1 | J123-1 |
| 26 | Blue-Red | J122-2 | J123-3 |
| 27 | Blue-Orange |  | J123-4 |
| 28 | Blue-Yellow |  | J123-5 |

For 17 to 24 the page heads the left column `To Backbox` and the right one `To Playfield`. The table of PDF 43 prints other pins for 17 and for 20 to
28. The two wiring pages agree with each other, and the definition follows them.

Flippers on the same page: `Gray/Yellow` left power J109-5. `Blue/Yellow` right power J109-7. `Black/Blue` and `Black/Yellow`, upper flippers, `Not Used`. `Blue/Gray`
lower left J109-3 and J110-7. `Blue/Violet` lower right J109-4 and J110-6. `Orange/Gray` left ground J110-2 and -1. `Orange/Violet`
right ground J110-4 and -3.

## Motor circuit (PDF 104, printed 3-4)

Relay board: J1-2 `Brown-Black`, solenoid 9, from J127-1. J1-1 `Gray-Yellow`, +12 V, from J118-2. J2-1 and J2-2 `White-Blue`, 50 V AC, from J104-1 and J104-2. J2-6
and J2-7 go to the motor. PDF 106 lists 9 with the Violet-Orange coils all the same.
