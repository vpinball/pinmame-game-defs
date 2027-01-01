# Twister — Magnet Processor and Driver Board

Transcribed from `Sega_1996_Twister_English_Manual_with_paginated_schematics.pdf` (Sega *Twister* game manual, 148 scanned pages), PDF pages 104 and 105 (printed pages 90 and 91), "Playfield Magnet Processor/Driver Schematic & Theory of Operation", board 520-5143-00, and PDF page 44 (the "TWISTER SPECIFIC" tests). The crop
`magnet-board.webp` shows the schematic.

| Connector | Wire | Signal |
| --- | --- | --- |
| J1-1, J1-2 | VIO/YEL | +50V |
| J1-3, J1-4, J1-13 | BLK | GND |
| J1-5 | GRN/YEL | switch drive 4, to both switch transistors |
| J1-6 |  | KEY |
| J1-7 | WHT/BRN | FLP SW, transistor Q2 |
| J1-8 | WHT/GRY | SAT SW, transistor Q1 |
| J1-9 | ORN/RED | enable, processor input RB1 |
| J1-10 | ORN/BRN | enable, processor input RB0 |
| J1-11 | WHT/BLK | RESET |
| J1-12 | GRY/GRN | 9VAC |
| J1-14 | RED | +5V |
| J2-3, J2-1 | WHT/BRN, WHT/GRN | Magnet Diverter |
| J3-1, J3-3 | BLU, BLU/WHT | Magna Disc |

- The board `operates the playfield electromagnets in a bidirectional manner; that is, the coil operates both as a sensor and a magnet`.
- Detect Mode measures the discharge of a capacitor through the coil, which takes longer with a ball in the field. `The nominal frequency of operation … has values typically between 700 and 800 Hz`.
- `Grab Mode simply drives the magnet full on without detection, and Hold and Detect Mode applies pulse-width modulated power to the magnet and runs the detect routine during the "off" portions of the waveform. In the latter mode, data concerning the ball is fed back to the main processor through switch matrix drives (Q1, Q2, D1, D2).`
- The board `cannot "grab"` (full power) and detect at the same time. The magnet can release the ball gradually, `the monitored-release mode that walks the ball off the right of the Magna Disc (Twister) after a skill-shot`.
- The main processor resets the board at the start of each ball.
- PDF page 44, Magna Disc Magnet Test: `In Magnet Test, press and hold the Start Button to operate the Magna Disc (Magnet). The display will also indicate the status of the Magnet Switch (Sw. 25) which is transistor Q2 acting as a switch on the Magnet Processor Board. Q2 is switched on by U1 when it senses a ball above the magnet due to a change in the inductance of the magnet coil.`
- PDF page 44, Magnet Diverter Test: the same for the `Diverter Magnet (right of Top Lanes)` and `Magnet Switch (Sw. 32) which is transistor Q1`.
