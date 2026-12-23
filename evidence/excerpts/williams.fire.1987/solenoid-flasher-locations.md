# Fire! — Solenoids/Flashers List, Playfield Circuit Boards, and Control Diagram

Source: `Williams_1987_Fire_Instruction_Manual.pdf` (75 pages, SHA-256
`ca74750161c39853dfcb77d477376b08ceea094fa6c322dd372fd49d589c5c60`), PDF pages 59 (`FIRE! 54`), 61
(`FIRE! 56`), and 64 (`FIRE! 59`). Read visually from the 300 dpi/214 dpi grayscale renders.

## Solenoids/Flashers list (PDF page 59, printed `FIRE! 54`)

| Item | Part No. | Description |
| --- | --- | --- |
| 01A | AE-23-800-01 | Outhole Kicker |
| 01C | #89 Flashlamps | L. RESCUE & 3-Bank Flashers |
| 02A | AE-23-800-03 | Ball Shooter Lane Feeder |
| 02C | #89 Flashlamps | R. RESCUE & 3-Bank Flashers |
| 03A | AE-24-900-02 | Left Ramp Raise |
| 03C | #89 Flashlamps | Center Ramp Flashers |
| 04A | SM-26-600-DC | Left Ramp Lower |
| 04C | #89 Flashlamps | Window & FIRE Flashers |
| 05A | AE-23-800-06 | Fireplug |
| 05C | SM-26-600-DC | Right Ramp Lower |
| 06A | AE-23-800-02 | Right Lockup |
| 06C | #89 Flashlamps | Lwr L 3-Bank & L B'box Flashers |
| 07A | AE-24-900-02 | Right Ramp Raise |
| 07C | #89 Flashlamps | Lwr R 3-Bank & R B'box Flashers |
| 08A | AE-23-800-03 | Knocker (or Ticket Dispenser) |
| 08C | AE-23-800-02 | Bell Striker |
| 09 | 5580-12145-00 | Cntr Ramp Motor Relay* |
| 10 | 5580-12145-00 | Gen. Illumin. Relay, P'field*** |
| 11 | 5580-09555-01 | Gen. Illumin. Relay, B'box** |
| 12 | 5580-12145-00 | Solenoid A/C Select Relay*** |
| 13 | 5580-12145-00 | Flames/Motor Relay (P'fld)* |
| 14 | #89 Flashlamps | Flames Flashers, B'box |
| 15 | AE-23-800-03 | Left Kickbig |
| 16 | 5580-12145-00 | Window Lights Relay*** |
| 17 | (blank) | Spare (Not Used) |
| 18 | (blank) | Spare (Not Used) |
| 19 | AE-24-900-02 | Upper Left Kicker |
| 20 | AE-24-900-02 | Upper Right Kicker |
| 21 | AE-23-800-03 | Lower Left Kicker |
| 22 | AE-23-800-03 | Lower Right Kicker |
| - | FL 11630-50VDC | Left and Right Flipper |

Notes printed under the list:
- `* - via relay, 5580-12145-00, on C-11677-3 Relay Bd.`
- `** - In backbox on Power Supply, D-8345`
- `*** - On Relay Board, C-11677-2`

## Playfield Circuit Boards Locations (PDF page 61, printed `FIRE! 56`)

Under-playfield board layout shows:
- `C-11677-2` Relay Board (Sol. 10, 12, 16) — three relays mounted under the playfield
- `C-11677-3` Relay Board (Sol. 09, 13) — two relays mounted under the playfield
- `C-11702` Solenoid A/C Diode Board (upper right underside)
- `C-11718` Bonus Lamp P.C. Board, `C-11740` Mult. Lamp Board
- `B-11492` Flames Tube Motor Assembly (`14-7944` Motor), `14-7944` Ladder Ramp Motor
- Flasher Lamp Resistor Boards `B-11263`, `B-11263-1`, `B-11263-2` labelled `01C`, `02C`, `03C`, `04C`,
  `06C`, `07C` (`01C-04C` use 5 ohm 10W / 330 ohm 7W for 2-4 #89 bulbs in parallel; `06C`/`07C` feed the
  playfield single-bulb + backbox pair).

## Solenoids and Special Switches Control Diagram (PDF page 64, printed `FIRE! 59`)

Controlled solenoids strip (top):
- `SOL 9` `BRN/BLK` `8J3-09`: `RELAY BOARD CENTER RAMP MOTOR (Q17)`
- `SOL 10` `BRN/RED` `8J3-10`: `RELAY BOARD GEN ILLUMIN P'FLD (Q09)`
- `SOL 11` `BRN/ORN` `6P3-5`: `RELAY BOARD GEN ILLUMIN B'BOX (Q16)`
- `SOL 12` `BRN/YEL` `8J3-12`: `RELAY BOARD A/C SELECT (Q08)` (switches `8J3-35 BRN "A SIDE B+"` and `8J3-36 ORN "C SIDE B+"`)
- `SOL 13` `BRN/GRN` `8J3-13`: `RELAY BOARD TUBE LITE P'FLD (Q15)`
- `SOL 14` `BRN/BLU` `6P3-6`: `FLASH LAMP 4 LAMPS CENTER B'BOX (Q07)` (note: Solenoid Table prints `8P3-14`, schematic prints `6P3-6`; both place it in the backbox and schematic establishes 4 lamps)
- `SOL 15` `BRN/VIO` `8J3-15`: `SOLENOID LEFT KICKBIG (Q14)`
- `SOL 16` `BRN/GRY` `8J3-16`: `RELAY BOARD WINDOW LIGHTS (Q06)`

Special solenoids and special switches (bottom):
- `SOLENOID 17 (Q75)` `BLU/BRN` `8J3-17` / `SPEC SWITCH 17` `ORN/BRN` `1J8-18` `U45,P12`: `NOT USED (SPARE)`
- `SOLENOID 18 (Q71)` `BLU/RED` `8J3-18` / `SPEC SWITCH 18` `ORN/RED` `1J8-19` `U45,P5`: `NOT USED (SPARE)`
- `SOLENOID 19 (Q73)` `BLU/ORN` `8J3-19` / `SPEC SWITCH 19` `ORN/BLK` `1J8-20` `U45,P2`: `UPPER LEFT KICKER`
- `SOLENOID 20 (Q69)` `BLU/YEL` `8J3-20` / `SPEC SWITCH 20` `ORN/YEL` `1J8-21` `U45,P9`: `UPPER RIGHT KICKER`
- `SOLENOID 21 (Q77)` `BLU/GRN` `8J3-21` / `SPEC SWITCH 21` `ORN/GRN` `1J8-22` `U50,P2`: `LOWER LEFT KICKER`
- `SOLENOID 22 (Q79)` `BLU/BLK` `8J3-22` / `SPEC SWITCH 22` `ORN/BLU` `1J8-23` `U50,P5`: `LOWER RIGHT KICKER`

Uncertain cells: none.
