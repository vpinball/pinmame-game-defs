# Vector auxiliary lamp driver A9 and the lamps on it

Sources: manual PDF page 48, schematic W-1207-13 revision c with its two charts; page 45, W-1255-4 revision b, the board's own wiring. The public column is not printed: public = 64 + 16 × decoder + output + 1. The board takes the four data lines and the three address bits of the lamp driver A5, and its own strobe from the MPU.

| public | decoder output | SCR | connector | wire | printed on W-1207-13 | printed on W-1255-4 |
| --- | --- | --- | --- | --- | --- | --- |
| 65 | 1st decoder, output 0 | A9Q1 | A9J2-7 | 10 | 1ST TOP LANE ARROW & #2 TOP LANE | 1ST TOP LANE ARROW & 2 TOP LANE |
| 66 | 1st decoder, output 1 | A9Q2 | A9J2-4 | 15 | 5TH TOP LANE ARROW | 5TH TOP LANE ARROW |
| 67 | 1st decoder, output 2 | A9Q3 | A9J2-8 | 51 | VECTORSCAN QUALIFIED GATE & #1 TOP LANE | VECTOR SCAN QUALIFIED GATE & 1 TOP LANE |
| 68 | 1st decoder, output 3 | A9Q4 | A9J2-10 | 80 | 1 TOP & RIGHT | [no text] |
| 69 | 1st decoder, output 4 | A9Q5 | A9J2-9 | 54 | 5 BOTTOM & RIGHT | [no text] |
| 70 | 1st decoder, output 5 | A9Q6 | A9J2-6 | 45 | 1 LEFT & BOTTOM | [no text] |
| 71 | 1st decoder, output 6 | A9Q7 | A9J2-5 | 60 | 5 TOP & LEFT | [no text] |
| 81 | 2nd decoder, output 0 | A9Q8 | A9J2-14 | 12 | 2ND TOP LANE ARROW & #3 TOP LANE | 2ND TOP LANE ARROW & 3 TOP LANE |
| 82 | 2nd decoder, output 1 | A9Q9 | A9J2-11 | 18 | 6TH TOP LANE ARROW | 6TH TOP LANE ARROW |
| 83 | 2nd decoder, output 2 | A9Q10 | A9J2-15 | 52 | SHOOTER PLUNGER | SHOOTER PLUNGER |
| 84 | 2nd decoder, output 3 | A9Q11 | A9J2-18 | 57 | 2 TOP & RIGHT | [no text] |
| 85 | 2nd decoder, output 4 | A9Q12 | A9J2-17 | 43 | 6 BOTTOM & RIGHT | [no text] |
| 86 | 2nd decoder, output 5 | A9Q13 | A9J2-13 | 40 | 2 LEFT & BOTTOM | [no text] |
| 87 | 2nd decoder, output 6 | A9Q14 | A9J2-12 | 62 | 6 TOP & LEFT | [no text] |
| 97 | 3rd decoder, output 0 | A9Q15 | A9J3-8 | 13 | 3RD TOP LANE ARROW & #4 TOP LANE | 3RD TOP LANE ARROW & 4 TOP LANE |
| 98 | 3rd decoder, output 1 | A9Q16 | A9J3-3 | 20 | 7TH TOP LANE ARROW & STORAGE MEMORY LANE | 7TH TOP LANE ARROW & STORAGE MEMORY LANE |
| 99 | 3rd decoder, output 2 | A9Q17 | A9J3-9 | 53 | 3X VECTORSCAN | 3X VECTOR SCAN |
| 100 | 3rd decoder, output 3 | A9Q18 | A9J3-11 | 70 | 3 TOP & RIGHT | [no text] |
| 101 | 3rd decoder, output 4 | A9Q19 | A9J3-10 | 25 | 7 BOTTOM & RIGHT | [no text] |
| 102 | 3rd decoder, output 5 | A9Q20 | A9J3-7 | 82 | 3 LEFT & BOTTOM | [no text] |
| 103 | 3rd decoder, output 6 | A9Q21 | A9J3-4 | 95 | 7 TOP & LEFT | [no text] |
| 113 | 4th decoder, output 0 | A9Q22 | A9J3-15 | 14 | 4TH TOP LANE ARROW & #5 TOP LANE | 4TH TOP LANE ARROW & 5 TOP LANE |
| 114 | 4th decoder, output 1 | A9Q23 | A9J3-12 | 21 | 8TH TOP LANE RED ARROW & STOR.MEMORY LANE | 8TH TOP LANE RED ARROW & STORAGE MEMORY LANE |
| 115 | 4th decoder, output 2 | A9Q24 | A9J3-16 | 56 | 2X VECTORSCAN | 2X VECTOR SCAN |
| 116 | 4th decoder, output 3 | A9Q25 | A9J3-18 | 72 | 4 TOP & RIGHT | [no text] |
| 117 | 4th decoder, output 4 | A9Q26 | A9J3-17 | 38 | 8 BOTTOM & RIGHT | [no text], wire N/U |
| 118 | 4th decoder, output 5 | A9Q27 | A9J3-14 | 27 | 4 LEFT & BOTTOM | [no text] |
| 119 | 4th decoder, output 6 | A9Q28 | A9J3-13 | 96 | 8 TOP & LEFT | [no text] |

