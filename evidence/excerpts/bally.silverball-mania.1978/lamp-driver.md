# Silverball Mania lamp driver outputs

Sources: manual PDF page 42, A5 lamp driver schematic W-1182-21 revision c (decoder, SCR and connector of each output); page 44, plug-connector sheet W-1187-17c, LAMP DRIVER A5 block; page 43, lamp list of the playfield sheet W-1192-17c. The three agree on every pin and wire. A letter in square brackets is the one the sheet marks above and below in MANIA.

The public column is not printed: public = 16 × decoder + output + 1, with U1 as decoder 0. Output 15 of each decoder is not connected, so 16, 32, 48 and 64 have no lamp.

| public | decoder output | SCR | connector | wire | printed function | second branch, N/U |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | U1:0 | A5Q14 | A5J1-18 | 58 | "S" CENTER |  |
| 2 | U1:1 | A5Q12 | A5J1-19 | 60 | "E" CENTER |  |
| 3 | U1:2 | A5Q13 | A5J1-17 | 57 | 2nd "L" CENTER |  |
| 4 | U1:3 | A5Q8 | A5J1-23 | 56 | "N" CENTER |  |
| 5 | U1:4 | A5Q9 | A5J1-14 | 54 | TOP "S" TARGET |  |
| 6 | U1:5 | A5Q10 | A5J1-15 | 13 | LEFT "E" TARGET |  |
| 7 | U1:6 | A5Q11 | A5J1-16 | 12 | UPPER "L" SIDE TAR. |  |
| 8 | U1:7 | A5Q4 | A5J1-28 | 78 | CENTER "N" TARGET |  |
| 9 | U1:8 | A5Q1 | A5J1-24 | 50 | TOP CENTER R.O. LANE |  |
| 10 | U1:9 | A5Q2 | A5J1-25 | 90 | 2X BONUS |  |
| 11 | U1:10 | A5Q3 | A5J1-26 and A5J2-21 | 91 and 47 | 5X BONUS / SHOOT AGAIN |  |
| 12 | U1:11 | A5Q7 | A5J2-13 | 53 | 2nd "L" ON INSERT | A5J1-27 |
| 13 | U1:12 | A5Q16 | A5J2-22 | 62 | BALL IN PLAY |  |
| 14 | U1:13 | A5Q5 | A5J2-16 | 34 | "S" ON INSERT |  |
| 15 | U1:14 | A5Q6 | A5J2-14 | 12 | "E" ON INSERT |  |
| 17 | U2:0 | A5Q29 | A5J1-1 | 41 | "I" CENTER |  |
| 18 | U2:1 | A5Q27 | A5J1-9 | 52 | "R" CENTER |  |
| 19 | U2:2 | A5Q28 | A5J1-8 | 51 | 3rd "L" CENTER |  |
| 20 | U2:3 | A5Q35 | A5J1-3 | 45 | MAN[I]A CENTER |  |
| 21 | U2:4 | A5Q34 | A5J1-2 | 43 | TOP "I" TARGET |  |
| 22 | U2:5 | A5Q22 | A5J1-10 | 23 | LEFT "R" TARGET |  |
| 23 | U2:6 | A5Q26 | A5J1-7 | 34 | LOWER "L" SIDE TAR. |  |
| 24 | U2:7 | A5Q25 | A5J1-6 | 25 | RIGHT "I" RETURN R.O. |  |
| 25 | U2:8 | A5Q24 | A5J1-5 | 48 | BOTTOM KICKER UP(2) |  |
| 26 | U2:9 | A5Q17 | A5J1-11 | 65 | 3X BONUS |  |
| 27 | U2:10 | A5Q23 | A5J2-8 | 93 | MATCH | A5J1-4 |
| 28 | U2:11 | A5Q21 | A5J2-12 | 61 | 3rd "L" ON INSERT | A5J1-12 |
| 29 | U2:12 | A5Q15 | A5J2-23 | 97 | HIGH SCORE TO DATE |  |
| 30 | U2:13 | A5Q18 | A5J2-20 | 35 | "I" ON INSERT |  |
| 31 | U2:14 | A5Q19 | A5J2-15 | 23 | "R" ON INSERT |  |
| 33 | U3:0 | A5Q36 | A5J3-26 | 38 | 1st "L" CENTER |  |
| 34 | U3:1 | A5Q38 | A5J3-25 | 36 | "B" CENTER |  |
| 35 | U3:2 | A5Q44 | A5J3-19 | 67 | "M" CENTER |  |
| 36 | U3:3 | A5Q49 | A5J3-17 | 27 | MANI[A] CENTER |  |
| 37 | U3:4 | A5Q48 | A5J3-16 | 25 | TOP "L" TARGET |  |
| 38 | U3:5 | A5Q37 | A5J3-23 | 98 | LEFT "B" TARGET |  |
| 39 | U3:6 | A5Q32 | A5J3-27 | 40 | "M" LEFT OUT R.O. |  |
| 40 | U3:7 | A5Q20 | A5J1-13 | 96 | "A" RIGHT OUT R.O. |  |
| 41 | U3:8 | A5Q42 | A5J3-21 | 30 | 30K BONUS |  |
| 42 | U3:9 | A5Q41 | A5J3-20 | 64 | 4X BONUS |  |
| 43 | U3:10 | A5Q40 | A5J3-22 | 23 | S.P. SHOOTS AGAIN | A5J2-9 |
| 44 | U3:11 | A5Q39 | A5J3-24 | 72 | X BALL ARROW | A5J2-4 |
| 45 | U3:12 | A5Q33 | A5J2-11 | 95 | GAME OVER |  |
| 46 | U3:13 | A5Q30 | A5J2-6 | 85 | 1st "L" ON INSERT |  |
| 47 | U3:14 | A5Q31 | A5J2-2 | 20 | "B" ON INSERT |  |
| 49 | U4:0 | A5Q57 | A5J3-1 | 10 | "V" CENTER |  |
| 50 | U4:1 | A5Q50 | A5J3-12 | 21 | "A" CENTER |  |
| 51 | U4:2 | A5Q51 | A5J3-15 | 53 | M[A]NIA CENTER |  |
| 52 | U4:3 | A5Q54 | A5J3-11 | 20 | TOP L & R R.O. LANE |  |
| 53 | U4:4 | A5Q55 | A5J3-9 | 15 | TOP "V" TARGET |  |
| 54 | U4:5 | A5Q60 | A5J3-3 | 81 | RIGHT "A" TARGET |  |
| 55 | U4:6 | A5Q59 | A5J3-4 | 14 | "A" LEFT RETURN R.O. |  |
| 56 | U4:7 | A5Q58 | A5J3-2 | 95 | RIGHT SPINNER |  |
| 57 | U4:8 | A5Q56 | A5J3-10 | 91 | 30K & SILVERBALL SPECIAL |  |
| 58 | U4:9 | A5Q46 | A5J3-18 | 56 | KICKER SPC'L. W/L |  |
| 59 | U4:10 | A5Q52 | A5J3-13 | 13 | CREDIT INDICATOR | A5J2-5 |
| 60 | U4:11 | A5Q53 | A5J3-14 | 84 | LEFT SPINNER | A5J2-3 |
| 61 | U4:12 | A5Q47 | A5J2-10 | 98 | TILT |  |
| 62 | U4:13 | A5Q43 | A5J2-7 | 91 | "V" ON INSERT |  |
| 63 | U4:14 | A5Q45 | A5J2-1 | 60 | "A" ON INSERT |  |

