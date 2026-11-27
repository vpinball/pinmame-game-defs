# Stern Shrek (2008) — general illumination and flipper circuit (manual transcription)

Status: **transcribed from the rendered factory pages; not independently reviewed.** Literal transcription; no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Shrek Pinball Service Game Manual*, Stern Pinball, Inc., February 2008, v1.0+ (downloaded 2026-11-27 from `https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf`) |
| PDF SHA-256 | `7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a` |
| Locator | PDF page **123** (printed Section 5, Chapter 2, Page 99, "General Illumination Circuit Detailed Wiring Diagram") and PDF page **127** (printed Section 5, Chapter 2, Page 103, "3- Flipper Circuit Wiring Diagram"); flipper assemblies PDF pages **92-94** (printed Section 4, Chapter 2, pages 68-70) |
| Method | Visual transcription of 300 dpi renders of the cited pages. |

## General illumination (PDF page 123)

The page shows a "Partial View I/O Power Driver PCB (520-5249-00)": a "G.I. RELAY RLY1" (relay part "FRL264", contacts printed 1/5 NC/3 NO and 2/6 NC/4 NO, coil terminals 7 and 8) with coil diode "D49 1N4004", driven from "+20VDC" by transistor "Q44 MMBT3904 TRANSISTOR" with base resistor "R150 1K" ("RELAY DRIVER") from the "U21 74HCT273 DATA LATCH" (pins D0, VCC, Q0, "11 CLK" from "U20", GND). The relay's printed note is "G.I.s 5.7VAC INPUT FROM TRANSFORMER". Four fuses "F1", "F2", "F3", "F4", each "5A 250V SLO-BLO", each followed by a status LED branch: L9 (R14 680, D50 1N4148, "AP2012EC LED"), L10 (R15 680, D51 1N4148, AP2012EC LED), L11 (R16 680, D52 1N4148, AP2012EC LED), L12 (R17 680, D53 1N4148, AP2012EC LED). Connector "J14 TRANSFORMER" pins 1-6 are printed YEL, YEL, YEL, YEL-WHT, YEL-WHT, YEL-WHT ("Primary" / "2ndary 5.7v AC"); "Transformer PRI-103.5-115-207-230V 50/60Hz 750VA CLASS 130 EPBO". Connector "J15 GENERAL ILLUMINATION" is drawn with pins 9 8 7 6 [5 KEY] 4 3 2 1 and colour dots violet, green, yellow, brown/white, (key), violet, green, yellow, brown.

| Circuit | Printed fuse and path | Printed colour mark | Printed location | Printed bulbs |
| --- | --- | --- | --- | --- |
| 1 | "J15-P6 to J15-P1 (Fuse **F1**) = BRN-WHT to WHT-BRN" | B | "Location:  Not Used" | "0 ea. #44 Bulb"; bulb positions printed "#0", "#0", "#0*" |
| 2 | "J15-P7 to J15-P2 (Fuse **F2**) = YELLOW to WHT-YEL" | Y | "Location:  Left Side"; "Spot Lights Above P/F" | "13 each #44 Bulb"; "3 each #555 Bulb"; bulb positions printed "#1", "#2", "#16*" |
| 3 | "J15-P8 to J15-P3 (Fuse **F3**) = GREEN to WHT-GRN" | G | "Location:" followed by "+ US Coin Door X2 (Euro X3)"; "Yellow Bulbs"; "Coin Door" / "Wiring Harness Connector"; "On Coin Door" | "10 each #44 Bulb"; "2 each #555 Bulb"; bulb positions printed "#1", "#3" (wire "YEL-WHT" / "YEL"), "#12*" |
| 4 | "J15-P9 to J15-P4 (Fuse **F4**) = VIOLET to WHT-VIO" | V | "Location:" (printed blank); "Spot Lights Above P/F" | "8 each #44 Bulb"; "10 each #555 Bulb"; bulb positions printed "#1", "#2", "#10*" |

