# Solenoid diagram, power wiring, opto boards and interboard signals

`reviewed: true`; read by the curator from the rendered pages on 2027-01-01
`source: Bally_1990_Pool_Sharks_Schematics.pdf, PDF pages 91, 92, 107, 108 and 110`

The pages are drawings. The facts below are the ones read from them.

## Solenoid diagram (PDF page 107, printed 3-19)

- A side on 25 V, 5J11-4, BRN: 01A `Outhole Kicker`, 02A `Ball Shooter Lane Feeder`, 05A `Top Eject Hole`, 08A `Shark Eject Hole`.
- A side on 50 V, 5J12-11, YEL-VIO: 03A `Left Dr Tgt Reset`, 04A `Right Dr Tgt Reset`, 06A `Diverter`, 07A `Knocker`.
- C side, 5J11-1, ORN: 01C to 08C. The typical circuit has a #906 bulb for 01C with a 4 ohm resistor on the Master Interconnect Board D-12313-2014; fuses F2C 5 A and F2A 2.5 A.
- Controlled solenoids on 25 V, 5J11-9, RED: 9, 10, 11, 12, 15 and 16. The box of 16 prints `NOT USED`, where the Solenoid Table prints `Backglass Tiger` and a #89 flashlamp.
- Heading `Special Solenoids (50V)`, 5J12-6, VIO-YEL: 13 `Right Shark`, 14 `Not Used`, 18 and 20. The box of 14 prints 5J2-3 and Q7; the box of 13 prints Q7 and 5J6-3, where the Solenoid Table prints Q15 and 5J6-5.
- Special solenoids on 25 V, 5J11-11, RED-WHT: 17, 19, 21 and 22 `Not Used`.

## Power wiring (PDF page 108, printed 3-20)

- General illumination, 5.9 VAC, YEL and YEL-WHT, 7J3 to 2J6, fuses F1-F4, 5 A each.
- Insert board 2J7: pin 10 BRN, pin 9 GRN, pin 8 WHT-BRN, pin 7 WHT-GRN. Playfield 2J9: pin 7 WHT-YEL, pin 6 YEL, pin 5 VIO, pin 1 WHT-VIO. Coin door 2J10: pin 10 YEL, pin 9 WHT-YEL.
- RED, 5P11-9: `Sol. 09, 10, 11, 12, 15`.
- Each flipper circuit has its cabinet switch and an end-of-stroke switch across the coil. A separate `Lane Change Switch` is drawn mechanically linked to each flipper button: GRN-GRY/WHT-RED for the left one (row 2, switch 58), GRN-GRY/WHT-BRN for the
  right one (row 1, switch 57).

## Opto boards (PDF pages 91 and 92)

The 4-Bank Opto Board C-12944 and the 3-Bank Opto Board C-13205-1 each read one beam per drop target with an LM339 comparator on +12 V. The comparator's output goes to the switch matrix.

## Interboard signals (PDF page 110, printed 3-22)

- 2J11, which the interconnect schematic (PDF 104) leads to the insert panel: BRN-BLK Sol 9, BLK-RED 02C, BLK-ORN 03C, BLK-YEL 04C, BLK-BLU 06C, BLK-VIO 07C, BLK-GRY 08C, BRN-GRY Sol 16, BRN-VIO Sol 15.
- 2J7, insert board: pin 5 ORG, +25 V of the C side; pin 6 RED, +25 V.
- 2J8-5: RED, `+25 Vdc Solenoid 9-11, 15, 16`.
