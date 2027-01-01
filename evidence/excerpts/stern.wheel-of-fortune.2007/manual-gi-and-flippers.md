# Stern Wheel of Fortune (2007) — general illumination and flipper circuit (manual transcription)

Status: **transcribed from the rendered factory page; checked again cell by cell against the rendered page.** This is a literal transcription. It makes no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Wheel Of Fortune Service Game Manual*, Stern Pinball, Inc., 2007 (downloaded 2027-01-01 from `https://www.ipdb.org/files/5254/Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf`) |
| Original PDF | `Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf` (204 pages) |
| PDF SHA-256 | `539b9b2bef7110cf6df4ca99f5466cda27bb4570eec794158ccf55e84528ce56` |
| Locator | PDF page **113** (printed "Section 5, Chapter 2", "Page 93", "Playfield Wiring", heading "General Illumination Circuit Detailed Wiring Diagram") and PDF page **117** (printed "Section 5, Chapter 2", "Page 97", heading "2-Flipper Circuit Wiring Diagram") |
| Method | Visual transcription of 250-400 dpi renders of PDF pages 113 and 117 (cropped into sections), cross-checked against the PDF text layer. Bulb letters on the drawing were counted by eye on the cropped renders. |
| Blank-cell convention | `— (printed blank)` means the printed cell was visibly empty; it is never completed from a neighbouring row. |

## PDF page 113: general illumination

### Printed circuits

| Circuit | Drawing letter | J15 pins (printed) | Fuse | Printed wire colours | Printed location | Bulbs in schematic | Letters drawn on the page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | B (brown disc) | J15-P6 to J15-P1 | F1 | BRN-WHT to WHT-BRN | Upper Playfield X12 | 12 ea. #44 Bulb (`#1`, `#2`, … `#12*`) | 12 |
| 2 | Y (black disc, yellow letter) | J15-P7 to J15-P2 | F2 | YELLOW to WHT-YEL | Left & Lower Playfield X12 | 11 ea. #44 Bulb and 1 ea. #555 Bulb (`#1`, `#2`, … `#12*`) | 12 (one of them at the Left Slingshot reflector box) |
| 3 | G (green disc) | J15-P8 to J15-P3 | F3 | GREEN to WHT-GRN | Back Panel X10 + Spots X3 + US Coin Door X2 (Euro X3) | 10 ea. #44 Bulb and 5 ea. #555 Bulb (`#1`, … `#3`, … `#15*`) | 13: 10 on the back panel view and 3 at playfield reflector boxes |
| 4 | V (violet disc) | J15-P9 to J15-P4 | F4 | VIOLET to WHT-VIO | Middle to Lower Playfield X14 | 14 ea. #44 Bulb (`#1`, `#2`, … `#14*`) | 14 |

Printed notes: under circuit 2 "Note: GI above P/F is #555 Bulb."; under circuit 3 "Note: GIs above P/F is #555 Bulb."; bottom "* G.I. Bulb quantities may change during production."

Circuit 3 schematic: a "Coin Door Wiring Harness Connector" block lies between the #44 bulbs (`#1`) and the #555 bulbs (`#3`, `#15*`); the last is captioned "On Coin Door"; wire labels there are `YEL-WHT` (upper) and `YEL` (lower). Horizontal wire labels at the circuits: `WHT-BRN`, `WHT-YEL` and `YEL`, `WHT-GRN` and `GRN`, `WHT-VIO` and `VIO`.

### Connector J15 "GENERAL ILLUMINATION"

| J15 pin | Printed vertical wire label | Printed pin dot colour |
| --- | --- | --- |
| 1 | — (printed blank) | brown |
| 2 | WHT-YEL | yellow |
| 3 | WHT-GRN | green |
| 4 | WHT-VIO | violet |
| 5 | [5 KEY] | none (key) |
| 6 | BRN-WHT | brown |
| 7 | YELLOW | yellow |
| 8 | GREEN | green |
| 9 | VIOLET | violet |

### I/O Power Driver PCB partial view and transformer