Output 7 of each decoder is N/U. The board has 28 SCRs, MCR-106 (E-585-29). Pins J2-1, J2-2, J2-16 and J3-1 are N/U, J2-3 and J3-2 are keys, and J3-5, J3-6, J3-19 and J3-20 are ground.

## Input plug J1

| pin | wire | to | signal |
| --- | --- | --- | --- |
| 1 | 13 | A5J4-15 | AD1 |
| 2 | 32 | A5J4-14 | AD0 |
| 3 | 90 | A4J1-8 | LAMP STROBE |
| 4 | 45 | A5J4-16 | AD2 |
| 5 | (none) | [blank] | [blank] |
| 6 | (none) | KEY | KEY |
| 7 | 23 | A5J4-6 | PD1 |
| 8 | 63 | A5J4-7 | PD0 |
| 9 | 71 | A5J4-5 | PD2 |
| 10 | 74 | A5J4-4 | PD3 |
| 11 | 84 | A5J4-3 | +5 |
| 12 | (none) | [blank] | [blank] |
| 13 | (none) | [blank] | [blank] |
| 14 | (none) | [blank] | [blank] |
| 15 | 58 | A5J4-11 | GND |

## Door frame chart, LOOKING AT BACKSIDE OF GLASS

Each side of the frame has eight numbered bulbs on the common wire 20.

| side | bulb order | wires |
| --- | --- | --- |
| top | 1 to 8 | 80, 57, 70, 72, 60, 62, 95, 96 |
| right | 1 to 8 | 80, 57, 70, 72, 54, 43, 25, 38 |
| bottom | 8 to 1 | 38, 25, 43, 54, 27, 82, 40, 45 |
| left | 8 to 1 | 96, 95, 62, 60, 27, 82, 40, 45 |

So each of the sixteen wires lights one bulb on each of two sides.

## TOP (LOOKING AT BACKSIDE OF INSERT)

The chart shows the CENTER RING of 8 bulbs on wires 10 and 83, and 18 G.I. bulbs between wire 70 and the wires 40 and 50.

## Flasher plugs in the back box

| board | pin | wire | to |
| --- | --- | --- | --- |
| G.I. FLASHER DRIVER J1 | 1 | (none) | N/U |
| G.I. FLASHER DRIVER J1 | 2 | 20 | A2J1-5 |
| G.I. FLASHER DRIVER J1 | 3 | 43 | A5J3-26 |
| G.I. FLASHER DRIVER J1 | 4 | 15 | TRIAC GATE (MOUNTED ON POWER MODULE) |
| G.I. FLASHER DRIVER J1 | 5 | (none) | KEY |
| G.I. FLASHER DRIVER J1 | 6 | 85 | GND A2J1-9 |
| LAMP FLASHER DRIVER J1 | 1 | 83 | TO CENTER RING LITES |
| LAMP FLASHER DRIVER J1 | 2 | 20 | A2J1-5 |
| LAMP FLASHER DRIVER J1 | 3 | 58 | A5J1-18 |
| LAMP FLASHER DRIVER J1 | 4 | (none) | N/U |
| LAMP FLASHER DRIVER J1 | 5 | (none) | KEY |
| LAMP FLASHER DRIVER J1 | 6 | 85 | GND |

The loads "G.I. FLASHER LITE" on wire 43 and "LAMP FLASHER LITE" on wire 58 go to A2J1-5.

## The decoders' selectors

The interrupt routine of the ROM strobes selectors 0 to 7 and no others (tools/seeds/bally/vector-1981-auxiliary-lamp-scan.json). The decoders take three bits, and PinMAME keeps the fourth. So the public numbers 73 to 80, 89 to 96, 105 to 112 and 121 to 128 never change.
