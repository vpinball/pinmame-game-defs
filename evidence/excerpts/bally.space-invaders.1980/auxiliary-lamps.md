# Space Invaders auxiliary lamp driver A9 and the back glass

Source: the English manual with schematics on yellow pages, PDF page 47, AUXILIARY LAMP DRIVER SCHEMATIC W-1207-2, 1-30-80, revision A. The board AS-2518-52 carries four decoders MC14028B (U2 to U5), one for each of the data lines PD0 to PD3, and 28 SCRs. Output 7 of each decoder is printed N/U and has no SCR.

The public column is not printed: public = 65 + 16 × data line + decoder output, as PinMAME's `by35.c` numbers the lamp columns 9 to 16. The names "left & bottom 1" and so on are the sheet's: they name one lamp at either of two sides of the door frame.

| public | data line and output | SCR | connector | wire | lamps |
| --- | --- | --- | --- | --- | --- |
| 65 | PD0:0 | Q1 | A9J2-7 | 10 | LEFT & BOTTOM 1 |
| 66 | PD0:1 | Q2 | A9J2-4 | 15 | TOP & LEFT 5 |
| 67 | PD0:2 | Q3 | A9J2-8 | 51 | TOP & RIGHT 1 |
| 68 | PD0:3 | Q4 | A9J2-10 | 56 | BOTTOM & RIGHT 5 |
| 69 | PD0:4 | Q5 | A9J2-9 | 84 | creature insert light 7 |
| 70 | PD0:5 | Q6 | A9J2-6 | 80 | creature insert light 2 |
| 71 | PD0:6 | Q7 | A9J2-5 | (none) | N/U |
| 81 | PD1:0 | Q8 | A9J2-14 | 12 | LEFT & BOTTOM 2 |
| 82 | PD1:1 | Q9 | A9J2-11 | 18 | TOP & LEFT 6 |
| 83 | PD1:2 | Q10 | A9J2-15 | 52 | TOP & RIGHT 2 |
| 84 | PD1:3 | Q11 | A9J2-18 | 57 | BOTTOM & RIGHT 6 |
| 85 | PD1:4 | Q12 | A9J2-17 | (none) | N/U |
| 86 | PD1:5 | Q13 | A9J2-13 | 81 | creature insert light 6 |
| 87 | PD1:6 | Q14 | A9J2-12 | (none) | N/U |
| 97 | PD2:0 | Q15 | A9J3-8 | 13 | LEFT & BOTTOM 3 |
| 98 | PD2:1 | Q16 | A9J3-3 | 20 | TOP & LEFT 7 |
| 99 | PD2:2 | Q17 | A9J3-9 | 53 | TOP & RIGHT 3 |
| 100 | PD2:3 | Q18 | A9J3-11 | 58 | BOTTOM & RIGHT 7 |
| 101 | PD2:4 | Q19 | A9J3-10 | 90 | creature insert light 3 |
| 102 | PD2:5 | Q20 | A9J3-7 | 82 | creature insert light 5 |
| 103 | PD2:6 | Q21 | A9J3-4 | (none) | N/U |
| 113 | PD3:0 | Q22 | A9J3-15 | 14 | LEFT & BOTTOM 4 |
| 114 | PD3:1 | Q23 | A9J3-12 | 21 | TOP & LEFT 8 |
| 115 | PD3:2 | Q24 | A9J3-16 | 54 | TOP & RIGHT 4 |
| 116 | PD3:3 | Q25 | A9J3-18 | 72 | BOTTOM & RIGHT 8 |
| 117 | PD3:4 | Q26 | A9J3-17 | 91 | creature insert light 1 |
| 118 | PD3:5 | Q27 | A9J3-14 | 83 | creature insert light 8 |
| 119 | PD3:6 | Q28 | A9J3-13 | (none) | N/U |

72, 88, 104 and 120 are output 7.

## Plug A9J1

| pin | wire | to |
| --- | --- | --- |
| 1 | 13 | A5J4-15 AD1 |
| 2 | 32 | A5J4-14 AD0 |
| 3 | 90 | A4J1-8 LAMP STROBE |
| 4 | 45 | A5J4-16 AD2 |
| 5 | (none) | N/U |
| 6 | (none) | KEY |
| 7 | 65 | A5J4-6 PD1 |
| 8 | 63 | A5J4-7 PD0 |
| 9 | 71 | A5J4-5 PD2 |
| 10 | 74 | A5J4-4 PD3 |
| 11 | 84 | A5J4-3 +5 |
| 12 | (none) | N/U |
| 15 | 58 | A5J4-11 GND |

## Door frame

The drawing, "LOOKING AT BACKSIDE OF GLASS", shows eight lamps on each of the four sides, with these wires:

| side | order | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| top | 1 to 8 | 51 | 52 | 53 | 54 | 15 | 18 | 20 | 21 |
| right | 1 to 8 | 51 | 52 | 53 | 54 | 56 | 57 | 58 | 72 |
| bottom | from right to left | 10 | 12 | 13 | 14 | 56 | 57 | 58 | 72 |
| left | from the bottom up | 10 | 12 | 13 | 14 | 15 | 18 | 20 | 21 |

Every wire of the frame reaches two lamps, so sixteen outputs light 32 lamps. They go round the frame: 1 to 4 and 5 to 8 of two neighbouring sides together.

The creature insert has seven switched lights, drawn with two bulbs each: 1 (wire 91), 2 (80), 3 (90), 5 (82), 6 (81), 7 (84) and 8 (83). A pair of general illumination leads is drawn there too. The common return is wire 20.
