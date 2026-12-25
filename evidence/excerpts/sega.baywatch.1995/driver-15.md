# Baywatch: driver 15

Curator; the manual was read from renders of `Baywatch_Manual.pdf` (SHA-256 `9545ae03f7ef1bcc41f3e5e08b6be996d581f9141b1f70228fe9969ba9ace400`). ROM places are addresses only.

## What the manual prints

- Driver table (PDF 44 / printed 40): row 15 reads NOT USED, with dashes in the columns for wire, connector and coil. See `coils.md`.
- Coil wiring (PDF 45 / printed 41 and PDF 88 / printed 84): NO COIL AT THIS LOCATION.
- Backbox Wiring Diagram (PDF 87 / printed 83), CPU connector CN12: pin 8, coil drive 15, has no wire (N.C.) and the function NOT USED.
- The ROM's own coil test names driver 15 NOT USED.

## Why PinMAME still shows pulses at 15

The coil table of the CPU ROM holds an entry for driver 15, the pair `0E 10`, and a small routine that fires it.

| Driver | Member | Entry | Routine | Calls |
| --- | --- | --- | --- | --- |
| baywatch | baycpua.400 | 7C1E | 8B12 | 8E38, 8FC7, 9059, 93D4, 9C9C |
| bay_d400 | baycpud.400 | 7C1E | 8B12 | 8E38, 8FC7, 9059, 93D4, 9C9C |
| bay_e400 | baycpua2.400 | 7C1E | 8B12 | 8E38, 8FC7, 9059, 93D4, 9C9C |
| bay_402 | baycpua.402 | 7C1E | 8B12 | 8E38, 8FC7, 9059, 93D4, 9C9C, D633, D63C |
| bay_d300 | baycpud.300 | 7BC9 | none | none |

The CPU ROMs of `bay_401`, `bay_f201` and `bay_g300` were not at hand.

In the retained gameplay runs of `baywatch` the pulses at 15 come while the G.I. relay 11 flickers. The program drives an output that the machine does not use.
