# Apollo 13 — Cabinet/Coin Door Wiring Diagram

Read from `Apollo_13_Manual.pdf` (IPDB 3592), PDF page 108 (printed page 98, Section 5 Chapter 3 "Cabinet Wiring").
The diagram is printed rotated 90 degrees; it was rotated and read from 300 dpi crops, with the OCR text used only to
find the page. Switch symbols are drawn as single-pole switches; the diagram prints no `N.O.`/`N.C.` marking on the
cabinet switches (the only `N.C.` labels are on unused pins, a diode symbol and the shaker board). Where the symbol
shows a make-contact it is described as drawn.

## Coin door switches (all share the drive `SW DRIVE 1` GRN/BRN, `CPU BD CN5` pin 1)

Each coin-door switch is drawn between the SW DRIVE 1 bus and one return wire to `CPU BD CN7`. The wire colours and
CN7 pins as printed, with the diagram's own "SW RETURN n" label:

| Coin door switch (as printed) | Return wire | CPU BD CN7 pin | Label |
| --- | --- | --- | --- |
| PLUMB TILT SWITCH | WHT/BRN | 9 | SW RETURN 1 |
| (EUROPEAN USE) 4TH COIN | WHT/RED | 8 | SW RETURN 2 |
| CREDIT SWITCH | WHT/ORG | 7 | SW RETURN 3 |
| RIGHT COIN | WHT/YEL | 6 | SW RETURN 4 |
| (U.S. BILL ACCEPTOR) CENTER COIN | WHT/GRN | 5 | SW RETURN 5 |
| LEFT COIN | WHT/BLU | 3 | SW RETURN 6 |
| SLAM TILT | WHT/VIO | 2 | SW RETURN 7 (printed `SWRETURN 7`) |

"LAUNCH SWITCH": drawn between the `GRN/RED` (`CN5` pin 3, `SW DRIVE 2`) line and the WHT/BRN (SW RETURN 1) line.
`CN5` pin 9 `GRN/GRY` is labelled `SW DRIVE 9` and carries the note "TO SSFB CN1-4".
The `SW DRIVE 1`, `SW DRIVE 2` and `SW DRIVE 9` labels are printed with those numbers (drive 8 of the playfield
diagram prints as `SW DRIVE 9` here).

Coin door lamps: two bulb symbols in parallel from `I/O DRVR BD J15-8` pin 3 `GRN` and pin 7 `WHT/GRN`, labelled `GI
6.3VAC` on both pins.

## Portal service buttons (CPU BD CN6, ground via CPU CN7-10 BLK)

| Button (as printed) | Wire | CPU BD CN6 pin |
| --- | --- | --- |
| VOLUME | GRY/BLU | 8 |
| SERVICE CREDITS | GRY/VIO | 9 |
| BEGIN TEST | GRY/BLK | 10 |
| MEM PROTECT SWITCH | BLK/RED | 12 |

The three buttons are drawn as switches with a common line returning to the coin-door ground wire `BLK` at `CPU CN7`
pin 10 (printed `BLK`). The MEM PROTECT SWITCH is drawn between `BLK/RED` (CN6-12) and that same `BLK` line to `CPU CN7`
pin 10. The group is labelled "PORTAL SERVICE BUTTONS".

## Sentinel coin door section (dashed box "FOR USE ONLY IN SENTINEL COIN DOOR")

"SENTINEL INTERFACE BOARD 520-5037-01". Connector `CN1`: 7 `SW RET 6` `WHT/BLU`, 6 `SW RET 5` `WHT/GRN`, 5 `SW RET 4`
`WHT/YEL`, 4 `SW DRV 1` `GRN/BRN`, 3 `KEY`, 2 `GND` `BLK`, 1 `20VDC` `BRN`. These are connected to `CPU CN7` pins 3, 5, 6,
`CN5` pin 1, `CN7` pin 10 and `J7-1` of the I/O board. `CN3`: pins 1 to 5 labelled `N/U`, `N/U`, `N/U` [?], `KEY`, `WHT/RED`, with `SW RET 2` printed beside pin 5; the
`WHT/RED` wire goes to `CPU CN7` pin 8.
`CN2` ("TO SENTINEL COIN MECH. WIRING CONFIGURATION WILL VARY ACCORDING TO COUNTRY"): 1 `+12 VDC` `RED`, 2 `IN 1`
`WHT/BLU`, 3 `KEY`, 4 `IN 2` `WHT/GRN`, 5 `IN 3` `WHT/YEL`, 6 `N/U`, 7 `IN 4` `WHT/RED`, 8 `N/U`, 9 `+12VDC` `RED`, 10 `GND`
`WHT`, 11 `SW 1` `GRY/YEL`, 12 `SW 2` `GRY/GRN`, 13 `SW 3` `GRY/BLU`, 14 `N/U`, 15 `SW 4` `GRY/VIO` (wire colours on
`CN2` pins 6 and 8 and 14 print `N/U`).

