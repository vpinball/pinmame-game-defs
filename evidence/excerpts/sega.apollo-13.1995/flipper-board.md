# Apollo 13 — Solid State Flipper Board (SSFB) theory, flowchart and schematic

Read from `Apollo_13_Manual.pdf` (IPDB 3592): PDF page 109 (printed page 99, "2-Flipper Wiring Diagram"),
PDF page 110 (printed page 100, Section 5 Chapter 4 "Printed Circuit
Boards (PCBs)", "New Solid State Flipper Board"), PDF page 111 (printed page 101, "Solid State 2-Flipper Board (Part Nº
520-5080-00) Circuit Troubleshooting Flowchart"), PDF page 112 (printed page 102, "Solid State Flipper Board Schematic")
and PDF page 113 (printed page 103, "Solid State Flipper Board Component Layout"). Read from 200 dpi renders; the OCR text
was used only to find the pages. The manual prints no "flipper enable" input from the CPU on these pages; the CPU-facing
signals are the switch drive and switch return lines (CN1 pins 3 to 5) and the cabinet switch and EOS inputs. The coil
table (printed page 24) lists coils #15 and #16 as "LEFT/RIGHT FLIPPER ENABLE" (see `coil-table.md`).

## New Solid State Flipper Board (PDF 110)

"We have redesigned our Solid State Flipper Board (SSFB) so that a misadjustment or failure of the End-of-Stroke (EOS)
Switch will not affect the operation of the flippers. The flippers will still work! The EOS Switch is strictly an added
feature, not a functional part of the circuit (see EOS Switch Theory of Operation)."

### Theory of Operation for the Solid State Flippers

"The Solid State Flipper Board is a Multiple Flipper Solenoid Driver Circuit. Each solenoid driver circuit contains a One
Shot Timer, a 50V Driver, and an 8V Driver.

Looking at one circuit, Schmidt NAND gates U1A, U1b, and U1D make up the One Shot Timer. The timer length is controlled by
R10, R33 and C2. The output of the timer is gated at U1C with the buffered switch input from Q6. The output of U1C controls
the 50V driver circuit consisting of Q4, Q1, Q2, Q3, and D1. As long as the flipper button is activated, Q6 will keep the
8V driver circuit, SR1, on.

The 50 volts provides the actuation power to the flipper solenoid while the 8 volts provides the holding power."

### Theory of Operation for the EOS Switch

"The End of Stroke (EOS) Switch used in our flipper circuit is a Gold Peened Contact, Blade Switch Assembly, mounted on the
flipper assembly.

Electrically, it is connected in series with the Cabinet Flipper Switch and the Flipper EOS input on the Solid State
Flipper Board (SSFB) connector CN1 which enables the 50 Volt DC Drive Circuit.

Refering to the Flipper Wiring Diagram, one side of the Flipper Cabinet Switch is connected to ground (BLK-Wire), the
other side (BLU-VIO Wire) is connected to the flipper switch input on the SSFB Connector CN1 which enables your 9 Volt DC
holding voltage and is connected in series to the EOS switch which is a normally closed switch.

The function of the EOS Switch is to prevent the flipper bat from being knocked back by a high velocity shot on the
playfield. If while holding the flipper in the up position, the bat is moved back 1/16" or more, the EOS Switch will close
giving the coil another 50 Volt pulse."

### EOS Switch Adjustment

"The switch contacts should be adjusted so that when the solenoid is energized, the contacts stay closed for almost the
full travel of the plunger. The contacts should open 1/16" before the plunger bottoms out or reaches maximum travel."

### Troubleshooting Tips

"The only indication of a problem you will have is the player complaining that when the flipper bat is being held in the
up position, a high velocity shot from one of the playfield solenoids causes the ball to hit the flipper bat and
physically knock it back. This will not occur if the EOS Switch is working. Check switch for alignment and continuity,
replace if necessary."

Note box: "See the inside cover and the end of Section 3, Chapter 2, Diagnostics, for information on the Dr. Pinball
option through the Portals Service Menu for additional information and help through an additional flow chart."

## Circuit Troubleshooting Flowchart (PDF 111)

Title: "Solid State 2-Flipper Board (Part Nº 520-5080-00) Circuit Troubleshooting Flowchart". Boxes, in the order of the
drawing:

- START: "Does flipper energize?" YES: "Does flipper remain energized when button is held?" (YES: OK!; NO: "Check fuses F2
  & F4 on SSFB." then NPF: "Check connector CN2, Pins 6 & 7 for 8v AC on SSFB." YES: REPLACE SSFB; NO: "Check 2-Pin
  connector (GRY & GRY/GRN wire) beneath head in Cabinet for continuity. Check output voltage for 9v AC from
  transformer." and back to the CN2 pins 6 & 7 check).
- NO: "Does LED flicker on SSFB?" YES: "Check fuses F1 & F3 on SSFB." then NPF: "Check connector CN2, Pins 8 & 9 for
  50v DC on SSFB." (YES: REPLACE SSFB; NO: "Check F21 (5 Amp Slo-Blo) on I/O Driver Board." then NPF: "Check connector J10,
  Pins 4 & 5 for 50v DC on I/O Driver Board." YES: "Check wiring and connections."; NO: "REPLACE I/O Driver Board.").
- NO (LED does not flicker): "Check for a good GND connection to flipper cabinet switch (Black wires)." then "Check
  flipper switch mounted on side of cabinet. (N. O. switch)" then "Check wiring and connections from CN1 to EOS to cabinet
  switches." then "Connect a Jumper from GND to CN1 Pins 1 or 9 on SSFB; Does LED Flicker?" (YES: back to the GND
  check; NO: REPLACE SSFB).
- Footers: "SEE GLOSSARY OF TERMS FOR UNKNOWN ACRONYMS." and "FOR FURTHER REFERENCE, SEE 2-FLIPPER WIRING DIAGRAM."

## Solid State Flipper Board Schematic (PDF 112)

Board block: "SOLID STATE FLIPPER BOARD", part no `520-5080-00`, model `TY-FFASI-4006`, "SEGA PINBALL, INC.".

Connector CN1 (pins left to right on the drawing, labels as printed):

| CN1 pin | Label |
| --- | --- |
| CN1-10 | FLIPPER SWITCH "B" |
| CN1-9 | END OF STROKE "B" |
| CN1-8 | +5V DC |
| CN1-7 | FLIPPER SWITCH "A" |
| CN1-6 | GROUND |
| CN1-5 | SWITCH RETURN "B" |
| CN1-4 | SWITCH DRIVE |
| CN1-3 | SWITCH RETURN "A" |
| CN1-2 | KEY |
| CN1-1 | END OF STROKE "A" |

Connector CN2:

| CN2 pin | Label |
| --- | --- |
| CN2-1 | COIL "B" |
| CN2-2 | COIL "B" |
| CN2-3 | KEY |
| CN2-4 | COIL "A" |
| CN2-5 | COIL "A" |
| CN2-6 | 8.0VAC |
| CN2-7 | 8.0VAC |
| CN2-8 | +50.0VDC |
| CN2-9 | +50.0VDC |

Components named: gates `U1`, `U2` (4093), transistors `Q1`-`Q12` (`Q5` and `Q7` 2N3904 on the switch return inputs
from CN1), SCRs `SR1` and `SR2` (`S2800B`), fuses `F1`-`F4` 3A (F3 on COIL "B" pins, F1 on COIL "A" pins, F4 and F2 on the
8.0VAC pins), diodes `D1`-`D12`, LEDs `L1` and `L2`, with Q5/Q7 isolating each switch return. COIL "B" (CN2-1/2)
runs through F3 to `Q10` (TIP36C) and `Q9` (TIP32C); COIL "A" (CN2-4/5) runs through F1 to `Q3` (TIP36C) and `Q2`
(TIP32C). Drawing note: "ALL RESISTOR
VALUES ARE IN OHMS, 1/4W, 5%, UNLESS OTHERWISE SPECIFIED. ALL CAPACITOR VALUES ARE IN MICROFARADS, UNLESS OTHERWISE
SPECIFIED."

## Solid State Flipper Board Component Layout (PDF 113)

Board `520-5080-00`, `TY-FFASI-4006`, "REV.-B", "2nd GENERATION SOLID STATE FLIPPER". Connector `CN1` (pins 1 to 10) at
the top, `CN2` (pins 9 to 1) at the bottom. Fuses printed: `F1` `3A SB` and `F3` `3A SB` under the headings "RIGHT OUTPUT"
and "LEFT OUTPUT", and `F2`, `F4` `3A SB` with "WARNING: DO NOT OVER FUSE" over the heading "9VAC HOLDING" (the
"RIGHT OUTPUT" heading sits over F1 and F2, "LEFT OUTPUT" over F3 and F4).

## 2-Flipper Wiring Diagram (PDF 109, printed page 99)

Read from a 200 dpi render and a 400 dpi crop of the SSFB connector area. Flipper board connector CN2 as drawn:

| CN2 pin | Wire | Drawn to |
| --- | --- | --- |
| 1, 2 | GRY/YEL | LEFT FLIP COIL ("LEFT FLIP POWER") |
| 4, 5 | BLU/YEL | RIGHT FLIP COIL |
| 6 | GRY | FROM XFMR ("9 VAC") |
| 7 | GRY/GRN | FROM XFMR ("9 VAC") |
| 8, 9 | RED/YEL | I/O BD J10-1 / J10-2 ("50 VDC") |

Each flipper coil, with its diode, is drawn between its CN2 pins and the I/O board's J9: the left coil to J9-8 `ORG/GRY`
(Q15) and the right coil to J9-9 `ORG/VIO` (Q16).

## Cross-check with the Flipper Coils table (printed page 24)

The Flipper Coils table gives the right flipper "Cabinet Switch BLU-VIO SSFB CN1-7", "Switch Return WHT-GRY ... SSFB
CN1-3", "E.O.S. BRN-VIO RT. EOS SW. TO CN1-1" and the left flipper "Cabinet Switch BLU-GRY SSFB CN1-10", "Switch Return
WHT-VIO ... SSFB CN1-5", "E.O.S. BRN-GRY LT. EOS SW. TO CN1-9"; both rows give "Switch Drive GRN-GRY ... SSFB CN1-4".
These agree with the schematic's "A" (CN1-7, 3, 1) and "B" (CN1-10, 5, 9) labels, so "A" is the right flipper and "B"
the left.

## Notes

- The Flipper Coils table gives the flipper coil outputs as right `CN2-7, 8` ("50v Q2, Q3, / 8vAC SR1") and left
  `CN2-4, 5` ("50v Q2, Q10, / 8vAC S R2"), and the 8vAC hold as "to SSFB CN2-9, 10". The 2-Flipper Wiring Diagram
  (printed page 99) wires the left coil to CN2-1/2 and the right coil to CN2-4/5, and the SSFB schematic prints
  CN2-1/2 as COIL "B" (the left, by the CN1 cross-check) with Q9 and Q10, CN2-4/5 as COIL "A" (the right) with Q2 and
  Q3, CN2-6/7 as 8.0VAC and CN2-8/9 as +50.0VDC (CN2 has 9 pins; "CN2-10" does not exist on this board). The table's
  pins and its left "Q2" disagree with both pages. The "50vDC Power ... to SSFB CN2-11, 12" cell in the Flipper Coils
  table likewise names pins that CN2 does not have, and the wiring diagram brings the 50 VDC from I/O board
  J10-1/J10-2 where the flowchart checks J10 pins 4 and 5.
- The theory text speaks of "9 Volt DC holding voltage" and the flowchart of "9v AC" and "8v AC"; the schematic prints
  `8.0VAC`; the board layout prints "9VAC HOLDING" and the wiring diagram "9 VAC".
- The theory text says the EOS switch is "a normally closed switch" connected in series with the cabinet flipper switch;
  the flowchart calls the cabinet flipper switch "(N. O. switch)".
