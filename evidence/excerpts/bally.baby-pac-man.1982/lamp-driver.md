# Baby Pac-Man lamp outputs

Sources: manual PDF page 39, W-1279 revision c, lamp/solenoid driver AS-2518-107; PDF page 40, W-1280 revision c, playfield. Both sheets print the same pairs. The public numbers are derived from the decoder output and the phase ([driver source](driver-source.md)) and were checked in the runs.

| decoder output | SCR | pin | wire | public, phase A | printed, phase A | public, phase B | printed, phase B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U1-0 | A3Q22 | A3J3-11 | 43 | 1 | FRUITS "U" | 33 | FRUITS "F" |
| U1-1 | A3Q19 | A3J3-13 | 36 | 2 | RIGHT INSIDE LANE | 34 | FRUITS "T" |
| U1-2 | A3Q15 | A3J3-14 | 67 | 3 | TUNNEL 1ST "N" | 35 | TUNNEL "T" |
| U1-3 | A3Q23 | A3J3-10 | 13 | 4 | RIGHT SPINNER ARROW | 36 | TUNNEL "E" |
| U1-4 | A3Q27 | A3J3-6 | 25 | 5 | NO. 1 ROW "C" | 37 | NO. 1 ROW "P" |
| U1-5 | A3Q16 | A3J3-15 | 98 | 6 | NO. 1 ENERGIZER | 38 | NO. 1 ROW 2ND "A" |
| U1-6 | A3Q20 | A3J3-12 | 40 | 7 | NO. 2 ROW "C" | 39 | NO. 2 ROW "P" |
| U1-7 | A3Q24 | A3J3-9 | 30 | 8 | NO. 2 ENERGIZER | 40 | NO. 2 ROW 2ND "A" |
| U1-8 | A3Q29 | A3J3-3 | 64 | 9 | NO. 3 ROW "C" | 41 | NO. 3 ROW "P" |
| U1-9 | A3Q25 | A3J3-8 | 78 | 10 | NO. 3 ENERGIZER | 42 | NO. 3 ROW 2ND "A" |
| U1-10 | A3Q26 | A3J3-7 | 23 | 11 | NO. 4 ROW "C" | 43 | NO. 4 ROW "P" |
| U1-11 | A3Q30 | A3J3-2 | 72 | 12 | NO. 4 ENERGIZER | 44 | NO. 4 ROW 2ND "A" |
| U1-12 | A3Q17 | A3J2-5 | 95 | 13 | 6K ARROW | 45 | 2K ARROW |
| U1-13 | A3Q28 | A3J2-4 | 85 | 14 | OUTHOLE RIGHT SIDE FLASHER | 46 | EXTRA BALL ARROW |
| U1-14 | A3Q21 | A3J2-3 |  | 15 | N/U | 47 | N/U |
| U2-0 | A3Q1 | A3J1-15 | 10 | 17 | FRUITS "I" | 49 | FRUITS "R" |
| U2-1 | A3Q3 | A3J1-13 | 21 | 18 | LEFT INSIDE LANE | 50 | FRUITS "S" |
| U2-2 | A3Q2 | A3J1-14 | 53 | 19 | TUNNEL 2ND "N" | 51 | TUNNEL "U" |
| U2-3 | A3Q4 | A3J1-12 | 20 | 20 | LEFT SPINNER ARROW | 52 | TUNNEL "L" |
| U2-4 | A3Q5 | A3J1-11 | 15 | 21 | NO. 1 ROW "M" | 53 | NO. 1 ROW 1ST "A" |
| U2-5 | A3Q6 | A3J1-10 | 81 | 22 | LEFT SAUCER ARROW | 54 | NO. 1 ROW "N" |
| U2-6 | A3Q7 | A3J1-9 | 14 | 23 | NO. 2 ROW "M" | 55 | NO. 2 ROW 1ST "A" |
| U2-7 | A3Q13 | A3J1-5 | 95 | 24 | RIGHT SAUCER ARROW | 56 | NO. 2 ROW "N" |
| U2-8 | A3Q11 | A3J1-7 | 91 | 25 | NO. 3 ROW "M" | 57 | NO. 3 ROW 1ST "A" |
| U2-9 | A3Q14 | A3J1-4 | 56 | 26 | SHOOT AGAIN | 58 | NO. 3 ROW "N" |
| U2-10 | A3Q18 | A3J1-3 | 35 | 27 | NO. 4 ROW "M" | 59 | NO. 4 ROW 1ST "A" |
| U2-11 | A3Q12 | A3J1-6 | 84 | 28 | FRUIT OUTLANE | 60 | NO. 4 ROW "N" |
| U2-12 | A3Q9 | A3J2-11 | 35 | 29 | 8K ARROW | 61 | 4K ARROW |
| U2-13 | A3Q8 | A3J2-12 | 91 | 30 | OUTHOLE LEFT SIDE FLASHER | 62 | TUNNEL OUTLANE |
| U2-14 | A3Q10 | A3J2-10 |  | 31 | N/U | 63 | N/U |

- W-1279 prints the SCRs Q1 to Q30 as 2N6050 in the drawing and as 2N5060 (E-585-14) in note 1. Every lamp has a diode in series.
- Four outputs reach a second pin that is N/U: Q26 at J2-1, Q30 at J2-2, Q18 at J2-7 and Q12 at J2-9.
- W-1279 writes "EX. BALL ARROW" for EXTRA BALL ARROW, "OUTHOLE RT. SIDE FLASHER" and "OUTHOLE LT. SIDE FLASHER".
- The wire 95 appears twice, at J1-5 and at J2-5, and so do 35 (J1-3, J2-11) and 91 (J1-7, J2-12).

## Supply

The lamps hang on a center-tapped winding. W-1280 connects every phase A lamp to the wire 90 and every phase B lamp to the wire 20, each behind a 10 amp fuse. W-1281 and W-1284 label the two wires the other way round, 20 as phase A and 90 as phase B. Nothing in a game depends on it: the pairs of names are the same on all sheets.
