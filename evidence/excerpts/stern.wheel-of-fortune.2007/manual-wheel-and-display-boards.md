# Stern Wheel of Fortune (2007) — WoF test menu, opto amplifier, wheel board and mini display board (manual transcription)

Status: **transcribed from the rendered factory page; not independently reviewed.** This is a literal transcription. It makes no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Wheel Of Fortune Service Game Manual*, Stern Pinball, Inc., 2007 (downloaded 2027-01-01 from `https://www.ipdb.org/files/5254/Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf`) |
| Original PDF | `Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf` (204 pages) |
| PDF SHA-256 | `539b9b2bef7110cf6df4ca99f5466cda27bb4570eec794158ccf55e84528ce56` |
| Locator | PDF pages **37** (printed "Section 3, Chapter 2, Page 17"), **151** (printed "Section 5, Chapter 4, Page 131") and **152-157** (printed pages 132-137) |
| Method | Visual transcription of 250-350 dpi renders of the cited pages and of enlarged schematic crops. Schematic connections are read from the drawn lines and set out here as tables. |
| Blank-cell convention | `— (printed blank)` means the printed cell was visibly empty; it is never completed from a neighbouring row. |

## PDF page 37: Wheel of Fortune tests

### Wheel of Fortune Tests

To initiate, from the DIAGNOSTICS MENU, select the "WoF" Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. The GAME TEST MENU consists of three (3) parts: Wheel Motor Test, Wheel L.E.D. Tests (Single & All Wheel L.E.D. Tests) and Auxiliary Display Test. Follow the on-screen prompts. Menu subject to change. These Menus are provided to allow the technician a simple method of testing game specific coils, switches and PCBs, if required.:

### Wheel Motor Test

To initiate, from the WoF TEST MENU, select the "TEST" Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. This test lines up the Wheel Point/Award Amount with the Dot Display & programming. Coil Transistors Q4 – Q7 are energized in this test in specific pairing which results in a smooth wheel rotation. Switch 47 is the OPTO on the PCB (see Switch Test, Page 14; as you move the wheel, Sw. 47 will light up. ). This alignment test is also done automatically at power-up or wheel usage.

### Wheel L.E.D. Tests (Single Wheel L.E.D. Test & All Wheel L.E.D. Test)

To initiate, from the WoF TEST MENU, select the "LED" Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. Select either the "ONE" or "ALL" Icons.

