# Playboy 35th Anniversary switched-solenoid circuit

Source: PDF pages 50 and 51, printed pages 38 and 39, `CPU BOARD 3 OF 4`, read from a 200 dpi render.

| Printed | Input | Clamp and filter | Gate (7402) | Transistors | Output |
| --- | --- | --- | --- | --- | --- |
| SWITCHED SOL. DRV. 1 | CN18-2 | D1, C40 | 12A, pins 11, 12, 13 | Q2 2N4401, Q8 TIP122 | CN19-3 |
| SWITCHED SOL. DRV. 2 | CN18-3 | D2, C41 | 12A, pins 5, 6, 4 | Q3 2N4401, Q9 TIP122 | CN19-4 |
| SWITCHED SOL. DRV. 3 | CN18-4 | D3, C42 | 12A, pins 2, 3, 1 | Q4 2N4401, Q10 TIP122 | CN19-6 |
| SWITCHED SOL. DRV. 4 | CN18-5 | D4, C43 | 12A, pins 8, 9, 10 | Q5 2N4401, Q11 TIP122 | CN19-7 |
| SWITCHED SOL. DRV. 5 | CN18-8 | D5, C44 | 12B, pins 5, 6, 4 | Q6 2N4401, Q12 TIP122 | CN19-8 |
| SWITCHED SOL. DRV. (no number) | CN18-9 | D6, C45 | 12B, pins 2, 3, 1 | Q7 2N4401, Q13 TIP122 | CN19-9 |

The inputs are headed `SPICAL SOL. SWITCH INPUTS` (printed so) and numbered 1 to 6 in this order; CN18-6 and CN18-7 are GND. The diodes are 1N5234, the capacitors 0.1u, and RA24, 4.7K x8, pulls every input up. The second input of all six gates is `(1-12G) EN BLNK`, with a bar over it.

So a switch that grounds its CN18 line fires its coil whenever the enable line is low, and nothing else reaches these gates. Of the two PIAs on the sheet, 11D ($2400) leads to the lamp matrix and is drawn without CA2 and CB2; 5F ($2100) leads to SOL. DRV. 9 to 16, and its CB2, pin 19, is `EN (1-1F)`.
