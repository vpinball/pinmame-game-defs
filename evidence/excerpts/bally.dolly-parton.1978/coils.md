# Dolly Parton coils

Sources: manual PDF page 42, the coil region of W-1192-15c; page 43, the solenoid driver schematic W-1183-19c; page 45, the solenoid driver block of the plug-connector sheet W-1187-15c; page 25, the parts list "#1162-E DOLLY PARTON", ASSEMBLY COILS.

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| +43 VDC, A2J1-6, wire 60, no playfield fuse | LEFT FLIPPER, two windings with an end-of-stroke contact across one | A3J1-8 | 40 |
| the same | RIGHT FLIPPER, the same | A3J1-9 | 70 |
| 1 A S.B. fuse, wire 30 | OUT HOLE KICKER | A3J1-5 | 95 |
| the same | BOTTOM THUMPER BUMPER | A3J5-10 | 74 |
| the same | TOP THUMPER BUMPER | A3J5-11 | 78 |
| the same | LEFT THUMPER BUMPER | A3J5-12 | 75 |
| the same | LEFT SLINGSHOT | A3J5-9 | 71 |
| the same | RIGHT SLINGSHOT | A3J5-15 | 85 |
| the same | PARTON SAUCER | A3J5-13 | 80 |
| the same | [no name] | A3J5-14 | 83 |
| the same | DROP TARGET RESET | A3J5-8 | 18 |

Every coil has a diode across it. The coil symbol on A3J5-14 has no name; the two other sheets print that pin N/U.

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | connector | printed | public (derived) |
| --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4, J1-3 | N/U | 1 |
| 1 | Q1 | J2-9 | N/U | 2 |
| 2 | Q5 | J2-10 | N/U | 3 |
| 3 | Q6 | J2-11 | N/U | 4 |
| 4 | Q7 | J2-12 | N/U | 5 |
| 5 | Q3 | J2-5 | KNOCKER | 6 |
| 6 | Q4 | J1-5 | OUTHOLE KICKER | 7 |
| 7 | Q8 | J5-10 | BOTTOM THUMPER BUMPER | 8 |
| 8 | Q13 | J5-12 | LEFT THUMPER BUMPER | 9 |
| 9 | Q14 | J5-11 | TOP THUMPER BUMPER | 10 |
| 10 | Q9 | J5-9 | LEFT SLINGSHOT | 11 |
| 11 | Q10 | J5-15 | RIGHT SLINGSHOT | 12 |
| 12 | Q12 | J5-13 | PARTON SAUCER | 13 |
| 13 | Q11 | J5-14 | N/U | 14 |
| 14 | Q16 | J5-8 | DROP TARGET RESET | 15 |
| 15 | [none] | [none] | OPEN | 16 |

Continuous outputs: Q15 K1, FLIPPER ENABLE RLY (public 19); Q17 J5-7 N/U (public 17); Q18 J5-3, J2-15 and J3-9, all N/U (public 20); Q19 J2-8 COIN LOCKOUT (public 18).

## Solenoid driver A3 output plugs, complete

| plug | pin | wire | printed |
| --- | --- | --- | --- |
| J1 | 1 | (none) | N/U |
| J1 | 2 | (none) | N/U |
| J1 | 3 | (none) | N/U |
| J1 | 4 | (none) | N/U |
| J1 | 5 | 95 | OUTHOLE |
| J1 | 6 | (none) | N/U |
| J1 | 7 | (none) | KEY |
| J1 | 8 | 40 | L. FLIP. COIL |
| J1 | 9 | 70 | R. FLIP. COIL |
| J2 | 1 | 10 | R. FLIP. SW. |
| J2 | 2 | 20 | L. FLIP. SW. |
| J2 | 3 | (none) | KEY |
| J2 | 4 | (none) | N/U |
| J2 | 5 | 85 | KNOCKER |
| J2 | 6 | (none) | NOTE 1. |
| J2 | 7 | 31 | TEST SW. RET. |
| J2 | 8 | 36 | COIN LOCKOUT |
| J2 | 9 | 58 | N/U |
| J2 | 10 | 57 | N/U |
| J2 | 11 | 56 | N/U |
| J2 | 12 | 54 | N/U |
| J2 | 13 | (none) | [blank] |
| J2 | 14 | (none) | [blank] |
| J2 | 15 | (none) | [blank] |
| J5 | 1 | (none) | N/U |
| J5 | 2 | (none) | N/U |
| J5 | 3 | (none) | N/U |
| J5 | 4 | (none) | N/U |
| J5 | 5 | (none) | N/U |
| J5 | 6 | (none) | KEY |
| J5 | 7 | 81 | N/U |
| J5 | 8 | 18 | DROP TARGET RESET |
| J5 | 9 | 71 | LEFT SLINGSHOT |
| J5 | 10 | 74 | BOTTOM THUMPER BUMPER |
| J5 | 11 | 78 | TOP THUMPER BUMPER |
| J5 | 12 | 75 | LEFT THUMPER BUMPER |
| J5 | 13 | 80 | PARTON SAUCER |
| J5 | 14 | 83 | N/U |
| J5 | 15 | 85 | RIGHT SLINGSHOT |

Note 1 on the sheet: THESE PINS ARE RESERVED FOR FUTURE USE.

## ASSEMBLY COILS

| printed | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper (2) | AQ-25-500/34-4500 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |
| Drop Target Reset | NO-26-1900 |
| Saucer (1) | AO-27-1300 |

The same page lists "Bulbs, #44" as E-125-22 and the 1 A playfield solenoid fuse as E-133-44. MODULES: Lamp Driver A5 AS-2518-23; Display Driver A1 (5 used) AS-2518-21; Solenoid Driver/Voltage Regulator A3 AS-2518-22; MPU A4 AS-2962-12; Transformer & Rectifier A2 AS-2877-1; Rectifier Board AS-2518-18; Sound AS-2888-4.