Upon entering Single Wheel L.E.D. Test, you will notice the first LED is shown along with the LED lit up on the actual Wheel. The Dot Matrix Display will light up (highlight) the corresponding '4-square' dots in the on-screen matrix and display its name for reference (see Single Coil or Flash Lamp Test, #25 FLASH: WHEEL (X4), Page 15, to energize F1–F4).

Upon entering All Wheel L.E.D. Test, you will notice all of the LEDs will blink on and off along with the LEDs on the actual Wheel. For troubleshooting, wiring & schematics, review Section 5, Chapter 4, PCBs, Pages 132–135.

### Auxiliary Dot Display Test

To initiate, from the WoF TEST MENU, select the "DOT TEST" Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. Both the actual Auxiliary Display and the corresponding "Mini-Dot Display" shown on the main Dot Display will cycle through tests to determine all LEDs in each LED block are lighting up correctly. For schematic, review Section 5, Chapter 4, PCBs, Pages 136–137.

Two pictured screens, both titled "AUXILIARY DOT DISPLAY TEST": "USE -/+ TO OPERATE MANUALLY / PRESS 'BACK' TO EXIT" and "PRESS 'SELECT' TO RESUME / PRESS 'BACK' TO EXIT".

## PDF page 151: opto amplifier board 520-5239-01

Headings: "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01-ASY) Component Layout & Parts (for OPTO Switches 51 & 53)" and "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01) Wiring (General) (OPTO Switches 51 & 53)". Board legends: "520-5239-01", "237-0301-00 REV.-D".

### Connectors J1-J4 (wiring drawing; cables from the transceiver PCBs, "Qty. 2 per Switch", 500-6775-00)

| Connector | Printed function | Pin | Wire | Signal | Switch |
| --- | --- | --- | --- | --- | --- |
| J1 | TRANSMITTER 1 | 1 | SILVER | Anode | SWITCH 51 |
| J1 | TRANSMITTER 1 | 2 | COPPER | Cathode | SWITCH 51 |
| J2 | RECEIVER 1 | 1 | SILVER | Anode | SWITCH 51 |
| J2 | RECEIVER 1 | 2 | COPPER | Cathode | SWITCH 51 |
| J3 | TRANSMITTER 2 | 1 | SILVER | Anode | SWITCH 53 |
| J3 | TRANSMITTER 2 | 2 | COPPER | Cathode | SWITCH 53 |
| J4 | RECEIVER 2 | 1 | SILVER | Anode | SWITCH 53 |
| J4 | RECEIVER 2 | 2 | COPPER | Cathode | SWITCH 53 |

### Connector J5 ("Part of Playfield Cable", heading "Switch Matrix")

| Pin | Wire | Signal | Destination |
| --- | --- | --- | --- |
| 1 | WHT-ORG | Return | to CPU PCB J6-P7 |
| 2 | WHT-GRN | Return | to CPU PCB J6-P5 |
| 3 | GRN-YEL | Drive | to CPU PCB J1-P5 |
| 4 | BLK | Ground | — (printed blank) |
| 5 | RED | +5V DC | to I/O PCB J16-P8 |

Board silkscreen at J5, pins 1 to 5: "SW RTN1", "SW RTN2", "SW COM", "GND", "VDC".

### Parts

| ITEM | QTY | PART NUMBER | REF-DESIGNATOR | DESCRIPTION |
| --- | --- | --- | --- | --- |
| — | 1 | 520-5239-01-ASY | OPTO Transmitter/Receiver Amplifier PCB | (incl. Items 1–14 + Item 15 spacers) |
| 1 | 1 | — (printed blank) | R7 | Resistor SMT 805, 150K Ω 1/10W 5% |
| 2 | 2 | — (printed blank) | R5, R6 | Resistor SMT 805, 180 Ω 1/10W 5% |
| 3 | 1 | — (printed blank) | R9 | Resistor SMT 805, 180K Ω 1/10W 5% |
| 4 | 4 | — (printed blank) | R1, R3, R12, R13 | Resistor SMT 805, 1K Ω 1/10W 5% |
| 5 | 2 | — (printed blank) | R10, R11 | Resistor SMT 805, 1M Ω 1/10W 5% |
| 6 | 2 | — (printed blank) | R2, R4 | Resistor SMT 805, 470 Ω 1/10W 5% |
| 7 | 1 | — (printed blank) | R8 | SResistor SMT 805, 6.8K Ω 1/10W 5% |
| 8 | 3 | — (printed blank) | C1, C2, C3 | Cap.-SMT Cer. .1uF 50v 10% X7R |
| 9 | 2 | — (printed blank) | D1, D2 | Diode, 1N4148W, 100v, 350MW |
| 10 | 2 | — (printed blank) | Q1, Q2 | Transistor, MMST3904, NPN, 40v, .02A |
| 11 | 1 | — (printed blank) | U1 | LM339M, Low Power Offset QUA |
| 12 | 4 | Mfg. 22-23-2021 | J1, J2, J3, J4 | Conn. 2-Pin, 0.1 Header (1 Row, VT, Tin) |
| 13 | 1 | Mfg. 640445-5 | J5 | Conn. 5-Pin, .156 Header (1 Row, VT, Tin) |
| 14 | 2 | Mfg. APT3216SURC | L1, L2 | LEDD-SMT, Red 1206 |
| 15 | 4 | 254-5007-02 | corners | Spacer, 1/4" Slf. Rtn. (.153" ID X 9/32" OD X 3/8") |

## PDF page 152: "Wheel LED & OPTO PCB (520-5283-00) Schematic"

### Latch outputs and LEDs

All six latches are drawn as 74ACT574. U2, U3, U4 are clocked by CLK 1; U5, U6, U7 by CLK 2. "Series resistor" is in ohms as printed. "Return" is where the resistor goes. White LEDs carry no colour on the schematic; their only marking there is the side legend "7 × LM1-PWR1-11-N1-MT" (U4 row) and "6 × LM1-PWR1-11-N1-MT" (U7 row).

