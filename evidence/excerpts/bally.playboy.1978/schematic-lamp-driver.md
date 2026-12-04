# Playboy - A5 lamp driver schematic, connector function lists

Transcribed from `Bally_1978_Playboy_Schematics.pdf`, PDF page 2, "A5 LAMP DRIVER SCHEMATIC", "PLAYBOY", part no. W-1182-11c (title block: game "#1116-E"), read from native-resolution crops of the ~320 dpi scan. The sheet draws the four MC14514CP decoders U1-U4 (E-620-37) driving the SCRs (Q1-Q60) and brings their outputs to connectors J1 and J3 ("TO PLAYFIELD") and J2 ("TO BACK BOX"). The three connector lists are transcribed whole, in the order the sheet prints them (top to bottom), with the pin number first. The sheet prints a number sign before the key-lane, key-target and player numbers; it is kept as `#`. The sheet's SCR-to-pin wiring is a drawing: it is not transcribed whole, but the SCRs that reach an N/U pin, Shoot Again or S.P.S.A. are listed under "SCR branches" below. Those routes were followed wire by wire over the scan with a line-following script and checked by eye on zoomed crops, a line crossing another without a junction dot being taken as not connected.

## J1 (TO PLAYFIELD)

| pin | function |
| ---: | --- |
| 22 | N/U |
| 21 | N/U |
| 20 | KEY |
| 18 | BONUS 1K |
| 19 | BONUS 5K |
| 17 | BONUS 9K |
| 23 | #1KEY LANE |
| 14 | #5KEY TARGET |
| 15 | GROTTO #1 |
| 16 | GROTTO #5 |
| 28 | MARCH TARGET |
| 24 | SEPTEMBER TARGET |
| 25 | N/U |
| 26 | N/U |
| 27 | N/U |
| 1 | BONUS 2K |
| 9 | BONUS 6K |
| 8 | BONUS 10K |
| 3 | #2 KEY LANE |
| 2 | GROTTO 25K |
| 10 | GROTTO #2 |
| 7 | 5X BONUS |
| 6 | MAY TARGET |
| 5 | R.O. BUTTON |
| 11 | N/U |
| 13 | JANUARY TARGET |
| 4 | N/U |
| 12 | N/U |

## J2 (TO BACK BOX)

| pin | function |
| ---: | --- |
| 21 | SHOOT AGAIN |
| 13 | N/U |
| 22 | BALL IN PLAY |
| 16 | #1 PLAYER |
| 14 | 1ST PLAYER UP |
| 8 | MATCH |
| 12 | N/U |
| 23 | HIGH SCORE TO DATE |
| 20 | #2 PLAYER |
| 15 | 2ND PLAYER UP |
| 11 | GAME OVER |
| 6 | #3 PLAYER |
| 2 | 3RD. PLAYER UP |
| 9 | N/U |
| 4 | N/U |
| 5 | N/U |
| 3 | N/U |
| 10 | TILT |
| 7 | #4 PLAYER |
| 1 | 4TH PLAYER UP |
| 17 | N/U |
| 18 | KEY |
| 19 | N/U |

## J3 (TO PLAYFIELD)

| pin | function |
| ---: | --- |
| 26 | BONUS 3K |
| 25 | BONUS 7K |
| 19 | BONUS 20K |
| 17 | #3 KEY LANE |
| 16 | 5000 ARROW |
| 23 | GROTTO #3 |
| 27 | 3X BONUS |
| 21 | SPECIAL ARROW |
| 20 | N/U |
| 22 | S.P. SHOOTS AGAIN |
| 24 | RIGHT OUTLANE |
| 1 | BONUS 4K |
| 12 | BONUS 8K |
| 15 | 5 KEYS SPECIAL |
| 11 | #4 KEY LANE |
| 9 | DROP TARGET SPECIAL |
| 3 | GROTTO #4 |
| 4 | 2X BONUS |
| 2 | JULY TARGET |
| 10 | E.B. ARROW |
| 18 | N/U |
| 13 | CREDIT INDICATOR |
| 14 | LEFT OUTLANE |
| 5 | N/U |
| 6 | N/U |
| 7 | N/U |
| 8 | KEY |
| 28 | N/U |

## SCR branches

Every SCR whose anode reaches a pin printed N/U, J2-21 (SHOOT AGAIN) or J3-22 (S.P. SHOOTS AGAIN), with every pin that SCR reaches. The SCR numbers are read from the labels beside each SCR; Q2 and Q3 are printed close together and are told apart by the anode row each label sits on.

| SCR | pins its anode reaches |
| --- | --- |
| Q2 | J1-25 (N/U) |
| Q3 | J1-26 (N/U), J2-21 (SHOOT AGAIN) |
| Q7 | J1-27 (N/U), J2-13 (N/U) |
| Q17 | J1-11 (N/U) |
| Q20 | J1-13 (JANUARY TARGET) |
| Q21 | J1-12 (N/U), J2-12 (N/U) |
| Q23 | J1-4 (N/U), J2-8 (MATCH) |
| Q39 | J3-24 (RIGHT OUTLANE), J2-4 (N/U) |
| Q40 | J3-22 (S.P. SHOOTS AGAIN), J2-9 (N/U) |
| Q41 | J3-20 (N/U) |
| Q46 | J3-18 (N/U) |
| Q52 | J3-13 (CREDIT INDICATOR), J2-5 (N/U) |
| Q53 | J3-14 (LEFT OUTLANE), J2-3 (N/U) |

Q20 is listed because its row was followed to J1-13 while checking the neighbouring N/U pins. The N/U pins J1-21, J1-22, J2-17, J2-19, J3-5, J3-6, J3-7 and J3-28 have no wire drawn to them, and the KEY pins J1-20, J2-18 and J3-8 none either.

## Notes printed on the sheet

> NOTES:
> 1.\* SCRs ARE MCR 106-1 (E-585-29) ALL OTHERS ARE 2N5060 (E-585-14) OR EQUIVALENTS.
> 2. ALL RESISTORS ARE 1/4W, ± 5%.
> 3. PREFIX ALL REFERENCE DESIGNATIONS WITH "A5".
> 4.\* INDICATES 'AID' TEST POINT

The SCR designators the sheet marks with two asterisks (the MCR 106-1 parts of note 1) are not tied to connector pins here, because that tie is the drawing's routing.
