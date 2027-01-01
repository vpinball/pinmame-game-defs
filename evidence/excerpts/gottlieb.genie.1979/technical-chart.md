# Genie technical chart: complete factual tables

Source: Inkochnito, hosted by Pinball Rebel, `Gottlieb_Genie_Tech_Chart.pdf`, one page, SHA-256
`f624c480f9760e8da740e7bf8bc58dbeac3105103dfef0f85202da47ac05fac9`. Transcribed by a curator from the
rendered page and compared with its text layer on 2027-01-01. This is an enthusiast's redrawing, not a factory
print. `factory-drawings.md` holds the factory's own sheets, against which the curator script checks every pin,
transistor and wire.

Whitespace and curly/straight quotes are normalized. `[blank]` is an empty printed cell. The connectors and wires of
the strobes and returns stand in merged row and column headers on the page and are given once here. Descriptions and
wires of the cells are printed one by one and transcribed literally, repeated values included.

## Fuse List

| Wire in | Value | Wire out | description | location |
| --- | --- | --- | --- | --- |
| Blk-Red-Red (022) | 5 Amp Slo-Blo | Blk-Brn-Brn (011) | 115V Primary Fuse | Bottom Board |
| [merged with the row above: Blk-Red-Red (022)] | 2½ Amp Slo-Blo | [merged with the row above: Blk-Brn-Brn (011)] | 230V Primary Fuse | Bottom Board |
| Blk-Orn-Orn (033) | 1 Amp Slo-Blo | Brn | Small transformer primary fuse | Bottom Board |
| Yel-Blk-Blk (400) | 1 Amp Slo-Blo | Yel-Yel-Yel (444) | Sound Board Fuse | Bottom Board |
| Yel-Blu-Blu (466) | ¼ Amp Slo-Blo | Grn-Blk-Blk (500) | Displays 69VAC | Bottom Board |
| Blk-Blu-Blu (066) | 5 Amp Slo-Blo | Red-Slt-Slt (288) | Coils 25VAC | Bottom Board |
| Orn-Blk-Blk (300) | 5 Amp Slo-Blo | Orn-Brn-Brn (311) | Controlled lamps 8VAC | Bottom Board |
| Red-Blu-Blu (266) | 10 Amp | Red-Orn-Orn (233) | G.I. Playfield (via Tilt Relay) & Coin Chute 6VAC | Bottom Board |
| Red-Blu-Blu (266) | 12 Amp | Red-Red-Red (222) | G.I. Name & Scene Lights 6VAC | Bottom Board |
| [one blank cell merged across the row] | | | | |
| Red-Pur-Pur (277) | 2 Amp Slo-Blo | Red-Red-Red (222) | 4-Drop Target Bank Reset | Playfield |
| [merged with the row above: Red-Pur-Pur (277)] | [merged with the row above: 2 Amp Slo-Blo] | [merged with the row above: Red-Red-Red (222)] | 7-Drop Target Bank Reset | [merged with the row above: Playfield] |

## Switch Matrix

| Return header | Connector | Wire |
| --- | --- | --- |
| RETURN 0 | A1J7-12 & A1J6-3 | Blk-Blu-Blu (066) |
| RETURN 1 | A1J7-13 | Brn-Blk-Blk (100) |
| RETURN 2 | A1J7-14 | Brn-Red-Red (122) |
| RETURN 3 | A1J7-17 | Brn-Orn-Orn (133) |
| RETURN 4 | A1J7-16 | Brn-Yel-Yel (144) |
| RETURN 5 | A1J7-15 | Brn-Grn-Grn (155) |
| RETURN 6 | A1J7-11 | Brn-Blu-Blu (166) |
| RETURN 7 | A1J7-10 | Orn-Blu-Blu (366) |

| Strobe header | Connector(s) | Wire |
| --- | --- | --- |
| STROBE 0 | A1J7-2; A1J6-8 | Blk-Brn-Brn (011) |
| STROBE 1 | A1J7-3; A1J6-4 | Blk-Red-Red (022) |
| STROBE 2 | A1J7-4; A1J6-5 | Blk-Orn-Orn (033) |
| STROBE 3 | A1J7-7; A1J6-6 | Blk-Yel-Yel (044) |
| STROBE 4 | A1J7-6; [blank] | Blk-Grn-Grn (055) |