Public 11 feeds two lamps through two plugs: the 5X BONUS insert (J1-26) and SHOOT AGAIN on the back glass (J2-21). The playfield sheet prints (2) for BOTTOM KICKER UP and draws one lamp symbol. TOP L & R R.O. LANE and 30K & SILVERBALL SPECIAL name two inserts each.

All three sheets print 30K BONUS at J3-21 (public 41) and 30K & SILVERBALL SPECIAL at J3-10 (public 57). The playfield has a 15 THOUSAND and a 30 THOUSAND insert. The rules (page 8) light 15,000 on the first completion and 30,000 on the second, and the ROM lights 41 on the first completion and exchanges it for 57 on the second. So 41 is the 15,000 insert, and its printed name is a misprint.

## Complete plugs

### J1

| pin | wire | printed |
| --- | --- | --- |
| 1 | 41 | "I" CENTER |
| 2 | 43 | TOP "I" TARGET |
| 3 | 45 | MAN[I]A CENTER |
| 4 | 35 | N/U |
| 5 | 48 | BOTTOM KICKER UP(2) |
| 6 | 25 | RIGHT "I" RETURN R.O. |
| 7 | 34 | LOWER "L" SIDE TAR. |
| 8 | 51 | 3rd "L" CENTER |
| 9 | 52 | "R" CENTER |
| 10 | 23 | LEFT "R" TARGET |
| 11 | 65 | 3X BONUS |
| 12 | 61 | N/U |
| 13 | 96 | "A" RIGHT OUT R.O. |
| 14 | 54 | TOP "S" TARGET |
| 15 | 13 | LEFT "E" TARGET |
| 16 | 12 | UPPER "L" SIDE TAR. |
| 17 | 57 | 2nd "L" CENTER |
| 18 | 58 | "S" CENTER |
| 19 | 60 | "E" CENTER |
| 20 | (none) | KEY |
| 21 | (none) | N/U |
| 22 | (none) | N/U |
| 23 | 56 | "N" CENTER |
| 24 | 50 | TOP CENTER R.O. LANE |
| 25 | 90 | 2X BONUS |
| 26 | 91 | 5X BONUS |
| 27 | 53 | N/U |
| 28 | 78 | CENTER "N" TARGET |