| Latch | Output | Pin | LED | Colour on schematic | Series resistor | Return / other connection |
| --- | --- | --- | --- | --- | --- | --- |
| U2 | Q0 | 19 | D1 | RED | R13 110 | Q1 collector |
| U2 | Q1 | 18 | D2 | RED | R14 110 | Q1 collector |
| U2 | Q2 | 17 | D3 | RED | R15 110 | Q1 collector |
| U2 | Q3 | 16 | D4 | RED | R16 110 | Q1 collector |
| U2 | Q4 | 15 | D5 | RED | R17 110 | Q1 collector |
| U2 | Q5 | 14 | D6 | RED | R18 110 | Q1 collector |
| U2 | Q6 | 13 | D7 | RED | R19 110 | Q1 collector |
| U2 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | to U1 pin 11 (output pin 10 = RED OE) and U4 pin 1 /OE |
| U3 | Q0 | 19 | D8 | RED | R20 110 | Q2 collector |
| U3 | Q1 | 18 | D9 | RED | R21 110 | Q2 collector |
| U3 | Q2 | 17 | D10 | RED | R22 110 | Q2 collector |
| U3 | Q3 | 16 | D11 | RED | R23 110 | Q2 collector |
| U3 | Q4 | 15 | D12 | RED | R24 110 | Q2 collector |
| U3 | Q5 | 14 | D13 | RED | R25 110 | Q2 collector |
| U3 | Q6 | 13 | D14 | RED | R26 110 | Q2 collector |
| U3 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |
| U4 | Q0 | 19 | D15 | not printed | R27 47 | ground |
| U4 | Q1 | 18 | D16 | not printed | R28 47 | ground |
| U4 | Q2 | 17 | D17 | not printed | R29 47 | ground |
| U4 | Q3 | 16 | D18 | not printed (drawn grey, NOT STUFFED) | R30 47 | ground (resistor drawn grey, NOT STUFFED) |
| U4 | Q4 | 15 | D19 | not printed | R31 47 | ground |
| U4 | Q5 | 14 | D20 | not printed | R32 47 | ground |
| U4 | Q6 | 13 | D21 | not printed (drawn grey, NOT STUFFED) | R33 47 | ground (resistor drawn grey, NOT STUFFED) |
| U4 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |
| U5 | Q0 | 19 | D22 | RED | R34 110 | Q3 collector |
| U5 | Q1 | 18 | D23 | RED | R35 110 | Q3 collector |
| U5 | Q2 | 17 | D24 | RED | R36 110 | Q3 collector |
| U5 | Q3 | 16 | D25 | RED | R37 110 | Q3 collector |
| U5 | Q4 | 15 | D26 | RED | R38 110 | Q3 collector |
| U5 | Q5 | 14 | D27 | RED | R39 110 | Q3 collector |
| U5 | Q6 | 13 | D28 | RED | R40 110 | Q3 collector |
| U5 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | to U7 pin 1 /OE and U1 pin 13 (output pin 12 = RED OE2) |
| U6 | Q0 | 19 | D29 | RED | R41 110 | Q4 collector |
| U6 | Q1 | 18 | D30 | RED | R42 110 | Q4 collector |
| U6 | Q2 | 17 | D31 | RED | R43 110 | Q4 collector |
| U6 | Q3 | 16 | D32 | RED | R44 110 | Q4 collector |
| U6 | Q4 | 15 | D33 | YEL | R45 110 | Q4 collector |
| U6 | Q5 | 14 | D34 | BLU | R46 110 | Q4 collector |
| U6 | Q6 | 13 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |
| U6 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |
| U7 | Q0 | 19 | D35 | not printed | R47 47 | ground |
| U7 | Q1 | 18 | D36 | not printed | R48 47 | ground |
| U7 | Q2 | 17 | D37 | not printed | R49 47 | ground |
| U7 | Q3 | 16 | D38 | not printed | R50 47 | ground |
| U7 | Q4 | 15 | D39 | not printed | R51 47 | ground |
| U7 | Q5 | 14 | D40 | not printed | R52 47 | ground |
| U7 | Q6 | 13 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |
| U7 | Q7 | 12 | — (printed blank) | — (printed blank) | — (printed blank) | no connection drawn |

Printed note beside U4: "D18 & D21 / R30 & R33 / NOT STUFFED".

Q1-Q4 are MMBT3904, base resistors R9, R10 (10 K, from RED OE) and R11, R12 (10 K, from RED OE2).

CLK 1 and CLK 2 come from J1 pin 9 through three U1 (74HC04) inverters: pin 1 in, pin 2 to pin 3, pin 4 to pin 5 and to the CLK 2 tag, pin 6 to the CLK 1 tag. C12 47 pfd at pin 1.

### J1 (12PIN KK100)

| Pin | Connection |
| --- | --- |
| 1 | R1 1 K to D0 |
| 2 | R2 1 K to D1 |
| 3 | R3 1 K to D2 |
| 4 | R4 1 K to D3 |
| 5 | R5 1 K to D4 |
| 6 | R6 1 K to D5 |
| 7 | R7 1 K to D6 |
| 8 | R8 1 K to D7 |
| 9 | to U1 pin 1 (clock), C12 |
| 10 | no connection drawn |
| 11 | +5v rail (C1-C8) |
| 12 | ground rail |

