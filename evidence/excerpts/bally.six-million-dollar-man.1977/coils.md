# Six Million Dollar Man coils

Sources: manual PDF pages 51 and 52, the coil region of W-1192-6; pages 49 and 50, the solenoid driver block of the plug sheet W-1187-6c; pages 47 and 48, the solenoid driver schematic W-1183-10c; page 25, the parts list "#1138-E SIX MILLION DOLLAR MAN".

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| + 43 VDC, A2J1-6, wire 60 | LT FLIPPER, two windings with an N.C. end-of-stroke contact across one | A3J1-8 | 40 |
| the same | RT FLIPPER, the same | A3J1-9 | 70 |
| wire 30 behind a 1 A S.B. fuse | OUTHOLE | A3J1-5 | 95 |
| the same | DOWN POST | A3J1-3 | 67 |
| the same | TOP HOLE KICKER | A3J5-10 | 74 |
| the same | RT BUMPER | A3J5-11 | 78 |
| the same | LT BUMPER | A3J5-12 | 75 |
| the same | BOTTOM BUMPER | A3J5-9 | 71 |
| the same | LT SLING SHOT | A3J5-15 | 85 |
| the same | UP POST | A3J5-13 | 80 |
| the same | RT SLING SHOT | A3J5-14 | 83 |
| the same | DROP TARGET RESET | A3J5-8 | 18 |
| the same | GATE | A3J5-7 | 81 |

Every coil has a diode across it.

## Solenoid driver A3 output plugs, complete (W-1187-6c)

### J1

| pin | wire | name |
| --- | --- | --- |
| 1 | (none) | N/U |
| 2 | (none) | NOTE 1 |
| 3 | 67 | DOWN POST |
| 4 | (none) | N/U |
| 5 | 95 | OUTHOLE |
| 6 | (none) | N/U |
| 7 | (none) | KEY |
| 8 | 40 | LT. FLIPPER |
| 9 | 70 | RT. FLIPPER |

### J2

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | RT. FLIPPER SW. |
| 2 | 20 | LT. FLIPPER SW |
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
| 7 | 81 | GATE |
| 8 | 18 | DROP TARGET RESET |
| 9 | 71 | BOTTOM BUMPER |
| 10 | 74 | TOP HOLE KICKER |
| 11 | 78 | RIGHT BUMPER |
| 12 | 75 | LEFT BUMPER |
| 13 | 80 | UP POST |
| 14 | 83 | RT. SLINGSHOT |
| 15 | 85 | LT. SLINGSHOT |

NOTE 1 stands at the pins reserved for future use.

## Driver transistors (W-1183-10c)

| public (derived) | printed output | transistor | plug |
| --- | --- | --- | --- |
| 13 | POST UP | Q12 | A3J5-13 |
| 7 | OUTHOLE KICKER | Q4 | A3J1-5 |
| 6 | KNOCKER | Q3 | A3J2-5 |
| 8 | SAUCER | Q8 | A3J5-10 |
| 9 | LEFT THUMPER BUMPER | Q13 | A3J5-12 |
| 10 | RIGHT THUMPER BUMPER | Q14 | A3J5-11 |
| 11 | BOTTOM THUMPER BUMPER | Q9 | A3J5-9 |
| 12 | LEFT SLINGSHOT | Q10 | A3J5-15 |
| 14 | RIGHT SLINGSHOT | Q11 | A3J5-14 |
| 15 | DROP TARGET RESET | Q16 | A3J5-8 |
| 1 | POST DOWN | Q2 | A3J1-3 |
| 17 | GATE | Q17 | A3J5-7 |
| 18 | COIN LOCKOUT DOOR | Q19 | A3J2-8 |
| 19 | K1 RELAY (FLIPPER ENABLE) | Q15 | relay K1 on the board, 43 VDC |

Q18 (CONT. 3) goes to three plug pins; all of them are printed N/U or NOTE 1.

## ASSEMBLY COILS (PDF page 25)

| printed | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper Left & Right (2) | AQ-25-500/34-4500 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Saucer | AO-27-1300 |
| Thumper-Bumper (3) | AN-26-1200 |
| Sling-Shot (2) | AN-26-1200 |
| Gate | GA-34-4000 |
| Drop Target Reset | NO-24-1400 |
| Down Post | AN-26-1200 |
| Up Post | GA-31-2000 |

The same page lists "Bulbs, #44" as E-125-22 and the transformer as E-122-125. MODULES: Lamp Driver A5 AS-2518-23; Display Driver A1 (7 Used) AS-2518-21; Solenoid Driver/Voltage Regulator A3 AS-2518-22; MPU A4 AS-2962-2; Transformer & Rectifier A2 AS-2877-1; Rectifier Board (Part of A2) AS-2518-18; Sound AS-2888-1.