Wire labels printed beside the circuits: "WHT-BRN", "WHT-YEL", "YEL", "WHT-GRN", "GRN", "WHT-VIO", "VIO", and the vertical wire list "9 VIOLET, 8 GREEN, 7 YELLOW, 6 BRN-WHT, 4 WHT-VIO, 3 WHT-GRN, 2 WHT-YEL, 1 (WHT-BRN)". Printed footnote: "* G.I. Bulb quantities may change during production."

Playfield drawing (bottom view, captioned "Below: Bottom of playfield shown as if leaning up against the Backbox."): coloured marks Y (circuit 2) mostly on the left half, V (circuit 4) mostly on the right half. Four boxed callouts read: "Above Playfield: G.I. in Light Reflector Meg Spotlight" (Y), "Above Playfield: G.I. in Light Reflector Left Ramp @ Peter Spot" (Y), "Above Playfield: G.I. in Light Reflector Brian Spotlight" (Y), and "Above Playfield: X2 G.I. in Light Reflector on Stewie Mini-Pinball Spots" (V). (Transcribed as printed: the four callouts name another Stern game's characters and features, not Shrek's.) A separate inset captioned "Below: Located at the top of the P/F, rear view of the Back Panel." shows ten G marks in a row with wires "WHT-GRN" and "GRN". "This Edge is "Top of Playfield"."

## Flipper circuit (PDF page 127)

Title: "3- Flipper Circuit Wiring Diagram (Upper Mini-Playfield Flippers operate with lower button presses if programming allows.)" "Partial View CPU/Sound PCB (520-5246-00)" connector "J3 DEDICATED SWITCHES" ("Dedicated Switch IC Source Number: LVC245A"), pins printed 1, 2, [3 KEY], 4, 5, 6, 7, 8, 9, 10, each pin labelled "IC-U4" except 10 "Ground"; wire labels GRY-BRN (pin 1), GRY-RED (2), GRY-ORG (4), GRY-YEL (5), GRY-GRN (6), GRY-BLU (7), GRY-VIO (8), GRY-BLK (9), BLACK (10, ground symbol).

| Drawn switch | Printed state | Printed location | J3 pin it is drawn from (line followed by eye) |
| --- | --- | --- | --- |
| LEFT FLIPPER BUTTON SW. D-9 | N.O. | ON CABINET INSIDE LEFT DOUBLE-STACK, DEDICATED SWITCH | 1 |
| LEFT FLIPPER E.O.S. SW. D-10 | N.C. | ON LEFT FLIPPER ASSEMBLY, DEDICATED SWITCH | 2 |
| RIGHT FLIPPER BUTTON SW. D-11 | N.O. | ON CABINET INSIDE RIGHT DOUBLE-STACK, DEDICATED SWITCH | 4 |
| RIGHT FLIPPER E.O.S. SW. D-12 | N.C. | ON RIGHT FLIPPER ASSEMBLY, DEDICATED SWITCH | 5 |
| UPPER LEFT FLIPPER BUTTON SW. D-13 | N.O. | ON CABINET INSIDE UPR. LEFT DOUBLE-STACK, DEDICATED SWITCH | 6 |
| two greyed-out N.C. switches ("N.C.", no switch number printed) | N.C. | drawn greyed out, ground "GND (Black)" | 7 and 9 (faint lines) |
| UPPER RIGHT FLIPPER BUTTON SW. D-15 | N.O. | ON CABINET INSIDE UPR. RIGHT DOUBLE-STACK, DEDICATED SWITCH | 8 |

Each button is drawn with a capacitor across its contact and a "GND (Black)" ground; every E.O.S. is drawn with "GND (Black)". Printed key: "NOTE: N.C. = Normally Closed  N.O. = Normally Open  E.O.S. = End-of-Stroke".

Printed text (verbatim): "The Outside LEFT FLIPPER BUTTON located on the Cabinet operates both the Left Flipper & Upper Left Flipper, if used. The Outside RIGHT FLIPPER BUTTON located on the Cabinet operates both the Right Flipper & Upper Right Flipper, if used. RIGHT & LEFT BUTTONS: These switches are Double-stacked. Pressing half-way down operates the Lower Flippers (respectively); pressing full down operates both the Lower Flipper & Upper Flippers (respectively) simultaneously."

