# Future Spa auxiliary lamp driver A9 and the back-glass letters

Source: manual PDF pages 21 and 22, one sheet: "(A9) AUXILIARY LAMP DRIVER BOARD", W-1207-1, drawn 9-19-79, with a BULB CHART (INSERT). The chart draws the words Future Spa in outline, as on the back glass, with twelve numbered bulbs.

The public column is not printed. The board takes the same four lamp data lines as the lamp driver A5, but only the address bits AD0 and AD1, and its own strobe from the MPU. So public = 64 + 16 × data line + address + 1.

| public | decoder output | SCR | connector | wire | printed function |
| --- | --- | --- | --- | --- | --- |
| 65 | U2A:Q0 | A9Q6 | A9J2-7 | 58 | "F"-1 (TOP) |
| 66 | U2A:Q1 | A9Q5 | A9J2-6 | 60 | "S"-5 (BOTTOM) |
| 67 | U2A:Q2 | A9Q4 | A9J2-5 | 57 | 2ND "U"-9 |
| 81 | U2B:Q0 | A9Q1 | A9J2-1 | 41 | "F"-2 (BOTTOM) |
| 82 | U2B:Q1 | A9Q2 | A9J2-2 | 52 | "T"-6 (TOP) |
| 83 | U2B:Q2 | A9Q3 | A9J2-3 | 51 | "R"-10 |
| 97 | U3A:Q0 | A9Q12 | A9J2-18 | 38 | "S"-3 (TOP) |
| 98 | U3A:Q1 | A9Q11 | A9J2-19 | 36 | "T"-7 (BOTTOM) |
| 99 | U3A:Q2 | A9Q10 | A9J2-20 | 67 | "A"-11 |
| 113 | U3B:Q0 | A9Q7 | A9J2-11 | 10 | 1ST "U"-4 |
| 114 | U3B:Q1 | A9Q8 | A9J2-12 | 21 | "P"-8 |
| 115 | U3B:Q2 | A9Q9 | A9J2-17 | 53 | "E"-12 |

Output Q3 of each half decoder is printed N/U and has no SCR. The parts notes give twelve SCRs, MCR 106-1 (E-585-29).

## Input plug J1

| pin | wire | to | signal |
| --- | --- | --- | --- |
| 1 | 13 | A5J4-15 | AD1 |
| 2 | 32 | A5J4-14 | AD0 |
| 3 | 90 | A4J1-8 | LMP. STROBE |
| 4 | (none) | [blank] | N/U |
| 5 | (none) | [blank] | N/U |
| 6 | (none) | KEY | KEY |
| 7 | 65 | A5J4-6 | PD1 |
| 8 | 63 | A5J4-7 | PD0 |
| 9 | 71 | A5J4-5 | PD2 |
| 10 | 74 | A5J4-4 | PD3 |
| 11 | 84 | A5J4-3 | +5 |
| 12 | (none) | [blank] | N/U |
| 13 | (none) | [blank] | ground |
| 14 | (none) | [blank] | ground |
| 15 | 58 | A5J4-11 | GND |

## Bulb chart

F has bulb 1 at its top and 2 at its foot; the first u bulb 4; t bulb 6 at its top and 7 at its foot; the second u bulb 9; r bulb 10; e bulb 12. In the lower word S has bulb 3 at its top and 5 at its foot, p bulb 8 and a bulb 11. After power-on the ROM lights the twelve outputs in the order of these bulb numbers.