"FOR USA 2 SLOT COIN DOOR ONLY / AMP CONNECTOR TO $ BILL VALIDATOR": `LINE (AC)` `BLK` pin 4, `VOLTAGE(AC)` `WHT` pin 6,
`DIODE` pin 7 (part `112-5001-00`, `1N4001 DIODE`), `GRN/BRN` pin 8 (`SW DRV 1`), `WHT/GRN` pin 9 (`SW RET 5`).

## Other cabinet items on the page

- CREDIT BUTTON LAMP: lamp with series diode from `I/O DRVR BD J12` pin 9 `RED/GRY` ("LAMP RETURN 8") and `I/O DRVR BD
  J13` pin 9 `YEL/BRN` ("LAMP DRIVE 1").
- CABINET SPEAKER MONO: `CPU BD CN4` pin 7 `YEL/WHT` ("CENTER -") and pin 6 `YEL/BLK` ("CENTER +").
- KNOCKER: `I/O DRVR BD J10` pin 4 `YEL/VIO` "50VDC" and `I/O DRVR BD J8` pin 9 `BRN/GRY` "COIL DRV 8 Q8", with a
  diode across the coil.
- "TO COIN METER": pin 1 `RED` (from "I/O DRVR BD J16-7 +5VDC", number `22`), pin 2 `VIO/GRY` (from "I/O DRVR BD J7-10
  Q24", number `78`), pin 3 `N.C.`.
- SHAKER MOTOR box: "I/O BD J8" pin 8 to transistor `Q7`; `BRN/VIO` to connector `J1` (pins 8 and 7) of "SHAKER MOTOR
  BD 520-5065-00" [?] (the number prints `520-5065-00` or `520-5085-00`); `+16 VAC` `RED/WHT` "FROM TRANSFORMER" into
  J1 pin 2 (pins 1 and 2 joined) through the bottom `FUSE 2.5A` and `DIODE 1N5404`; J1 pins 4 and 3 (joined) feed two
  more `FUSE 2.5A` with a `DIODE 1N5404` each, the upper diode ending at `N.C.` and the middle one joining the bottom
  one's output; that output runs through a `1 RESISTOR` to `J2`, to "SHAKER MOTOR 12VDC" with `RED` and `BLU` leads.
- PRINTER INTERFACE box: `PRINTER BOARD CN1` 1 `ORG/BRN`, 2 `ORG/RED`, 3 `ORG/BLK`, 4 `KEY`, 5 `ORG/YEL`, 6 `ORG/GRN`, 7
  `ORG/BLU`, 8 `ORG/VIO`, 9 `ORG/GRY` from "DATA LINES I/O DRVR BD J2/1-9"; `CN2` 1 `GRY/RED` ("I/O DRVR BD J16-3
  +12VDC"), 2 `KEY`, 3 `GRN/WHT` ("J3-10 PRNTR CNT"), 4 `BRN/WHT` ("J3-9 PRNTR CLK"), 5 `ORG/WHT` ("J2-10 PRNTR ENABLE"), 6
  `N.C.`, 7 `BRN` ("J3-1 PRNTR BUSY"), 8 `N.C.`, 9 `RED` ("J16-7 +5VDC"), 10 `BLK` ("CPU CN7-10 GND").

## Notes

- Disagreement with the Switch Matrix Grid: the grid prints Row 1 as `WHT-GRY` `CN7-1`; this diagram prints
  `WHT/BRN` `CN7-9` as SW RETURN 1 (and the Playfield Switch Wiring Diagram, PDF 101, does the same). All of this page's
  switch-to-return pairs are numbered consistently with the grid's rows (plumb tilt row 1, 4th coin row 2, start/credit
  row 3, right coin row 4, centre coin row 5, left coin row 6, slam tilt row 7); only the colours and connector pins that
  go with each row number differ.
- The Switch Matrix Grid prints `CREDIT SWITCH` here as `START BUTTON` (switch 3) and `PLUMB BOB TILT` here as
  `PLUMB TILT SWITCH`.
- The coin door "CENTER COIN" is annotated "(U.S. BILL ACCEPTOR)" and 4TH COIN "(EUROPEAN USE)".
- Lamp drive pin: this page prints `J13` pin 9 for LAMP DRIVE 1 YEL/BRN, agreeing with the Playfield Lamp Wiring Diagram
  and not with the Lamp Matrix Grid's `J13-1`.