"Technical Overview" (verbatim): "Our Flipper System uses one supply voltage (+50VDC) for both kick & hold. Once the Game CPU detects a Flipper Cabinet Switch closure (during game play) it applies a 40msec pulse to the gate of the Flipper Drive Transistor (STP22NE10L). If it continues to detect a Flipper Cabinet Switch closure (the player holding the button in) it will continue to pulse the flipper drive transistor 1msec every 12msecs for the duration of the hold cycle." "The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to capture balls. The E.O.S. Dedicated Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40msec pulse of 50VDC to the coil."

I/O Power Driver PCB (520-5249-00) partial view (connector "J10 VOLTAGE OUTPUTS", pins 10 to 1 with "+50VDC RED-YEL HIGH POWER" at pin 6 and "BLACK GROUND" at pins 4/2, "[3 KEY]"; connector "J9 HIGH CURRENT SOLENOIDS", pins 1, 2, [3 KEY], 4, 5, 6, 7, 8, 9; "MOS FET IC Source Number: STP22NE10L"):

| Drawn driver | J9 pin | Wire | Coil | Label | Fuse and wire |
| --- | ---: | --- | --- | --- | --- |
| Q13 (drawn greyed out) | 6 | BLU-GRN | "00-0000" | "#13" | "GRY-YEL 3A SLO-BLO" |
| Q14 | 7 | BLU-BLK | 23-1500 | "#14 Upper Left Flipper" | "BLU-YEL 3A SLO-BLO" |
| Q15 | 8 | ORG-GRY | 23-1100 | "#15 (Lower) Left Flipper" | "GRY-YEL 3A SLO-BLO" |
| Q16 | 9 | ORG-VIO | 23-1100 | "#16 (Lower) Right Flipper" | "BLU-YEL 3A SLO-BLO" |

Printed notes: "Q14-Q16: These Coil Fuses are located under the playfield NEAR the assembly, see Section 5, Chapter 2, Playfield Wiring." "Note: Coil Diodes (1N4004) are integrated on the I/O Power Driver PC Board." The supply wires are printed "RED-YEL 50VDC" at both ends of the bottom bus.

## Flipper assemblies (PDF pages 92-94, printed Section 4, Chapter 2, pages 68-70)

All three pages carry the printed note "Reference Service Bulletin 152 for additional information on Items 12 & 14." and the side note "To Order the Flipper (Left/Right) Rebuild Kit ask for Part Nr.: 500-6307-10 (Left) / 500-6307-00 (Right) (includes Items 6, 10, 12, 13, 14 & 15)". Printed on the left/right assemblies: "The differences between the Left & Right Flippers are: Item 1, Item 4, and Item 14 (just the Bracket). The coils may also differ depending on the game."

