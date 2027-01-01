# Spy Hunter auxiliary lamp driver A9 and the lamps on it

Sources: schematics PDF sheet 10, W-1207, the schematic of the auxiliary lamp driver AS-2518-43; 20, the driver list; 7 and 8, the back box and the playfield sheet. The public column is not printed: public = 64 + 16 × decoder + output + 1. The board takes the four data lines and two address bits of the lamp driver A5, and its own strobe from the MPU.

| public | decoder output | SCR | connector | wire | printed on the driver list | wire on the back box sheet |
| --- | --- | --- | --- | --- | --- | --- |
| 65 | 1st decoder, output 0 | A9Q6 | A9J2-7 | 32 | MATCH ADVANCE 25K | 45 |
| 66 | 1st decoder, output 1 | A9Q5 | A9J2-6 | 45 | MATCH ADVANCE 125K | 68 |
| 67 | 1st decoder, output 2 | A9Q4 | A9J2-5 | 60 | BOOP BALL BONUS 25K | 95 |
| 81 | 2nd decoder, output 0 | A9Q1 | A9J2-1 | 43 | MATCH ADVANCE 50K | the same |
| 82 | 2nd decoder, output 1 | A9Q2 | A9J2-2 | 40 | MATCH ADVANCE 150K | the same |
| 83 | 2nd decoder, output 2 | A9Q3 | A9J2-3 | 62 | BOOP BALL BONUS 50K + PLAYFIELD DOUBLE | the same |
| 97 | 3rd decoder, output 0 | A9Q12 | A9J2-18 | 25 | MATCH ADVANCE 75K | the same |
| 98 | 3rd decoder, output 1 | A9Q11 | A9J2-19 | 82 | MATCH ADVANCE 200K | the same |
| 99 | 3rd decoder, output 2 | A9Q10 | A9J2-20 | 95 | BOOP BALL BONUS 100K + PLAYFIELD TRIPLE | 54 |
| 113 | 4th decoder, output 0 | A9Q7 | A9J2-11 | 15 | MATCH ADVANCE 100K | the same |
| 114 | 4th decoder, output 1 | A9Q8 | A9J2-12 | 27 | MATCH ADVANCE SPCL | the same |
| 115 | 4th decoder, output 2 | A9Q9 | A9J2-17 | 96 | BOOP BALL BONUS SPCL | the same |

Output 3 of each decoder is N/U. The board has 12 SCRs, MCR-106-1. Of the connector J2, pin 4 is the key, 8 and 9 are ground, and 10 and 13 to 16 are N/U.

## The decoders' selectors

The interrupt routine of the ROM strobes the selectors 0 to 3 and no others (tools/seeds/bally/spy-hunter-1984-auxiliary-lamp-scan.json). The decoders take two bits, and PinMAME keeps four. So the public numbers 69 to 80, 85 to 96, 101 to 112 and 117 to 128 never change.
