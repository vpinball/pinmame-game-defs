# The Who's Tommy Pinball Wizard (Data East 1994) - CPU board inputs and port B, the coin door, the backbox connectors and the illumination supply

Transcribed by hand from 300 dpi renders of the IPDB scan `Data_East_1994_The_Who_s_Tommy_Pinball_Wizard_Manual.pdf`. Each diagram spreads over two PDF pages.

## Coin door (PDF pages 67 and 68, printed page 62, `Cabinet Wiring Diagram`)

The dashed frame `COIN DOOR` joins the cabinet harness at the connector `1F/M4`, and the harness reaches the backbox through `1M/F`. Every contact is drawn open, and no contact has a legend for its rest state.

| 1F/M4 pin | Goes to | Wire | 1M/F pin | Other end |
| --- | --- | --- | --- | --- |
| 1 | the coin door's two lamps | YEL | 9 | 6.3 VAC FROM G.I. LAMP FUSES |
| 2 | the same lamps, other side | WHT/YEL | 10 | 6.3 VAC FROM G.I. LAMP FUSES |
| 3 | common of SW2, SW4, SW5, SW6, SW7 | GRN/BRN | 11 | CN8-1 SW DRIVE 1 |
| (none) | SW1 PLUMB TILT, through a diode | WHT/BRN | 12 | CN10-1 SW RETURN 1 |
| 13 | SW2 4TH COIN, through a diode | WHT/RED | (blank) | CN10-2 SW RETURN 2 |
| (none) | CREDIT BUTTON, through a diode | WHT/ORG | 13 | CN10-3 SW RETURN 3 |
| 4 | SW4 RIGHT COIN, through a diode | WHT/YEL | 14 | CN10-4 SW RETURN 4 |
| 5 | SW5 CENTER COIN, through a diode | WHT/GRN | 15 | CN10-5 SW RETURN 5 |
| 6 | SW6 LEFT COIN, through a diode | WHT/BLU | 16 | CN10-6 SW RETURN 6 |
| 7 | SW7 SLAM TILT, through a diode | WHT/VIO | 17 | CN10-7 SW RETURN 7 |
| (none) | (blank) | N.C. | 18 | CN10-8 SW RETURN 8 |
| (none) | MEMORY LOCK SWITCH, whose other side joins WHT | BLK/RED | 4 | CN14-1 DIAGNOSTICS SWITCHES |
| 10 | common of STEP and FOR/REV | WHT | 3 | CN14-2 DIAGNOSTICS SWITCHES |
| 11 | STEP | GRN | 1 | CN14-3 DIAGNOSTICS SWITCHES |
| 12 | FOR/REV | BLU | 2 | CN14-4 DIAGNOSTICS SWITCHES |

## CPU sheet 1 (PDF pages 81 and 82, printed page 69, `CPU Board Logic Diagram (Sheet 1)`)

| Connector | Printed | Path |
| --- | --- | --- |
| CN14-4 | UP/DOWN | pull-up R8 4.7K to +5; R7 470 and C83 .01 to pin 8 of NOR gate 1F (LS02), output pin 10 to `ADV. (2-1C)` |
| CN14-3 | ADVANCE | pull-up R5 4.7K to +5; R6 470 and C82 .01 to pin 5 of NOR gate 1F (LS02), output pin 4 to `UP/D (2-1C)` |
| CN14-1 | MEMPROT (with a bar) | pull-up R83 4.7K to +5; R82 and C158 .1 |
| CN14-2 | GND | ground |

The other input of both gates (pins 9 and 6) is the interrupt line, inverted by 6F (7404, pins 5 and 6). A closed contact pulls its input low, so its gate stands high between interrupts and falls with every interrupt. An open contact holds the gate low.

The names of the two signals that leave the sheet are swapped against the names at the connector. The path is the same either way: FOR/REV, CN14-4, 1F pin 10, CB1 of the 6821 at 11B.

## CPU sheet 2 (PDF pages 83 and 84, printed page 70, `CPU Board Logic Diagram (Sheet 2)`), the 6821 at 11B

