# Star Trek coils

Sources: schematics PDF page 9, the coil region of W-1192-9c; page 8, the solenoid driver block of the plug sheet W-1187-9c; page 7, the solenoid driver schematic W-1183-13c; manual PDF page 22, the parts list "#1148-E STAR TREK".

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| + 43 VDC, A2J1-6, wire 60 | L. FLIPPER, two windings with an N.C. end-of-stroke contact across one | A3J1-8 | 40 |
| the same | R. FLIPPER, the same | A3J1-9 | 70 |
| wire 30 behind a 1 A S.B. fuse | OUTHOLE KICK. | A3J1-5 | 95 |
| the same | TOP SAUCER | A3J5-10 | 74 |
| the same | R. BUMPER | A3J5-11 | 78 |
| the same | L. BUMPER | A3J5-12 | 75 |
| the same | BOTTOM BUMPER | A3J5-9 | 71 |
| the same | L. SLINGSHOT | A3J5-15 | 85 |
| the same | R. SLINGSHOT | A3J5-13 | 80 |
| the same | DROP TARGET RESET | A3J5-14 | 83 |
| the same | [a coil symbol without a name, beside DROP TARGET RESET] | A3J5-8 | 18 |

Every coil has a diode across it. The unnamed symbol has no counterpart: the plug sheet prints A3J5-8 N/U, the driver schematic gives the pin no name, the self-test table has eleven entries without it, and the parts list below has no coil left for it.

## Solenoid driver A3 output plugs, complete (W-1187-9c)

### J1

| pin | wire | name |
| --- | --- | --- |
| 1 | (none) | N/U |
| 2 | (none) | NOTE 1 |
| 3 | (none) | N/U |
| 4 | (none) | N/U |
| 5 | 95 | OUTHOLE |
| 6 | (none) | N/U |
| 7 | (none) | KEY |
| 8 | 40 | L. FLIP. COIL |
| 9 | 70 | R. FLIP. COIL |

### J2

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | R. FLIP. SW. |
| 2 | 20 | L. FLIP. SW. |
| 3 | (none) | KEY |
| 4 | (none) | N/U |
| 5 | 85 | KNOCKER |
| 6 | (none) | NOTE 1 |
| 7 | 31 | TEST SW. RET. |
| 8 | 36 | COIN LOCKOUT |
| 9 | 58 | N/U |
| 10 | 57 | N/U |
| 11 | 56 | N/U |
| 12 | 54 | N/U |
| 13 | (none) | [blank] |
| 14 | (none) | [blank] |
| 15 | (none) | [blank] |

### J5

| pin | wire | name |
| --- | --- | --- |
| 1 | (none) | N/U |
| 2 | (none) | N/U |
| 3 | (none) | NOTE 1 |
| 4 | (none) | N/U |
| 5 | (none) | N/U |
| 6 | (none) | KEY |
| 7 | 81 | N/U |
| 8 | 18 | N/U |
| 9 | 71 | BOTTOM THUMPER BUMPER |
| 10 | 74 | TOP SAUCER |
| 11 | 78 | RIGHT THUMPER BUMPER |
| 12 | 75 | LEFT THUMPER BUMPER |
| 13 | 80 | RIGHT SLINGSHOT |
| 14 | 83 | DROP TARGET RESET |
| 15 | 85 | LEFT SLINGSHOT |

NOTE 1 stands at the pins reserved for future use.

## Driver transistors (W-1183-13c)

| public (derived) | printed output | transistor | plug |
| --- | --- | --- | --- |
| 7 | OUTHOLE KICKER | Q4 | A3J1-5 |
| 6 | KNOCKER | Q3 | A3J2-5 |
| 8 | SAUCER | Q8 | A3J5-10 |
| 9 | LEFT THUMPER BUMPER | Q13 | A3J5-12 |
| 10 | RIGHT THUMPER BUMPER | Q14 | A3J5-11 |
| 11 | BOTTOM THUMPER BUMPER | Q9 | A3J5-9 |
| 14 | DROP TARGET RESET | Q11 | A3J5-14 |
| 12 | LEFT SLINGSHOT | Q10 | A3J5-15 |
| 13 | RIGHT SLINGSHOT | Q12 | A3J5-13 |
| 18 | COIN LOCKOUT DOOR | Q19 | A3J2-8 |
| 19 | K1 RELAY (FLIPPER ENABLE) | Q15 | relay K1 on the board, 43 VDC |

Q17 (CONT. 2) goes to J5-7 and Q18 (CONT. 3) to J5-3, J2-15 and J3-9; all four pins are printed N/U. Q16, the output of decoder line 14, goes to J5-8, which carries no name.

## ASSEMBLY COILS (manual PDF page 22)

| printed | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper Left & Right (2) | AQ-25-500/34-4500 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Saucer | AO-27-1300 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |
| Drop Target (Reset) | NO-26-1900 |

The same page lists "Bulbs, #44" as E-125-22 the transformer as E-122-125 and "Fuse, 1 Amp, 3AG Slow Blow (Playfield Solenoid Protection)" as E-133-44. MODULES: Lamp Driver A5 AS-2518-23; Display Driver A1 (5 Used) AS-2518-21; Solenoid Driver/Voltage Regulator A3 AS-2518-22; MPU A4 AS-2962-6; Transformer & Rectifier A2 AS-2877-1; Rectifier Board (Part of A2) AS-2518-18; Sound AS-2888-1.
