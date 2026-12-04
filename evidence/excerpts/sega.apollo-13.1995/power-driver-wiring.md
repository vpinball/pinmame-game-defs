# Apollo 13 — Backbox I/O Power Driver Board Detailed Wiring Diagram

Read from `Apollo_13_Manual.pdf` (IPDB 3592), PDF page 100 (printed page 90, Section 5 Chapter 1 "Backbox Wiring").
The diagram is printed rotated 90 degrees on the page; it was rotated and read from 300 dpi crops, with the OCR text used
only to find the page. The drawing carries the title "I/O POWER DRIVER BOARD WIRING DIAGRAM" and the date `11-21-95`.
Small print on the shaker motor board and the relay boards is at the limit of the scan; uncertain items are marked.

## High current coils, connector J8 (50 VDC HIGH POWER, fuse F21 5A S/B, F20 3A S/B)

Each coil shows its gauge-turns (the part number is not on this page) with a diode, between the 50 VDC rail and the
connector pin; the transistor is the Q number. Solenoid labels `SOL n` are printed at the rail end of each coil.

| J8 pin | Wire | Transistor, label as printed | Coil drawn | SOL |
| --- | --- | --- | --- | --- |
| 1 | BRN/BLK | Q1 TROUGH UP KICKER | 24-940 | SOL 1 |
| 3 | BRN/RED | Q2 AUTO LAUNCH | 24-940 | SOL 2 |
| 4 | BRN/ORG | Q3 RIGHT EJECT | 27-1500 | SOL 3 |
| 5 | BRN/YEL | Q4 CENTER EJECT | 27-1500 | SOL 4 |
| 6 | BRN/GRN | Q5 LEFT EJECT | 28-1050 | SOL 5 |
| 7 | BRN/BLU | Q6 NOT USED | "NO COIL AT THIS LOCATION" | (none) |
| 8 | BRN/VIO | Q7 SHAKER MOTOR | (goes to the shaker motor board connector, below) | (none) |
| 9 | BRN/GRY | Q8 KNOCKER | 23-800 | SOL 8 |

No J8 pin 2 is printed. The coil for Q7 is not drawn; BRN/VIO runs to the "SHAKER MOTOR BD 530-5065-00". The knocker
coil's BRN/GRY lead crosses the BRN/VIO wire with a hop and no junction dot: the two are not joined.

## High current coils, connector J9

| J9 pin | Wire | Transistor, label as printed | Coil drawn | SOL |
| --- | --- | --- | --- | --- |
| 1 | BLU/BRN | Q9 LEFT TURBO | 26-1200 | SOL 9 |
| 2 | BLU/RED | Q10 BOTTOM TURBO | 26-1200 | SOL 10 |
| 4 | BLU/ORG | Q11 RIGHT TURBO | 26-1200 | SOL 11 |
| 5 | BLU/YEL | Q12 LEFT SLING | 26-1200 | SOL 12 |
| 6 | BLU/GRN | Q13 RIGHT SLING | 26-1200 | SOL 13 |
| 7 | BLU/BLK | Q14 SUPER VUK (UNDER ARCH) | 24-940 | SOL 14 |
| 8 | ORG/GRY | Q15 LEFT FLIPPER GND | coil with diode (no gauge printed) | (to the flipper board) |
| 9 | ORG/VIO | Q16 RIGHT FLIPPER GND | coil with diode (no gauge printed) | (to the flipper board) |

No J9 pin 3 is printed. The Q15 and Q16 coils are drawn side by side in a small box, with a connector label that reads
`P1-2` and a part label `SFB CN2` [?] (very small print). The 50 VDC supply for the J9 coils is the YEL/VIO line from
J10 (`J10 P4/5`).

## Low current coils, connector J7 (20 VDC BRN)