Caption "Partial View I/O Power Driver PCB (520-5249-00)". Printed parts: U21 74HCT273 DATA LATCH (VCC pin 20 to +5VDC, D0 pin 3, Q0 pin 2, 11 CLK from `U20`, pin 10 GND); R150 1K; Q44 MMBT3904 TRANSISTOR ("RELAY DRIVER"); D49 1N4004 from +20VDC; "G.I. RELAY RLY1" FRL264 (contacts 1, 5 NC, 3 NO; 2, 6 NC, 4 NO; coil 7, 8).

| Fuse | Printed rating | Indicator LED | Series diode | Series resistor |
| --- | --- | --- | --- | --- |
| F1 | 5A 250V SLO-BLO | L9 AP2012EC LED | D50 1N4148 | R14 680 |
| F2 | 5A 250V SLO-BLO | L10 AP2012EC LED | D51 1N4148 | R15 680 |
| F3 | 5A 250V SLO-BLO | L11 AP2012EC LED | D52 1N4148 | R16 680 |
| F4 | 5A 250V SLO-BLO | L12 AP2012EC LED | D53 1N4148 | R17 680 |

J14 "TRANSFORMER": pins 1, 2, 3 `YEL`; pins 4, 5, 6 `YEL-WHT`. "G.I.s 5.7VAC INPUT FROM TRANSFORMER". "Transformer PRI-103.5-115-207-230V 50/60Hz 750VA CLASS 130 EPBO", "Primary", "2ndary 5.7v AC".

### Drawing captions

- "Below: Bottom of Playfield shown as if leaning up against the Backbox."; "This Edge is "Top of Playfield"."
- "Above Playfield: G.I. in Light Reflector on Left Slingshot Plastic." (letter Y, yellow lead)
- "Above Playfield: G.I. in Light Reflector on Right Slingshot Plastic." (letter G, green lead)
- "Above Playfield: G.I. in Light Reflector on Sign over Mini-Ramp." (letter G, green lead)
- "Above Playfield: G.I. in Light Reflector on Right Plastic Ramp." (letter G, green lead)
- "Below: Located at the top of the P/F, rear view of the Back Panel."; "GIs on rear Back Panel (X10)"; lead labels `WHT-GRN`, `GREEN`.

The page therefore draws four above-playfield reflector boxes (one Y, three G).

## PDF page 117: 2-flipper circuit

Captions: "Partial View CPU/Sound PCB (520-5246-00)"; "Dedicated Switch IC Source Number : LVC245A"; "J3 DEDICATED SWITCHES"; "Partial View I/O Power Driver PCB (520-5249-00)"; "J10 VOLTAGE OUTPUTS"; "J9 HIGH CURRENT SOLENOIDS"; "MOS FET IC Source Number : STP22NE10L". Items for upper flippers are printed in grey.

### Connector J3 and switches

| J3 pin | IC | Wire | Switch | Printed switch name | Contact | Printed location | Print colour |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | IC-U4 | GRY-BRN | SW. D-9 | LEFT FLIPPER BUTTON | N.O. | ON CABINET INSIDE LEFT DOUBLE-STACK; DEDICATED SWITCH | black |
| 2 | IC-U4 | GRY-RED | SW. D-10 | LEFT FLIPPER E.O.S. | N.C. | ON LEFT FLIPPER ASSEMBLY; DEDICATED SWITCH | black |
| 3 | — (printed blank) | [ 3 KEY ] | — (printed blank) | — (printed blank) | — (printed blank) | — (printed blank) | black |
| 4 | IC-U4 | GRY-ORG | SW. D-11 | RIGHT FLIPPER BUTTON | N.O. | ON CABINET INSIDE RIGHT DOUBLE-STACK; DEDICATED SWITCH | black |
| 5 | IC-U4 | GRY-YEL | SW. D-12 | RIGHT FLIPPER E.O.S. | N.C. | ON RIGHT FLIPPER ASSEMBLY; DEDICATED SWITCH | black |
| 6 | IC-U4 | GRY-GRN | SW. D-13 | UPPER LEFT FLIPPER BUTTON | N.O. | ON CABINET INSIDE UPR. LEFT DOUBLE-STACK; DEDICATED SWITCH | grey |
| 7 | IC-U4 | GRY-BLU | SW. D-14 | UPPER LEFT FLIPPER E.O.S. | N.C. | ON LEFT FLIPPER ASSEMBLY; DEDICATED SWITCH | grey |
| 8 | IC-U4 | GRY-VIO | SW. D-15 | UPPER RIGHT FLIPPER BUTTON | N.O. | ON CABINET INSIDE UPR. RIGHT DOUBLE-STACK; DEDICATED SWITCH | grey |
| 9 | IC-U4 | GRY-BLK | SW. D-16 | UPPER RIGHT FLIPPER E.O.S. | N.C. | ON RIGHT FLIPPER ASSEMBLY; DEDICATED SWITCH | grey |
| 10 | Ground | BLACK | — (printed blank) | — (printed blank) | — (printed blank) | — (printed blank) | black |

