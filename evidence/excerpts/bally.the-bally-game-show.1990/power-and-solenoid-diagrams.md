# Solenoid diagram, power wiring and the sound overlay lamp board

`reviewed: true`; read by the curator from the rendered pages on 2027-01-01
`source: Bally_1990_Game_Show_Operations_Manual.pdf, PDF pages 66, 94, 109 and 110`

The pages are drawings. The facts below are the ones read from them.

## Solenoid diagram (PDF page 109, printed 3-19)

- Controlled solenoids on 25 V, 5J11-9, RED: 9 `Playfield Gnl Illum Relay`, 10 `Top Ramp Gate`, 11 `Center Ramp Flasher`, 12 A/C select, 15 backbox relay, 16 `Teeth Flasher`.
- Special solenoids on 25 V, 5J11-11, RED-WHT: 17, 19, 21 and 22 `Not Used`.
- Heading `Special Solenoids (50V)`, 5J12-6, VIO-YEL: 13 `Bell`, 14 `Ball Popper`, 18 and 20. The box of 14 prints 5J2-3 and Q7; the box of 13 prints Q7 as well, where the Solenoid Table prints Q15.
- A side on 25 V, 5J11-4, BRN: 01A, 02A, 05A, 08A. A side on 50 V, 5J12-11, YEL-VIO: 07A, and 03A, 04A and 06A, not used.
- C side, 5J11-1, ORN: 01C `Top Cntr Lane Flasher`, 02C `R Back Pnl & 3 Mil`, 03C `Left Playfield`, 04C `Right Playfield`, 05C `Top Left Flasher`, 06C `R Back Pnl & Wheel`, 07C and 08C `Applause`.
- The typical flasher circuit has a 4 ohm resistor on the Master Interconnect Board D-12313-2003.

## Power wiring (PDF page 110, printed 3-20)

- General illumination, 5.9 VAC, YEL and YEL-WHT, passes 2J6 and the fuses F1-F4, 5 A each.
- Insert board 2J7: pin 10 BRN, pin 9 GRN, pin 8 WHT-BRN, pin 7 WHT-GRN. Playfield 2J9: pin 5 VIO, pin 1 WHT-VIO. Sound overlay lamp board 2J9: pin 7 WHT-YEL, pin 6 YEL. Coin door 2J10: pin 10 YEL, pin 9 WHT-YEL.
- Each flipper circuit has its cabinet switch and an end-of-stroke switch across the coil. A separate `Lane Change Switch` is drawn mechanically linked to each flipper button: GRN-GRY/WHT-RED for the left one (row 2, switch 58), GRN-GRY/WHT-BRN for the right one (row 1, switch 57).

## Sound Overlay Lamp Assembly C-13286 (PDF pages 66 and 94)

The board sits between the CPU board and the sound board. It decodes the sound commands 00 to 1F and latches their lower five bits, which drive five TIP122 transistors, `EX LMP 1` to `EX LMP 5`. A 0 bit switches its lamp string on.
