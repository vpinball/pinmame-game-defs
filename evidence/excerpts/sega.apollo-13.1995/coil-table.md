# Apollo 13 — Coils Detailed Chart Table and Flipper Coils

Read from `Apollo_13_Manual.pdf` (IPDB 3592): PDF page 34 (printed page 24, Section 3 Chapter 2, "Coils Detailed Chart
Table" with the "FLIPPER COILS" table at the foot) and PDF page 35 (printed page 25, "Coils Detailed Chart Table
Continued"). Read from 200 dpi renders; the flipper table was re-read from a 400 dpi crop. The Windows OCR was used only
to find the pages.

The `Driver Ouput Board` column (spelling as printed on the header) prints `I/O Pwr. Drvr.` on every row of the three
coil groups and the flash group and is omitted from the tables. The last column prints the coil gauge-turns over the
coil part number; both are joined with ` / ` here. Column headings: "Drive Transistor (D.T.)", "Driver Ouput Board",
"D.T. Control Line Color", "D.T. Control Line Connect", "Power Line Color", "Power Line Connnection" (as printed on
page 24), "Power Voltage", "Coil GA/Turn".

## High Current Coils Group 1 (PDF 34)

| # | Name as printed | D.T. | Control colour | Control connect | Power colour | Power connection | Voltage | Coil GA-turns / part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | TROUGH UP-KICKER | Q1 | BRN-BLK | J8-P1 | YEL-VIO | J10-4/5 | 50v | 25-1240 / 090-5036-01 |
| #2 | AUTO LAUNCH | Q2 | BRN-RED | J8-P3 | YEL-VIO | J10-4/5 | 50v | 24-940 / 090-5036-01 |
| #3 | RIGHT BALL EJECT | Q3 | BRN-ORG | J8-P4 | YEL-VIO | J10-4/5 | 50v | 27-1500 / 090-5004-01 |
| #4 | CENTER BALL EJECT | Q4 | BRN-YEL | J8-P5 | YEL-VIO | J10-4/5 | 50v | 27-1500 / 090-5004-01 |
| #5 | ROCKET BALL EJECT | Q5 | BRN-GRN | J8-P6 | YEL-VIO | J10-4/5 | 50v | 28-1050 / 090-5046-00 |
| #6 | NOT USED (shaded) | Q6 | BRN-BLU | J8-P7 | BRN | -- | (shaded) | (shaded) |
| #7 | SHAKER MOTOR | Q7 | BRN-VIO | J8-P8 | YEL-VIO | J10-4/5 | 50v | N/A |
| #8 | KNOCKER | Q8 | BRN-GRY | J8-P9 | YEL-VIO | J10-4/5 | 50v | 23-800 / 090-5001-01 |

On the shaded #6 row the printed cells are `NOT USED`, `Q6`, `I/O Pwr. Drvr.`, `BRN-BLU`, `J8-P7`, `BRN`, then
dashes in the power connection and voltage cells and a blank coil cell. No `J8-P2` is printed on any row.

## High Current Coils Group 2 (PDF 34)

| # | Name as printed | D.T. | Control colour | Control connect | Power colour | Power connection | Voltage | Coil GA-turns / part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #9 | LEFT TURBO BUMPER | Q9 | BLU-BRN | J9-P1 | YEL-VIO | J10-4/5 | 50v | 26-1200 / 090-5044-00 |
| #10 | BOTTOM TURBO BUMPER | Q10 | BLU-RED | J9-P2 | YEL-VIO | J10-4/5 | 50v | 26-1200 / 090-5044-00 |
| #11 | RIGHT TURBO BUMPER | Q11 | BLU-ORG | J9-P4 | YEL-VIO | J10-4/5 | 50v | 26-1200 / 090-5044-00 |
| #12 | LEFT SLINGSHOT | Q12 | BLU-YEL | J9-P5 | YEL-VIO | J10-4/5 | 50v | 26-1200 / 090-5044-00 |
| #13 | RIGHT SLINGSHOT | Q13 | BLU-GRN | J9-P6 | YEL-VIO | J10-4/5 | 50v | 26-1200 / 090-5044-00 |
| #14 | SUPER VUK (UNDER ARCH) | Q14 | BLU-BLK | J9-P7 | YEL-VIO | J10-4/5 | 50v | 24-940 / 090-5036-01 |
| #15 | LEFT FLIPPER ENABLE | Q15 | ORG-GRY | J9-P8 | GRY-YEL | J10-4/5 | 50v | 22-1080 / 090-5032-00 |
| #16 | RIGHT FLIPPER ENABLE | Q16 | ORG-VIO | J9-P9 | BLU-YEL | J10-4/5 | 50v | 22-1080 / 090-5032-00 |

No `J9-P3` is printed on any row.

## Low Current Coils Group 1 (PDF 34)

| # | Name as printed | D.T. | Control colour | Control connect | Power colour | Power connection | Voltage | Coil GA-turns / part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #17 | 5-BALL TROUGH LOCK BALL | Q17 | VIO-BRN | J7-P2 | BRN | J7-1 | 20v | 25-1240 / 090-5036-01 |
| #18 | UP/DOWN RAMP | Q18 | VIO-RED | J7-P3 | BRN | J7-1 | 20v | 27-1500 / 090-5004-01 |
| #19 | MOON MOTOR RELAY | Q19 | VIO-ORG | J7-P4 | BRN | J7-1 | 20v | 24V DC / 10A DPDT |
| #20 | ROCKET MOTOR RELAY | Q20 | VIO-YEL | J7-P6 | BRN | J7-1 | 20v | 24V DC / 10A DPDT |
| #21 | TRAP DOOR | Q21 | VIO-GRN | J7-P7 | BRN | J7-1 | 20v | 28-1050 / 090-5046-00 |
| #22 | 8 BALL LOCK PLUNGER | Q22 | VIO-BLU | J7-P8 | BRN | J7-1 | 20v | 27-1500 / 090-5004-01 |
| #23 | UP/DOWN POST | Q23 | VIO-BLK | J7-P9 | BRN | J7-1 | 20v | 27-1500 / 090-5004-01 |
| #24 | NOT USED (shaded) | Q24 | VIO-GRY | J7-P10 | BRN | -- | (shaded) | (shaded) |

No `J7-P1` or `J7-P5` is printed as a control connect. The relay rows #19 and #20 print "24V DC" and "10A DPDT" in
place of a coil gauge and part number.

## Flash Lamps (FLAMP) (PDF 35, "Coils Detailed Chart Table Continued")

Each flash lamp number lists its locations with a quantity (printed `X3`, `X1`, ...) and the bulb type with its part
number. The control and power columns are the same layout as above. All power lines are ORG, `J6-P10`, 20v. The "Bulb
Type" cell lists, from the top: bulb count and type, with the part number printed beneath.

| # | Locations and quantities as printed | D.T. | Control colour | Control connect | Power colour | Power connection | Voltage | Bulb type as printed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | Under Right Ramp X3; Backbox Insert X1 | Q25 | BLK-BRN | J6-P1 | ORG | J6-P10 | 20v | 3X #906 (165-5004-00); 1X #89 (165-5000-89) |
| #2 | Under Right Ramp X3; Backbox Insert X1 | Q26 | BLK-RED | J6-P2 | ORG | J6-P10 | 20v | 3X #906 (165-5004-00); 1X #89 (165-5000-89) |
| #3 | Under Right Ramp X3; Backbox Insert X1 | Q27 | BLK-ORG | J6-P3 | ORG | J6-P10 | 20v | 3X #906 (165-5004-00); 1X #89 (165-5000-89) |
| #4 | Pop Bumper Area X2; Backpanel X1; Backbox Insert X1 | Q28 | BLK-YEL | J6-P4 | ORG | J6-P10 | 20v | 4X #89 (165-5000-89) |
| #5 | Upper Right Playfield X1; Lower Right Playfield X2; Backpanel X1 | Q29 | BLK-GRN | J6-P5 | ORG | J6-P10 | 20v | 4X #89 (165-5000-89) |
| #6 | Upper Left Playfield X1; Lower Left Playfield X1; Backpanel X1 | Q30 | BLK-BLU | J6-P6 | ORG | J6-P10 | 20v | 3X #89 (165-5000-89) |
| #7 | Pop Bumper Area X1; Backpanel X1; Backbox Insert X1 | Q31 | BLK-VIO | J6-P7 | ORG | J6-P10 | 20v | 3X #89 (165-5000-89) |
| #8 | Rocket Area X2; Backbox Insert X2 | Q32 | BLK-GRY | J6-P8 | ORG | J6-P10 | 20v | 4X #89 (165-5000-89) |

No flash lamp row prints `J6-P9`. The #906 bulb part number prints `165-5004-00`; the #89 prints `165-5000-89`.

## Aux. Data Line (PDF 35)

Header: "Aux. Data Line", "Driver Output Board LOC. Under Playfield", "D.T. Control Line Color", "D.T. Control Line
Connect", "Power Line Color", "Power Line Connection", "Power Voltage". The drive transistor and coil cells are shaded.

| # | Name | Driver output board | Control colour | Control connect | Power colour | Power connection | Voltage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | Magnet Grab | Magnet Driver | BLUE | P4 | YEL-VIO | P3 | 50v |
| #2 | Magnet Hold | Magnet Driver | BLUE | P4 | YEL-VIO | P3 | 50v |

Both rows print the same control line and connections.

## FLIPPER COILS (PDF 34)

Columns: SSFB Nº, Flipper Coil, Cabinet Switch, Switch Drive, Switch Return, E.O.S., GND, Flipper 50vDC Power, Flipper
8vAC Hold, Flipper Coil Output.

| SSFB Nº | Flipper Coil | Cabinet Switch | Switch Drive | Switch Return | E.O.S. | GND | Flipper 50vDC Power | Flipper 8vAC Hold | Flipper Coil Output |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SSFB 1 | Lwr. Rt. Flipper 22-1080 | BLU-VIO / SSFB CN1-7 | GRN-GRY / CPU CN8-9 TO SSFB CN1-4 | WHT-GRY / CPU CN10-1 TO SSFB CN1-3 | BRN-VIO / RT. EOS SW. TO CN1-1 | BLK / CPU CN5 TO CN1-6 | BLK-WHT / PPB J7-1, -5 to SSFB CN2-11, 12 | GRY-GRN-GRY / P/S CN1-10, -11, to SSFB CN2-9, 10 | 50v Q2, Q3, / 8vAC SR1 / CN2-7, 8 |
| SSFB 1 | Lwr. Lt. Flipper 22-1080 | BLU-GRY / SSFB CN1-10 | GRN-GRY / CPU CN8-9 TO SSFB CN1-4 | WHT-VIO / CPU CN10-2 TO SSFB CN1-5 | BRN-GRY / LT. EOS SW. TO CN1-9 | BLK / CPU CN5 TO CN1-6 | BLK-WHT / PPB J7-1, -5 to SSFB CN2-11, 12 | GRY-GRN-GRY / P/S CN1-10, -11, to SSFB CN2-9, 10 | 50v Q2, Q10, / 8vAC S R2 / CN2-4, 5 |

Both rows print "SSFB 1" in the first column. The left flipper 8vAC output cell reads `S R2` [?] (the first letter of
the left cell may be `S` as part of `SR2`) and its 50v cell reads `Q2, Q10,`; the right row reads `Q2, Q3,` and `SR1`.

## Typical Switch, Coil & Lamp Wiring (PDF 35)

Drawing title "TYPICAL SWITCH, COIL & LAMP WIRING". Labels: switch side view with terminals `N.C.` `N.O.` `COM` and wires
`WHT` `GRN`, with a diode (`1N4001`); coil drawing with callouts `Anode (Non-Banded Side)`, `Cathode (Banded Side)`, a
diode marked `1N4004`, `Power Supply Voltage`, `Drive Transistor` (to ground); lamp drawing with `YEL`, `COMMON`, `RED`,
"Diode 1N4001".

## Notes

- The Flash Lamps header on page 35 prints "Bulb Type" and the Aux. Data Line header prints "Power Line Connection" while
  page 34 headers print "Power Line Connnection" (three n's) and "Driver Ouput Board".
- Flipper coil outputs: the coil group lists #15 LEFT FLIPPER ENABLE and #16 RIGHT FLIPPER ENABLE as 50v coils
  (22-1080 / 090-5032-00) on Q15 and Q16, while the FLIPPER COILS table lists the flippers with Q2/Q3 and Q2/Q10
  and SR1/SR2.
