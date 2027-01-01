# Lost World coils

Sources: manual PDF page 43, the coil region of W-1192-3c; page 38, the solenoid driver schematic W-1183-7c; page 42, the solenoid driver block of the back box wiring sheet W-1187-3; page 23, "XI. PARTS LIST #1119-E LOST WORLD", ASSEMBLY COILS.

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| +43 VDC, A2J1-6, wire 60, no playfield fuse | LT FLIPPER, two windings with an end-of-stroke contact across one | A3J1-8 | 40 |
| the same | RT FLIPPER, the same | A3J1-9 | 70 |
| 1AMP SLO BLO fuse, wire 30 | OUT HOLE | A3J1-5 | 63 |
| the same | LT SAUCER | A3J5-10 | 74 |
| the same | RT BUMPER | A3J5-11 | 78 |
| the same | LT BUMPER | A3J5-12 | 75 |
| the same | BOTTOM BUMPER | A3J5-9 | 71 |
| the same | LT SLING SHOT | A3J5-15 | 85 |
| the same | RT SAUCER | A3J5-13 | 80 |
| the same | RT SLING SHOT | A3J5-14 | 83 |
| the same | [no name] | A3J5-8 | 18 |

Every coil has a diode across it. The coil symbol on A3J5-8 has no name; the two other sheets print that pin N/U.

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | connector | printed | public (derived) |
| --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4, J1-3 | [no name] | 1 |
| 1 | Q1 | J2-9, J1-2 | N/U | 2 |
| 2 | Q5 | J2-10 | N/U | 3 |
| 3 | Q6 | J2-11 | N/U | 4 |
| 4 | Q7 | J2-12 | N/U | 5 |
| 5 | Q3 | J2-5, J3-4 | KNOCKER | 6 |
| 6 | Q4 | J1-5 | OUT HOLE | 7 |
| 7 | Q8 | J5-10 | LEFT SAUCER | 8 |
| 8 | Q13 | J5-12 | LEFT BUMPER | 9 |
| 9 | Q14 | J5-11 | RIGHT BUMPER | 10 |
| 10 | Q9 | J5-9 | BOTTOM BUMPER | 11 |
| 11 | Q10 | J5-15 | LEFT SLING SHOT | 12 |
| 12 | Q12 | J5-13 | RIGHT SAUCER | 13 |
| 13 | Q11 | J5-14 | RIGHT SLING SHOT | 14 |
| 14 | Q16 | J5-8, J2-6, J3-7 | N/U | 15 |
| 15 | [none] | [none] | OPEN | 16 |

Continuous outputs: Q15 K1, FLIPPER ENABLE RLY. (public 19); Q17 J5-7 N/U (public 17); Q18 J5-3, J2-15 and J3-9, all N/U (public 20); Q19 J2-8 COIN LO. (public 18). The sheet's first change reads "MOVED J3-8-4 TO J2-5": the knocker.

## Solenoid driver A3 output plugs, complete

| plug | pin | wire | printed |
| --- | --- | --- | --- |
| J1 | 1 | (none) | [blank] |
| J1 | 2 | (none) | [blank] |
| J1 | 3 | (none) | [blank] |
| J1 | 4 | (none) | [blank] |
| J1 | 5 | 63 | OUTHOLE |
| J1 | 6 | (none) | [blank] |
| J1 | 7 | (none) | [blank] |
| J1 | 8 | 40 | LT FLIPPER |
| J1 | 9 | 70 | RT FLIPPER |
| J2 | 1 | 10 | RT FLIPPER SW |
| J2 | 2 | 20 | LT FLIPPER SW |
| J2 | 3 | (none) | KEY |
| J2 | 4 | (none) | N/U |
| J2 | 5 | 85 | KNOCKER |
| J2 | 6 | (none) | NOTE 1 |
| J2 | 7 | 31 | TEST SW. RET. |
| J2 | 8 | 36 | COIN LOCKOUT |
| J2 | 9 | 58 | N/U |
| J2 | 10 | 57 | N/U |
| J2 | 11 | 56 | N/U |
| J2 | 12 | 54 | N/U |
| J2 | 13 | (none) | [blank] |
| J2 | 14 | (none) | [blank] |
| J2 | 15 | (none) | [blank] |
| J5 | 1 | (none) | [blank] |
| J5 | 2 | (none) | [blank] |
| J5 | 3 | (none) | [blank] |
| J5 | 4 | (none) | [blank] |
| J5 | 5 | (none) | [blank] |
| J5 | 6 | (none) | [blank] |
| J5 | 7 | 81 | N/U |
| J5 | 8 | 18 | N/U |
| J5 | 9 | 71 | BOTTOM BUMPER |
| J5 | 10 | 74 | LT SAUCER |
| J5 | 11 | 78 | RT BUMPER |
| J5 | 12 | 75 | LT BUMPER |
| J5 | 13 | 80 | RT SAUCER |
| J5 | 14 | 83 | RT SLING SHOT |
| J5 | 15 | 85 | LT SLING SHOT |

Note 1 on the sheet: THESE PINS ARE RESERVED FOR FUTURE USE.

## ASSEMBLY COILS

| printed | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper Left & Right (2) | AQ-25-500/34-4500 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Saucer (2) | AO-27-1300 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |

The same page lists "Bulbs, #44" as E-125-22. MODULES: Lamp Driver A5 AS-2518-23; Display Driver A1 (5 Used) AS-2518-21; Solenoid Driver/Voltage Regulator A3 AS-2518-22; MPU A4 AS-2962; Transformer & Rectifier A2 AS-2877-1; Rectifier Board (Part of A2) AS-2511-18; Sound AS-2888-1. PDF page 33 draws the sound module, AS-2518-32.