| Printed switch | Description | Cell wire |
| --- | --- | --- |
| SW.00 | Test Button | Brn-Blk-Blk (100) |
| SW.10 | "A" Rollover (2) | Red-Blk-Blk (200) |
| SW.20 | #1 Yellow Drop Target | Orn-Pur-Pur (377) |
| SW.30 | #1 Red Drop Target | Orn-Blk-Blk (300) |
| SW.40 | Special Target | Blk-Pur-Pur (077) |
| SW.50 | 10 Point Contacts (10) | Blk-Orn-Orn (033) |
| SW.60 | #5 Red Drop Target | Orn-Yel-Yel (344) |
| SW.70 | #2 White Drop Target | Red-Yel-Yel (244) |
| SW.01 | #1 Coin Chute | Brn-Red-Red (122) |
| SW.11 | "B" Rollover (2) | Red-Brn-Brn (211) |
| SW.21 | #2 Yellow Drop Target | Yel-Pur-Pur (477) |
| SW.31 | #3 Red Drop Target | Orn-Brn-Brn (311) |
| SW.41 | Kickout Hole | Brn-Brn-Brn (111) |
| SW.51 | Right Extra Ball Target | Pur-Blu-Blu (766) |
| SW.61 | #7 Red Drop Target | Orn-Grn-Grn (355) |
| SW.71 | #4 White Drop Target | Red-Grn-Grn (255) |
| SW.02 | #2 Coin Chute | Brn-Orn-Orn (133) |
| SW.12 | Not Used | [blank] |
| SW.22 | Not Used | [blank] |
| SW.32 | Not Used | [blank] |
| SW.42 | Not Used | [blank] |
| SW.52 | Not Used | [blank] |
| SW.62 | Not Used | [blank] |
| SW.72 | Not Used | [blank] |
| SW.03 | Replay Button | Brn-Yel-Yel (144) |
| SW.13 | "C" Rollover (2) | Red-Red-Red (222) |
| SW.23 | #3 Yellow Drop Target | Grn-Pur-Pur (577) |
| SW.33 | Spin Target | Orn-Blu-Blu (366) |
| SW.43 | Bottom Pop Bumper | Grn-Grn-Grn (555) |
| SW.53 | Top Rollover Buttons (3), Top Pop Bumpers (2) | Brn-Pur-Pur (177) |
| SW.63 | 500 & Add Bonus Rollovers (3), Center Target | Brn-Red-Red (122) |
| SW.73 | Outside Rollovers (3) | Blk-Blu-Blu (066) |
| SW.04 | Tilt | Blu-Blu-Blu (666) |
| SW.14 | "C" Rollover (2) | Red-Orn-Orn (233) |
| SW.24 | #4 Yellow Drop Target | Blu-Pur-Pur (677) |
| SW.34 | Not Used | [blank] |
| SW.44 | Left Extra Ball Target | Orn-Orn-Orn (333) |
| SW.54 | 3000 Point Rollovers (2) | Brn-Orn-Orn (133) |
| SW.64 | Bottom Rollover Buttons (2) | Brn-Blk-Blk (100) |
| SW.74 | #5 White Drop Target | Red-Blu-Blu (266) |

Both SW.13 and SW.14 are printed "C". The factory's own sheet C-19273 has "C" and "D" there, and "#6 White" where this chart
prints "#5 White" at SW.74; it also prints wire 866 for the spin target, not 366.

No STROBE 5 region, special-input row, DIP descriptions or switch construction symbols are printed. Omission is not a
printed Not Used claim.

## Lamps and solenoids

