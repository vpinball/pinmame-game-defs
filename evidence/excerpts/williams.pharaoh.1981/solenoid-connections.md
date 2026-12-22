# Pharaoh — Solenoid Connections and Wiring

## Table 4. Solenoid Connections (`16P-504-103`, PDF pages 8-9)

| Sol. No. | Function | Wire Color | Connections | Driver Trans. | Solenoid Part No. |
| --- | --- | --- | --- | --- | --- |
| 01 | Ball Release | GRY-BRN | 2P11-4, 8P3-1, 8P6-11 | Q15 | SA-23-850-DC |
| 02 | Ball Ramp Thrower | GRY-RED | 2P11-5, 8P3-2, 8P6-12 | Q17 | SG-23-850-DC |
| 03 | Backbox Gen. Illum. Relay | GRY-ORN | 2P11-7, 9P2-2 | Q19 | 5580-09613-00 |
| 04 | Upper Playfield Gen. Illum. | GRY-YEL | 2P11-8, 8P3-4 | Q21 | 5580-09613-00 |
| 05 | Lower Playfield Gen. Illum. | GRY-GRN | 2P11-9, 8P3-5, 8P6-13 | Q23 | 5580-09613-00 |
| 06 | Slaves Tomb Ball Shooter | GRY-BLU | 2P11-3, 8P3-6 | Q25 | SG-23-750-DC |
| 07 | Hidden Tomb Ball Shooter Relay | GRY-VIO | 2P11-2, 8P3-7, 8P6-14 | Q27 | 5580-0961 3-00 |
| 08 | Not Used | GRY-BLK | 2P11-1, 8P3-8 | Q29 | -- |
| 09 | Upper Left Drop Targets Reset | BRN-BLK | 2P9-9, 8P3-9 | Q31 | SA3-23-850-DC |
| 10 | Upper Center Drop Targets Reset | BRN-RED | 2P9-7, 8P3-10 | Q33 | SA3-23-850-DC |
| 11 | Lower Center Drop Targets Reset | BRN-ORN | 2P9-1, 8P3-11, 8P6-15 | Q35 | SA3-23-850-DC |
| 12 | Lower Right Drop Targets Reset | BRN-YEL | 2P9-2, 8P3-12, 8P6-16 | Q37 | SA3-23-850-DC |
| 13 | Upper Eject Hole | BRN-GRN | 2P9-3, 8P3-13 | Q39 | SG-23-850-DC |
| 14 | Lower Eject Hole | BRN-BLU | 2P9-4, 8P3-14, 8P6-17 | Q41 | SG-23-850-DC |
| 15 | Bell | BRN-VIO | 2P9-5, 7P1-17 | Q43 | SM-29-1000-DC |
| 16 | Coin Lockout | BRN-GRY | 2P9-6, 7P1-18, 7P2-4 | Q45 | SM-35-4000-DC |
| 17* | Upper Kicker | BLU-BRN | 2P12-7, 8P3-17 | Q2 | SG-23-850-DC |
| 18* | Left Kicker | BLU-RED | 2P12-4, 8P3-18, 8P6-7 | Q4 | SG-23-850-DC |
| 19* | Right Kicker | BLU-ORN | 2P12-3, 8P3-19, 8P6-8 | Q6 | SG-23-850-DC |
| 20 | Not Used | BLU-YEL | 2P12-6, 8P3-20 | Q8 | -- |
| 21* | Left Magnet | BLU-GRN | 2P12-8, 8P3-21, 8P6-9 | Q10 | 5580-09613-00 |
| 22* | Right Magnet Relay | BLU-BLK | 2P12-9, 8P3-22, 8P6-10 | Q12 | 5580-09613-00 |
| * | Lower Right Flipper | BLU-VIO | 7P1-8, 8P3-34, 8P6-3 | -- | SFL-19-400/30-750-DC |
| * | Upper Right Flipper | BLK-YEL | 7P1-31, 8P3-33 | -- | SFL-19-400/30-750-DC |
| * | Lower Left Flipper | BLU-GRY | 7P1-10, 8P3-32, 8P6-4 | -- | SFL-19-400/30-750-DC |
| * | Upper Left Flipper | BLK-BLU | 7P1-30, 8P3-31 | -- | SFL-19-400/30-750-DC |

