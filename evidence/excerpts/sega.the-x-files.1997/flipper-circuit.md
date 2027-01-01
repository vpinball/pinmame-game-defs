# The X Files — 2-Flipper Circuit Wiring Diagram

Transcribed from `Sega_1997_The_X_Files_Manual.pdf` (Sega *The X-Files* game manual, 148 scanned pages), PDF page 105, printed page 91. The crop `flipper-circuit.webp` shows the diagram.

| Switch | Contact | Wire | CN6 pin |
| --- | --- | --- | --- |
| Left flipper cabinet switch | N.O. | GRY/BRN | 2 |
| Left EOS switch | N.C. | GRY/RED | 3 |
| Right flipper cabinet switch | N.O. | GRY/ORG | 4 |
| Right EOS switch | N.C. | GRY/YEL | 6 |

The four switches share BLK (GROUND) at J16 pin 10 of the I/O Power Driver Board.

| Coil | Supply | Fuse | After the fuse | Control | Transistor |
| --- | --- | --- | --- | --- | --- |
| Left flipper 22-1080 | RED/YEL 50V DC, J10 pin 1 | 3A SLO-BLO (Located under Playfield) | GRY/YEL | ORG/GRY, J9 pin 8 | Q15 |
| Right flipper 22-1080 | RED/YEL 50V DC, J10 pin 2 | 3A SLO-BLO (Located under Playfield) | BLU/YEL | ORG/VIO, J9 pin 9 | Q16 |

`Technical Overview`:

> Our New Flipper System uses one supply voltage (50v DC) for both kick and hold. Once the Game CPU detects a flipper cabinet switch closure (during game play) it applies a 40 msec pulse to the gate of the flipper
> drive transistor (STP20N10L). If it continues to detect a flipper cabinet switch closure (the player holding the button in) it will continue to pulse the flipper drive transistor 1 msec every 12 msecs for the duration
> of the hold cycle.
>
> The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to capture balls. The E.O.S. Switch is a normally closed switch which opens
> approximately a 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40 msec pulse
> of 50v DC to the coil.