### J2 (10 PIN KK-100)

| Pin | Connection |
| --- | --- |
| 10 | +20 Vdc rail (C13 220 ufd 35v, C14 0.1 ufd, U8 pin 3 In) |
| 9 | ground side of C14 |
| 8 | no connection drawn |
| 7 | F1 cathode side (joined with pins 6, 5, 4) |
| 6 | joined with pins 7, 5, 4 |
| 5 | joined with pins 7, 6, 4 |
| 4 | joined with pins 7, 6, 5 |
| 3 | +5v / R59 22 K |
| 2 | D41 1N4148 to Q5 BSS123 |
| 1 | R58 33 to Q5 |

J3 (2 PIN KK-100): pins 1 and 2 are across R57 (pin 1 on the J5 side of R57, pin 2 on the U8 side). U8 is an LM317; R53, R54, R55, R56 are 4.7 ohm in parallel; R57 is printed "0 ohm"; F1-F4 are LXCL-PWF3 in series. OPTO 1 is an EE-SX1109 with R60 180 to +5v and R59 22 K.

Printed update note: "Schematic Only Update. Reference to J4 & J5 Test Pads removed. Value correction to R57 0 ohm (was 10 ohm). Trace line removed between old reference points (J4 & J5)." J4 and J5 are still drawn in grey.

### "AUXILLARY OUTPUTS" table (columns are STROBE, rows are DATA)

| DATA | BRN/WHT | GRN/WHT |
| --- | --- | --- |
| ORG/BRN | WHEEL PCB DATA 0 B1 | DISPLAY PCB DATA 0 C1 |
| ORG RED | WHEEL PCB DATA 1 B1 | DISPLAY PCB DATA 1 C1 |
| ORG/BLK | WHEEL PCB DATA 2 B2 | DISPLAY PCB DATA 2 C2 |
| ORG/YEL | WHEEL PCB DATA 3 B3 | DISPLAY PCB DATA 3 C3 |
| ORG/GRN | WHEEL PCB DATA 4 B4 | DISPLAY PCB DATA 4 C4 |
| ORG/BLU | WHEEL PCB DATA 5 B5 | DISPLAY PCB DATA 5 C5 |
| ORG/VIO | WHEEL PCB DATA 6 B6 | DISPLAY PCB DATA 6 C6 |
| ORG/GRY | WHEEL PCB DATA 7 B7 | DISPLAY PCB DATA 7 C7 |

## PDF page 153: "Wheel LED & OPTO PCB (520-5283-00) Wiring"

Cable legend: "Wheel Mech Cable 036-5525-09-98". Board label: "LED Wheel PCB 520-5283-00", "Rear View (bottom of PCB, rotated 90°)".

### Board side: J2

| Pin | Wire | Signal |
| --- | --- | --- |
| 10 | ORG | +18V DC |
| 9 | BLK | Ground |
| 8 | — (printed blank) | KEY |
| 7 | BLK-BRN | Coil Drive 25 |
| 6 | BLK-BRN | Coil Drive 25 |
| 5 | BLK-BRN | Coil Drive 25 |
| 4 | BLK-BRN | Coil Drive 25 |
| 3 | RED | +5V DC |
| 2 | TAN-VIO | Switch + |
| 1 | GRN-ORG | Switch - |

### Board side: J1

| Pin | Wire | Signal |
| --- | --- | --- |
| 12 | BLK | Ground |
| 11 | RED | +5V DC |
| 10 | — (printed blank) | KEY |
| 9 | BRN WHT | Clock 2 |
| 8 | ORG-GRY | Data 7 |
| 7 | ORG-VIO | Data 6 |
| 6 | ORG-BLU | Data 5 |
| 5 | ORG-GRN | Data 4 |
| 4 | ORG-YEL | Data 3 |
| 3 | ORG-BLK | Data 2 |
| 2 | ORG-RED | Data 1 |
| 1 | ORG-BRN | Data 0 |

### "Connects to Coil cable" (2-pin)

| Pin | Wire | Signal |
| --- | --- | --- |
| 1 | ORG | +18V DC |
| 2 | BLK-BRN | Coil Drive 25 |

### "Connects to Switch cable" (6-pin)

