# Star Wars Episode I power driver board connectors

Source: *Star Wars Episode I Operations Manual*, Williams, 1999 (model 50069), IPDB machine 4458. Transcribed from the connector lists on PDF pages 130 to 133 (printed 3-28 to 3-31) and the coin-door interface board on PDF page 127 (printed 3-25). J101/J102, J106/J107, J110/J111 and J115/J116 are pairs of headers wired in parallel; the board list gives one row for both. The purpose column uses the board's general names: on J112 it calls drives 37 to 40 upper flippers, but this game has none and its own solenoid table assigns them to the shield and the laser flashers.

## J101/J102, playfield power

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J102-1 | PF6-1 | RED-BRN | Solenoids 1-4 |
| J102-2 | PF6-2 | RED-BLK | Solenoids 5-8 |
| J102-3 | PF6-3 | RED-ORG | Solenoids 9-12 |
| J102-4 |  | N/C | Not Connected |
| J102-5 | PF6-9 | BLK | Ground for solenoids |
| J102-6 | PF6-10 | ORG | Signal ground |
| J102-7 | PF6-4 | RED-YEL | Solenoids 13-16 |
| J102-8 | PF6-11 | RED-WHT | +20V flashlamp |
| J102-9 | PF6-12 | GRY-YEL | +12V unregulated |

## J103, flipper power

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J103-1 | PF6-5 | RED-GRN | Lower right flipper |
| J103-2 | PF6-6 | RED-BLU | Lower left flipper |
| J103-3 | PF6-7 | RED-VIO | Upper right flipper |
| J103-4 | PF6-8 | RED-GRY | Upper left flipper |

## J106/J107, lamp matrix B

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J107-1 | PF2-1 | RED-BRN | Lamp Row 1B |
| J107-2 | PF2-2 | RED-BLK | Lamp Row 2B |
| J107-3 | PF2-3 | RED-ORG | Lamp Row 3B |
| J107-4 | PF2-4 | RED-YEL | Lamp Row 4B |
| J107-5 | PF2-5 | RED-GRN | Lamp Row 5B |
| J107-6 | PF2-6 | RED-BLU | Lamp Row 6B |
| J107-7 | PF2-7 | RED-VIO | Lamp Row 7B |
| J107-8 | PF2-8 | RED-GRY | Lamp Row 8B |
| J107-9 |  | N/C | Not Connected |
| J107-10 | PF2-10 | YEL-BRN | Lamp Column 1B |
| J107-11 | PF2-11 | YEL-RED | Lamp Column 2B |
| J107-12 | PF2-12 | YEL-ORG | Lamp Column 3B |
| J107-13 | PF2-13 | YEL-BLK | Lamp Column 4B |
| J107-14 | PF2-14 | YEL-GRN | Lamp Column 5B |
| J107-15 | PF2-15 | YEL-BLU | Lamp Column 6B |
| J107-16 | PF2-16 | YEL-VIO | Lamp Column 7B |
| J107-17 | PF2-17 | YEL-GRY | Lamp Column 8B |
| J107-18 |  | N/C | Not Connected |

## J108, lamp matrix A

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J108-1 | PF1-1 | BRN-BLK | Lamp Row 1A |
| J108-2 | PF1-2 | BRN-RED | Lamp Row 2A |
| J108-3 | PF1-3 | BRN-ORG | Lamp Row 3A |
| J108-4 | PF1-4 | BRN-YEL | Lamp Row 4A |
| J108-5 | PF1-5 | BRN-GRN | Lamp Row 5A |
| J108-6 | PF1-6 | BRN-BLU | Lamp Row 6A |
| J108-7 | PF1-7 | BRN-VIO | Lamp Row 7A |
| J108-8 | PF1-8 | BRN-GRY | Lamp Row 8A |
| J108-9 | PF1-9 | YEL-BRN | Lamp Column 1A |
| J108-10 | PF1-10 | YEL-RED | Lamp Column 2A |
| J108-11 | PF1-11 | YEL-ORG | Lamp Column 3A |
| J108-12 | PF1-12 | YEL-BLK | Lamp Column 4A |
| J108-13 | PF1-13 | YEL-GRN | Lamp Column 5A |
| J108-14 | PF1-14 | YEL-BLU | Lamp Column 6A |
| J108-15 | PF1-15 | YEL-VIO | Lamp Column 7A |
| J108-16 | PF1-16 | YEL-GRY | Lamp Column 8A |

