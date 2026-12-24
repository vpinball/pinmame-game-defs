# Kiss - general illumination and flipper connectors

Source: `Bally_1979_Kiss_Manual.pdf`, read from the rendered pages.

## Playfield wiring sheet (PDF page 40)

| GEN. ILLUM. | wire | pin |
| --- | ---: | --- |
| 5.9 VAC | 10 | A2J1-8 |
| 5.9 VAC | 70 | A2J1-5 |
| RET. | 40 | A2J1-2 |
| RET. | 50 | A2J1-1 |

The sheet draws one lamp symbol for the string and prints no count.

## Plug-connector sheet W-1187-10 c (PDF page 53), A1 insert block

| circuit | feed | return | drawn |
| --- | --- | --- | --- |
| GEN ILL. LAMPS ( ) | A2J3-11 (10), 5.9 V.A.C. | A2J3-2 (50) | one lamp symbol; the count parentheses are blank |
| GEN ILL. LAMPS ( ) | A2J3-10 (70) | A2J3-1 (40) | one lamp symbol; the count parentheses are blank |

Junction dots join the two feeds and the two returns.

## The same sheet, A2 TRANSFORMER

| J1 PLAYFIELD | wire | to | J2 CABINET | wire | to |
| ---: | --- | --- | ---: | --- | --- |
| 1 | 50 | GEN. ILL. RET. (PLAYFIELD) | 1 | 38 | GEN. ILL. BUSS |
| 2 | 40 | GEN. ILL. RET. | 2 | 40 | SOL. BUSS |
| 3 | | SPARE | 3 | | SPARE |
| 4 | | KEY | 4 | | SPARE GRND. |
| 5 | 70 | GEN. ILL. BUSS | 5 | 41 | GEN. ILL. RET. |
| 6 | 60 | SOL. BUSS (PLAYFIELD) | 6 | 30 | SW. AC POWER |
| 7 | 20 | SW. ILL. BUSS | 7 | 20 | AC RET. |
| 8 | 10 | GEN. ILL. BUSS | 8 | | KEY |
| | | | 9 | 70 | FLIP. SW. RET. |
| | | | 10 | 40 | PWR. LINE GND. |

## The same sheet, VOLTAGE REGULATOR / SOLENOID DRIVER A3

| J1 | wire | to | J2 | wire | to |
| ---: | --- | --- | ---: | --- | --- |
| 1 | | N/U | 1 | 10 | R. FLIP. SW. |
| 2 | | N/U | 2 | 20 | L. FLIP. SW. |
| 3 | | N/U | 3 | | KEY |
| 4 | | N/U | 4 | | N/U |
| 5 | 95 | OUTHOLE | 5 | 85 | KNOCKER |
| 6 | | N/U | 6 | | NOTE 1 |
| 7 | | KEY | 7 | 31 | TEST SW. RET. |
| 8 | 40 | L. FLIP COIL | 8 | 36 | COIN LOCKOUT |
| 9 | 70 | R. FLIP COIL | 9 | 58 | N/U |
| | | | 10 | 57 | N/U |
| | | | 11 | 56 | N/U |
| | | | 12 | 54 | N/U |