| Pin | Wire | Signal |
| --- | --- | --- |
| 1 | RED | +5V DC |
| 2 | BLK | Ground |
| 3 | BRN-WHT | Clock 2 |
| 4 | — (printed blank) | KEY |
| 5 | TAN-VIO | Switch + |
| 6 | GRN-ORG | Switch - |

### "Connects to Switch cable" (9-pin)

| Pin | Wire | Signal |
| --- | --- | --- |
| 1 | ORG-BRN | Data 0 |
| 2 | ORG-RED | Data 1 |
| 3 | ORG-BLK | Data 2 |
| 4 | ORG-YEL | ORG-YEL |
| 5 | ORG-GRN | ORG-GRN |
| 6 | ORG-BLU | ORG-BLU |
| 7 | ORG-VIO | ORG-VIO |
| 8 | ORG-GRY | ORG-GRY |
| 9 | — (printed blank) | KEY |

## PDF pages 154-155: "Wheel LED & OPTO PCB (520-5283-00) Component Layout & Parts" (and "Continued")

Page 154 view: "Rear View (Connectors and Stepper Motor)". Page 155 view: "Front View (LEDs & OPTO)", where the D18 and D21 positions are marked "NS". Board legend: "STERN PINBALL, INC. 520-5283-00 REV. B".

### Page 154 (items 1-14; header note ">>>15-30")

| ITEM | QTY. | SPI PART NR. | (MFG. P.N.) | REF-DESIGNATOR | DESCRIPTION |
| --- | --- | --- | --- | --- | --- |
| — | 1 | 520-5283-00 | — (printed blank) | Wheel LED & OPTO PCB | Complete PCB Assembly |
| 1 | 1 | 121-6017-00 | (101-0001790) | R57 | Resistor SMT 0805, 0.0 Ω 5% |
| 2 | 4 | 121-6020-00 | (101-0001827) | R9, R10, R11, R12 | Resistor SMT 0805, 10K 5% |
| 3 | 27 | — (printed blank) | (101-0001833) | R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43, R44, R45, R46 | Resistor SMT 0805, 110 Ω 5% |
| 4 | 1 | — (printed blank) | (101-0001897) | R60 | Resistor SMT 0805, 180 Ω 5% |
| 5 | 8 | 121-6022-00 | (101-0001905) | R1, R2, R3, R4, R5, R6, R7, R8 | Resistor SMT 0805, 1K Ω 5% |
| 6 | 1 | — (printed blank) | (101-0001949) | R59 | Resistor SMT 0805, 22K Ω 5% |
| 7 | 1 | 121-6024-00 | (101-0002009) | R58 | Resistor SMT 0805, 33 Ω 5% |
| 8 | 4 | — (printed blank) | (101-0002044) | R53, R54, R55, R56 | Resistor SMT 0805, 4.7 Ω 5% |
| 9 | 13 | 121-6014-00 | (101-0002065) | R27, R28, R29, R30, R31, R32, R33, R47, R48, R49, R50, R51, R52 | Resistor SMT 0805, 47 Ω 5% |
| 10 | 7 | 125-6001-00 | (121-0000056) | C2, C3, C4, C5, C6, C7, C8 | Capacitor SMT 0805, CER .1uF 50V 10% X7R |
| 11 | 1 | 125-6016-00 | (121-0004245) | C12 | Capacitor SMT 0805, CER 47pF 50V 5% NPO |
| 12 | 1 | — (printed blank) | (131-0003867) | C1 | Cap.-THT Radial Alum 470uF 25V 20% 85 |
| 13 | 1 | — (printed blank) | (134-0005898) | C13 | Cap.-THT Radial Alum 220uF 35V 20% 105C |
| 14 | 1 | — (printed blank) | (181-0004347) | D41 | Diode SMT Minimelf DL/LL4148 100V 500mW |

### Page 155 (items 15-29, in printed order; header note "<<< 1-14")

