# Vector coils

Sources: manual PDF page 44, the coil region of the playfield sheet W-1192-34 revision c; page 52, the solenoid driver schematic W-1183-38 revision c; page 46, the solenoid driver block of the back box sheet W-1187-34 revision c; page 51, the solenoid expander W-1251 revision b; page 25 (printed 20), the parts list.

## Coil region of the playfield sheet

| supply | printed coil | return pin | wire |
| --- | --- | --- | --- |
| +43 VDC, A2J1-7, wire 60, no playfield fuse | LEFT FLIPPER | A3J1-8 | 40 |
| the same | TOP LEFT FLIPPER, through a normally open contact on the left flipper (wire 85) | A3J1-8 | 40 |
| the same | RIGHT FLIPPER | A3J1-9 | 70 |
| the same | TOP RIGHT FLIPPER, through a normally open contact on the right flipper (wire 83) | A3J1-9 | 70 |
| 1 A S.B. fuse, wire 30 | RIGHT SLINGSHOT | A3J5-8 | 18 |
| the same | LEFT SLINGSHOT | A3J5-14 | 83 |
| the same | 3 LOWER DROP TARGET RESET | A3J2-9 | 78 |
| the same | 3 TOP DROP TARGET RESET | A3J2-11 | 91 |
| the same | LEFT BOTTOM SAUCER | A3J2-10 | 71 |
| the same | X-Y-Z DROP TARGET RESET | A3J2-4 | 74 |
| the same | THUMPER BUMPER | A3J5-13 | 67 |
| the same | RIGHT BOTTOM SAUCER, a second diode in series | A3J2-12 | 81 |
| expander relay at rest, wire 91 | OUTHOLE KICKER | A3J1-5 | 95 |
| the same | CAPTIVE BALL #1 KICK UP | A3J5-12 | 80 |
| the same | CAPTIVE BALL #2 | printed A3J5-10; A3J5-9 | 71 |
| the same | CAPTIVE BALL #1 KICK DOWN | A3J5-11 | 78 |
| the same | CAPTIVE BALL #3 | A3J5-15 | 74 |
| expander relay energized, wire 90 | 3 TOP DROP TARGET (LEFT) | A3J1-5 | 95 |
| the same | 3 TOP DROP TARGET (MIDDLE) | A3J5-10 | 85 |
| the same | 3 TOP DROP TARGET (RIGHT) | A3J5-12 | 80 |
| the same | 3 LOWER DROP TARGET (MIDDLE) | A3J5-9 | 71 |
| the same | 3 LOWER DROP TARGET (LEFT) | A3J5-11 | 78 |
| the same | 3 LOWER DROP TARGET (RIGHT) | A3J5-15 | 74 |

The sheet prints "A3J5-10" at CAPTIVE BALL #2, but its wire 71 belongs to J5-9 on pages 46 and 52, and J5-10 (wire 85) already drives the middle upper target. The ROM's solenoid test drives the same output for both coils of wire 71.

Note 4 of the sheet: coil diodes are 1N4004 (E-587-6).

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | connector | printed | wire on page 46 | public (derived) |
| --- | --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4 | X-Y-Z DROP TARGET RESET | 74 | 1 |
| 1 | Q1 | J2-9 | 3 LOWER DROP TAR. RESET | 78 | 2 |
| 2 | Q5 | J2-10 | LEFT BOTTOM SAUCER | 71 | 3 |
| 3 | Q6 | J2-11 | 3 TOP DROP TAR. RESET | 91 | 4 |
| 4 | Q7 | J2-12 | RIGHT BOTTOM SAUCER | 81 | 5 |
| 5 | Q3 | J2-5 | KNOCKER | 85 | 6 |
| 6 | Q4 | J1-5 | OUTHOLE OR 3 TOP D.T. (LEFT) | 95 | 7 |
| 7 | Q8 | J5-10 | 3 TOP DROP TARGET (MIDDLE) | 85 | 8 |
| 8 | Q13 | J5-12 | CAPTIVE BALL #1 KICK UP OR 3 TOP DROP TAR. (RIGHT) | 80 | 9 |
| 9 | Q14 | J5-11 | CAPTIVE BALL #1 KICK DOWN OR 3 LOWER DROP TARGET (LEFT) | 78 | 10 |
| 10 | Q9 | J5-9 | CAPTIVE BALL #2 OR 3 LOWER DROP TAR. (MIDDLE) | 71 | 11 |
| 11 | Q10 | J5-15 | CAPTIVE BALL #3 OR 3 LOWER DROP TARGET (RIGHT) | 74 | 12 |
| 12 | Q12 | J5-13 | THUMPER BUMPER | 67 | 13 |
| 13 | Q11 | J5-14 | LEFT SLINGSHOT | 83 | 14 |
| 14 | Q16 | J5-8 | RIGHT SLINGSHOT | 18 | 15 |
| 15 | [none] | [none] | OPEN |  | 16 |