Figure 2 Solenoid Chart prints `04 Upper Playfield Gen. Illum. Relay`, `05 Lower Playfield Gen. Illum. Relay`, and `21 Left Magnet Relay`.

### Table 4 Notes (verbatim)
1. Contacts of solenoid 7 switch ground to Hidden Tomb solenoid (Part No. SG-23-550-DC). Contacts of solenoids 21 - and 22 switch ground to magnets (Part No. 20-9297).
2. Special switch connections for solenoids 17 through 19 are as follows:
   - `17--ORN-BRN--2P13-5, 8P3-24`
   - `18--ORN-RED--2P13-3, 8P3-25, 8P6-5`
   - `19--ORN-BLK--2P13-2, 8P3-26, 8P6-6`
3. Flipper button connections are as follows:
   - `Right--ORN-VIO--2P12-1, 7P1-7`
   - `Left--ORN-GRY--2P12-2, 7P1-9`

## Playfield Solenoid Wiring Diagram (`16P-504-101`, PDF pages 39-40 / printed 25)
- `8P3-3` (SOL. 3) and `8P3-8` (SOL. 8) are `N/C` on `8J3`. On `2J12/2P12`, drivers `Q2` (SOL. 17), `Q4` (SOL. 18), `Q6` (SOL. 19), `Q10` (SOL. 21), and `Q12` (SOL. 22) are drawn; SOL. 20 (`Q8`) and slots 23-24 are not drawn. Special switch lines `8P3-27,28,29` (SOL 20-22 SPEC. SW.) are `N/C` on `8J3`.
- Coils/relays drawn: `8L1` BALL RELEASE, `8L2` BALL RAMP THROWER, `8L4` UPPER GENERAL ILLUM. RELAY (with `8R7 100 3W`, diode `8D132`), `8L5` LOWER GENERAL ILLUM. RELAY (with `8R8 100 3W`, diode `8D133`), `8L6` SLAVES TOMB BALL SHOOTER, `8L7` HIDDEN TOMB BALL SHOOTER RELAY (switching `8L30` HIDDEN TOMB BALL SHOOTER, diode `8D158`, via `8F3 8A`), `8L9` UPPER LEFT DROP TARGET 3-BANK RESET, `8L10` UPPER CENTER DROP TARGET 3-BANK RESET, `8L11` printed `LOWER LEFT DROP TARGET 3-BANK RESET` (Table 4 and Figure 2 say Lower Center), `8L12` printed `LOWER CENTER DROP TARGET 3-BANK RESET` (Table 4 and Figure 2 say Lower Right), `8L13` UPPER EJECT HOLE, `8L14` LOWER EJECT HOLE, `8L17` UPPER RIGHT KICKER, `8L18` LOWER LEFT KICKER, `8L19` LOWER RIGHT KICKER, `8L21` LEFT MAGNET RELAY (with `8R9 100 3W`, switching `8L28` LEFT MAGNET via `8F2 8A`), `8L22` RIGHT MAGNET RELAY (with `8R10 100 3W`, switching `8L29` RIGHT MAGNET via `8F1 8A`).
- Flippers: `8L24` BOTTOM LEFT FLIPPER, `8L25` BOTTOM RIGHT FLIPPER, `8L26` UPPER LEFT FLIPPER, `8L27` UPPER RIGHT FLIPPER (each dual-wound with EOS contact and diode `8D152`-`8D155`).
- Special switches: `8SW65` UPPER KICKER (`8C1 22`, `8R1 100`), `8SW66` LEFT KICKER (`8C2 22`, `8R2 100`), `8SW67` RIGHT KICKER (`8C3 22`, `8R3 100`). Note: `2P13` pins for SOL 17/18/19 SPEC. SW. are drawn as `2P13-2` (`ORN-BRN`, `8P3-26`), `2P13-5` (`ORN-RED`, `8P3-24`), `2P13-3` (`ORN-BLK`, `8P3-25`), differing from Table 4 Note 2.
- Driver board relay `Z1` switches ground to `2P12-1` (Right) and `2P12-2` (Left) flipper button returns.