| ITEM | QTY. | SPI PART NR. | (MFG. P.N.) | REF-DESIGNATOR | DESCRIPTION |
| --- | --- | --- | --- | --- | --- |
| — | 1 | 520-5283-00 | — (printed blank) | Wheel LED & OPTO PCB | Complete PCB Assembly |
| 15 | 4 | — (printed blank) | (211-0003589) | Q1, Q2, Q3, Q4 | Trans.-SMT MMST/B3904, NPN, 40V, 0.2A SOT-23 |
| 16 | 1 | 110-6002-00 | (211-0011181) | Q5 | Trans.-SMT BSS123, 100V 6 Ω N-CHAN SOT-23 |
| 17 | 1 | — (printed blank) | (221-0000956) | U1 | IC-SMT 74HC04 Hex Inverter SO |
| 18 | 6 | — (printed blank) | (221-0006048) | U2, U3, U4, U5, U6, U7 | IC-SMT 74ACT574 Octal D-Type W/3 SOIC |
| 19 | 1 | — (printed blank) | (221-0009595) | U8 | IC-SMT LM317EMP, 1A 40V Linear SOT-223 |
| 22 | 25 | — (printed blank) | (425-0007678) | D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D22, D23, D24, D25, D26, D27, D28, D29, D30, D31, D32 | LEDD-SMT Red, 1206, Top |
| 23 | 1 | — (printed blank) | (425-0010706) | D33 | LEDD-SMT Ultrabright Yellow, 1206 |
| 24 | 1 | — (printed blank) | (425-0010805) | D34 | LEDD-SMT Blue, 1206, Top |
| 25 | 4 | — (printed blank) | (425-0015679) | F1, F2, F3, F4 | LEDD-SMT Superbright LXCL-PWF3 |
| 26 | 11 | — (printed blank) | (425-0015681) | D15, D16, D17, D19, D20, D21, D35, D36, D37, D38, D39, D40 (NS=NOT STUFFED D18, D21) | LEDD-SMT White 1210, LM1-PWR1-11-N1-MT |
| 27 | 1 | 112-6004-00 | (429-0015680) | OPTO1 | LEDO-SMT 3mm Horz. Slotted OPTO EE-SX11091 |
| 21 | 1 | — (printed blank) | (315-0004125) | J1 | Connector, 12-Pin KK100 Hdr. 1-Row, VT, Tin, .1” |
| 20 | 1 | — (printed blank) | (315-0003429) | J2 | Connector, 10-Pin Kk100 Hdr. 1-Row, VT, Tin, .1” |
| 29 | 1 | — (printed blank) | — (printed blank) | J3 | Connector, 2-Pin KK-100 |

## PDF page 156: "Playfield Mini-Dot Display (5X7) X5 PCB (520-5274-00) Schematic"

Five digits "DIGIT 1" to "DIGIT 5", each LTP757KR. No part is marked NOT STUFFED. U2-U6 are 74ACT574 latches in a chain that drive the row lines: Q0-Q6 of U2-U5 also feed the next latch's D0-D6, and Q0-Q4 of U6 feed D0-D4 of U7, whose D5-D7 are tied to ground. U7 drives the column signals. The latches drive dot-block rows and columns, not individual D-numbered LEDs. No LED colour is printed on the schematic.

### Latch outputs to row and column signals

Note the crossed order at Q2/Q3: it is as drawn.

| Latch | Output | Pin | Signal |
| --- | --- | --- | --- |
| U2 | Q0 | 19 | ROW A1 |
| U2 | Q1 | 18 | ROW A2 |
| U2 | Q2 | 17 | ROW A4 |
| U2 | Q3 | 16 | ROW A3 |
| U2 | Q4 | 15 | ROW A5 |
| U2 | Q5 | 14 | ROW A6 |
| U2 | Q6 | 13 | ROW A7 |
| U2 | Q7 | 12 | no connection drawn |
| U3 | Q0 | 19 | ROW B1 |
| U3 | Q1 | 18 | ROW B2 |
| U3 | Q2 | 17 | ROW B4 |
| U3 | Q3 | 16 | ROW B3 |
| U3 | Q4 | 15 | ROW B5 |
| U3 | Q5 | 14 | ROW B6 |
| U3 | Q6 | 13 | ROW B7 |
| U3 | Q7 | 12 | no connection drawn |
| U4 | Q0 | 19 | ROW C1 |
| U4 | Q1 | 18 | ROW C2 |
| U4 | Q2 | 17 | ROW C4 |
| U4 | Q3 | 16 | ROW C3 |
| U4 | Q4 | 15 | ROW C5 |
| U4 | Q5 | 14 | ROW C6 |
| U4 | Q6 | 13 | ROW C7 |
| U4 | Q7 | 12 | no connection drawn |
| U5 | Q0 | 19 | ROW D1 |
| U5 | Q1 | 18 | ROW D2 |
| U5 | Q2 | 17 | ROW D4 |
| U5 | Q3 | 16 | ROW D3 |
| U5 | Q4 | 15 | ROW D5 |
| U5 | Q5 | 14 | ROW D6 |
| U5 | Q6 | 13 | ROW D7 |
| U5 | Q7 | 12 | no connection drawn |
| U6 | Q0 | 19 | ROW E1 |
| U6 | Q1 | 18 | ROW E2 |
| U6 | Q2 | 17 | ROW E4 |
| U6 | Q3 | 16 | ROW E3 |
| U6 | Q4 | 15 | ROW E5 |
| U6 | Q5 | 14 | ROW E6 |
| U6 | Q6 | 13 | ROW E7 |
| U6 | Q7 | 12 | no connection drawn |
| U7 | Q0 | 19 | COL 1 |
| U7 | Q1 | 18 | COL 2 |
| U7 | Q2 | 17 | COL 4 |
| U7 | Q3 | 16 | COL 3 |
| U7 | Q4 | 15 | COL 5 |
| U7 | Q5 | 14 | no connection drawn |
| U7 | Q6 | 13 | no connection drawn |
| U7 | Q7 | 12 | no connection drawn |

