# Atlantis coil table and coil wiring

- Source: `Bally_1989_Atlantis_Manual.pdf` (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`), PDF page 121 (printed 6-25), the table ATLANTIS COIL TABLE; PDF page 122 (printed 6-26), ATLANTIS COIL WIRING, W. Stone, 3/22/88, REV A; and the notes of PDF page 95 (printed 5-23).
- Region: the whole coil table with its notes, and every labelled load and connector pin of the wiring sheet.

## Coil table (6-25), as printed

| SOL. NO. | SOLENOID DESCRIPTION | SOL. TYPE | WIRE COLOR | CONTROL BOARD | DRIVER TRANSISTOR | SOLENOID PART NUMBER |
|---|---|---|---|---|---|---|
| 01 | Right Slingshot | Momentary | White-Red | CJ9-1 | Q18 | A365-00067-0029 |
| 02 | Left Bumper | Momentary | Yellow-White | CJ6-4 | Q14 | A365-00067-0006 |
| 03 | Drop Target Reset | Momentary | Yellow-Blue | CJ6-2 | Q12 | A365-00067-0019 |
| 04 | Right Bumper | Momentary | Blue-White | CJ8-6 | Q15 | A365-00067-0006 |
| 05 | Middle Bumper | Momentary | Blue-Orange | CJ8-7 | Q16 | A365-00067-0006 |
| 06 | Left Slingshot | Momentary | Yellow-Brown | CJ6-5 | Q17 | A365-00067-0029 |
| 07 | Popper Kicker | Momentary | Yellow-Red | CJ6-1 | Q11 | A365-00067-0029 |
| 08 | Ramp Lift | Momentary | Yellow-Green | CJ6--3 | Q13 | A365-00067-0006 |
| 09 | Ball Eject | Momentary | White-Brown | CJ9-6 | Q22 | A365-00067-0006 |
| 10 | Outhole | Momentary | White-Black | CJ9-8 | Q39 | A365-00067-0006 |
| 11 | Knocker* | Momentary | White-Gray | CJ9-11 | Q40 | A365-00067-0006 |
| 12 | Submarine Eject | Momentary | Yellow-Violet | CJ6-7 | Q10 | A365-00067-0006 |
| 13 | Not Used | Continuous | Blue-Green | CJ9-10 | Q8 | -- |
| 14 | Flipper Enabling Relay | Continuous | -- | -- | Q7 | 114E-00001-0011 |
| 15 | Drain Plug | Momentary | White-Blue | CJ9-2 | Q19 | A365-00067-0006 |
| 16 | Ramp Down | Momentary | White-Yellow | CJ9-3 | Q20 | SM-28-900-DC |
| 17 | Saucer | Momentary | White-Green | CJ9-4 | Q21 | A365-00067-0006 |
| 18 | Reserved for German | Momentary | White-Orange | CJ9-7 | Q38 | -- |
| 19 | Not Used | Continuous | White-Violet | CJ9-9 | Q9 | -- |

Flipper rows, under the heading FLIPPER DESCRIPTION / WIRE COLORS & CONNECTORS:

| No. | Flipper | Wire colors & connectors | Part number |
|---|---|---|---|
| 20 | Left Flipper | Gray: CJ6-8 | FL-11630 |
| 21 | Right Flipper | Gray-White: CJ6-9 | FL-11630 |

NOTES as printed:

- For continuous solenoid 19, install jumper JW8. Remove jumper JW9.
- To use switch strobe at CJ4-1, install jumper JW9. Remove jumper JW8.
- To use extra display at CJ2-19, install jumper JW11. Remaove jumper JW10.
- *Knocker is located in the backbox.

## Coil wiring (6-26)

Wire codes: 1 RED, 2 BLUE, 3 YELLOW, 4 GREEN, 5 WHITE, 6 BROWN, 7 ORANGE, 8 BLACK, 9 GRAY, 0 NO COLOR, 11 VIOLET.

| Wire | Connector | Load as labelled |
|---|---|---|
| 40 | FJ3-2/15J3-2, +50V | Left Bottom Flipper; a second box NOT USED (CBJ7-6) |
| 40 | FJ3-1/15J3-1, +50V | Right Bottom Flipper; a second box NOT USED (CBJ7-5) |
| 711 | CJ6-9 | R. Cab Switch 1, then CBJ7-3, wire 211, to Right Bottom Flipper; a second switch NOT USED |
| 79 | CJ6-8 | L. Cab Switch 1, then CBJ7-4, wire 29, to Left Bottom Flipper; a second switch NOT USED |
| 60 | PJ1-7, +43V | supply: 1A 250V Slow Blow to wire 18, 2A 250V Slow Blow to wire 10 |
| 34 | CJ6-3 | RAMP LIFT (08) |
| 27 | CJ8-7 | MIDDLE BUMPER (05) |
| 32 | CJ6-2 | DROP TARGET RESET (03) |
| 56 | CJ9-6 | Ball Eject (09) |
| 311 | CJ6-7 | SUB EJECT (12) |
| 35 | CJ6-4 | LEFT BUMPER (02) |
| 51 | CJ9-1 | RIGHT SLINGSHOT (01) |
| 27 | CJ8-7 (second drawing of the pin) | NOT USED |
| 36 | CJ6-5 | LEFT SLINGSHOT (06) |
| 32 | CJ6-2 (second drawing of the pin) | NOT USED |
| 31 | CJ6-1 | POPPER KICKER (07) |
| 54 | CJ9-4 | SAUCER (17) |
| 53 | CJ9-3 | RAMP DOWN (16) |
| 52 | CJ9-2 | DRAIN PLUG (15) |
| 59 | CJ9-11 | Knocker (11) |
| 24 | CJ9-10 | SUB MOTOR (13) |
| 58 | CJ9-8 | Outhole (10) |
| 25 | CJ8-6 | RIGHT BUMPER (04) |

The popper kicker and both slingshots return to wire 10 (the 2A fuse), every other coil to wire 18 (the 1A fuse). CJ9-7 and CJ9-9 (solenoids 18 and 19) are not drawn. Inset: "Flipper Enabling Relay (14)", "Control Board (Backbox)". Second inset: "SOLENOID EXPANDER BOARD A084-91878-A000", marked by hand "(NOT USED)", whose BLU-GRN wire would go to CJ9-10.

## Coil page notes (5-23), as printed

- For coil wire colors and coil part numbers, see the Coil Table.
- Although coil drivers switch the Submarine Motor Relay no coils.
- The "Flipper-Enable" Relay is located on the CPU Board. It provides ground to the flippers.
