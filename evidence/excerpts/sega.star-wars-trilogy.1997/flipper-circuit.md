# Star Wars Trilogy — 2-Flipper Circuit Wiring Diagram

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054), PDF page 92, printed Section 5, Chapter 2 page 89, from a
300 dpi render. The crop `flipper-circuit.webp` renders the drawing.

- CPU/SOUND BOARD (PARTIAL VIEW), CN6 "DEDICATED SWITCH IN": GRY/YEL, GRY/ORG, GRY/RED and GRY/BRN.
- GRY/ORG to the N.O. RIGHT FLIPPER CABINET SWITCH; GRY/BRN to the N.O. LEFT FLIPPER CABINET SWITCH.
- GRY/YEL to the N.C. RIGHT EOS SWITCH; GRY/RED to the N.C. LEFT EOS SWITCH.
- All four return on BLK (GROUND) to J16 "POWER OUT", pin 10, on the I/O POWER DRIVER BOARD (PARTIAL VIEW).
- MOS FET STP20N10L: Q15 to J9 pin 8 (ORG/GRY) and Q16 to J9 pin 9 (ORG/VIO), "HIGH CURRENT SOLENOIDS".
- J10 "VOLTAGE OUTPUTS" pins 1 and 2: RED/YEL 50V DC, each through a "3A SLO-BLO (Located under Playfield)", then BLU/YEL to
  the RIGHT FLIPPER COIL (22-1080) returning on ORG/VIO, and GRY/YEL to the LEFT FLIPPER COIL (22-1080) returning on ORG/GRY.
- "NOTE: N.C. = Normally Closed, N.O. = Normally Open".

Technical Overview, verbatim: "Our New Flipper System uses one supply voltage (50v DC) for both kick and hold. Once the Game
CPU detects a flipper cabinet switch closure (during game play) it applies a 40 msec pulse to the gate of the flipper drive
transistor (STP20N10L). If it continues to detect a flipper cabinet switch closure (the player holding the button in) it will
continue to pulse the flipper drive transistor 1 msec every 12 msecs for the duration of the hold cycle. The E.O.S.
(End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has the flipper energized to
capture balls. The E.O.S. Switch is a normally closed switch which opens approximately a 1/16" when the flipper is energized.
The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the
playfield and will apply another 40 msec pulse of 50v DC to the coil."
