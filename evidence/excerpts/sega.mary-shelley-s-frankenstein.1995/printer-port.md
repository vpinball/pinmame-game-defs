# Mary Shelley's Frankenstein: the CPU port behind public 37-44

Curator; read from renders of the schematics `Sega_1995_Mary_Shelley_s_Frankenstein_English_Manual_pages_67_93_which_are_the_schematics_OCR_searchable.pdf` (SHA-256 `e4eeb409e321ea1eb3f9d30120e488db8b638a6d3d69f3c66c2c9ca7919bf883`). ROM places are addresses only. The table of CPU connector CN3 on the Backbox Wiring Diagram (PDF 5 / printed 71) and the text of the servo board's sheet (PDF 27 / printed 93) are in `servo.md`.

## Cabinet Wiring Diagram (PDF 4 / printed 70), PRINTER BOARD

A dashed box labelled PRINTER BOARD holds two connectors. The wires of CN1 are marked DATA LINES CPU CN3/1-9.

| Pin of CN1 | Wire | Pin of CN2 | From | Wire |
| --- | --- | --- | --- | --- |
| 1 | ORG/BRN | 1 | PS CN6/3 12VDC | GRY/RED |
| 2 | ORG/RED | 2 | KEY | KEY |
| 3 | ORG/BLK | 3 | CPU CN1/6 PRINTER CONTROL | VIO/WHT |
| 4 | KEY | 4 | CPU CN1/5 PRINTER STROBE | VIO |
| 5 | ORG/YEL | 5 | CPU CN2/1 ENABLE | GRY/BLK |
| 6 | ORG/GRN | 6 | [blank] | N.C. |
| 7 | ORG/BLU | 7 | CPU CN3/11 CA2 PRINTER BUSY | ORG/WHT |
| 8 | ORG/VIO | 8 | [blank] | N.C. |
| 9 | ORG/GRY | 9 | PS CN6/10 +5VDC | GRY |
| | | 10 | CPU CN5/7 GRND | BLK |

The printer is an option: Adjustment 60 is Reset Printer?, 61 Printer Interface and 62 the A.L.I.S.O.N. interface.

## Which bit is on which pin

CPU Board Logic Diagram, sheet 2 of 4 (PDF 12 / printed 78): PIA 11B has PB0 on CN3 pin 9, PB1 on 8, PB2 on 7, PB3 on 5, PB4 on 4, PB5 on 3, PB6 on 2 and PB7 on 1, CA2 on 11 and CB2 on 10.

## What the CPU ROM writes there

Every instruction in `franka.103` (CRC32 a9aba9be) that stores to `$2802`, port B of this PIA. The drivers `frankst`, `frankstg` and `franksti` all name this ROM; the archive of `franksti` was not at hand.

| Place | What it does |
| --- | --- |
| 44DB, 459E | start-up: clears the port and sets its direction |
| BF47 | bit 7 on: enable |
| BF5D | bit 0 on: clock high |
| BF6D | bit 0 off: clock low |
| BF08 | bit 7 off: end of the word |
| D3DF | the printer routine, which first waits for the flag that a transition on CA2 raises |

The stores from BF08 to BF6D belong to one routine. It puts one bit of a word on bit 1, lowest bit first, and changes bit 0 after each, so the clock makes one transition per data bit and four pulses per word. Bit 7 is on for the length of the word. This is the signal that the servo board's sheet draws: a transition-sensitive clock with four pulses per 8-bit word, data, and an active-high enable. So public 37 is the clock, 38 the data and 44 the enable of the creature's head.

| Word | Set at | Called from |
| --- | --- | --- |
| `$21` | BF0D | C28C (end of a game and reset), 424C and 4CBA, 7AAB and 7AE4 (entering and leaving the head test), 7AD8 (every second press of Start in the test), B3D7 |
| `$22` | BF22 | C44C (start of a ball), 7ACF (first press of Start in the test) |

The routine sends no other word. It holds a word back while any of `$16B2`, `$16B3` and `$12F5` is not 0. From the callers, `$22` starts the head's movement and `$21` ends it. What the movement looks like is stored in the micro-controller on the servo board, a PIC16C56, and no source describes it.

## What PinMAME publishes

`s11.c` at revision 46e1a01a: `pia2b_w` (lines 392-409) publishes port B as public 37-44, bit 0 as 37, because the driver sets `S11_PRINTERLINE`. The PIA's set-up (line 733) names no CA2 input, and the driver sets only CA1 and CB1 (lines 104-117). So the printer routine never gets its flag, and bits 2 to 6, public 39-43, stay 0.

PinMAME's output updates come about every 16 ms and a bit lasts about 19 ms, so not every edge shows at its exact time. The two words can still be told apart: at `$21` the data line rises together with the first clock edge, at `$22` one step later. The retained runs show `$21` at power-up, `$22` when a game starts and the two in turn in the head test.

On other games of this board some ROMs drive a coin meter through port B. This ROM has no store for it, and the wiring diagram puts the meter on CB2. In the retained run `creature-throw` two coins are inserted, and none of 37-44 moves.
