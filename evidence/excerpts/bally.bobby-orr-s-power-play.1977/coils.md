# Power Play coils

Sources: schematics PDF page 8, the coil region of W-1192c; page 7, the solenoid driver block of the plug sheet W-1187c; page 3, the solenoid driver schematic W-1183-4c; manual PDF page 25, the parts list "#1120-E POWER PLAY".

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| + 43 VDC, A2J1-6, wire 60 | L. FLIPPER, two windings with an N.C. end-of-stroke contact across one | A3J1-8 | 40 |
| the same | L. CENT. FLIPPER, the same | an N.O. contact at the left flipper, wire 80 in a box, to the return of L. FLIPPER | 80 |
| the same | R. FLIPPER, the same | A3J1-9 | 70 |
| the same | R. CENT. FLIPPER, the same | an N.O. contact at the right flipper, wire 60 in a box, to the return of R. FLIPPER | 60 |
| 1 A S.B. fuse F1, wire 30 | OUTHOLE KICK. | A3J1-5 | 63 |
| the same | TOP HOLE SAUCER | A3J5-10 | 74 |
| the same | R. BUMPER | A3J5-11 | 78 |
| the same | L. BUMPER | A3J5-12 | 75 |
| the same | BOTTOM BUMPER | A3J5-9 | 71 |
| the same | L. SLINGSHOT | A3J5-15 | 85 |
| the same | L. TARGET RESET | A3J5-13 | 80 |
| the same | R. SLINGSHOT | A3J5-14 | 83 |
| the same | R. TARGET RESET | A3J5-8 | 18 |
| the same | DOWN POST | A3J1-3 | 50 |
| the same | UP POST | A3J5-7 | 81 |

Every coil has a diode across it.

## Solenoid driver A3 output plugs, complete (W-1187c)

### J1

| pin | wire | name |
| --- | --- | --- |
| 1 | (none) | N/U |
| 2 | (none) | NOTE 1 |
| 3 | (none) | DOWN POST |
| 4 | (none) | N/U |
| 5 | 63 | OUTHOLE |
| 6 | (none) | N/U |
| 7 | (none) | KEY |
| 8 | 40 | L. FLIPPER |
| 9 | 70 | R. FLIPPER |

### J2

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | RT. FLIP. SW. |
| 2 | 20 | LT. FLIP. SW. |
| 3 | (none) | KEY |
| 4 | (none) | N/U |
| 5 | (none) | NOTE 1 |
| 6 | (none) | NOTE 1 |
| 7 | 31 | TST. SW. RET. |
| 8 | 36 | COIN LK.OUT |
| 9 | 58 | CHIME 10 |
| 10 | 57 | CHIME 100 |
| 11 | 56 | CHIME 1000 |
| 12 | 54 | EXTRA CHIME |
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
| 7 | 81 | UP POST |
| 8 | 18 | RT. DROP TARGET RESET |
| 9 | 71 | BOTTOM BUMPER |
| 10 | 74 | SAUCER |
| 11 | 78 | R. BUMPER |
| 12 | 75 | L. BUMPER |
| 13 | 80 | L.DROP TARGET RESET |
| 14 | 83 | RT. SLING SHOT |
| 15 | 85 | LT. SLING SHOT |

J1-3 DOWN POST has no wire number here; the playfield sheet gives 50. Note 1 on the sheet: THESE PINS ARE RESERVED FOR FUTURE USE.

The knocker is drawn beside the insert on the same sheet: A2J3-13 (wire 53, 43 V.D.C.) through L1, CR1 across it, to A3J3-4 (wire 83).

## Driver transistors (W-1183-4c)

| public (derived) | printed output | transistor | plug |
| --- | --- | --- | --- |
| 7 | OUTHOLE KICKER | Q4 | A3J1-5 |
| 6 | KNOCKER | Q3 | A3J3-4 |
| 8 | TOPHOLE SAUCER | Q8 | A3J5-10 |
| 1 | POST DOWN | Q2 | A3J1-3 |
| 2 | CHIME 10 | Q1 | A3J2-9 |
| 3 | CHIME 100 | Q5 | A3J2-10 |
| 4 | CHIME 1000 | Q6 | A3J2-11 |
| 5 | CHIME, EXTRA | Q7 | A3J2-12 |
| 9 | LEFT THUMPER BUMPER | Q13 | A3J5-12 |
| 10 | RIGHT THUMPER BUMPER | Q14 | A3J5-11 |
| 11 | BOTTOM THUMPER BUMPER | Q9 | A3J5-9 |
| 13 | LEFT DROP TARGET | Q12 | A3J5-13 |
| 15 | RIGHT DROP TARGET | Q16 | A3J5-8 |
| 12 | LEFT SLINGSHOT | Q10 | A3J5-15 |
| 14 | RIGHT SLINGSHOT | Q11 | A3J5-14 |
| 17 | POST UP | Q17 | A3J5-7 |
| 18 | COIN LOCKOUT DOOR | Q19 | A3J2-8 |
| 19 | K1 RELAY (FLIPPER ENABLE) | Q15 | relay K1 on the board, 43 VDC |

Q18 (CONT. 3) goes to J5-3, J2-15 and J3-9, all printed N/U. The sheet names J5-7 UP POST and leaves the N/U of the base drawing beside it.

## ASSEMBLY COILS (manual PDF page 25)

| printed | part number |
| --- | --- |
| Chimes (4) | CN-31-2000 |
| Coin Lockout | FO-36-7000 |
| Flipper Left & Right (4) | AQ-25-500/34-5050 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Saucer | AO-27-1300 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |
| Play-More Post (UP) | GA-31-2000 |
| Play-More Post (DOWN) | AN-26-1200 |
| Drop Target (Reset) (2) | NO-26-1900 |

The same page lists "Bulbs, #44" as E-125-22 and the transformer as E-122-125. MODULES: Lamp Driver A5 AS-2518-14; Display Driver A1 (5 Used) AS-2518-15; Solenoid Driver/Voltage Regulator A3 AS-2518-16; MPU A4 AS-2887-5; Transformer & Rectifier A2 AS-2877-1; Rectifier Board (Part of A2) AS-2518-18. No sound module is listed.
