# Black Hole: bottom board and cabinet (printed page 48)

Source: the Scribd copy of the Gottlieb *Black Hole Instruction Manual* (document 223467608), viewer page 50 (printed page
48), the right half of a fold-out; its left half is printed page 47. Title block: "D. GOTTLIEB & CO.", "BOTTOM BOARD AND
CABINET SYSTEM 80", drawn 8-5-81, "E-21342". "USED ON" is blank. Read from the page image; the crop beside this file shows
the lower part. Three digits are a wire: the colour code on page 47 reads 0 black, 1 brown, 2 red, 3 orange, 4 yellow,
5 green, 6 blue, 7 purple, 8 slate, 9 white.

## Cabinet switches, through diode board A15 ("1N270 (6)")

| Switch, as printed | Switch wire | A15 P1/J1 pin | Drawn to | Wire to A1 | A1J5 pin |
| --- | --- | --- | --- | --- | --- |
| PLAY/TEST SWITCH | 500 | 1 | STROBE 0 | 400 | 2 |
| LEFT COIN SWITCH | 511 | 2 | STROBE 1 | 411 | 3 |
| RIGHT COIN SWITCH | 522 | 3 | STROBE 2 | 422 | 4 |
| CENTER COIN SWITCH | 533 | 4 | STROBE 3 | 433 | 5 |
| REPLAY BUTTON | 544 | 5 | STROBE 4 | 444 | 6 |
| PLUMB BOB TILT and BALL ROLL TILT, in parallel | 555 | 6 | STROBE 2, by a jumper; the pads STROBE 5 (455, A1J5-7) and STROBE 7 (477, A1J5-9) are free | 422 | 4 |

The other side of the first five is RETURN 7 (wire 677, A15-8, A1J5-1). The other side of the two tilts is RETURN 6 (wire
666, A15-7, A1J5-8). The coin and test switches, the replay button and the slam switch are inside a dashed frame "FRONT
DOOR"; the two tilts are outside it.

The sheet's box "STROBE CODE" reads: 0 TEST SW, 1 LEFT COIN SW., 2 RIGHT COIN SW., 3 CENTER COIN SW (1 to 3: SEE NOTE 4),
4 REPLAY BUTTON, 5 TILT SW. For the tilt it disagrees with the jumper drawn beside it. Note 4 reads "REFER TO INSTRUCTION
MANUAL FOR GERMAN GAME VARIATIONS."

SLAM SWITCH is drawn normally closed: wire 700, A15-9, to A1J5-10 "ANTI-CHEAT SW."; its other side goes to ground through
A12J7/A12P7-9.

## Cabinet wiring through the transformer panel

- A12J7/A12P7: 2 (055) and 4 (388) LEFT FLIPPER SWITCH; 7 (222) and 8 (077) COIN LOCKOUT with its diode; 1 (000) and 3
  (066) COIN CHUTE ILLUMINATION, three lamps; 9 and 10 to ground.
- A12J8 "TO PLAYFIELDS": 1 (000) 6.3 VAC RETURN; 2 (066) 6.3 VAC; 3 (222) +24 VDC; 4 (255); 5 (366) +38 VDC; 7 (044) RIGHT
  FLIPPER SW; 8 (055); 11 (388) SWITCH RET.; 12 (388).
- A3J5 "FROM MASTER DRIVER BOARD": 1, 5, 6 and 7 the sound lines; 2 (077) COIN LOCKOUT; 3 to ground; 8 (088) KNOCKER.
- A3J6 "TO MASTER DRIVER BOARD": 4 to ground; 3 (655), 2 (644) and 1 (633) for the left, right and center counters,
  "OPTIONAL MECHANICAL COIN COUNTERS".
- Fuses: F1 1/2A S.B. sound/speech power supply; F2 5A S.B. power supply; F3 1/4A S.B. displays; F4 8A S.B. solenoids; F5
  10A controlled lamps; F6 10A playboard illumination; F7 15A lightbox; F8 1A S.B. sound/speech power supply.
