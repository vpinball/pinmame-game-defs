# Sinbad technical chart: complete factual tables

Source: Inkochnito, hosted by Pinball Rebel, `Gottlieb_Sinbad_Tech_Chart.pdf`, one page, SHA-256
`de74aaecc5f360cedd19cd80f0fddb6571b235ddcb1766a21b763b6660e19d10`. Transcribed by a curator from the
rendered page and compared with its text layer on 2026-12-24. This is an enthusiast's redrawing, not a factory
print. `factory-drawings.md` holds the factory drawings of the two boards, against which the curator script
checks every pin and transistor.

Quotes and wire spelling follow the page, "Margenta" included; whitespace and curly/straight quotes are normalized.
`[blank]` is an empty printed cell. The connectors and wires of the strobes and returns stand in merged row and
column headers on the page and are given once here. Descriptions and wires of the cells are printed one by one and
transcribed literally, repeated values included.

## Fuse List

| Wire in | Value | Wire out | description | location |
| --- | --- | --- | --- | --- |
| Orn | 5 Amp Slo-Blo | Blu | 115V Primary Fuse | Bottom Board |
| [merged with the row above: Orn] | 2½ Amp Slo-Blo | [merged with the row above: Blu] | 230V Primary Fuse | Bottom Board |
| Wht-Yel | ¼ Amp Slo-Blo | Blu-Wht-Red | Displays 69VAC | Bottom Board |
| Yel | 5 Amp Slo-Blo | Red-Wht | Coils 25VAC | Bottom Board |
| Blu-Blk | 5 Amp Slo-Blo | Orn-Blk | Controlled lamps 8VAC | Bottom Board |
| Yel-Red | 7½ Amp | Brn-Red | G.I. Playfield (via Tilt Relay) & Coin Chute 6VAC | Bottom Board |
| Yel-Red | 10 Amp | Wht-Red | G.I. Name & Scene Lights 6VAC | Bottom Board |
| [one blank cell merged across the row] | | | | |
| Red | 2 Amp Slo-Blo | Orn-Blk | Red Target Bank Reset | Playfield |
| Red | 1 Amp Slo-Blo | Blu-Blk | Purple Target Bank Reset | Playfield |
| Red | 1 Amp Slo-Blo | Yel-Red | White & Yellow Target Bank Reset | Playfield |
| Red | ½ Amp Slo-Blo | ? | Out Hole | Playfield |

## Switch Matrix

| Return header | Connector | Wire |
| --- | --- | --- |
| RETURN 0 | A1J7-12 & A1J6-3 | Yellow |
| RETURN 1 | A1J7-13 | Blue-White |
| RETURN 2 | A1J7-14 | Orange-White |
| RETURN 3 | A1J7-17 | Brown-White |
| RETURN 4 | A1J7-16 | Green-White |
| RETURN 5 | A1J7-15 | Purple-White |
| RETURN 6 | A1J7-11 | Yellow-White |
| RETURN 7 | A1J7-10 | Yellow-Black |

| Strobe header | Connector(s) | Wire |
| --- | --- | --- |
| STROBE 0 | A1J7-2; A1J6-8 | Blue |
| STROBE 1 | A1J7-3; A1J6-4 | Orange |
| STROBE 2 | A1J7-4; A1J6-5 | Brown |
| STROBE 3 | A1J7-7; A1J6-6 | Green |
| STROBE 4 | A1J7-6; [blank] | Purple |

| Printed switch | Description | Cell wire |
| --- | --- | --- |
| SW.00 | Test Button | Blue-White |
| SW.10 | Swinging Target | Orange-Green |
| SW.20 | White Drop Target | Yellow-Blue |
| SW.30 | #1 Purple Drop Target | Orange-Black |
| SW.40 | Top and Left Yellow Rollover (2) | Yellow |
| SW.50 | #1 Red Drop Target | Brown-White |
| SW.60 | #3 Red Drop Target | Maroon-Yellow |
| SW.70 | Red Rollover | Margenta |
| SW.01 | #1 Coin Chute | Orange-White |
| SW.11 | Not Used | [blank] |
| SW.21 | #1 Yellow Drop Target | Orange-White |
| SW.31 | #2 Purple Drop Target | Brown-Black |
| SW.41 | White Rollover White Targets (2) | Black-White-Red |
| SW.51 | #2 Red Drop Target | Orange-White |
| SW.61 | #4 Red Drop Target | Maroon-Green |
| SW.71 | Purple Rollover | Yellow-Black |
| SW.02 | #2 Coin Chute | Brown-White |
| SW.12 | Not Used | [blank] |
| SW.22 | Not Used | [blank] |
| SW.32 | Not Used | [blank] |
| SW.42 | Not Used | [blank] |
| SW.52 | Not Used | [blank] |
| SW.62 | Not Used | [blank] |
| SW.72 | Not Used | [blank] |
| SW.03 | Replay Button | Green-White |
| SW.13 | Not Used | [blank] |
| SW.23 | Not Used | [blank] |
| SW.33 | Not Used | [blank] |
| SW.43 | Not Used | [blank] |
| SW.53 | Not Used | [blank] |
| SW.63 | Not Used | [blank] |
| SW.73 | Not Used | [blank] |
| SW.04 | Tilt | Purple-White |
| SW.14 | Pop Bumper Switches (2) | White-Orange |
| SW.24 | #2 Yellow Drop Target | Slate-White |
| SW.34 | #3 Purple Drop Target | Slate-Black |
| SW.44 | Right Yellow Rollover (2) | Blue |
| SW.54 | 10 Point Contacts (8) | White-Slate |
| SW.64 | Not Used | [blank] |
| SW.74 | Rollover Buttons (4) | Slate-White-Red |

