# Stars general illumination

Source: *Stern 1978 Stars Manual*, PDF pages 28 and 29 (`12B-185-1`, `12B-185-2`), 31 (`12B-185-3`) and 33/34 (`B-464-S`), checked against the native renders. The title block of the last sheet reads `POWER TRANSFORMER MODULE SCHEMATIC FOR STINGRAY SOLID STATE`, `9-20-77`; it is the common board, printed in this game's manual.

## The four strings

| String | Bus | Return | Where it is drawn |
| --- | --- | --- | --- |
| Playfield | A2J1-8 (W) | A2J1-1 (R) | PDF 29, `6 VAC`, `GEN. ILLUM` |
| Back box | A2J3-11 (R) | A2J3-2 (W) | PDF 28, `5.9 VAC`; colours from PDF 34 |
| Back box | A2J3-10 (O) | A2J3-1 (G) | PDF 28, `5.9 VAC`; colours from PDF 34 |
| Coin door | A2J2-1 (Y-B) | A2J2-5 (G-R) | PDF 31, one lamp symbol without a name |

PDF 28 prints the return of the second back-box string as `A3J3-1`; the connector lists put it on A2J3-1. It also prints `13` beside this lamp symbol. The photographed panels have eleven bulbs on each of the two strings ([photographs](playfield-photographs.md)).

## Connector lists of the transformer board

PDF 34, with wire colours:

| Pin | J1 PLAYFIELD | J2 CABINET | J3 BACK BOX |
| ---: | --- | --- | --- |
| 1 | GEN ILL. RET. (R) | GEN. ILL. BUS (Y-B) | GEN. ILL. RET. (G) |
| 2 | GEN. ILL. RET. | SOLENOID BUS (G) | GEN. ILL. RET. (W) |
| 3 | SPARE | SPARE | FEATURE LAMP RET. (R-B) |
| 4 | KEY | SPARE | FEATURE LAMP RET. (W-R) |
| 5 | GEN. ILL. BUS | GEN. ILL. RET. (G-R) | TO REG.(175) INPUT (GREY-BLU) |
| 6 | SOLENOID BUS (Y) | AC POWER (Y) | FEATURE LAMP BUS (BLU) |
| 7 | FEATURE LAMP BUS (BLU) | AC RET. (W) | KEY |
| 8 | GEN ILL. BUS (W) | KEY | TO REG. +5 INPUT (O) |
| 9 | | FLIPPER SW. RET (O) | RELAY (Y) |
| 10 | | POWER LINE GND (G) | GEN. ILL. BUS (O) |
| 11 | | | GEN. ILL. BUS (R) |
| 12 | | | Z.C. INPUT A4J4-15 (GREY) |
| 13 | | | SOLENOID BUS (W-Y) |
| 14 | | | FEATURE LAMP RET. (W-B) |
| 15 | | | +5 RET (W-BLU) |
| 16 | | | 175 RET (B-BLU) |
| 17 | | | +5 FILT RET (W-BRN) |
| 18 | | | 175 FILT RET (W) |
| 19 | | | SOLENOID RET BUS (R-Y) |
| 20 | | | SOLENOID RET BUS (W-O) |

PDF 28 lists the same pins without colours: J3-1 and -2 `GEN. ILL RET BACK BOX`, J3-10 and -11 `GEN ILL BUS`, J1-1 `GEN. ILL RET PLAYFIELD`, J1-2 `GEN ILL RET`, J1-5 and -8 `GEN. ILL BUSS`, J2-1 `GEN ILL. BUSS`, J2-5 `GEN ILL. RET`.

## Feed

Every bus comes from the 7.3 VAC winding (17/18) of the transformer through fuse F5 (20 A). No relay, driver or switch is drawn in it.
