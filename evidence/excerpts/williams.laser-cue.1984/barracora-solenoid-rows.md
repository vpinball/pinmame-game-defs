# Barracora Solenoid Rows Used for Laser Cue

Barracora instruction booklet `16P-510-103` (Williams game 510, System 7), `Table 4. Solenoid Connections`, PDF page 11 / printed `11`. Only the rows below are transcribed. Barracora has the same drop-target arrangement, one coil per target plus one per bank, and the same driver board.

| SOL. NO. | FUNCTION | WIRE COLOR | CONNECTIONS | DRIVER TRANS. | SOLENOID PART NO. |
| --- | --- | --- | --- | --- | --- |
| 02 | A Drop Target Reset | GRY-RED | 2P11-5, 8P3-2 | Q17 | SA5-24-750-DC |
| 03 | RR Drop Target Reset | GRY-ORN | 2P11-7 | Q19 | SA5-24-750-DC |
| 04 | A Drop Target Reset | GRY-YEL | 2P11-8, 8P3-4 | Q21 | SA5-24-750-DC |
| 05 | C Drop Target Reset | GRY-GRN | 2P11-9, 8P3-5 | Q23 | SA5-24-750-DC |
| 06 | O Drop Target Reset | GRY-BLU | 2P11-3, 8P3-6 | Q25 | SA5-24-750-DC |
| 09 | B-A-RR Drop Target Bank Release | BRN-BLK | 2P9-9, 8P3-9 | Q31 | SA6-24-750-DC |
| 10 | A-C-O-R-A Drop Target Bank Release | BRN-RED | 2P9-7, 8P3-10 | Q33 | SA6-24-750-DC |
| *18 | Left Jet Bumper | BLU-RED | 2P12-4, 8P3-18 | Q4 | SG1-23-850-DC |
| *19 | Right Jet Bumper | BLU-ORN | 2P12-3, 8P3-19 | Q6 | SG1-23-850-DC |

What the rows support:

- The coil parts name the two jobs. Laser Cue prints `SA-5-24-750-DC` for `Drop Target 1` to `Drop Target 5` and `SA-6-24-750-DC` for `Drop Target Bank`, without saying which way each moves the targets. Barracora calls the same parts `Drop Target Reset` and `Drop Target Bank Release`: the single coils raise, the bank coil drops.
- Driver Q6, solenoid 19, wire `BLU-ORN`, is on 2P12-3. Laser Cue's row 19 prints Q6 and `BLU-ORN` with `2P12-4`, which repeats row 18; the Firepower II table repeats the same pair.