No STROBE 5 region, special-input row, DIP descriptions or switch construction
symbols are printed. Omission is not a printed Not Used claim.

## Lamps and solenoids

| transistor | connector | code | description | wire color | transistor type |
| --- | --- | --- | --- | --- | --- |
| Q01 | J5-18 | L01 | Game Over Relay | Wht-Blu | MPS-U45 |
| Q Relay | [blank] | [blank] | Match / Game Over Light | Yel-Blk | [blank] |
| Q Relay | [blank] | [blank] | Ball in Play | Pur-Red | [blank] |
| Q02 | J5-19 | L02 | Tilt Relay | Wht-Orn | MPS-U45 |
| T Relay | [blank] | [blank] | Tilt Light | Wht-Brn-Blk | [blank] |
| Q03 | J5-17 | L03 | High Game to Date | Wht-Brn | MPS-U45 |
| Q04 | J5-15 | L04 | Same Player Shoot Again | Wht-Grn | MPS-U45 |
| Q05 | J5-13 | L05 | Red Rollover | Wht-Pur | MPS-A13 |
| Q06 | J5-14 | L06 | Purple Rollover | Wht-Yel | MPS-A13 |
| Q07 | J5-12 | L07 | Top Yellow Rollover | Blu-Wht-Red | MPS-A13 |
| Q08 | J5-11 | L08 | Bottom Left Yellow Rollover | Orn-Wht-Red | MPS-A13 |
| Q09 | J5-9 | L09 | White Rollover | Brn-Wht-Red | MPS-A13 |
| Q10 | J5-10 | L10 | Top White Rollover | Grn-Wht-Red | MPS-A13 |
| Q11 | J5-8 | L11 | Bottom White Target | Pur-Wht-Red | MPS-A13 |
| Q12 | J5-7 | L12 | Not Used | Yel-Wht-Red | MPS-A13 |
| Q13 | J5-5 | L13 | Not Used | Blu-Wht-Blk | MPS-A13 |
| Q14 | J5-6 | L14 | Advance | Orn-Wht-Blk | MPS-A13 |
| Q15 | J5-4 | L15 | Advance | Brn-Wht-Blk | MPS-A13 |
| Q16 | J5-3 | L16 | Advance | Grn-Wht-Blk | MPS-A13 |
| Q17 | J5-1 | L17 | Advance | Pur-Wht-Blk | MPS-A13 |
| Q18 | J5-2 | L18 | Advance | Yel-Wht-Blk | MPS-A13 |
| Q19 | J3-20 | L19 | 5X Bonus | Wht-Blu-Red | MPS-A13 |
| Q20 | J3-18 | L20 | 3X Bonus | Wht-Orn-Red | MPS-A13 |
| Q21 | J3-16 | L21 | 4X Bonus | Wht-Brn-Red | MPS-A13 |
| Q22 | J3-17 | L22 | 2X Bonus | Wht-Grn-Red | MPS-A13 |
| Q23 | J3-15 | L23 | 1,000 Bonus | Wht-Pur-Red | MPS-A13 |
| Q24 | J3-14 | L24 | 2,000 Bonus | Wht-Yel-Red | MPS-A13 |
| Q33 | J3-12 | L25 | 3,000 Bonus | Wht-Blu-Blk | MPS-A13 |
| Q34 | J3-13 | L26 | 4,000 Bonus | Wht-Orn-Blk | MPS-A13 |
| Q35 | J3-11 | L27 | 5,000 Bonus | Wht-Brn-Blk | MPS-A13 |
| Q36 | J3-9 | L28 | 6,000 Bonus | Wht-Grn-Blk | MPS-A13 |
| Q37 | J3-7 | L29 | 7,000 Bonus | Wht-Pur-Blk | MPS-A13 |
| Q38 | J3-8 | L30 | 8,000 Bonus | Wht-Yel-Blk | MPS-A13 |
| Q39 | J3-6 | L31 | 9,000 Bonus | Blu-Wht-Wht | MPS-A13 |
| Q40 | J3-5 | L32 | 10,000 Bonus | Orn-Wht-Wht | MPS-A13 |
| Q41 | J3-4 | L33 | Right Yellow Rollover | Brn-Wht-Wht | MPS-A13 |
| Q42 | J3-3 | L34 | Bottom Yellow Rollover | Grn-Wht-Wht | MPS-A13 |
| Q43 | J3-2 | L35 | Not Used | Pur-Wht-Wht | MPS-A13 |
| Q44 | J3-1 | L36 | Not Used | Yel-Wht-Wht | MPS-A13 |
| Q32 | J4-6 | Solenoid 1 | Outhole | Blu-Red | 2N6043 |
| Q25 | J2-1 | Solenoid 2 | Knocker | Orn-Red | 2N6043 |
| Q26 | J2-2 | Solenoid 3 | 10's chime | Orn-Blk | 2N6043 |
| Q27 | J2-3 | Solenoid 4 | 100's chime | Grn-Red | 2N6043 |
| Q28 | J2-4 | Solenoid 5 | 1000's chime | Pur-Red | 2N6043 |
| Q31 | J4-5 | Solenoid 6 | White-Yellow Drop Target Bank Reset | Yel-Red | 2N6043 |
| Q30 | J4-4 | Solenoid 7 | Purple Drop Target Bank Reset | Blu-Blk | 2N6043 |
| Q29 - Q45 | J4-2 | Solenoid 8 | Red Drop Target Bank Reset | Orn-Blk | MPS-U45 - 2N3055 |

