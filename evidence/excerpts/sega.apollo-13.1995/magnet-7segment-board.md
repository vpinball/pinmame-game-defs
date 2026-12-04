# Apollo 13 — Playfield Magnet Interface & 7-Segment Display Board Diagram

Read from `Apollo_13_Manual.pdf` (IPDB 3592), PDF page 103 (printed page 93, Section 5 Chapter 2 "Playfield Wiring").
Read from 200 and 300 dpi renders; the schematic's component labels are very small and several are at the limit of the
scan, so they are marked `[?]` where uncertain. The OCR text was used only to find the page.

## Sub-assemblies drawn

- A dashed box "APOLLO DISPLAY 520-5130-06" [?] (the playfield display board with the 7-segment display, a 74LS273 latch
  `U2`, a 7447 decoder `U1`, a 555 timer `U3`, transistors `Q4` (2N3906), `Q5` and `Q6` (2N3904), diode `D31` (1N4004)
  and resistors `R10`..`R41`). A 7-segment display symbol is drawn at the upper left with segments a to g, labelled
  "7 SEG DISP" and a type number [?]. The symbol is one digit drawn on its side (segments a to g each labelled once),
  driven by the single 7447 decoder `U1`; a 400 dpi crop of the symbol shows no second digit.
- A dashed box "AUX-DRV 520-5130-02" [?] at the top (the magnet driver): terminals `3` `YEL/VIO` (+50V), `4` `BLU` (to the
  magnet), `5` `BLK` (ground), `1` (gate drive from the display board via resistor `R41` 27K [?]), a MOSFET `Q3` (type
  `P55N10L` [?]), diode `D10` 1N4004, capacitor `C1` .1µF 100V.
- The magnet coil is drawn at the top labelled "MOON MAGNET" with a part number reading `090-5042-00` [?]. One end of the
  coil goes through a `3A` fuse, drawn in series with the coil, to its own `+50V`; the other end (`BLU`) goes to AUX-DRV
  terminal `4`, the MOSFET's switched side. AUX-DRV terminal `3` (`YEL/VIO`) has a separate `+50V` connection that
  reaches the flyback diode `D10`, which sits between terminals `4` and `3`; the fuse is not on that connection (checked
  on a 300 dpi crop).
- At the bottom a box "I/O BOARD" with connectors `J2` (pins 1, 2, 3, 5, 6, 7, 8, 9) and `J3` (pins 11 and 12).

## Connections from the I/O board to the display board

Both boards print a connector `J2`, so the table names each side's board. The display board's connector reads `J2` at
the board edge above pin 11 (read on 300 and 400 dpi crops rotated upright); its pins carry a data-bit label (`D0`..`D7`) beside the pin
number and, for six of them, a signal name further in.

| I/O board pin | Wire | Display board pin | Data-bit label | Signal label on the display board |
| --- | --- | --- | --- | --- |
| J3-12 | WHT/BRN/BLK | J2-4 | (none) | /CLR |
| J3-11 | BLU/WHT (22 GAUGE) | J2-10 | (none) | CLK |
| J2-1 | ORN/BRN | J2-9 | D0 [?] (smudged; the D1-D7 sequence gives D0) | BCD0 |
| J2-2 | ORN/RED | J2-1 | D1 | BCD1 |
| J2-3 | ORN/BLK | J2-2 | D2 | BCD2 |
| J2-5 | ORN/YEL | J2-3 | D3 | BCD3 |
| J2-6 | ORN/GRN | J2-6 | D4 | HOLD |
| J2-7 | ORN/BLU | J2-5 | D5 | DN [?] (reads `DN`; could be `ON`) |
| J2-8 | ORN/VIO | J2-8 | D6 (blurred, read in sequence) | (blank) |
| J2-9 | ORN/GRY | J2-7 | D7 (blurred, read in sequence) | (blank) |
| (to board pin 11) | RED, +5V | J2-11 | (none) | +5V |
| (to board pin 13) | BLK | J2-13 | (none) | ground |

So the moon magnet's D5 runs from I/O board J2-7 to display board J2-5, and its D4 from I/O board J2-6 to display board
J2-6; display board J2-7 is D7 and J2-8 is D6, neither named. The I/O board's run of J2 pins skips pin 4 (no `J2-4` is
printed on the I/O side). The `J3-11` / `J3-12` ends and the mapping of which of the two goes to /CLR and CLK follow the
drawing's vertical wires and are good to the reading of the scan. The `3A` fuse is in the coil's own `+50V`
branch; the `+50V` on the driver's terminal 3 (`YEL/VIO`) feeds the flyback diode. This page does not print where on the
I/O board either `+50V` leaves (the I/O board diagram gives `J10-P4/5`, see `power-driver-wiring.md`).

Board-to-driver wire: `J2` pin 15 on the display board `BLU/WHT (18 GAUGE)` goes to AUX-DRV terminal 1.

## Port data table (printed at the lower right)

"PORT DATA":

| Bit | Signal | Group |
| --- | --- | --- |
| D0 | BCD0 | DISPLAY DATA |
| D1 | BCD1 | DISPLAY DATA |
| D2 | BCD2 | DISPLAY DATA |
| D3 | BCD3 | DISPLAY DATA |
| D4 | HOLD | MOON MAGNET |
| D5 | DN [?] (reads `DN`; could be `ON`) | MOON MAGNET |

D6 and D7 appear only as pin labels on the display board's J2 (pins 8 and 7), not in the PORT DATA table.

The brace groups D0-D3 as "DISPLAY DATA" and D4-D5 as "MOON MAGNET".

## Notes

- The page title reads "Playfield Magnet Interface & 7-Segment Display Board Diagram". The same board appears on PDF
  page 100 as "LAMP 7-SEG MAG INT BD" with `MAG CLK BLU/WHT`, `MAG CLR WHT/BRN/BLK`, `+5 VDC` and a `MAG DRVR` block under the
  "BOTTOM SIDE PLAYFIELD" dashed box (see `power-driver-wiring.md`).
- On this page the clock wire is `BLU/WHT` (22 GAUGE) and the clear wire `WHT/BRN/BLK`; on PDF 100 the signal names are
  `MAG CLK BLU/WHT` and `MAG CLR WHT/BRN/BLK`.