J109 repeats rows 1A to 4A on pins 1 to 4 and columns 1A to 3A on pins 9 to 11 for the coin door; its other pins are not connected.

## J110/J111, drives 1 to 8, 17 to 24 and logic outputs 41 to 47

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J111-1 | PF5-1 | BLU-BRN | Solenoid Drive 17 |
| J111-2 | PF5-2 | BLU-RED | Solenoid Drive 18 |
| J111-3 | PF5-3 | BLU-ORG | Solenoid Drive 19 |
| J111-4 | PF5-4 | BLU-YEL | Solenoid Drive 20 |
| J111-5 | PF5-5 | BLU-GRN | Solenoid Drive 21 |
| J111-6 | PF5-6 | BLU-BLK | Solenoid Drive 22 |
| J111-7 | PF5-7 | BLU-VIO | Solenoid Drive 23 |
| J111-8 | PF5-8 | BLU-GRY | Solenoid Drive 24 |
| J111-9 | PF5-9 | BRN-WHT | Drive 41-Logic |
| J111-10 | PF5-10 | ORG-WHT | Drive 42-Logic |
| J111-11 | PF5-11 | YEL-WHT | Drive 43-Logic |
| J111-12 | PF5-12 | BLU-WHT | Drive 44-Logic |
| J111-13 | PF5-13 | VIO-BRN | Solenoid Drive 1 |
| J111-14 | PF5-14 | VIO-RED | Solenoid Drive 2 |
| J111-15 | PF5-15 | VIO-ORG | Solenoid Drive 3 |
| J111-16 | PF5-16 | VIO-YEL | Solenoid Drive 4 |
| J111-17 | PF5-17 | VIO-GRN | Solenoid Drive 5 |
| J111-18 | PF5-18 | VIO-BLU | Solenoid Drive 6 |
| J111-19 | PF5-19 | VIO-BLK | Solenoid Drive 7 |
| J111-20 | PF5-20 | VIO-GRY | Solenoid Drive 8 |
| J111-21 | PF5-21 | VIO-WHT | Drive 45-Logic |
| J111-22 | PF5-22 | GRY-WHT | Drive 46-Logic |
| J111-23 | PF5-23 | BLK-WHT | Drive 47-Logic |
| J111-24 |  | N/C | Not Connected |

## J112, drives 9 to 16, 25 to 28 and 33 to 40

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J112-1 | PF3-1 | YEL-GRN | 33 Lower Right Flipper Power |
| J112-2 | PF3-2 | ORG-GRN | 34 Lower Right Flipper Hold |
| J112-3 | PF3-3 | YEL-BLU | 35 Lower Left Flipper Power |
| J112-4 | PF3-4 | ORG-BLU | 36 Lower Left Flipper Hold |
| J112-5 | PF3-5 | YEL-VIO | 37 Upper Right Flipper Power |
| J112-6 | PF3-6 | ORG-VIO | 38 Upper Right Flipper Hold |
| J112-7 | PF3-7 | YEL-GRY | 39 Upper Left Flipper Power |
| J112-8 | PF3-8 | ORG-GRY | 40 Upper Left Flipper Hold |
| J112-9 | PF3-9 | BLK-BRN | Solenoid Drive 25 |
| J112-10 | PF3-10 | BLK-RED | Solenoid Drive 26 |
| J112-11 | PF3-11 | BRN-BLK | Solenoid Drive 9 |
| J112-12 | PF3-12 | BRN-RED | Solenoid Drive 10 |
| J112-13 | PF3-13 | BRN-ORG | Solenoid Drive 11 |
| J112-14 | PF3-14 | BRN-YEL | Solenoid Drive 12 |
| J112-15 | PF3-15 | BRN-GRN | Solenoid Drive 13 |
| J112-16 | PF3-16 | BRN-BLU | Solenoid Drive 14 |
| J112-17 | PF3-17 | BRN-VIO | Solenoid Drive 15 |
| J112-18 | PF3-18 | BRN-GRY | Solenoid Drive 16 |
| J112-19 | PF3-19 | BLK-ORG | Solenoid Drive 27 |
| J112-20 | PF3-20 | BLK-YEL | Solenoid Drive 28 |

