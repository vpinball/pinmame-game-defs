# General illumination, ship-motor, flipper, cabinet and coin-door wiring (manual transcription)

Literal transcription of the rendered factory pages; not independently reviewed. It settles no placement.

| Field | Value |
| --- | --- |
| Source | `Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf` (IPDB machine 5163) |
| PDF SHA-256 | `faa493698371d4e6d2d821c9f6489ce780d50cfd92c5a0ed71c50a99df1875be` |
| Locator | PDF pages **121**, **123**, **127**, **130** and **131** (printed pages 97, 99, 103, 106 and 107) |
| Method | Visual transcription of 130-300 dpi renders; the text layer of page 123 agrees |

## General Illumination Circuit Detailed Wiring Diagram (PDF page 123)

"Partial View I/O Power Driver PCB (520-5249-00)": relay "G.I. RELAY RLY1" (FRL264, diode D49 1N4004) from +20VDC through transistor Q44 with resistor R150; "G.I.s INPUT FROM TRANSFORMER 5.7VAC"; fuses F1-F4, each "5A 250V SLO-BLO".

| Circuit | Printed path | Printed location | Printed bulbs | Printed positions |
| --- | --- | --- | --- | --- |
| 1 | "J15-P6 to J15-P1 (Fuse F1) = BRN-WHT to WHT-BRN" | "Upr. Left P/F X11 + Spotlight Ship X2" | "13 ea. #44 Bulb" | #1, #2, #13* |
| 2 | "J15-P7 to J15-P2 (Fuse F2) = YELLOW to WHT-YEL" | "Rt. Playfield X12 + Spotlight Chest X1" | "12 ea. #44 Bulb", "1 ea. #555 Bulb" | #1, #2, #13* |
| 3 | "J15-P8 to J15-P3 (Fuse F3) = GREEN to WHT-GRN" | "Back Panel X10 + Rt. Ramp X3 + US Coin Door X2 (Euro X3)" | "13 ea. #44 Bulb", "2 ea. #555 Bulb" | #1, #14, #15* ("On Coin Door", "Coin Door Wiring Harness Connector", wires YEL-WHT and YEL) |
| 4 | "J15-P9 to J15-P4 (Fuse F4) = VIOLET to WHT-VIO" | "Mid. Lt & Lower Playfield X16" | "16 ea. #44 Bulb" | #1, #2, #16* |

Notes on the page: "* G.I. Bulb quantities may change during production." and "Note: G.I.s above P/F are #555 Bulbs." The playfield drawing ("Below: Bottom of Playfield shown as if leaning up against the Backbox.") marks each socket with a coloured letter: B for circuit 1, Y for circuit 2, G for circuit 3 and V for circuit 4.

The Lamp Locations page (PDF page 9) adds: "THE TOP TEN CLEAR BULBS ARE G.I.s; NOT CONTROL LAMPS. THE 3 LEDS MODULES ON THE RIGHT RAMP ARE G.I.s; NOT CONTROL LAMPS."

## Ship motor relay and flash lamps (PDF page 121)

| Relay contact | Printed function | Wire | Connector |
| --- | --- | --- | --- |
| 1 | N.C. | BRN 20VDC | J7-P1 |
| 2 | N.C. | VIO-GRN | J7-P7 |
| 3 | N.O. | VIO-GRN | |
| 4 | N.O. | BRN 20VDC | |
| 5 | COMM | ORG-RED | to the motor |
| 6 | COMM | ORG-GRN | to the motor |
| 7 | coil | BLK-ORG | J6-P3 |
| 8 | coil | BRN 20VDC | |

Q27 is printed "(Reverse)" and Q21 "(On/Off)". The page draws Q20 X1, Q22 X2, Q30 X3, Q31 X1 and Q32 X1 #89 flash lamps.

## 2- Flipper Circuit Wiring Diagram (PDF page 127)

