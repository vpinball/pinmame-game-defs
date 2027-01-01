# Twister — Flipper Circuit

Transcribed from `Sega_1996_Twister_English_Manual_with_paginated_schematics.pdf` (Sega *Twister* game manual, 148 scanned pages), PDF page 103, printed page 89, "New 2-Flipper Circuit Wiring Diagram". The crop
`flipper-circuit.webp` shows the diagram.

| Switch | Contact | Wire |
| --- | --- | --- |
| Left flipper cabinet switch | N.O. | GRY/BRN |
| Left EOS switch | N.C. | GRY/RED |
| Right flipper cabinet switch | N.O. | GRY/ORG |
| Right EOS switch | N.C. | GRY/YEL |

The four switches go to CN6 `DEDICATED SWITCH IN` of the CPU/Sound Board and share BLK (GROUND) at J16 pin 10 of the I/O Power Driver Board.

| Coil | Supply | Fuse | After the fuse | Control | Transistor |
| --- | --- | --- | --- | --- | --- |
| Right flipper 22-1080 | RED/YEL 50V, J10 | 3A SLO-BLO (Located under Playfield) | GRY/YEL | ORG/VIO, J9 | Q16 |
| Left flipper 22-900 | RED/YEL 50V, J10 | 3A SLO-BLO (Located under Playfield) | BLU/YEL | ORG/GRY, J9 | Q15 |

`Technical Overview`:

> Our New Flipper System uses one supply voltage (50v DC) for both kick and hold. Once the Game CPU detects a flipper cabinet switch closure (during game play) it applies a 40 msec pulse to the gate of the flipper
> drive transistor (STP20N10L). If it continues to detect a flipper cabinet switch closure (the player holding the button in) it will continue to pulse the flipper drive transistor 1 msec every 12 msecs for the duration
> of the hold cycle.
>
> The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to capture balls. The E.O.S. Switch is a normally closed switch which opens
> approximately a 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40 msec pulse
> of 50v DC to the coil.

- PDF page 102 prints the same two fuse-side wires. The ROM's coil test shows them the other way round: coil 15 GRY-YEL ORG-GRY, coil 16 BLU-YEL ORG-VIO.