## J113, cabinet switches

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J113-1 |  | BLK-BRN | D17 Slam Tilt |
| J113-2 |  | BLK-RED | D18 Interlock |
| J113-3 |  | BLK-ORG | D19 Plumb Bob Tilt |
| J113-4 |  | BLK-YEL | D20 Not Used |
| J113-5 |  | GRY-YEL | +12V DC |
| J113-6 |  | BLK-GRN | D21 Right Flipper Button |
| J113-7 |  | BLK-BLU | D22 Left Flipper Button |
| J113-8 |  | BLK-VIO | D23 Right Feature Button |
| J113-9 |  | BLK-GRY | D24 Left Feature Button |
| J113-10 |  | BLK | Ground |

## J114, coin door switches

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J114-1 |  | ORG-BRN | D1 |
| J114-2 |  | ORG-RED | D2 |
| J114-3 |  | ORG-BLK | D3 |
| J114-4 |  | ORG-YEL | D4 |
| J114-5 |  | ORG-GRN | D5 |
| J114-6 |  | ORG-BLU | D6 |
| J114-7 |  | N/C | Not Connected |
| J114-8 |  | ORG-VIO | D7 Coin 7 (may be used for DBV) |
| J114-9 |  | ORG-GRY | D8 |
| J114-10 |  | GRY-BLK | D9 Escape |
| J114-11 |  | GRY-ORG | D10 Down |
| J114-12 |  | GRY-RED | D11 Up |
| J114-13 |  | GRY-BRN | D12 Enter |
| J114-14 |  | BLK | Ground |

## J115/J116, playfield switches

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J116-1 | PF4-1 | GRN-BRN | Switch Column 1 |
| J116-2 | PF4-2 | GRN-RED | Switch Column 2 |
| J116-3 | PF4-3 | GRN-ORG | Switch Column 3 |
| J116-4 | PF4-4 | GRN-WHT | Switch Column 4 |
| J116-5 | PF4-5 | GRN-BLK | Switch Column 5 |
| J116-6 | PF4-6 | GRN-BLU | Switch Column 6 |
| J116-7 | PF4-7 | GRN-VIO | Switch Column 7 |
| J116-8 | PF4-8 | GRN-GRY | Switch Column 8 |
| J116-9 | PF4-9 | BLK-GRN | D13 Lower Right Flipper E.O.S. |
| J116-10 | PF4-10 | BLK-BLU | D14 Lower Left Flipper E.O.S. |
| J116-11 | PF4-11 | GRY-YEL | +12V DC |
| J116-12 | PF4-12 | WHT-BRN | Switch Row 1 |
| J116-13 | PF4-13 | WHT-RED | Switch Row 2 |
| J116-14 | PF4-14 | WHT-ORG | Switch Row 3 |
| J116-15 | PF4-15 | WHT-YEL | Switch Row 4 |
| J116-16 | PF4-16 | WHT-GRN | Switch Row 5 |
| J116-17 | PF4-17 | WHT-BLU | Switch Row 6 |
| J116-18 | PF4-18 | WHT-VIO | Switch Row 7 |
| J116-19 | PF4-19 | WHT-GRY | Switch Row 8 |
| J116-20 | PF4-20 | BLK-VIO | D15 (not used) |
| J116-21 | PF4-21 | BLK-GRY | D16 (not used) |
| J116-22 | PF4-22 | BLK | Ground |

## J117, ticket dispenser and coin meter

| Board connector | Playfield bracket connector | Wire | Purpose |
| --- | --- | --- | --- |
| J117-3 |  | WHT | Drive 48-Logic, ticket driver to the coin door interface board |
| J117-4 |  | GRY-VIO | +12V, coin door |
| J117-5 |  | GRY-GRN | D25 Ticket Notch |
| J117-6 |  | GRY-BLU | D26 Ticket Low |
| J117-7 |  | BLUE | Coin Counter |

Pins 1, 2 and 8 are not connected.

## Coin door interface board, J10

J10-2 YEL-RED Lamp Column 2; J10-3 YEL-BRN Lamp Column 3; J10-10 BRN-ORG Lamp 13; J10-11 ORG-BRN Lamp 23. The other J10 pins are not connected or keyed.