### J2

| pin | wire | printed |
| --- | --- | --- |
| 1 | 60 | "A" ON INSERT |
| 2 | 20 | "B" ON INSERT |
| 3 | 84 | N/U |
| 4 | 72 | N/U |
| 5 | (none) | N/U |
| 6 | 85 | 1st "L" ON INSERT |
| 7 | 91 | "V" ON INSERT |
| 8 | 93 | MATCH |
| 9 | (none) | N/U |
| 10 | 98 | TILT |
| 11 | 95 | GAME OVER |
| 12 | 61 | 3rd "L" ON INSERT |
| 13 | 53 | 2nd "L" ON INSERT |
| 14 | 12 | "E" ON INSERT |
| 15 | 23 | "R" ON INSERT |
| 16 | 34 | "S" ON INSERT |
| 17 | (none) | N/U |
| 18 | (none) | KEY |
| 19 | (none) | N/U |
| 20 | 35 | "I" ON INSERT |
| 21 | 47 | SHOOT AGAIN |
| 22 | 62 | BALL IN PLAY |
| 23 | 97 | HIGH SCORE TO DATE |

### J3

| pin | wire | printed |
| --- | --- | --- |
| 1 | 10 | "V" CENTER |
| 2 | 95 | RIGHT SPINNER |
| 3 | 81 | RIGHT "A" TARGET |
| 4 | 14 | "A" LEFT RETURN R.O. |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | KEY |
| 9 | 15 | TOP "V" TARGET |
| 10 | 91 | 30K & SILVERBALL SPECIAL |
| 11 | 20 | TOP L & R R.O. LANE |
| 12 | 21 | "A" CENTER |
| 13 | 13 | CREDIT INDICATOR |
| 14 | 84 | LEFT SPINNER |
| 15 | 53 | M[A]NIA CENTER |
| 16 | 25 | TOP "L" TARGET |
| 17 | 27 | MANI[A] CENTER |
| 18 | 56 | KICKER SPC'L. W/L |
| 19 | 67 | "M" CENTER |
| 20 | 64 | 4X BONUS |
| 21 | 30 | 30K BONUS |
| 22 | 23 | S.P. SHOOTS AGAIN |
| 23 | 98 | LEFT "B" TARGET |
| 24 | 72 | X BALL ARROW |
| 25 | 36 | "B" CENTER |
| 26 | 38 | 1st "L" CENTER |
| 27 | 40 | "M" LEFT OUT R.O. |
| 28 | (none) | N/U |

The switched illumination bus is 5.4 VDC on wire 20: A2J1-7 to the playfield and A2J3-6 to the back box.