| transistor | connector | code | description | wire code | wire color | transistor type |
| --- | --- | --- | --- | --- | --- | --- |
| Q01 | J5-18 | L01 | Game Over Relay (Q) | 400 | Yel-Blk-Blk | MPS-U45 |
| Q Relay | [blank] | [blank] | Match / Game Over Light | 366 | Orn-Blu-Blu | [blank] |
| Q Relay | [blank] | [blank] | Ball in Play | 255 | Red-Grn-Grn | [blank] |
| Q02 | J5-19 | L02 | Tilt Relay (T) | 411 | Yel-Brn-Brn | MPS-U45 |
| T Relay | [blank] | [blank] | Tilt Light | 822 | Slt-Red-Red | [blank] |
| Q03 | J5-17 | L03 | High Game to Date | 422 | Yel-Red-Red | MPS-U45 |
| Q04 | J5-15 | L04 | Same Player Shoot Again | 433 | Yel-Orn-Orn | MPS-U45 |
| Q05 | J5-13 | L05 | Spin Target | 455 | Yel-Grn-Grn | MPS-A13 |
| Q06 | J5-14 | L06 | Advance Multiplier | 466 | Yel-Blu-Blu | MPS-A13 |
| Q07 | J5-12 | L07 | Bottom "D" Rollover | 500 | Grn-Blk-Blk | MPS-A13 |
| Q08 | J5-11 | L08 | Bottom "C" Rollover | 511 | Grn-Brn-Brn | MPS-A13 |
| Q09 | J5-9 | L09 | Bottom "A" Rollover | 522 | Grn-Red-Red | MPS-A13 |
| Q10 | J5-10 | L10 | Bottom "B" Rollover | 533 | Grn-Orn-Orn | MPS-A13 |
| Q11 | J5-8 | L11 | Left "Extra Ball" | 544 | Grn-Yel-Yel | MPS-A13 |
| Q12 | J5-7 | L12 | 5000 When Lit | 566 | Grn-Blu-Blu | MPS-A13 |
| Q13 | J5-5 | L13 | Top "C" Rollover | 600 | Blu-Blk-Blk | MPS-A13 |
| Q14 | J5-6 | L14 | Top "D" Rollover | 611 | Blu-Brn-Brn | MPS-A13 |
| Q15 | J5-4 | L15 | Top "B" Rollover | 622 | Blu-Red-Red | MPS-A13 |
| Q16 | J5-3 | L16 | Top "A" Rollover | 633 | Blu-Orn-Orn | MPS-A13 |
| Q17 | J5-1 | L17 | Special | 644 | Blu-Yel-Yel | MPS-A13 |
| Q18 | J5-2 | L18 | Score Bonus When Lit | 655 | Blu-Grn-Grn | MPS-A13 |
| Q19 | J3-20 | L19 | 5X Bonus | 700 | Pur-Blk-Blk | MPS-A13 |
| Q20 | J3-18 | L20 | 4X Bonus | 711 | Pur-Brn-Brn | MPS-A13 |
| Q21 | J3-16 | L21 | 2X Bonus | 722 | Pur-Red-Red | MPS-A13 |
| Q22 | J3-17 | L22 | 3X Bonus | 733 | Pur-Orn-Orn | MPS-A13 |
| Q23 | J3-15 | L23 | 1000 Bonus | 744 | Pur-Yel-Yel | MPS-A13 |
| Q24 | J3-14 | L24 | 2000 Bonus | 755 | Pur-Grn-Grn | MPS-A13 |
| Q33 | J3-12 | L25 | 3000 Bonus | 800 | Slt-Blk-Blk | MPS-A13 |
| Q34 | J3-13 | L26 | 4000 Bonus | 811 | Slt-Brn-Brn | MPS-A13 |
| Q35 | J3-11 | L27 | 5000 Bonus | 822 | Slt-Red-Red | MPS-A13 |
| Q36 | J3-9 | L28 | 6000 Bonus | 833 | Slt-Orn-Orn | MPS-A13 |
| Q37 | J3-7 | L29 | 7000 Bonus | 844 | Slt-Yel-Yel | MPS-A13 |
| Q38 | J3-8 | L30 | 8000 Bonus | 855 | Slt-Grn-Grn | MPS-A13 |
| Q39 | J3-6 | L31 | 9000 Bonus | 111 | Brn-Brn-Brn | MPS-A13 |
| Q40 | J3-5 | L32 | 10,000 Bonus | 333 | Orn-Orn-Orn | MPS-A13 |
| Q41 | J3-4 | L33 | 20,000 Bonus | 444 | Yel-Yel-Yel | MPS-A13 |
| Q42 | J3-3 | L34 | Not Used | 555 | Grn-Grn-Grn | MPS-A13 |
| Q43 | J3-2 | L35 | Not Used | 666 | Blu-Blu-Blu | MPS-A13 |
| Q44 | J3-1 | L36 | Right "Extra Ball" | 777 | Pur-Pur-Pur | MPS-A13 |
| Q32 | J4-6 | Solenoid 1 | Outhole Kicker | 200 | Red-Blk-Blk | 2N6043 |
| Q25 | J2-1 | Solenoid 2 | Knocker | 211 | Red-Brn-Brn | 2N6043 |
| Q26 | J2-2 | Solenoid 3 | 10's chime | 311 | Orn-Brn-Brn | 2N6043 |
| Q27 | J2-3 | Solenoid 4 | 100's chime | 244 | Red-Yel-Yel | 2N6043 |
| Q28 | J2-4 | Solenoid 5 | 1000's chime | 255 | Red-Grn-Grn | 2N6043 |
| Q31 | J4-5 | Solenoid 6 | Kickout Hole | 266 | Red-Blu-Blu | 2N6043 |
| Q30 | J4-4 | Solenoid 7 | 4-Drop Target Bank Reset | 300 | Orn-Blk-Blk | 2N6043 |
| Q29 - Q45 | J4-2 | Solenoid 8 | 7-Drop Target Bank Reset | 311 | Orn-Brn-Brn | MPS-U45 - 2N3055 |