| Assembly | Title as printed | Item 3 | Item 4 | Item 9 coil | Bat assembly (associated, not included) |
| --- | --- | --- | --- | --- | --- |
| PDF 92, printed 68 | "Flipper (Lower Left) Assembly, 500-6543-14-ND (Items 1-15) and Assoc. Parts: Yellow Flipper Bat & Shaft Assy., 515-5133-06-06 (Items AP-A/-B)" | "Power (EOS / End-of-Stroke) Switch" 180-5149-00, quantity 1 | "Sw. Plate/Spring Return Brkt. (LEFT)" 535-7354-01 | "Coil, 23-1100 [ NO DIODE ] (Left)" 090-5030-ND; drawing label "23-1100 Left, Q15"; "DEDICATED SW. D-10" | AP-A "YELLOW Flipper Bat (Plain) & Shaft (Non-Knurled End) Assembly" 515-5133-06-06; AP-B "Large Flipper BLACK Rubber Ring" 545-5277-00 |
| PDF 93, printed 69 | "Flipper (Lower Right) Assembly, 500-6543-04-ND (Items 1-15) and Assoc. Parts: Yellow Flipper Bat & Shaft Assy., 515-5133-06-06 (Items AP-A/-B)" | "Power (EOS / End-of-Stroke) Switch" 180-5149-00, quantity 1 | "Sw. Plate/Spring Return Brkt. (RIGHT)" 535-7354-00 | "Coil, 23-1100 [ NO DIODE ] (Right)" 090-5030-ND; drawing label "23-1100 Right, Q16"; "DEDICATED SW. D-12" | AP-A "YELLOW Flipper Bat (Plain) & Shaft (Non-Knurled End) Assembly" 515-5133-06-06; AP-B "Large Flipper BLACK Rubber Ring" 545-5277-00 |
| PDF 94, printed 70 | "Flipper (Upper Left) Assembly, 500-6543-35-NDM (Items 1-15) and Assoc. Parts: Yellow Mini-Flipper Bat & Shaft Assy., 515-6275-06 (Items AP-A/-B)" | "1/4" x 3/8" Plastic Spacer Gray" quantity 2, 254-5000-02 (the row printed in the position of the EOS switch row on the two lower pages) | "Sw. Plate/Spring Return Brkt. (LEFT)" 535-7354-01 | "Coil, 23-1500 [ NO DIODE ] (Left)" 090-5062-ND; drawing label "23-1500 Upper Left, Q14" | AP-A "YELLOW Mini-Flipper Bat (Plain) & Shaft (Non-Knurled End) Assembly" 515-6275-06; AP-B "Small Flipper BLACK Rubber Ring" 545-5207-00 |

Further printed content common to the three pages:
- Row text common to all: "COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE BELOW FOR DETAILS." Item 1 "Flipper Base Plate (LEFT/RIGHT)" "See FRP1"; item 2 "Flipper Bat Bushing (White Plastic) .25" ø I.D." 545-5070-00; item 5 "Flipper Return Spring" 265-5035-00; item 6 "Coil Stop Bracket Sub-Assembly" 515-6308-01; item 7 "Spring Washer (17/32" ID X 3/4" X 1")" 269-5002-00; item 8 "Coil Support Bracket" 535-7356-00; item 10 "Coil Sleeve" 545-5388-00; item 11 "Deflector Pad (Bumper)" 545-5428-00; item 12 "Flipper Plunger & Link Sub-Assy." 515-6304-03; item 13 "Crank Bar" 530-5070-02; item 14® "Switch Actuator (LEFT/RIGHT) Sub-Assy." 515-7257-01 (left pages) / 515-7257-00 (right page); item 15 "Set Screw: #10-32 X 3/4" Socket Hd." quantity 2, 237-6144-00.
- Rebuild kits (printed table): FRP1 "Flipper Base Plate Kit (LEFT/RIGHT)" 515-6617-01 (lower left), 515-6617-00 (lower right), 515-6617-01-93 "Modified" (upper left); FRP2 "Plunger, Link & Crank (LEFT/RIGHT) Assy." 515-7203-01 (left pages) / 515-7203-00 (right); FRP3 "Flipper (LEFT/RIGHT) Rebuild Kit" 500-6307-10 (left pages) / 500-6307-00 (right).
- Upper-left page only: yellow callout "... and on this Game Only: Item 1 or FRP1, This Flipper Base Plate for the Upper Left Flipper has been modified to fit on this game. This Support Foot ► has been removed." and, rotated beside the item 3 position in the drawing, "POWER (End-of-Stroke) SWITCH NOT REQUIRED FOR UPPER FLIPPERS". The drawing's item 3 position carries two switch-blade stacks with leaf contacts drawn on this page as on the lower pages; the item 3 row of this page is the plastic spacer above.
- Lower pages' drawing labels: "DEDICATED SW. D-10" (left) / "DEDICATED SW. D-12" (right) beside item 3; "LEFT STYLE SWITCH PLATE/SPRING RETURN BRACKET" / "RIGHT STYLE ..."; "Coil on the Left Side of the Plate" / "Coil on the Right Side of the Plate"; every coil drawing is printed "NO DIODE" above and below the coil label.