| Switch | Printed contact | Printed location | J3 pin | Wire |
| --- | --- | --- | ---: | --- |
| LEFT FLIPPER BUTTON SW. D-9 | N.O. | ON CABINET INSIDE LEFT DOUBLE-STACK | 1 | GRY-BRN |
| LEFT FLIPPER E.O.S. SW. D-10 | N.C. | ON LEFT FLIPPER ASSEMBLY | 2 | GRY-RED |
| RIGHT FLIPPER BUTTON SW. D-11 | N.O. | ON CABINET INSIDE RIGHT DOUBLE-STACK | 4 | GRY-ORG |
| RIGHT FLIPPER E.O.S. SW. D-12 | N.C. | ON RIGHT FLIPPER ASSEMBLY | 5 | GRY-YEL |

The upper flipper switches D-13 to D-16 are drawn greyed out. Printed text: "The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to capture balls. The E.O.S. Dedicated Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized." The page's coils are #15 "(Lower) Left Flipper" 23-1100, ORG-GRY at J9-P8, fuse wire GRY-YEL, and #16 "(Lower) Right Flipper" 23-1100, ORG-VIO at J9-P9, fuse wire BLU-YEL, each with a 3A SLO-BLO fuse.

## Cabinet Wiring Diagram (PDF page 130)

| Switch | Printed contact | Wires |
| --- | --- | --- |
| SW. D-9, D-11 flipper buttons ("location : cabinet inside left" / "right", "below flipper button") | N.O. | GRY-BRN, GRY-ORG |
| SW. D-10, D-12 flipper E.O.S. (greyed out here) | N.C. | GRY-RED, GRY-YEL |
| SW. D-13, D-15 upper flipper buttons (drawn as the second contact of each double-stack) | N.O. | GRY-GRN, GRY-VIO |
| SW. D-17 TILT PENDULUM (PLUMB BOB) | N.O. | LT. GRN-BRN |
| SW. D-19 TICKET NOTCH (IF USED) (dashed) | N.O. | LT. GRN-ORG |
| SW. 15 TOURNAMENT BUTTON | N.O. | GRN-BRN, TAN-VIO |
| SW. 16 START BUTTON | N.O. | GRN-BRN, TAN-WHT |

LAMP 1 is the START BUTTON's (YEL-BRN / ORG-BRN / RED-BRN) and LAMP 2 the TOURNAMENT BUTTON's (YEL-RED / ORG-BRN). "Q24 OPTIONAL COIL ~ e.g. Coin or Tix Meter ~ (location : Coin Door)": J7-P10 VIO-GRY, +5VDC RED from J16. The "COIL POWER INTERLOCK SWITCH (location : inside Coin Door)" opens the 16VAC and 48VAC supplies of the 20VDC and 50VDC coils.

## Coin Door Wiring Diagram (PDF page 131)

SW. D-1 (LEFT COIN SLOT, PNK-BRN), D-3 (RIGHT COIN SLOT, PNK-ORG), D-4 (4TH COIN SLOT, PNK-YEL), D-5 (5TH COIN SLOT, PNK-GRN) and D-18 (SLAM TILT (OPTIONAL), LT. GRN-RED) are drawn as open contacts to BLACK; D-2 (PNK-RED) goes to a connector ("TO CENTER COIN SLOT / DOLLAR BILL ACCEPTOR or VALIDATOR (OPTIONAL)"). D-4, D-5 and D-18 are greyed out. The four service buttons D-21 (BACK, GREEN, LT. GRN-BLK), D-22 (-, RED, LT. GRN-BLU), D-23 (+, RED, LT. GRN-VIO) and D-24 (SELECT, BLACK, LT. GRN-GRY) are drawn as open push buttons. The page prints no N.O. or N.C. text at these contacts. The door's "#555 G.I. BULBS (location : Coin Door)" hang between WHT-GRN and GREEN of J15: two drawn solid and one greyed out. "WIRING CONFIGURATION WILL VARY ACCORDING TO COUNTRY".