Continuous outputs: Q15 K1, the flipper enable relay (PB6, public 19); Q17 J5-7 N/U (PB4, public 17); Q18 J5-3, J2-15 and J3-9, all N/U (PB7, public 20); Q19 J2-8 COIN LOCKOUT (PB5, public 18). J2-6, a second branch of the right slingshot output, and J1-2, J1-3, J3-4 and J3-7 are N/U.

## Solenoid driver A3 output plugs, complete (page 46)

| plug | pin | wire | printed |
| --- | --- | --- | --- |
| J1 | 1 | (none) | N/U |
| J1 | 2 | (none) | [blank] |
| J1 | 3 | (none) | [blank] |
| J1 | 4 | (none) | N/U |
| J1 | 5 | 95 | (A) OUTHOLE OR 3 TOP D.T. (LEFT) |
| J1 | 6 | (none) | N/U |
| J1 | 7 | (none) | KEY |
| J1 | 8 | 40 | L. FLIP. COIL |
| J1 | 9 | 70 | R. FLIP. COIL |
| J2 | 1 | 10 | R FLIP. SW. |
| J2 | 2 | 20 | L FLIP. SW. |
| J2 | 3 | (none) | KEY |
| J2 | 4 | 74 | X-Y-Z D.T. RESET |
| J2 | 5 | 85 | KNOCKER |
| J2 | 6 | (none) | NOTE 1. |
| J2 | 7 | 31 | TEST SW. RET |
| J2 | 8 | 36 | COIN LOCKOUT |
| J2 | 9 | 78 | 3 LOWER D.T. RESET |
| J2 | 10 | 71 | LEFT BOT. SAUCER |
| J2 | 11 | 91 | 3 TOP D.T. RESET |
| J2 | 12 | 81 | RIGHT BOT. SAUCER |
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
| J5 | 8 | 18 | RIGHT SLING SHOT |
| J5 | 9 | 71 | (A) CAPTIVE BALL #2 OR 3 LOWER DROP TARGET (MIDDLE) |
| J5 | 10 | 85 | 3 TOP DROP TAR. (MIDDLE) |
| J5 | 11 | 78 | (B) CAPTIVE BALL #1 KICK DOWN OR 3 LOWER DROP TARGET (LEFT) |
| J5 | 12 | 80 | (C) CAPTIVE BALL #1 KICK UP OR 3 TOP DROP TARGET (RIGHT) |
| J5 | 13 | 67 | THUMPER BUMPER |
| J5 | 14 | 83 | LEFT SLINGSHOT |
| J5 | 15 | 74 | (D) CAPTIVE BALL #3 OR 3 LOWER DROP TARGET (RIGHT) |

"NOTE 1": "THESE PINS ARE RESERVED FOR FUTURE USE."

## Solenoid expander, AS-2518-66 (page 51)

The board (P2948-452) has an opto-coupler MOC 3011, a relay K1 with the diode CR1 and the resistor R1 of 330 ohms, and a #44 bulb as the load of the lamp driver.

| pin | wire on page 44 | printed |
| --- | --- | --- |
| 1 | 20 | SWITCHED ILL. BUSS |
| 2 | 60 | LAMP DRIVER SCR (A5J2-1) |
| 3 | 85 | GND |
| 4 | N/U | tied to pin 9 |
| 5 | 90 | normally open contact |
| 6 | KEY | KEY |
| 7 | 91 | normally closed contact |
| 8 | N/U |  |
| 9 | 30 | +43 VDC |
| 10 | N/U |  |

## ASSEMBLY COILS (page 25, whole table)

| coil | part number |
| --- | --- |
| COIN LOCKOUT | FO-36-7000 |
| FLIPPER (4) | AQ-25-500/34-4500 |
| TOP RIGHT SAUCER (KICK UP AND DOWN), MIDDLE AND LOWER | AT-29-2100 |
| KNOCKER | AR-26-1200 |
| OUTHOLE | AT-27-1300 |
| SLING-SHOT (2) | AO-26-1200 |
| DROP TARGET RESET (3) | NO-26-1900 |
| INDIVIDUAL DROP TARGET (6) | CV-31-2000 |
| LOWER SAUCERS (2) | AO-27-1300 |

The list leaves out the coil of the thumper bumper.

## Other parts on page 25

| part | part number |
| --- | --- |
| Bulbs, #555 | E-125-73 |
| Fuse, 1 Amp. 3 AG Slow Blow (Playfield Solenoid Protection) | E-133-44 |
| Lamp Driver A5 | AS-2518-23 |
| Display Driver A1 (2 used) | AS-2518-21 |
| Display Driver A1 (4 used) | AS-2518-58 |
| Solenoid Drive/Voltage Regulator A3 | AS-2518-22 |
| MPU A4 | AS-2962-32 |
| Transformer & Rectifier A2 | AS-2877-6 |
| Rectifier Board (Part of A2) | AS-2518-54 |
| Squawk & Talk | AS-3107-9 |
| Auxiliary Lamp Driver A9 | AS-2518-52 |
| Solenoid Expander | AS-2518-66 |
| Aux. Driver (G.I. Flasher) | AS-2518-68 |
| Triac Lamp Flasher A19 (2) | AS-2518-82 |
