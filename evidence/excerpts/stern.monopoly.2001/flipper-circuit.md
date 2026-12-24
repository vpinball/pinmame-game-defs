# Monopoly — 3-Flipper Circuit Wiring Diagram

Transcribed from `manual.pdf`, PDF page 113 (printed page 96). The crop `flipper-circuit.webp` shows the page.

- "Our Flipper System uses one supply voltage (50v DC) for both kick & hold. Once the Game CPU detects a Flipper Cabinet Switch closure (during game
  play) it applies a 40msec pulse to the gate of the Flipper Drive Transistor (STP-20N10L). If it continues to detect a Flipper Cabinet Switch closure
  (the player holding the button in) it will continue to pulse the flipper drive transistor 1msec every 12msecs for the duration of the hold cycle."
- "The E.O.S. Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized. The Game CPU will detect a switch
  closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40msec pulse of 50v DC to
  the coil."
- "Note: If an Upper Flipper is used, the Flipper Button (on the same side of the cabinet as the Upper Flipper) will have a "Double-Stacked" E.O.S.
  Switch. This allows the player to push the Flipper Button either half-way down to energize only the Lower Flipper or pushing the Flipper Button
  all the way down to energize both the Lower & Upper Flippers."

| Switch | Name | Wire | CN6 pin | Drawn |
| --- | --- | --- | --- | --- |
| DS-1 | LEFT FLIPPER CABINET DEDICATED SWITCH | GRY-BRN | 2 | N.O. |
| DS-2 | LEFT E.O.S. ON ASSY. DEDICATED SWITCH | GRY-RED | 3 | N.C. |
| DS-3 | RIGHT FLIPPER CABINET DEDICATED SWITCH | GRY-ORG | 4 | N.O. |
| DS-4 | RIGHT E.O.S. ON ASSY. DEDICATED SWITCH | GRY-YEL | 6 | N.C. |
| DS-5 | UPPER FLIPPER CABINET DEDICATED SWITCH | GRY-GRN | 7 | N.O. |

The common of all five ends at `BLK (GROUND)`, pin 11 of J16 POWER OUT on the I/O power driver board.

| Coil | Winding | Driver | Control | Fuse under the playfield |
| --- | --- | --- | --- | --- |
| RIGHT FLIPPER COIL | 22-1080 YEL-GRN | Q16 | ORG-VIO J9-P9 | 3A SLO-BLO, RED-YEL to BLU-YEL |
| LEFT FLIPPER COIL | 22-1080 YEL-GRN | Q15 | ORG-GRY J9-P8 | 3A SLO-BLO, RED-YEL to GRY-YEL |
| UPPER FLIPPER COIL | 23-1500 BLU | Q14 | BLU-BLK J9-P7 | 3A SLO-BLO, RED-YEL to GRY-YEL |
