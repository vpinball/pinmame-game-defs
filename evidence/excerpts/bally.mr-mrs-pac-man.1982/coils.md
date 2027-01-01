# Mr. & Mrs. Pac-Man coils

Sources: schematics PDF half-sheets 3 and 4, the coil region of the playfield sheet W-1192-37 revision c; 15 and 16, the solenoid driver schematic W-1183-41; 6, the solenoid driver block of the back box sheet W-1187-37 revision c; 11 and 12, the solenoid expander W-1251 revision b; manual PDF page 24 (printed 20), the parts list.

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| +43 VDC, A2J1-7, wire 60, no playfield fuse | LEFT FLIPPER | A3J1-8 | 40 |
| the same | RIGHT FLIPPER | A3J1-9 | 70 |
| the same | TOP RIGHT FLIPPER, through a normally open contact on the right flipper (wire 18) | A3J1-9 | 70 |
| 1 A S.B. fuse, wire 30 | OUTHOLE KICKER | A3J1-5 | 95 |
| the same | GATE | A3J5-7 | 90 |
| the same | TOP LEFT SAUCER KICK LEFT | A3J2-4 | 74 |
| the same | TOP LEFT SAUCER KICK RIGHT | A3J2-9 | 78 |
| the same | RIGHT SAUCER | A3J2-10 | 71 |
| expander relay at rest, wire 90 | LEFT THUMPER BUMPER | A3J5-12 | 80 |
| the same | CENTER THUMPER BUMPER | A3J5-11 | 78 |
| the same | LEFT SLINGSHOT | A3J5-9 | 71 |
| the same | RIGHT SLINGSHOT | A3J5-15 | 74 |
| the same | LEFT 4 DROP TARGET RESET | A3J5-13 | 67 |
| the same | RIGHT 4 DROP TARGET RESET | A3J5-14 | 83 |
| the same | TOP 3 DROP TARGET RESET | A3J5-8 | 18 |
| expander relay energized, wire 91 | LEFT DROP TARGET #1 | A3J5-10 | 85 |
| the same | LEFT DROP TARGET #2 | A3J5-12 | 80 |
| the same | LEFT DROP TARGET #3 | A3J5-11 | 78 |
| the same | LEFT DROP TARGET #4 | A3J5-9 | 71 |
| the same | RIGHT DROP TARGET #1 | A3J5-15 | 74 |
| the same | RIGHT DROP TARGET #2 | A3J5-13 | 67 |
| the same | RIGHT DROP TARGET #3 | A3J5-14 | 83 |
| the same | RIGHT DROP TARGET #4 | A3J5-8 | 18 |

So the outhole kicker, the gate and the three saucer coils are fed directly and do not depend on the relay. Every coil behind the relay has a second diode in series.

Coil diodes are 1N4004 (E-587-6). The flippers carry capacitors of .01 mfd, 500 V, marked "GERMANY ONLY" (note 5).

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | connector | printed | wire on the back box sheet | public (derived) |
| --- | --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4 | TOP LEFT SAUCER KICK LEFT | 74 | 1 |
| 1 | Q1 | J2-9 | TOP LEFT SAUCER KICK RIGHT | 78 | 2 |
| 2 | Q5 | J2-10 | RIGHT SAUCER | 71 | 3 |
| 3 | Q6 | J2-11 | N/U | [none] | 4 |
| 4 | Q7 | J2-12 | N/U | [none] | 5 |
| 5 | Q3 | J2-5 | KNOCKER | 85 | 6 |
| 6 | Q4 | J1-5 | OUTHOLE KICKER | 95 | 7 |
| 7 | Q8 | J5-10 | LEFT 4 DROP TARGET #1 (BOTTOM) | 85 | 8 |
| 8 | Q13 | J5-12 | LEFT THUMP. BUMP. OR LEFT 4 DROP TAR. #2 | 80 | 9 |
| 9 | Q14 | J5-11 | CENTER THUMP. BUMP. OR LEFT 4 DROP TAR. #3 | 78 | 10 |
| 10 | Q9 | J5-9 | LEFT SLINGSHOT OR LEFT 4 DROP TAR. #4 (TOP) | 71 | 11 |
| 11 | Q10 | J5-15 | RIGHT SLINGSHOT OR RIGHT DROP TAR. #1 (TOP) | 74 | 12 |
| 12 | Q12 | J5-13 | LEFT 4 DROP TARGET RESET OR RIGHT 4 DROP TARGET #2 | 67 | 13 |
| 13 | Q11 | J5-14 | RIGHT 4 DROP TARGET RESET OR RIGHT 4 DROP TARGET #3 | 83 | 14 |
| 14 | Q16 | J5-8 | TOP 3 DROP TARGET RESET OR RIGHT 4 DROP TARGET #4 (BOTTOM) | 18 | 15 |
| 15 | [none] | [none] | OPEN | [none] | 16 |

Continuous outputs: Q15 K1, the flipper enable relay (PB6, public 19); Q17 J5-7 GATE (PB4, public 17); Q18 J5-3, J2-15 and J3-9, all N/U (PB7, public 20); Q19 J2-8 COIN LOCKOUT (PB5, public 18). J1-2, J1-3, J2-6, J2-11, J2-12, J3-4 and J3-7 are N/U.

