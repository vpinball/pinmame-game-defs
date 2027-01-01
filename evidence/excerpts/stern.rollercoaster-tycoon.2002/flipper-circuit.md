# RollerCoaster Tycoon — 4-Flipper Circuit Wiring Diagram

Transcribed from `Stern_2002_RollerCoaster_Tycoon_English_Manual.pdf` (Stern *RollerCoaster Tycoon* game manual, 188-page PDF with a text layer), PDF page 126 (printed page 106). The crop `flipper-circuit.webp` shows the page.

- "The Outside LEFT FLIPPER BUTTON located on the Cabinet operates both the Left & Upper Left Flipper. The Outside RIGHT FLIPPER BUTTON located on the Cabinet operates both the Right & Upper Right Flipper. RIGHT BUTTON ONLY: This switch is
  Double-stacked. Pressing half-way down operates the Lower Right Flipper; pressing full down operates both the Lower & Upper Right Flippers simultaneously."
- The Technical Overview names one 50v supply for kick and hold: a pulse of 40 msec, then 1 msec every 12 msecs for as long as the button is held, through an STP20N10L. The end-of-stroke switch is normally closed and opens
  approx. 1/16" when the flipper is energized.

| Switch | Wire | CN6 pin | Drawn |
| --- | --- | --- | --- |
| DS-1 left button | GRY-BRN | 2 | N.O. |
| DS-2 left E.O.S. | GRY-RED | 3 | N.C. |
| DS-3 right button | GRY-ORG | 4 | N.O. |
| DS-4 right E.O.S. | GRY-YEL | 6 | N.C. |
| DS-5 upper right button | GRY-GRN | 7 | N.O. |

The common of all five is BLK to pin 11 of J16.

| Coil | Winding | Wrap | Driver | Control | Fuse under the playfield |
| --- | --- | --- | --- | --- | --- |
| Lower right | 22-1080 | YEL-GRN | Q16 | ORG-VIO J9-P9 | 3A S.B., RED-YEL to BLU-YEL |
| Lower left | 22-1080 | YEL-GRN | Q15 | ORG-GRY J9-P8 | 3A S.B., RED-YEL to GRY-YEL |
| Upper right | 25-1600 | WHT | Q14 | BLU-BLK J9-P7 | 3A S.B., RED-YEL to BLU-YEL |
| Upper left | 25-1400 | RED | Q13 | BLU-GRN J9-P6 | 3A S.B., RED-YEL to GRY-YEL |

- The 50V supply enters as RED-YEL from J10 pins 1 and 2.
- The upper flippers have no end-of-stroke switch.