- CA1 (its pin printed 48) takes `(1-8H)UP/D` and CB1 (pin 18) takes `(1-8H)ADV.`.
- PA4 (pin 6) is `(1-1H) LED`.
- PA7 (pin 9) is pulled up to +5 through RA19-9 4.7K and goes to ground through `J8`, drawn as two terminals joined by a dashed line.
- PB0 to PB7 (pins 10 to 17) pass RA3 4.7K x 8 to the connector headed `CN3 TO CON. CN1 (MAS DIS. BD)`:

| CN3 pin | Printed | Signal |
| --- | --- | --- |
| 12 | N.C. | BLANKING (with a bar) |
| 9 | SEG.A | PB0 |
| 8 | SEG.B | PB1 |
| 7 | SEG.C | PB2 |
| 5 | SEG.D | PB3 |
| 4 | SEG.E | PB4 |
| 3 | SEG.F | PB5 |
| 2 | SEG.G | PB6 |
| 1 | (blank) | PB7 |
| 11 | N.C. | CA2 |
| 10 | N.C. | CB2 |
| 6 | KEY | (blank) |

## Backbox connectors of the CPU board (PDF page 69, printed page 62, `Backbox Wiring Diagram`)

| Connector | Label | Wire |
| --- | --- | --- |
| CN1-1 to 4 | (blank) | N.C. |
| CN1-5 | PRINTER STROBE | VIO |
| CN1-6 | PRINTER CONTROL | VIO/WHT |
| CN1-7 | AUXILLIARY SOLENOID BOARD | BRN/WHT or GRN/WHT (blurred) |
| CN1-8 | (blank) | KEY |
| CN1-9 | (blank) | N.C. |
| CN2-1 | ENABLE | GRY/BLK |
| CN2-7 | KEY | KEY |
| CN2-2 to 6, 8, 9 | N.C. | N.C. |
| CN3-1 | DATA LINE TO PRINTER & AUX. BD | ORG/GRY |
| CN3-2 | DATA LINE TO PRINTER & AUX. BD | ORG/VIO |
| CN3-3 | DATA LINE TO PRINTER & AUX. BD | ORG/BLU |
| CN3-4 | DATA LINE TO PRINTER & AUX. BD | ORG/GRN |
| CN3-5 | DATA LINE TO PRINTER & AUX. BD | ORG/YEL |
| CN3-6 | KEY | KEY |
| CN3-7 | DATA LINE TO PRINTER & AUX. BD | ORG/BLK |
| CN3-8 | DATA LINE TO PRINTER & AUX. BD | ORG/RED |
| CN3-9 | DATA LINE TO PRINTER & AUX. BD | ORG/BRN |
| CN3-10 | CB2 MOTOR STROBE | GRY/RED |
| CN3-11 | CA2 PRINTER BUSY | ORG/WHT |
| CN3-12 | N.C. | N.C. |

## General illumination supply

PDF page 70, printed page 63, `Backbox Wiring Diagram`, PPB board J5, `FUSED 6.3 VAC OUT`:

| Pin | Wire | Goes to |
| --- | --- | --- |
| J5-9 | WHT/VIO | PLAYFIELD |
| J5-8 | KEY | (blank) |
| J5-7 | WHT/BRN | BACK BOX DOOR |
| J5-6 | WHT/YEL | PLFD & COIN DOOR |
| J5-5 | WHT/BRN | BACK BOX DOOR |

On the same page the power supply's CN7-1 is `COIL DRIVE 11` on a BRN/ORG wire, the relay that switches the illumination.

PDF page 78, printed page 67, the playfield's lamp wiring: `G.I. LAMPS`, connector 4M/F6 pins 1 to 4, wires YEL, WHT-YEL, VIO and WHT-VIO, `TO G.I. FUSES`.

## Servo Motor Interface Board (PDF pages 113 and 114)

The input connector P2 carries +12V, KEY, CLOCK, DATA, CLEAR (with a bar), +5VDC and GND. U4 latches one DATA line on CLOCK; its other five D inputs are grounded.