## Solenoid expander, AS-2518-66

The board (P2948-452) has an opto-coupler, a relay K1 and a #44 bulb, "SOLENOID EXPANDER LITE", as the load of the lamp driver.

| pin | wire on the playfield sheet | printed |
| --- | --- | --- |
| 1 | 20 | SWITCHED ILL. BUSS |
| 2 | 62 | SCR ANODE, LAMP DRIVER (A9J2-12) |
| 3 | 85 | GND A2J1-9 |
| 4 | N/U | tied to pin 9 |
| 5 | 91 | normally open contact |
| 6 | KEY | KEY |
| 7 | 90 | normally closed contact |
| 8 | N/U |  |
| 9 | 30 | 43 VDC |
| 10 | N/U |  |

## ASSEMBLY COILS (manual PDF page 24, whole table)

| coil | part number |
| --- | --- |
| Coin Lockout | FO-36-7000 |
| Flipper (3) | AQ-25-500/34-4500 |
| Top Left Saucer (Kick to Right) | AO-30-3000 |
| Top Left Saucer (Kick to Left) | AO-29-2100 |
| Right Saucer | AO-27-1300 |
| Knocker | AR-26-1200 |
| Outhole Kicker | AN-26-1200 |
| Sling-Shot (2) | AT-26-1200 |
| Drop Target Reset (3) | NB-26-1900 |
| Individual Drop Target (7) | CV-31-2000 |
| Individual Drop Target (1) | CJ-31-2000 |
| Thumper Bumper (2) | AT-26-1200 |
| Gate | GA-34-4000 |

The list does not say which of the eight individual target coils is the CJ-31-2000.

## Other parts on that page

| part | part number |
| --- | --- |
| Transformer (Domestic or Export) | E-122-161 |
| Bulbs, #555 | E-125-73 |
| Fuse, 1 Amp. 3 AG Slow Blow (Playfield Solenoid Protection) | E-133-44 |
| Lamp Driver A5 | AS-2518-23 |
| Display Driver A1 (2 used) | AS-2518-21 |
| Display Driver A1 (4 used) | AS-2518-58 |
| Solenoid Drive/Voltage Regulator A3 | AS-2518-22 |
| MPU A4 | AS-2962-35 |
| Transformer & Rectifier A2 | AS-2877-9 |
| Rectifier Board (Part of A2) | AS-2518-54 |
| Squawk & Talk | AS-3107-12 |
| Auxiliary Lamp Driver A9 | AS-2518-52 |
| Solenoid Expander | AS-2518-66 |
| Aux. Driver (G.I. Flasher) | AS-2518-68 |
| Pac Lite Matrix | AS-2518-98 |

## PANEL TOP PARTS (manual PDF page 13, printed 9, whole table)

| no. | part | part number |
| --- | --- | --- |
| 1 | Bottom Arch | P-5871-95 |
| 2 | Shooter Gauge | P-6359-57 |
| 3 | Read-Out Cover | M-1949-3 |
| 4 | Slingshot Assy. | ASE-2593-12 (2) |
| 5 | Ball Gate & Wire Assy. | ASE-2250-111 (2) |
| 6 | Ball Gate & Wire Assy. | ASE-2250-112 |
| 7 | Bumper Cap | A-4009-8 |
| 8 | Bumper Collar | C-1018-9 |
| 9 | Eject Hole Assy. | ASE-428-41 |
| 10 | Two-Way Eject Hole | ASE-3054 |
| 11 | Relay Gate Assy. | ASE-2308-26 |
| 12 | Clear Plastics & Bushings | A-2890-166 |
| 13 | Screened Plastics | M-1330-203 |
| 14 | Buffer Wire | M-121-53 |
| 15 | Guide Wire | M-121-56 |
| 16 | Guide Wire | M-121-126 |
| 17 | Molded Flipper | A-3994-5 (3) |
| 18 | Ball Gate & Wire Assy. | ASE-2250-90 |
| 19 | Flipper Assembly (R) | ASE-1587-130 |
| 20 | Flipper Assembly (L) | ASE-1587-131 |
| 21 | Flipper Assembly (R) | ASE-1587-135 |
| 22 | Ball Guide | A-3032-111 |
| 23 | Ball Guide | A-3032-113 |
| 24 | Ball Guide | A-3032-114 |
| 25 | Ball Guide | A-3032-115 |
| 26 | Ball Guide | A-3032-112 |
| 27 | Wire Actuator | ASE-2806-9 (2) |
| 28 | Wire Actuator | ASE-2806-10 (2) |
| 29 | D/T & Memory Assy. | ASE-3038-8 |
| 30 | D/T & Memory Assy. | ASE-3038-9 |
| 31 | Drop Target Assy. | ASE-2795-98 |
| 32 | Guide Wire | M-121-90 |
| 33 | Guide Wire | M-121-32 |

The drawing beside the table puts 5 on the gates at the left and right wire spinner openings in front of the two lanes, 9 on the right saucer, 10 on the top left saucer, 11 on the gate in the left outlane, 18 on the gate of the right crossover lane, 19 on the upper right flipper, 20 on the left and 21 on the right front flipper, 29 on the right and 30 on the left bank of four, and 31 on the top bank of three.
