# Mr. & Mrs. Pac-Man auxiliary lamp driver A9 and the lamps on it

Sources: schematics PDF half-sheets 9 and 10, W-1207-14 revision c; 7 and 8, W-1255-7 revision b, the board's wiring. The public column is not printed: public = 64 + 16 × decoder + output + 1. The board takes the four data lines and the three address bits of the lamp driver A5, and its own strobe from the MPU.

| public | decoder output | SCR | connector | wire | printed |
| --- | --- | --- | --- | --- | --- |
| 65 | 1st decoder, output 0 | A9Q1 | A9J2-7 | 90 | #4 RED MONSTER MAZE |
| 66 | 1st decoder, output 1 | A9Q2 | A9J2-4 | 15 | #8 RED MONSTER MAZE |
| 67 | 1st decoder, output 2 | A9Q3 | A9J2-8 | 91 | #12 RED MONSTER MAZE |
| 68 | 1st decoder, output 3 | A9Q4 | A9J2-10 | 80 | #16 RED MONSTER MAZE |
| 69 | 1st decoder, output 4 | A9Q5 | A9J2-9 | 54 | #20 RED MONSTER MAZE |
| 70 | 1st decoder, output 5 | A9Q6 | A9J2-6 | 41 | #24 RED MONSTER MAZE |
| 71 | 1st decoder, output 6 | A9Q7 | A9J2-5 | 61 | TO PIN 3 G.I. FLASH DRIVER |
| 81 | 2nd decoder, output 0 | A9Q8 | A9J2-14 | 12 | #3 RED MONSTER MAZE |
| 82 | 2nd decoder, output 1 | A9Q9 | A9J2-11 | 18 | #7 RED MONSTER MAZE |
| 83 | 2nd decoder, output 2 | A9Q10 | A9J2-15 | 52 | #11 RED MONSTER MAZE |
| 84 | 2nd decoder, output 3 | A9Q11 | A9J2-18 | 57 | #15 RED MONSTER MAZE |
| 85 | 2nd decoder, output 4 | A9Q12 | A9J2-17 | 32 | #19 RED MONSTER MAZE |
| 86 | 2nd decoder, output 5 | A9Q13 | A9J2-13 | 40 | #23 RED MONSTER MAZE |
| 87 | 2nd decoder, output 6 | A9Q14 | A9J2-12 | 62 | TO AUX DRIVER J1-3 |
| 97 | 3rd decoder, output 0 | A9Q15 | A9J3-8 | 13 | #2 RED MONSTER MAZE |
| 98 | 3rd decoder, output 1 | A9Q16 | A9J3-3 | 25 | #6 RED MONSTER MAZE |
| 99 | 3rd decoder, output 2 | A9Q17 | A9J3-9 | 65 | #10 RED MONSTER MAZE |
| 100 | 3rd decoder, output 3 | A9Q18 | A9J3-11 | 70 | #14 RED MONSTER MAZE |
| 101 | 3rd decoder, output 4 | A9Q19 | A9J3-10 | 35 | #18 RED MONSTER MAZE |
| 102 | 3rd decoder, output 5 | A9Q20 | A9J3-7 | 82 | #22 RED MONSTER MAZE |
| 103 | 3rd decoder, output 6 | A9Q21 | A9J3-4 | 95 | PAC MAN SPECIAL |
| 113 | 4th decoder, output 0 | A9Q22 | A9J3-15 | 14 | #1 RED MONSTER MAZE |
| 114 | 4th decoder, output 1 | A9Q23 | A9J3-12 | 21 | #5 RED MONSTER MAZE |
| 115 | 4th decoder, output 2 | A9Q24 | A9J3-16 | 56 | #9 RED MONSTER MAZE |
| 116 | 4th decoder, output 3 | A9Q25 | A9J3-18 | 72 | #13 RED MONSTER MAZE |
| 117 | 4th decoder, output 4 | A9Q26 | A9J3-17 | 38 | #17 RED MONSTER MAZE |
| 118 | 4th decoder, output 5 | A9Q27 | A9J3-14 | 27 | #21 RED MONSTER MAZE |
| 119 | 4th decoder, output 6 | A9Q28 | A9J3-13 | 96 | #25 RED MONSTER MAZE |

Output 7 of each decoder is N/U. The board has 28 SCRs, MCR-106 (E-585-29). Pins J2-1, J2-2, J2-16 and J3-1 are N/U, J2-3 and J3-2 are keys, and J3-5, J3-6, J3-19 and J3-20 are ground.

Two outputs drive no lamp of the game:

- 71 (wire 61) feeds pin 3 of the G.I. flasher under the playfield, whose triac switches the playfield lighting.
- 87 (wire 62) feeds pin 2 of the solenoid expander.

Each of the two has a small bulb beside its board as the load of the lamp driver.

## The decoders' selectors

The interrupt routine of the ROM strobes selectors 0 to 7 and no others (tools/seeds/bally/mr-mrs-pac-man-1982-auxiliary-lamp-scan.json). The decoders take three bits, and PinMAME keeps the fourth. So the public numbers 73 to 80, 89 to 96, 105 to 112 and 121 to 128 never change.