### Row signals to digit pins (series resistors 300)

| Digit | Digit row | Digit pin | Signal | Resistor |
| --- | --- | --- | --- | --- |
| 1 | ROW 1 | 12 | ROW A1 | R15 |
| 1 | ROW 2 | 11 | ROW A2 | R14 |
| 1 | ROW 3 | 2 | ROW A3 | R12 |
| 1 | ROW 4 | 9 | ROW A4 | R13 |
| 1 | ROW 5 | 4 | ROW A5 | R11 |
| 1 | ROW 6 | 5 | ROW A6 | R10 |
| 1 | ROW 7 | 6 | ROW A7 | R9 |
| 2 | ROW 1 | 12 | ROW B1 | R22 |
| 2 | ROW 2 | 11 | ROW B2 | R21 |
| 2 | ROW 3 | 2 | ROW B3 | R19 |
| 2 | ROW 4 | 9 | ROW B4 | R20 |
| 2 | ROW 5 | 4 | ROW B5 | R18 |
| 2 | ROW 6 | 5 | ROW B6 | R17 |
| 2 | ROW 7 | 6 | ROW B7 | R16 |
| 3 | ROW 1 | 12 | ROW C1 | R29 |
| 3 | ROW 2 | 11 | ROW C2 | R28 |
| 3 | ROW 3 | 2 | ROW C3 | R26 |
| 3 | ROW 4 | 9 | ROW C4 | R27 |
| 3 | ROW 5 | 4 | ROW C5 | R25 |
| 3 | ROW 6 | 5 | ROW C6 | R24 |
| 3 | ROW 7 | 6 | ROW C7 | R23 |
| 4 | ROW 1 | 12 | ROW D1 | R36 |
| 4 | ROW 2 | 11 | ROW D2 | R35 |
| 4 | ROW 3 | 2 | ROW D3 | R33 |
| 4 | ROW 4 | 9 | ROW D4 | R34 |
| 4 | ROW 5 | 4 | ROW D5 | R32 |
| 4 | ROW 6 | 5 | ROW D6 | R31 |
| 4 | ROW 7 | 6 | ROW D7 | R30 |
| 5 | ROW 1 | 12 | ROW E1 | R43 |
| 5 | ROW 2 | 11 | ROW E2 | R42 |
| 5 | ROW 3 | 2 | ROW E3 | R40 |
| 5 | ROW 4 | 9 | ROW E4 | R41 |
| 5 | ROW 5 | 4 | ROW E5 | R39 |
| 5 | ROW 6 | 5 | ROW E6 | R38 |
| 5 | ROW 7 | 6 | ROW E7 | R37 |

### Column signals through U8 (ULN2003A) to the digit column pins (all five digits in parallel)

| Signal | U8 input (pin) | U8 output (pin) | Digit column | Digit pin | Pull-down at U7 |
| --- | --- | --- | --- | --- | --- |
| COL 1 | 1B (1) | /1C (16) | COL 1 | 1 | R44 1K |
| COL 2 | 2B (2) | /2C (15) | COL 2 | 3 | R45 1K |
| COL 4 | 3B (3) | /3C (14) | COL 4 | 7 | R46 1K |
| COL 3 | 4B (4) | /4C (13) | COL 3 | 10 | R47 1K |
| COL 5 | 5B (5) | /5C (12) | COL 5 | 8 | R48 1K |

U8 6B (6), 7B (7) and GND (8) are tied to ground; COM (9), /6C (11) and /7C (10) are not connected.

### J1 (12PIN KK100)

No wire colours are printed for this connector.

