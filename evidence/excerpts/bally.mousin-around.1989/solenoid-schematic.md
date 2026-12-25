# Mousin' Around! - Controlled, Special & Switched Solenoids (schematic)

Source: `Bally_1989_Mousin_Around_Manual.pdf` (SHA-256
`6dcd83d1485a1b2e9909cc65b07d9ce23e1e7757e87cdf4a002984465b02d9f0`), PDF page 113 (footer `Controlled, Switched
& Special Solenoids 3-19`), read from the page rendered at 200 dpi. Every load block is transcribed; the drawn A/C select circuit is
described.

## `SWITCHED SOLENOIDS`

`"A" Side` 5J11-4 `BRN`, `"C" Side` 5J11-1 `ORN`, both `Aux Pwr Driver Board A/C Select Relay 25V Circuits`; 08A and the blocks below it on
the A side hang on 5J12-11, -12 `YEL-VIO` (`50V Circuits`).

| A load | Wire | Diodes | Wire | C load | Drive |
| --- | --- | --- | --- | --- | --- |
| Sol. 01A Outhole Kicker | Vio-Brn | D45 D46 | Blk-Brn | Sol. 01C Right Flipper Flasher | Gry-Brn 5J1-9 (Q33) |
| Sol. 02A Ball Shooter Lane Feeder | Vio-Red | D31 D32 | Blk-Red | Sol. 02C Left Flipper Flasher | Gry-Red 5J1-7 (Q25) |
| Sol. 05A Trap 1 Down | Vio-Grn | D37 D38 | Blk-Grn | Sol. 05C Top Right Flashers | Gry-Grn 5J1-4 (Q31) |
| Sol. 08A Trap 2 Down | Vio-Gry | D43 D44 | Blk-Gry | Sol. 08C Timer Flasher | Gry-Blk 5J1-1 (Q22) |
| Sol. 03A Trap 1 Up | Vio-Orn | D33 D34 | Blk-Orn | Sol. 03C Left Side Flasher | Gry-Orn 5J1-6 (Q32) |
| Sol. 04A Trap 2 Up | Vio-Yel | D35 D36 | Blk-Yel | Sol. 04C Back Panel Flasher | Gry-Yel 5J1-5 (Q24) |
| Sol. 06A Not Used | Vio-Blu | D39 D40 | Blk-Blu | Sol. 06C Right Ramp Flashers | Gry-Blu 5J1-3 (Q23) |
| Sol. 07A Knocker | Vio-Blk | D41 D42 | Blk-Vio | Sol. 07C Left Ramp Flashers | Gry-Vio 5J1-2 (Q30) |

## Controlled and special solenoids

| Supply | Load | Connections and wire |
| --- | --- | --- |
| `CONTROLLED SOLENOIDS (25V)` 5J11-9 RED | Sol. 9 INSERT BD: GNL ILLUM RELAY (Q17) | 5J2-9 Brn-Blk 2J4-3 |
| | Sol. 10 PLAYFIELD: GNL ILLUM RELAY (Q9) | 5J2-8 Brn-Red 2J4-5 |
| | Sol. 11 MOTOR RELAY (Q16) | 5J2-6 Brn-Orn 2J4-6 |
| | Sol. 12 A/C SELECT RELAY (AUX PWR DRVR) (Q8) | 5J2-5 Brn-Yel 1P12-5 |
| | Sol. 15 CENTER FLASHER (Q14) | 5J5-2 Brn-Vio 5J6-2 |
| | Sol. 16 MOUSE HOLE EXIT (Q6) | 5J2-1 Brn-Gry 5J6-1 |
| `SPECIAL SOLENOIDS (50V)` 5J12-6 VIO-YEL | Sol. 13 KICKBACK (Q15) | 5J2-4 Brn-Grn |
| | Sol. 14 BALL DIVERTER (Q7) | 5J2-3 Brn-Blu 5J6-3 |
| | Sol. 18 LEFT KICKER ("sling") (Q71) | 5J3-6 Blu-Red 5J7-6 |
| | Sol. 20 RIGHT KICKER ("sling") (Q69) | 5J3-4 Blu-Yel 5J7-5 |
| `SPECIAL SOLENOIDS (25V)` 5J11-11 RED-WHT | Sol. 17 LEFT JET BUMPER (Q75) | 5J3-7 Blu-Brn 5J7-7 |
| | Sol. 19 RIGHT JET BUMPER (Q73) | 5J3-3 Blu-Orn 5J7-3 |
| | Sol. 21 LOWER JET BUMPER (Q77) | 5J3-2 Blu-Grn 5J7-2 |
| | Sol. 22 TOP LANES GATE (Q79) | 5J3-1 Blu-Blk 5J7-1 |

The Solenoid Table (PDF page 84) prints 5J2-4 for both 13 and 14; this sheet gives 14 the pin 5J2-3. It prints 5J5-2 beside Sol. 15,
where the table prints 5J2-2.

`Typical A/C Select (Switched Solenoid) Circuit` draws pair 01: 01C's lamp is a `#89 Bulb`, `R Flipper Flasher`, between Blk-Brn (through
`R1= 4 ohm` on the Master Interconnect Bd D-12313-2009) and Orn (fuse `F2C 5A, S-B`, 5J11-1).