## Solenoids

| [blank] | Solenoid description | Solenoid Type | Power Wire | Fuse | Transfer Wire | Coil Wire Color | Connector | Driver Transistor | Transistor Type | Coil Type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L01 | Game Over Relay | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Yel-Blk-Blk (400) | A3J5-18 | Q01 | MPS-U45 | A-16890 |
| L02 | Tilt Relay | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Yel-Brn-Brn (411) | A3J5-19 | Q02 | MPS-U45 | A-16890 |
| Sol. 1 | Outhole | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Red-Blk-Blk (200) | A3J4-6 | Q32 | 2N6043 | A-16570 |
| Sol. 2 | Knocker | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Red-Brn-Brn (211) | A3J2-1 | Q25 | 2N6043 | A-5195 |
| Sol. 3 | 10's chime | Controlled | [blank] | [blank] | [blank] | Orn-Brn-Brn (311) | A3J2-2 | Q26 | 2N6043 | Sound Board |
| Sol. 4 | 100's chime | Controlled | [blank] | [blank] | [blank] | Red-Yel-Yel (244) | A3J2-3 | Q27 | 2N6043 | Sound Board |
| Sol. 5 | 1000's chime | Controlled | [blank] | [blank] | [blank] | Red-Grn-Grn (255) | A3J2-4 | Q28 | 2N6043 | Sound Board |
| Sol. 6 | Kickout Hole | Controlled | Red-Pur-Pur (277) | [blank] | [blank] | Red-Blu-Blu (266) | A3J4-5 | Q31 | 2N6043 | A-16570 |
| Sol. 7 | 4-Drop Target Bank Reset | Controlled | Red-Pur-Pur (277) | 2 Amp Slo-Blo | Brn-Slt-Slt (188) | Orn-Blk-Blk (300) | A3J4-4 | Q30 | 2N6043 | A-18318 |
| Sol. 8 | 7-Drop Target Bank Reset | Controlled | [merged with the row above: Red-Pur-Pur (277)] | [merged with the row above: 2 Amp Slo-Blo] | [merged with the row above: Brn-Slt-Slt (188)] | Orn-Brn-Brn (311) | A3J4-2 | Q29 - Q45 | MPS-U45 - 2N3055 | A-18102 (2) |
| [blank] | Kicking Rubber | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-5194 |
| [blank] | Top Left Pop Bumper | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-1496 |
| [blank] | Top Right Pop Bumper | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-1496 |
| [blank] | Bottom Pop Bumper | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-5194 |
| [blank] | Coin Lockout | Directly | Red-Pur-Pur (277) | [blank] | [blank] | [blank] | A6J1-11 | Directly wired to ground | [blank] | A-16890 |
| [blank] | Top Left Flipper | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Lower Flipper | [blank] | A-17875 |
| [blank] | Top Right Flipper | Directly | Orn-Red-Red (322) | [blank] | [blank] | [blank] | [blank] | Lower Flipper | [blank] | A-17875 |
| [blank] | Bottom Left Flipper | Directly | Orn-Yel-Yel (344) | [blank] | [blank] | [blank] | A6J5-4 | Button | [blank] | A-17875 |
| [blank] | Bottom Right Flippers | Directly | Orn-Grn-Grn (355) | [blank] | [blank] | [blank] | A6J5-5 | Button | [blank] | A-17875 (2) |

Transcriber's note, not on the chart: the fuse list gives the wire behind the fuse of the two bank resets as 222, the solenoid
table as 188. The factory's sheet C-19271 has 188.
