# RollerCoaster Tycoon — Opto and Dot Display Boards

Transcribed from `Stern_2002_RollerCoaster_Tycoon_English_Manual.pdf` (Stern *RollerCoaster Tycoon* game manual, 188-page PDF with a text layer), PDF pages 41, 42, 129, 130 and 160 to 163.

## Trough dual opto boards (PDF pages 129 and 130)

- `OPEN OPTO (Light Falling on LED) = SWITCH OPEN.` `CLOSED OPTO (Light Blocked) = SWITCH CLOSED.`
- Transmitter 520-5173-00, receiver 520-5174-00; LED1 is the lower, LED2 the upper beam.

## 1-position opto board 520-5222-00 (PDF page 162)

- "Note: In this game, this OPTO Board is used as a Playfield Detection Switch for the "Wheel Spin" Assembly. ... PCB is used for Switch 20, (GRN-ORG, WHT-YEL)."
- "If the "Black Spinning Metal Toothed" Wheel breaks the beam" the base of Q1 is pulled up and Q1 conducts through D1 during the matrix strobe.
- J1: 1 RED +5v J16-P8, 2 KEY, 3 WHT-YEL CN7-P6, 4 GRN-ORG CN5-P4, 5 BLK GROUND J16-P12.

## Long-Hop boards 520-5082-00 and 520-5083-01 (PDF page 163)

- "Note: In this game, this Combo OPTO Board is used as a P/F Detection Switch behind the 1-Bank Drop Target. ... PCBs are used for Switch 38, (GRN-BLK, WHT-BLU)."
- The light on CR1 drives the input of comparator U1 LM311; during a strobe the current flows through Q1. "This drives Q1 on and makes the switch." The page does not say in so many words whether that is with or without light.
- Receiver CN1: 1 RED +5v J16-P8, 2 WHT-BLU switch return CN7-P3, 3 GRN-BLK switch drive CN5-P6, ground BLK J16-P9-15.

## Dot Display (5X7) x3 PC Board 520-5221-00 (PDF pages 160 and 161)

- `(Flying Ghosts & Flying Turns Ramp Enter Sign)`. Three 5x7 dot blocks and four 74ACT574 latches.
- Connector from J2 of the I/O board: P1 ORG-BRN, P2 ORG-RED, P3 ORG-BLK, P5 ORG-YEL, P6 ORG-GRN, P7 ORG-BLU, P8 ORG-VIO, P9 ORG-GRY, P10 ORG-WHT; RED +5V J16-P5, BLK J16-P11.

## LED Test (PDF pages 41 and 42)

- "This test is provided to allow a method of testing the triple 5X7 Mini Dot Display on the "The Flying Ghosts" and "Flying Turns" Ramp Enter Sign. Upon entering the LED Test Menu, the Main Display & Mini-Dot Display will be blank."
- Six tests.