| J7 pin | Wire | Transistor, label as printed | Coil drawn | SOL |
| --- | --- | --- | --- | --- |
| 1 | (20 VDC BRN rail, from J7 pin 1) | | | |
| 2 | VIO/BRN | Q17 5 BALL LOCKOUT | 25-1240 | SOL 17 |
| 3 | VIO/RED | Q18 UP/DOWN RAMP | 27-1500 | SOL 18 |
| 4 | VIO/ORG | Q19 MOON MOTOR RELAY | (relay, no coil drawn here; goes to "MOON RELAY") | SOL 19 |
| 6 | VIO/YEL | Q20 ROCKET MOTOR RELAY | (relay; goes to "ROCKET RELAY") | SOL 20 |
| 7 | VIO/GRN | Q21 TRAP DOOR | 28-1050 | SOL 21 |
| 8 | VIO/BLU | Q22 8 BALL RELEASE | 27-1500 | SOL 22 |
| 9 | VIO/BLK | Q23 UP/DOWN POST | 27-1500 | SOL 23 |
| 10 | VIO/GRY CABINET | Q24 COIN METER | "IF REQUIRED" (coil with diode) | SOL 24 |

No J7 pin 5 is printed.

## Flash lamps, connector J6 (20 VDC ORG, `20 VDC LOW POWER`)

Each row shows four lamp symbols joined together and returning to the ORG 20 VDC rail (`FL 1` to `FL 8`, J6-10 `20 VDC
ORG`).

| J6 pin | Wire | Transistor | Label as printed |
| --- | --- | --- | --- |
| 1 | BLK/BRN | Q25 | INSERT X 1 / UNDER RT RAMP X3 |
| 2 | BLK/RED | Q26 | INSERT X 1 / UNDER RT RAMP X3 |
| 3 | BLK/ORG | Q27 | INSERT X 1 / UNDER RT RAMP X3 |
| 4 | BLK/YEL | Q28 | INSERT X 1 / POPS X 1 BACK PANEL X 1 |
| 5 | BLK/GRN | Q29 | BACK PANEL X 1 / UP RT X 1 LOW RT X 2 |
| 6 | BLK/BLU | Q30 | UPPER LEFT X 1 / ROCKET X 1 LOWER LEFT X 1 |
| 7 | BLK/VIO | Q31 | INSERT X 1 / BACK PANEL X 1 POPS 2 |
| 8 | BLK/GRY | Q32 | INSERT X 2 / ROCKET X2 |
| 10 | ORG | 20 VDC | `20 VDC ORG` |

No J6 pin 9 is printed. Q28 prints "POPS X 1" here against "Pop Bumper Area X2" in the Coils Detailed Chart Table; Q29
prints "BACK PANEL X 1" and "UP RT X 1 LOW RT X 2"; Q30 prints "UPPER LEFT X 1", "ROCKET X 1", "LOWER LEFT X 1" (the chart
prints Upper Left Playfield X1, Lower Left Playfield X1, Backpanel X1); Q31 prints "POPS 2" (the chart prints Pop Bumper
Area X1).

## Power and fuses

- `BRDG 1` (50 VDC): `J11 P3 48 VAC` through `F6 7A S/B` and `J11 P2 48 VAC`; output `50 VDC`, fuse `F21 5A S/B` to the
  high-power rail, `F20 3A S/B` to `J10 P3 N/U`.
- `BRDG 2` (20 VDC low power): `J17 P6 16 VAC` and `J17 P7 16 VAC` through `F7 5A S/B`.
- `BRDG 20` (controlled lamps): `J17 P8 13 VAC` and `J17 P9 13 VAC` through `F22 8A S/B`; output `18 VDC` to `J13 P10`
  with the label "CONTROLLED LAMPS".
- `J10 P4/5` YEL/VIO 50 VDC to the bottom-side playfield magnet driver through a `4A S/B` fuse.

## General Illumination (G.I.) block

Connector `J14` "FROM XFORMER": pins 1, 2, 3 `YEL`; pins 4, 5, 6 `YEL/WHT`. A box labelled `G RELAY` (a double-pole
double-throw relay with contacts numbered 1 to 6 and a coil with a `1N4004` diode and a transistor labelled `Q200`
[?]), its coil terminals 7 and 8 labelled `RLY DRV` (to Q200) and `20 VDC`, switches the G.I. feeds. Connector `J15` "TO PLFD GI": pin 1 `WHT/BRN`, pin 2 `WHT/YEL`, pin 3
`WHT/GRN`, pin 4 `WHT/VIO` (each through a fuse symbol), pin 5 `KEY`, pin 6 `BRN`, pin 7 `YEL`, pin 8 `GRN`, pin 9
`VIO`. The G.I. block is not labelled with bulb locations on this page.