## Solenoids

| [blank] | Solenoid description | Solenoid Type | Power Wire | Fuse | Transfer Wire | Coil Wire Color | Connector | Driver Transistor | Transistor Type | Coil Type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L01 | Game Over Relay | Controlled | Red | [blank] | [blank] | Wht-Blu | A3J5-18 | Q01 | MPS-U45 | A-16890 |
| L02 | Tilt Relay | Controlled | Red | [blank] | [blank] | Wht-Orn | A3J5-19 | Q02 | MPS-U45 | A-16890 |
| Sol. 1 | Outhole | Controlled | Red | ½ Amp Slo-Blo | ? | Blu-Red | A3J4-6 | Q32 | 2N6043 | A-16570 |
| Sol. 2 | Knocker | Controlled | Red | [blank] | [blank] | Orn-Red | A3J2-1 | Q25 | 2N6043 | A-5195 |
| Sol. 3 | 10's chime | Controlled | Red | [blank] | [blank] | Orn-Blk | A3J2-2 | Q26 | 2N6043 | A-17876 |
| Sol. 4 | 100's chime | Controlled | Red | [blank] | [blank] | Grn-Red | A3J2-3 | Q27 | 2N6043 | A-17876 |
| Sol. 5 | 1000's chime | Controlled | Red | [blank] | [blank] | Pur-Red | A3J2-4 | Q28 | 2N6043 | A-17876 |
| Sol. 6 | White-Yellow Drop Target Bank Reset | Controlled | Red | 1 Amp Slo-Blo | Wht-Red | Yel-Red | A3J4-5 | Q31 | 2N6043 | A-16570 |
| Sol. 7 | Purple Drop Target Bank Reset | Controlled | Red | 1 Amp Slo-Blo | Grn-Yel | Blu-Blk | A3J4-4 | Q30 | 2N6043 | A-16570 |
| Sol. 8 | Red Drop Target Bank Reset | Controlled | Red | 2 Amp Slo-Blo | Grn-Yel | Orn-Blk | A3J4-2 | Q29 - Q45 | MPS-U45 - 2N3055 | A-17891 |
| [blank] | Left Pop Bumper | Directly | Brn-Blk | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-1496 |
| [blank] | Right Pop Bumper | Directly | Brn-Blk | [blank] | [blank] | [blank] | [blank] | Switch | [blank] | A-1496 |
| [blank] | Coin Lockout | Directly | Red | [blank] | [blank] | [blank] | A6J1-11 | Directly wired to ground | [blank] | A-16890 |
| [blank] | Left Flipper | Directly | Brn-Blk | [blank] | [blank] | Grn-Blk | A6J5-4 | Button | [blank] | A-17875 |
| [blank] | Upper Left Flipper | Directly | Brn-Blk | [blank] | [blank] | Grn-Blk | A6J5-4 | Button | [blank] | A-17875 |
| [blank] | Right Flipper | Directly | Brn-Blk | [blank] | [blank] | Pur-Blk | A6J5-5 | Button | [blank] | A-17875 |
| [blank] | Upper Right Flipper | Directly | Brn-Blk | [blank] | [blank] | Pur-Blk | A6J5-5 | Button | [blank] | A-17875 |

Printed footnote: 2N6043 can be replaced with a TIP 102.

Transcriber's note, not on the chart: the fuse list gives the wire behind the fuse of each reset coil as Orn-Blk
(red), Blu-Blk (purple) and Yel-Red (white and yellow), which are the colours of the coils' driver wires in the
solenoid table; that table has Grn-Yel, Grn-Yel and Wht-Red as the wire between fuse and coil. The two cannot both be
right about the fused wire.
