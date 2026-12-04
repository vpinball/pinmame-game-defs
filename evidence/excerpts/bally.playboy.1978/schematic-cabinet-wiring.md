# Playboy - cabinet wiring sheet: coin door, slam and tilt switches, flipper buttons, knocker, speaker, coin lockout and door plug

Transcribed from `Bally_1978_Playboy_Schematics.pdf`, PDF page 6, the "WIRING DIAGRAM ELECTRONIC" sheet W-1186-5c, whose drawing is labelled "A7 CABINET ASSY. WIRING" (title block game number printed "1112-E"; one revision line "1 / A / ADDED SP. & KNOCKER / 6-8-78 / S.T.", the date partly overwritten in the scan), read from native-resolution crops of the ~320 dpi scan. Every labelled device, its connector pins, the printed wire numbers (boxed on the drawing; given here in parentheses) and the door plug table are transcribed. All device connections leave the sheet through a common trunk labelled "P1" (towards the door plug "J1") and "TO BACKBOX". An asterisk glyph printed after a signal name (note 3, AID test point) is written "✱".

## Coin lockout coil

| item | printed |
| --- | --- |
| coil | "COIN LOCK OUT", reference "L1", with diode "CR1" across it |
| supply line | "+43 VDC" (40) "TO A2J2-2" |
| return line | (36) "A3J2-8" |

## Coin door and cabinet switches

The switches hang from the strobe lines below. "ST1✱" (14) goes to "A4J3-3" and "ST0✱" (13) to "A4J3-2". Each switch's other contact goes to a return line:

| switch (as printed) | strobe feed | diode | return line (wire) | connector |
| --- | --- | --- | --- | --- |
| SLAM | ST1 | CR12 (printed above the switch, on its own strobe branch) | I7✱ (30) | A4J3-16 |
| COIN NO.2 | ST1 | *(none drawn)* | I2✱ (20) | A4J3-11 |
| COIN NO.1 | ST1 | *(none drawn)* | I1✱ (65) | A4J3-10 |
| COIN NO.3 | ST1 | *(none drawn)* | I0✱ (15) | A4J3-9 |
| CREDIT RESET | ST0, through "CR4" | CR4 | I5✱ (25) | A4J3-14 |

The return lines I3✱ (21) "A4J3-12", I6✱ (27) "A4J3-15" and I4✱ (23) "A4J3-13" are printed on this part of the sheet with no switch attached.

## General illumination and test switch

| item | printed |
| --- | --- |
| three lamps in parallel | "GEN. ILL. BUS (5.9 VAC)" (38) "A2J2-1", return (41) "A2J2-5" |
| "TEST SW" | (10) "A4J3-1" |
| "TEST SW RETURN" | (31) "A3J2-7" |

## Speaker

| item | printed |
| --- | --- |
| "SPEAKER" "8Ω" | circled "A"; (10) "A8J2-1" and (20) "A8J2-2" |

## Knocker

| item | printed |
| --- | --- |
| "KNOCKER" coil with a diode across it | circled "A"; (40) "A8J2-2" (as printed) and (85) "A3J2-5" |

## Slam, tilt and flipper switches (centre of the sheet)

Printed again in the centre column, with the same connector labels:

| item | printed |
| --- | --- |
| "ST1✱" | (14) "A4J3-3" |
| "ST0✱" | (13) "A4J3-2" |
| "SLAM" | on the ST1 line through "CR11" |
| "TILT PLUMB BOB" | with capacitor "C1" ".05" across it, joined to the ST0 line through "CR10" together with "TILT ROLL CAGE"; common node boxed (58) |
| "TILT ROLL CAGE" | on the ST0 line through "CR10" |
| return "I6✱" | (27) "A4J3-15" |
| return "I7✱" | (30) "A4J3-16" |
| "LEFT FLIPPER SWITCH" | (20) "A3J2-2", other contact to (70) "A2J2-9" |
| "RIGHT FLIPPER SWITCH" | (10) "A3J2-1", other contact to (70) "A2J2-9" (the common line shared with the left switch) |

The tilt plumb bob and tilt roll cage switches are drawn in parallel with each other and with C1, between the node (58) and the I6 return; the SLAM switch is drawn between CR11 and the I7 return.

## Lines to the backbox (bottom)

| wire | connector |
| ---: | --- |
| 30 | "TO A2J2-6" |
| 20 | "A2J2-7" |
| 40 | "A2J2-10" |

These three wires are printed vertically and join the trunk "TO BACKBOX".

## AC input (top right)

| item | printed |
| --- | --- |
| "POWER ON/OFF" (two poles joined by a dashed link) | (80) to terminal "1", and (50) to terminal "2" |
| "SERVICE OUTLET" | between the two power lines, with a ground symbol |
| terminal "1" | "L1" of filter "FL1" -> "120VAC" |
| "GRD" | "GRD" (from terminal "3" and the service outlet) |
| terminal "2" | "L2" of filter "FL1" -> "120VAC RETURN" |
| "GRD" "BR AID" | printed below "FL1" |
| "VR1" | a varistor symbol connected across the 120VAC and 120VAC RETURN lines |

## NOTE (CAUTION)

> NOTE: (CAUTION)
> (1) USE BALLY PART NO E-713 FOR 115-120 VAC.
> (2) USE BALLY PART NO E-713-1 FOR 220-240 VAC.
> (3) ✱ INDICATES AID TEST POINT

A second note under the drawing title: "NOTE:- DIODES ARE IN4004, (E-587-6)".

## DOOR PLUG (J1)

| TO | J1 PIN | TO | J1 PIN |
| --- | ---: | --- | ---: |
| A4J3-9 | 1 | A4J3-3 | 11 |
| A4J3-10 | 2 | A2J2-2 | 15 |
| A4J3-11 | 3 | A3J2-8 | 16 |
| A4J3-12 | 4 | A2J2-1 | 17 |
| A4J3-13 | 5 | A2J2-5 | 18 |
| A4J3-14 | 6 | A4J3-1 | 19 |
| A4J3-15 | 7 | A3J2-7 | 20 |
| A4J3-16 | 8 | *(blank)* | *(blank)* |
| A4J3-2 | 10 | *(blank)* | *(blank)* |

The left half prints no row for pin 9; the right half prints no rows for pins 12-14. The table is captioned "DOOR PLUG".