| Pin | Connection |
| --- | --- |
| 1 | R1 1K to D0 |
| 2 | R2 1K to D1 |
| 3 | R3 1K to D2 |
| 4 | R4 1K to D3 |
| 5 | R5 1K to D4 |
| 6 | R6 1K to D5 |
| 7 | R7 1K to D6 |
| 8 | R8 1K to U1 (74HCT74) pin 2 D |
| 9 | clock: U1 pin 3 CLK, U9 (74HCT00), C10 47 pfd |
| 10 | no connection drawn |
| 11 | +5v rail (C1 470ufd 25v, C2-C9 0.1) |
| 12 | ground rail |

Control logic: U1 pin 5 (Q) goes to U7 pin 1 /OE and U9 pin 2. U9 output pin 11 drives the common LE line of the latches. The second half of U1 (pins 8-13) is unused with its inputs tied to +5v.

## PDF page 157: "Playfield Mini-Dot Display (5X7) X5 PCB (520-5274-00) Component Layout & Parts"

Views: "Connector Side" (twice) and "5X7 Dot Block Side". Board legend: "STERN PINBALL, INC. 520-5274-00 REV. C".

| ITEM | QTY. | SPI PART NR. | (MFG. P.N.) | REF-DESIGNATOR | DESCRIPTION |
| --- | --- | --- | --- | --- | --- |
| — | 1 | 520-5274-00 | — (printed blank) | P/F Mini-Dot Display (5X7) X5 PCB | Complete PCB Assembly |
| 1 | 13 | 121-6022-00 | (101-0001905) | R1, R2, R3, R4, R5, R6, R7, R8, R44, R45, R46, R47, R48 | Resistor SMT 0805, 1K Ω 5% |
| 2 | 35 | — (printed blank) | (101-0001997) | R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43 | Resistor SMT 0805, 300 Ω 5% |
| 3 | 8 | 125-6001-00 | (121-0000056) | C2, C3, C4, C5, C6, C7, C8, C9 | Capacitor SMT 0805, CER .1UF 50V 10% X7R |
| 4 | 1 | 125-6016-00 | (121-0004245) | C10 | Capacitor SMT 0805, CER 47PF 50V 5% NPO |
| 5 | 1 | — (printed blank) | (131-0003867) | C1 | Cap.-THT Radial Alum 470uF 25V 20% 85 |
| 6 | 1 | — (printed blank) | (221-0005340) | U8 | IC-SMT, ULN2003, 16-Pin SO |
| 7 | 6 | — (printed blank) | (221-0006048) | U2, U3, U4, U5, U6, U7 | IC-SMT, 74ACT574 Octal D-Type W/3 SOIC |
| 8 | 1 | — (printed blank) | (221-0006853) | U1 | IC-SMT, 74HCT74D,Dual D FLIP/FLOP SOIC |
| 9 | 1 | — (printed blank) | (221-0010245) | U9 | IC-SMT 74HCT00 SO |
| 10 | 5 | 100-5040-01 | (428-0015692) | DIGIT1, DIGIT2, DIGIT3, DIGIT4, DIGIT5 | LEDA-THT, 5X7 Super Red Dot Block |
| 11 | 1 | — (printed blank) | (315-0004125) | J1 | Connector, 12-Pin KK100 Hdr. 1-Row, VT, Tin, .1” |

## Differences and oddities (as printed)

- Page 152 shows J2 pin 10 as "+20 Vdc"; page 153 labels the same pin "+18V DC".
- Page 152 "AUXILLARY OUTPUTS" (sic): the corner codes are B1/C1 for both DATA 0 and DATA 1, then B2/C2 to B7/C7; the DATA 1 row is printed "ORG RED" without a slash.
- Page 155, item 26: quantity 11, but the list names 12 designators including D21, which the same cell says is not stuffed.
- Page 154, items 3 and 9 quantities (27, 13) match their designator lists; item 9 includes R30 and R33, which page 152 says are not stuffed.
- Page 155 items are printed in the order ..., 19, 22-27, 21, 20, 29.
- Page 155 prints the opto as "EE-SX11091"; page 152 prints "EE-SX1109".
- Page 156: the Q2 and Q3 outputs of every latch go to row 4 and row 3 (U2-U6) and column 4 and column 3 (U7).
- Page 151 item 7 is printed "SResistor"; item 14 "LEDD-SMT".

## Uncertain readings

- Page 152: the J2 pin 9 and J3 connections are traced from thin schematic lines; no signal names are printed at those connectors.
- Page 151: the silkscreen labels at J5 are small; read as "SW RTN1", "SW RTN2", "SW COM", "GND", "VDC".
