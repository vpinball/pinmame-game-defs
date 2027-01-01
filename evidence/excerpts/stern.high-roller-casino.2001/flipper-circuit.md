# High Roller Casino — 2-Flipper Circuit Wiring Diagram

Transcribed from `Stern_2001_High_Roller_Casino_Manual.pdf` (Stern *High Roller Casino* game manual, 170-page PDF with a text layer), PDF page 110 (printed page 96). The crop `flipper-circuit.webp` shows the page.

- The Technical Overview names one 50v supply for kick and hold: a pulse of 40 msec, then 1 msec every 12 msecs for as long as the button is held, through an STP20N10L. "The E.O.S. Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized." If the bat is forced back, the CPU applies another 40 msec pulse.

| Switch | Wire | CN6 pin | Drawn |
| --- | --- | --- | --- |
| Left flipper cabinet switch | GRY-BRN | 2 | N.O. |
| Left EOS switch | GRY-RED | 3 | N.C. |
| Right flipper cabinet switch | GRY-ORG | 4 | N.O. |
| Right EOS switch | GRY-YEL | 6 | N.C. |
| Upper flipper cabinet switch | GRY-GRN | 7 | N.O., NOT USED |

The common of all is BLK (GROUND) to pin 10 of J16.

| Coil | Winding | Wrap | Driver | Control | Fuse under the playfield |
| --- | --- | --- | --- | --- | --- |
| Right flipper | 22-1080 | YEL-GRN | Q16 | ORG-VIO J9-P9 | 3A SLO-BLO, RED-YEL to BLU-YEL |
| Left flipper | 22-900 | YELLOW | Q15 | ORG-GRY J9-P8 | 3A SLO-BLO, RED-YEL to GRY-YEL |
| Center diverter | 23-1100 | ORANGE | Q14 | BLU-BLK J9-P7 | 3A SLO-BLO, RED-YEL to GRY-YEL |