## Connectors J2 and J3 (cabinet printer interface and magnet interface)

`J2` (to "CABINET PRNTR INT"): 1 `OUTPUT 0 ORG/BRN`, 2 `OUTPUT 1 ORG/RED`, 3 `OUTPUT 2 ORG/BLK`, 4 `KEY`, 5 `OUTPUT 3
ORG/YEL`, 6 `OUTPUT 4 ORG/GRN`, 7 `OUTPUT 5 ORG/BLU`, 8 `OUTPUT 6 ORG/VIO`, 9 `OUTPUT 7 ORG/GRY`, 10 `PRNTR ENABLE
ORG/WHT`.

`J3` (12 pins): 1 `PRNTR BUSY BRN`, 2 to 7 `N/U` (printed as N/U on each of the six wires), 8 `KEY`, 9 `PRNTR CLK
BRN/WHT`, 10 `PRNTR CNTL GRN/WHT`, 11 `MAG CLK BLU/WHT`, 12 `MAG CLR WHT/BRN/BLK`. The two MAG wires go to the box "LAMP 7 SEG MAG INT BD" ("BOTTOM SIDE
PLAYFIELD"), which also shows `+5 VDC`, a `BLU/WHT` line to a `MAG DRVR` block, then `BLU` to the magnet coil, and the
`J10 P4/5` `50 VDC YEL/VIO` supply through the `4A S/B` fuse.

## Rocket and moon relay boards and shaker motor board

- "J7-1 I/O BOARD" 20 VDC feeds two relay boards (`530-5010-00` [?]). `VIO/YEL ROCKET RELAY` (from Q20) and `VIO/ORG
  MOON RELAY` (from Q19) drive the relay coils. Each relay board shows contacts `N.O.`, `N.C.`, `COM`, `WHT`, a `BLK/YEL`
  (rocket) or `BLK/ORG` (moon) wire to `J11-3` / `J11-2`, and a `YEL/BLK` wire from `J10-10` through a motor symbol to
  the `WHT` common.
- "SHAKER MOTOR BD 530-5065-00" [?]: connector `J1` takes the `BRN/VIO` line from Q7 on pins 8 and 7 (joined), which
  runs across to the `J2` side, and "+15 VAC" `RED/WHT FROM TRANSFORMER` on pins 1 and 2 (joined, the wire drawn into
  pin 2). Three fuses labelled `2.5A`, each followed by a diode `1N5404`: the bottom fuse and diode take the
  transformer feed from pins 1/2; the two upper fuses hang off a separate line on pin 4 and the pin beside it (joined;
  the second digit looks like `5` [?], and the cabinet wiring diagram prints pins 4 and 3). The top diode ends at a
  contact labelled `N.C.`; the middle diode joins the bottom diode's output, which runs through a `1 RESISTOR` to
  `J2`. `J2` goes to the "CABINET SHAKER MOTOR 12VDC" with `RED` and `BLU` leads. The cabinet wiring diagram (printed
  page 98) draws the same board as "520-5065-00" [?] with "+16 VAC" [?].

## Notes

- Names differ from the Coils Detailed Chart Table: Q5 prints `LEFT EJECT` here (chart: ROCKET BALL EJECT); Q3 prints
  `RIGHT EJECT` (chart: RIGHT BALL EJECT); Q4 prints `CENTER EJECT` (chart: CENTER BALL EJECT); Q17 prints `5 BALL
  LOCKOUT` (chart: 5-BALL TROUGH LOCK BALL); Q22 prints `8 BALL RELEASE` (chart: 8 BALL LOCK PLUNGER); Q24 prints `COIN
  METER` with a coil "IF REQUIRED" (chart: NOT USED); Q15 and Q16 print `LEFT FLIPPER GND` and `RIGHT FLIPPER GND`
  (chart: LEFT/RIGHT FLIPPER ENABLE).
- The page shows J7 and J6 wire colours in the chart's colours (VIO/xxx and BLK/xxx written with a slash); the chart
  writes the same colours with a hyphen.
