# The Lost World: Jurassic Park — Opto Boards of the Trough and the Snagger

Transcribed from `Sega_Jurassic_Park_The_Lost_World_manual.pdf` (Sega *The Lost World: Jurassic Park* game manual, 146 scanned pages), PDF page 107 (printed page 92), "Trough Up-Kicker OPTO Theory of Operation & Schematic", and PDF page 109 (printed page 94), "Snagger Drive Motor OPTO PCB
Theory of Operation & Schematic".

## Trough up-kicker opto, boards 520-5124-00 and 520-5125-00

- `When the light is interrupted (BLOCKED) R1 bleeds the gate voltage off of Q1 allowing it to conduct, switching Q2 on, which acts as a CLOSED SWITCH.`
- `OPEN OPTO (Light Falling on LED) = SWITCH OPEN.` `CLOSED OPTO (Light Blocked) = SWITCH CLOSED.`

## Snagger drive motor opto board 520-5162-00 (`JP TRUCK OPTO`)

| CN1 pin | Wire | Signal |
| --- | --- | --- |
| 1 | RED | (+5v DC) from I/O Board J16-P8 |
| 2 | BLK | (Ground) |
| 3 | GRN/BLK | (Switch Drive from CPU/Snd. Board CN5-P6), emitters of Q1 and Q2 |
| 4 | WHT/ORG | (Switch Return to CPU/Sound Board CN7-P7), over D2 to Q2 of OP2 |
| 5 |  | KEY |
| 6 | WHT/YEL | (Switch Return to CPU/Sound Board CN7-P6), over D1 to Q1 of OP1 |

- The text: `an ordinary Photo-Interrupter designed to signal Switch #35 "HOME" (OP1) and Switch #36 "DOWN" (OP2) Positions back to the CPU Board`. The schematic says the reverse: OP2 pulls WHT/ORG, the return of row 3 and so switch 35, and OP1 pulls WHT/YEL, row 4 and so switch 36. PDF page 2 names them as the schematic does, `HOME Switch #35 (OP2)` and `DOWN OPTO Switch #36 (OP1)`.
- `If the Metal Flag Bracket (riveted on the CAM) of the Motor Shaft breaks the beam in the OPTO slot, the NPN Phototransistors stay off … Q1 and Q2 conduct through D1 & D2`. With light in the slot Q1 and Q2 stay off.
- `Note: There are also 2 mechanical Micro Switches on the Motor being used to prevent the motor from "over-traveling" in either direction (cuts off the power) and used as "fail-safe" switches in the unlikely event that the OPTO PCB fails`.
