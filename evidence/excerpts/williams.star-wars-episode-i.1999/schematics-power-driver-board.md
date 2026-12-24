# Star Wars Episode I schematics, power driver board

Source: *Star Wars Episode I Pinball 2000 Schematic Manual*, Williams, 1999, IPDB machine 4458, 15 scanned pages. The crops kept with this excerpt are cut from the pages' scans without scaling.

## Solenoid register D, PDF page 15 (printed page 13, "POWER DRIVER SCHEMATIC, sheet 5 of 5")

"DRIVE BANK D": latch U32 (74HCT574), clocked by -SOL_D, output enable BLANKING.

| U32 output | Pin | Goes to | Signal |
| --- | --- | --- | --- |
| Q1 | 19 | R168, Q67 | DRV 25 |
| Q2 | 18 | R169, Q68 | DRV 26 |
| Q3 | 17 | R170, Q69 | DRV 27 |
| Q4 | 16 | R171, Q70 | DRV 28 |
| Q5 | 15 | U33 A1 (pin 1) | Y1 (pin 18): DRV 29, to LED2 RED, R172 220 ohm, VCC; the drawing calls it "Health LED" |
| Q6 | 14 | U33 A2 (pin 2) | Y2 (pin 17) returns to A6 (pin 6); Y6 (pin 13): DRV 30, "RELAYCTR" |
| Q7 | 13 | U33 A3 (pin 3) | Y3 (pin 16): DRV 31, "COUNTER" |
| Q8 | 12 | U33 A4 (pin 4) | Y4 (pin 15): DRV 32, "-LMPTCTR" |

U33 is a ULN2803, eight inverting drivers. DRV 30 passes through two of them, so a 1 in the latch leaves RELAYCTR high.

## Relay and coin counter, PDF page 12 (printed page 10, sheet 2 of 5)

- RELAYCTR drives the base of Q71 (2N3904), which pulls the coil of K1 ("RELAY DPDT") from 12Vunreg.
- One pole of K1 connects +50VDC to fuses F100 to F103, which feed J101 and J102 (playfield and cabinet coils), and F104 to F107, which feed J103 "Flipper Power".
- The other pole connects 20VDC to pin 8 of J101 and J102, the flashlamp supply, and to LED15.
- Pin 9 of J101 and J102, +12V, does not pass through K1.
- COUNTER goes to J117 pin 7.

## Lamp test control, PDF page 14 (printed page 12, sheet 4 of 5)

- -LMPTCTR feeds the + inputs of two comparators in U25 (LM339-C); their - inputs sit at half of VCC (R134, R135).
- Their outputs reach V-REF-A through D85 and V-REF-B through D86. These are the references of the comparators that sense the lamp row currents of matrix A and matrix B.
- With -LMPTCTR low, both references are pulled down.
