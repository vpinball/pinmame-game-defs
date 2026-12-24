# The Getaway: High Speed II — Accelerator Board schematic (coil gating)

Transcribed from `Getaway_HSII_OPS.pdf`, PDF page 118, printed page 3-13, "A-15189 Accelerator Board
Schematic". The crop shows the whole drawing, turned as printed.

| Channel | Opto comparator | OR gate (4071): inputs | NAND gate (4011): inputs | Drivers | Coil pin |
| --- | --- | --- | --- | --- | --- |
| 1 | U4C, output lights LED 2 | U3D: comparator output, `ENABLE 1` | U2D: OR output, `DRIVER 1` | Q1, Q2, Q3 | J6 `COIL 1` |
| 2 | U4D, output lights LED 3 | U3C: comparator output, `ENABLE 2` | U2C: OR output, `DRIVER 2` | Q4, Q5, Q6 | J6 `COIL 2` |
| 3 | U4A, output lights LED 4 | U3A: comparator output, `ENABLE 3` | U2B: OR output, `DRIVER 3` | Q7, Q8, Q9 | J6 `COIL 3` |

- J8 carries `DRIVER 1`, `DRIVER 2`, `DRIVER 3`, a key pin, `ENABLE 1`, `ENABLE 2` and `ENABLE 3`.
- Each Enable line and each Driver line has a pull-up to VCC (+12VDC), so an Enable is active low.
- J5 brings in the opto pairs `OPTO1`, `OPTO2`, `OPTO3`; a fourth pair, `OPTO4`, has its own connector.
- The page draws no timer and no capacitor in the three channels. C1 is on the +12VDC supply. Every channel is a
  chain of gates and transistors from its opto and its Enable to its coil.
