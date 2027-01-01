# Space Invaders coils

Sources: the English manual with schematics on yellow pages, PDF page 44, the coil region of W-1192-19c; page 46, SOLENOID DRIVER VOLTAGE REGULATOR SCHEMATIC W-1183-23c; page 48, the solenoid driver block of the plug connector sheet W-1187-19c; page 25, parts list.

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| +43 VDC, A2J1-6, wire 60, no playfield fuse | LEFT FLIPPER, two windings with an N.C. contact across one | A3J1-8 | 40 |
| the same | UPPER LEFT FLIPPER, the same | through an N.O. contact at the left flipper to A3J1-8, lead marked 81 | 40 |
| the same | RIGHT FLIPPER, the same | A3J1-9 | 70 |
| the same | UPPER RIGHT FLIPPER, the same | through an N.O. contact at the right flipper to A3J1-9, lead marked 81 | 70 |
| 1A. S.B. fuse, wire 30 | OUTHOLE KICKER | A3J1-5 | 95 |
| the same | 3 DROP TARGET | A3J5-10 | 74 |
| the same | [no name] | A3J5-11 | 78 |
| the same | SINGLE DROP TARGET | A3J5-12 | 75 |
| the same | LEFT THUMPER BUMPER | A3J5-9 | 71 |
| the same | RIGHT THUMPER BUMPER | A3J5-15 | 85 |
| the same | BOTTOM THUMPER BUMPER | A3J5-13 | 80 |
| the same | LEFT SLINGSHOT | A3J5-14 | 83 |
| the same | RIGHT SLINGSHOT | A3J5-8 | 18 |

Every coil has a diode across it. The coil symbol on A3J5-11 has no name; the two other sheets print that pin N/U. The open contact in an upper flipper's return closes when the lower flipper of its side is up, so the upper one follows the lower one.

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | connector | printed | public (derived) |
| --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4, J1-3 | N/U | 1 |
| 1 | Q1 | J2-9, J1-2 | N/U | 2 |
| 2 | Q5 | J2-10 | N/U | 3 |
| 3 | Q6 | J2-11 | N/U | 4 |
| 4 | Q7 | J2-12 | N/U | 5 |
| 5 | Q3 | J2-5, J3-4 | KNOCKER | 6 |
| 6 | Q4 | J1-5 | OUTHOLE KICKER | 7 |
| 7 | Q8 | J5-10 | 3 DROP TARGET | 8 |
| 8 | Q13 | J5-12 | SINGLE DROP TARGET | 9 |
| 9 | Q14 | J5-11 | N/U | 10 |
| 10 | Q9 | J5-9 | LEFT THUMPER BUMPER | 11 |
| 11 | Q10 | J5-15 | RIGHT THUMPER BUMPER | 12 |
| 12 | Q12 | J5-13 | BOTTOM THUMPER BUMPER | 13 |
| 13 | Q11 | J5-14 | LEFT SLINGSHOT | 14 |
| 14 | Q16 | J5-8, J2-6, J3-7 | RIGHT SLINGSHOT; J2-6 N/U | 15 |
| 15 | [none] | [none] | OPEN | 16 |

J3-7 and J3-4 have no name. Continuous outputs: Q15 K1, FLIPPER ENABLE RLY. (public 19); Q17 J5-7 N/U (public 17); Q18 J5-3, J2-15 and J3-9, all N/U (public 20); Q19 J2-8 COIN LOCKOUT (public 18).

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
| J1 | 8 | 40 | L. FLIP COIL |
| J1 | 9 | 70 | R. FLIP COIL |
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
| J5 | 8 | 18 | RIGHT SLINGSHOT |
| J5 | 9 | 71 | LEFT THUMPER BUMPER |
| J5 | 10 | 74 | 3 DROP TARGET |
| J5 | 11 | 78 | N/U |
| J5 | 12 | 75 | SINGLE DROP TARGET |
| J5 | 13 | 80 | BOTTOM THUMPER BUMPER |
| J5 | 14 | 83 | LEFT SLINGSHOT |
| J5 | 15 | 85 | RIGHT THUMPER BUMPER |

Note 1 on the sheet: THESE PINS ARE RESERVED FOR FUTURE USE.

## Coils in the parts list

| printed | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper (4) | AQ-25-500/34-4500 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |
| Drop Target Reset | NO-26-1900 |
| Single Drop Target | AR-26-1200 |

The same page lists bulbs #44 as E-125-22, transformer E-122-131, playfield fuse 1 A slow blow E-133-44. MODULES: Lamp Driver A5 AS-2518-23; Auxiliary Lamp Driver A9 AS-2518-52; Display Driver A1 (5) AS-2518-21; Solenoid Driver/Voltage Regulator A3 AS-2518-22; MPU A4 AS-2962-17; Transformer & Rectifier A2 AS-2877-3; Rectifier Board AS-2518-49; Sound AS-3022-6.