Each button contact is drawn with a capacitor across it and "GND (Black)"; each E.O.S. contact goes to "GND (Black)". Printed: "NOTE: N.C. = Normally Closed N.O. = Normally Open E.O.S. = End-of-Stroke".

### Flipper coils (J9)

| Coil # | Printed name | Transistor | J9 pin | Control wire | Printed coil | Power wire | Fuse | Print colour |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #13 | Upper PF Left Flipper | Q13 | 6 | BLU-GRN | 00-0000 | GRY-YEL | 3A SLO-BLO | grey |
| #14 | Upper PF Right Flipper | Q14 | 7 | BLU-BLK | 00-0000 | BLU-YEL | 3A SLO-BLO | grey |
| #15 | (Lower) Left Flipper | Q15 | 8 | ORG-GRY | 23-900 | GRY-YEL | 3A SLO-BLO | black |
| #16 | (Lower) Right Flipper | Q16 | 9 | ORG-VIO | 23-900 | BLU-YEL | 3A SLO-BLO | black |

J9 pin 3 is printed "[ 3 KEY ]". All four fuse legs join "RED-YEL 50VDC".

### J10

| J10 pin | Printed connection |
| --- | --- |
| 1 | — (printed blank) |
| 2 | BLACK GROUND (pins 2, 4, 5 joined) |
| 3 | [ 3 KEY ] |
| 4 | BLACK GROUND (pins 2, 4, 5 joined) |
| 5 | BLACK GROUND (pins 2, 4, 5 joined) |
| 6 | +50VDC RED-YEL HIGH POWER; "Flippers" (pins 6, 7 joined) |
| 7 | "Flippers" (pins 6, 7 joined) |
| 8 | — (printed blank) |
| 9 | — (printed blank) |
| 10 | — (printed blank) |

### Printed text and notes

"The Outside LEFT FLIPPER BUTTON located on the Cabinet operates both the Left Flipper & Upper Left Flipper, if used. The Outside RIGHT FLIPPER BUTTON located on the Cabinet operates both the Right Flipper & Upper Right Flipper, if used. RIGHT & LEFT BUTTONS: These switches are Double-stacked. Pressing half-way down operates the Lower Flippers (respectively); pressing full down operates both the Lower Flipper & Upper Flippers (respectively) simultaneously."

"Technical Overview: Our Flipper System uses one supply voltage (+50VDC) for both kick & hold. Once the Game CPU detects a Flipper Cabinet Switch closure (during game play) it applies a 40msec pulse to the gate of the Flipper Drive Transistor (STP22NE10L). If it continues to detect a Flipper Cabinet Switch closure (the player holding the button in) it will continue to pulse the flipper drive transistor 1msec every 12msecs for the duration of the hold cycle."

"The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to capture balls. The E.O.S. Dedicated Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40msec pulse of 50VDC to the coil."

"Q13-Q16: These Coil Fuses are located under the playfield NEAR the assembly, see Section 5, Chapter 2, Playfield Wiring."

"NOTe: Coil Diodes (1N4004) are integrated on the I/O Power Driver PC Board."

## Differences from other pages

- The lower flipper coils are printed `23-900` here; the coil chart on PDF page 10 prints `22-900` (090-5020-30-ND) for #15 and #16.
- Numbers #13 and #14 are drawn here (grey) as upper flippers with coil `00-0000`; the coil chart on PDF page 10 assigns #13 and #14 to contestant jumps on the same control wires (BLU-GRN J9-P6, BLU-BLK J9-P7).

## Uncertain readings

None. The J15 pin 1 has no vertical wire label; its wire is labelled `WHT-BRN` at circuit 1.
