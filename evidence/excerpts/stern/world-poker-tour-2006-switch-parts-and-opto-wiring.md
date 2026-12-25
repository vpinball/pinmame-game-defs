# Stern World Poker Tour (2006): switch parts page and opto board wiring

Source: *World Poker Tour Manual*, Stern Pinball, `World_Poker_Tour_Manual.pdf`, SHA-256 `4cf31702805e75d37aef1c0c1624426000fec6cabf71a47e27691f5d5f8b6d01`. Attribution: Stern Pinball; license: NOASSERTION. Read from renders of the original vector pages on 2026-12-25 and checked by the curator. Words in quotation marks and code spans are literal; the rest describes the drawing. `#` in the first column is the page's own sign for "several switch numbers".

## Switch parts, PDF p.74 / printed Section 4 Chapter 1 p.50

Heading: "Playfield Top & Bottom - Switches", with "Back Panel - Switches".

| Item | Literal description | Qty. | Part number | Switch numbers on the page |
| --- | --- | ---: | --- | --- |
| A-# | Sw., Roll-Over Lite Force (Right Mount Style) | 4 | 500-6227-04 | 24, 25, 28, 29 |
| B-62 | Switch & Target Asm. 1" Sq. Lugs Left (White); Stack Sw. Radius End Lugs Left (180-5133-01) | 1 | 515-7497-08-00 | 62 |
| C-61 | Switch & Target Asm. 1" Sq. Lugs Rt.; Stack Sw. (180-5133-02) | 1 | 515-7497-08-01 | 61 |
| D-60 | Switch & Target Asm. Rect. Lugs Rt. (White); Stack Sw. 180-5133-02 | 1 | 515-7498-08-01 | 60 |
| E-42 | Switch & Target Asm. Sq. (White); Stack Sw. 180-5133-00 | 1 | 500-5232-08 | 42 |
| F-# | Switch & Target Asm. 1" Sq. Lugs Str. (Red); Stack Sw. 180-5206-00 | 4 | 500-6983-02 | 45, 46, 47, 48 |
| G-23 | Switch (for Shooter Lane) | 1 | 180-5157-00 | 23 |
| H-# | Switch (1 5/8" Actuator) (for Ramp Gates) | 3 | 180-5010-01 | 9, 51, 53 |
| i-# | Switch Asm., Stack (Blade) (for Pops); includes 180-5015-04 and the spoon actuator | 3 | 515-6459-09 | 30, 31, 32 |
| J-# | Switch (Roller Actuator, Lite-Force) | 3 | 180-5119-02 | 18, 19, 20 |
| K-# | Switch (End-of-Stroke), Stack (Blade) | 4 | 180-5149-00 | D-10, D-12, D-14, D-16 |
| L-# | Switch, Stack (Blade) | 6 | 180-5054-00 | 14 and 41 single, 26 and 27 dual |
| M-# | Switch (for Playfield Wire Gates) | 2 | 180-5087-00 | 44, 50 |
| N-# | Switch (1 1/4" Actuator) | 2 | 180-5010-04 | 8, 43 |
| O-# | Switch (Sim. Roller Actuator) VUKs | 3 | 180-5209-00 | 3, 49, 55 |
| P-#, Q-# | Dual OPTO transmitter and receiver | 1 each | 515-0173-00, 515-0174-00 | 21, 22 |
| R-#, S-# | Dual OPTO TRANSMITTER, Dual OPTO RECEIVER | 1 each | 520-5247-00, 520-5248-00 | 57, 58 |
| T-63 | OPTO ("U") Interruptor | 1 | 520-5251-00 | 63 |
| U-# | OPTO ("U") X4 | 4 | 520-5252-04 | the sixteen drop targets |
| V-# | Transceiver OPTO PCB Assembly, "Switch Matrix Numbers 52, 54, 56 & 59 Switch Note: Pairs required per switch." | 8 | 520-6775-00 | 52, 54, 56, 59 |

The page prints 520-6775-00 for item V; the chart and the assembly and wiring pages print 500-6775-00 for this board. Its playfield drawing shows the V boards of 54 on the left ramp and those of 59 on the back panel, at the transfer trough. Eight boards in four pairs mean that 54 and 59 are separate switches.

