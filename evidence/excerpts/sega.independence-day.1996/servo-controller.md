# Independence Day — Servo Controller Board

Transcribed from `Sega_1996_Independence_Day_Manual_with_paginated_schematics_and_wiring_diagrams.pdf` (Sega *Independence Day* game manual, 151 scanned pages), PDF page 104 (printed page 90), "Servo Controller Board Theory of Operation & Schematic", and PDF page 44
(printed page 30), the Head Servo Test. The crop `servo-controller.webp` shows the schematic of board 520-5152-00.

| CN1 pin | Wire | Text |
| --- | --- | --- |
| 1 | GRY/RED | Not Used |
| 2 |  | KEY |
| 3 | ORG/BRN | Not Used |
| 4 | ORG/RED | DATA (Signal In) |
| 5 | WHT/BLK | Not Used |
| 6 | RED | VCC +5v |
| 7 | BLK | Ground |

| CN2 pin | Wire | Text |
| --- | --- | --- |
| 1 | RED/BLK | 5v Out |
| 2 | BLK | GND Out |
| 3 | BLK | Signal Out |

> Connector CN1 Note: Three wires, CN1 Pin-1, Pin-3 & Pin-5 (GRY/RED, ORG/BRN & WHT/BLK) are connected but are NOT USED. This cable harness is adaptable to use with the Tommy Servo Bd., 520-5078-00, as a temporary
> replacement if the ID4 Servo Board, 520-5152-00, is being serviced.

> The "Little Monster" Servo Controller Board, Sega Part Nº 520-5152-00, sends a single PWM type servo to one of two positions with limit indication and overtravel burn-out protection.

> "RUN" the Servo Test so the "head closed" position is achieved. Rotate "POS 1" POT & "POS 2" POT to the center position. Plug in the Servo Motor and by hand, open the Alien Head Mechanism half-way (open). Adjust
> "POS 1" POT until the "HEAD CLOSES" and the LED just barely lights (or blinks). The Alien Head should now be closed with no Air Gap in-between the Head Halves. Advance (RUN) to the "HEAD OPEN" Test and adjust
> "POS 2" POT until the LED just barely lights (or blinks).

> Proper position of the Head should be when the Head opens, the left & right sides stop before touching the posts on either side (leaving a 1/32" - 1/16" gap). When the Head closes, the 2 halves should just gently touch
> closed.

- PDF page 44: `The display will also indicate the status of the Motor Base Switch (Sw. 52). Note: When the switch is "closed" the head is open; when the switch is "open" the head is closed.`
- PDF page 104: `If the processor drives this (via +5v on the "open" line) then the time constant is divided by the "POS 2" POT`, so a high level on DATA opens the head.
- PDF page 102 (printed page 88) draws the servo board on J2, J3 of the I/O Power Driver Board under the old number 520-5078-00: J2 pin 1 ORG/BRN, J2 pin 2 ORG/RED, J3 pin 12 WHT/BLK.