PDF p.90 draws the shooter lane's switch 180-5157-00 as a snap-action body with a lever, on bracket 535-6173-00 behind protect plate 535-6539-00, with diode 1N4004. PDF p.91 names 180-5119-02 "Micro Switch (Roller Actuator, Lite-Force)".

The page does not say how the contact of the roll-over assembly 500-6227-04 is built, so switches 24, 25, 28 and 29 keep an unknown construction.

## Switches 54 and 59

The left ramp's assembly page, PDF p.105 / printed Section 4 Chapter 2 p.81 ("Reverse-O-Matic Ramp & Left Wire Ramp"), lists item 4, "Transceiver OPTO PCB Assembly", quantity 2, 500-6775-00, and prints `SW. 54` at each of the two boards on the ramp's hood.

The transfer trough's assembly page, PDF p.119 / printed Section 4 Chapter 2 p.93, lists item 1, "Transfer Trough Weldment Assembly", 515-7483-00, and item 2, "Transceiver OPTO PCB Assembly", quantity 2, 500-6775-00. All its views print `SW. 54`.

The back panel's parts page, PDF p.113 / printed Section 4 Chapter 2 p.87, draws the two amplifier boards with these labels: "TO OPTOs SW. 56 VUK TUBE" and "TO OPTOs SW. 54 LT. RAMP" at board 1; "TO OPTOs SW. 59 ACE/HOLE" and "TO OPTOs SW. 52 RT. RAMP" at board 2.

PDF p.164 / printed Section 5 Chapter 4 p.138, "Mini PCB OPTOs (500-6775-00) to OPTO Trans/Rec Amplifier PCB Wiring Configuration for PCBs 1 & 2", "Rear View of the Backpanel":

| Board | Pin | Wire | Signal | CPU/Sound board |
| --- | --- | --- | --- | --- |
| Amplifier Board 1 (Right) | J5-P1 | WHT-GRY | Sw. 56 | J6-P1 |
| Amplifier Board 1 (Right) | J5-P2 | WHT-BLU | Sw. 54 | J6-P3 |
| Amplifier Board 1 (Right) | J5-P3 | GRN-YEL | Drive | J1-P5 |
| Amplifier Board 1 (Right) | J5-P4 | BLK | Ground | |
| Amplifier Board 1 (Right) | J5-P5 | RED | +5V DC | J16-P8 |
| Amplifier Board 2 (Left) | J5-P1 | TAN-ORG | Sw. 59 | J12-P7 |
| Amplifier Board 2 (Left) | J5-P2 | WHT-YEL | Sw. 52 | J6-P6 |
| Amplifier Board 2 (Left) | J5-P3 to P5 | as board 1 | Drive, Ground, +5V DC | as board 1 |

The same page labels the pairs "Left Ramp Made Sw. 54", "To Reverse-O-Matic, Upper Left Corner Playfield (Left Wire Ramp)", "Transfer Tube Sw. 59" and "Right Ramp Made Sw. 52".

The harness page, the parts page and page 113 agree with the switch chart (PDF p.6), whose rows print `LEFT RAMP MADE` on WHT-BLU and `TRANSFER TUBE` on TAN-ORG, and with the ROM's switch test, which names public switch 54 `LEFT RAMP MADE`, `GRN-YEL / WHT-BLU`, and public switch 59 `TRANSFER TUBE`, `GRN-YEL / TAN-ORG` (`tools/seeds/stern/world-poker-tour-2006-switch-sweep.json`). A photograph of a back panel from behind shows the printed label "CONNECT TO J1 ON OPTO BOARD 2 (SW.59)" on the trough's harness. The `SW. 54` on page 119 is therefore a misprint for SW. 59.

## Ball paths on the assembly pages

| PDF page | Literal statement |
| ---: | --- |
| 104 | "Ball can be stopped (locked) in the Left Wire Ramp." |
| 114 | "Ball can be locked inside this mechanism with the required hits against the bars." |
| 116 | "Ball is transferred from the lower playfield to the upper playfield when it enters this mechanism." |
| 118 | "Ball can be 'locked' before entering the upper playfield via the Right Ramp." |
| 119 | "Ball can exit from the upper playfield through this (another exit is via the Right Wire Ramp)." |
