# Spy Hunter coils

Sources: schematics PDF sheet 8, the coil region of the playfield sheet M051-00A17-A003; 11, the solenoid driver schematic W-1183; 6 and 7, the cabinet and the back box sheet; 20, the driver list; manual PDF page 24 (printed 20), the parts list, and 13, Figure II.

## Coil region of the playfield sheet

| supply | printed coil | return |
| --- | --- | --- |
| +43 VDC, A2J1-7 | LEFT FLIPPER | A3J1-8 (40) |
| the same | UPPER LEFT FLIPPER, behind a normally open contact | A3J1-8 (40) |
| the same | RIGHT FLIPPER | A3J1-9 (70) |
| the same | UPPER RIGHT FLIPPER, behind a normally open contact (wire 18) | A3J1-9 (70) |
| 1 A S.B. fuse, wire 30 | OUTHOLE, SAUCER, SLINGSHOT, DROP TARGET RESET, THUMPER BUMPER and GATE | the pins of the driver list, but the slingshot at A3J5-12 |

The slingshot's A3J5-12 is a misprint: that pin belongs to the decoder output of public 9. The driver list gives J5-13, whose transistor Q12 is public 13, and the ROM fires 13 for the slingshot.

## A3 SOLENOID DRIVER LOCATION (driver list, whole table; the heading prints "A5")

| transistor | description | jack | pin no. | wire color |
| --- | --- | --- | --- | --- |
| Q10 | THUMPER BUMPER | J5 | 15 | 74 |
| Q19 | COIN LOCKOUT | J2 | 8 | 36 |
| Q9 | DROP TARGET RESET | J5 | 9 | 71 |
| Q17 | GATE | J5 | 7 | 91 |
| Q15 or Q16, blurred | KNOCKER | J2 | 6 | 85 |
| Q12 | SLINGSHOT LT | J5 | 13 | 80 |
| Q14 | SAUCER | J5 | 11 | 83 |
| Q11 | OUTHOLE | J5 | 14 | 78 |

On the solenoid driver schematic J2-6 is a pin of Q16.

## Solenoid driver schematic, decoder outputs

| decoder output | transistor | pins | load of this game | public (derived) |
| --- | --- | --- | --- | --- |
| 0 | Q2 | J2-4, J1-3 | none on any sheet | 1 |
| 1 | Q1 | J2-9, J1-2 | none on any sheet | 2 |
| 2 | Q5 | J2-10 | none on any sheet | 3 |
| 3 | Q6 | J2-11 | none on any sheet | 4 |
| 4 | Q7 | J2-12 | none on any sheet | 5 |
| 5 | Q3 | J2-5, J3-4 | none on any sheet | 6 |
| 6 | Q4 | J1-5 | none on any sheet | 7 |
| 7 | Q8 | J5-10 | none on any sheet | 8 |
| 8 | Q13 | J5-12 | none on any sheet | 9 |
| 9 | Q14 | J5-11 | SAUCER (J5-11, wire 83) | 10 |
| 10 | Q9 | J5-9 | DROP TARGET RESET (J5-9, wire 71) | 11 |
| 11 | Q10 | J5-15 | THUMPER BUMPER (J5-15, wire 74) | 12 |
| 12 | Q12 | J5-13 | SLINGSHOT LT (J5-13, wire 80) | 13 |
| 13 | Q11 | J5-14 | OUTHOLE (J5-14, wire 78) | 14 |
| 14 | Q16 | J5-8, J2-6, J3-7 | KNOCKER (J2-6, wire 85) | 15 |
| 15 | [none] | [none] | OPEN | 16 |

Continuous outputs: Q15 K1, the flipper enable relay (PB6, public 19); Q17 J5-7 GATE (PB4, public 17); Q18 J5-3, J2-15 and J3-9 (PB7, public 20), no load on any sheet; Q19 J2-8 COIN LOCKOUT (PB5, public 18).

The back box sheet still prints wires at other pins of A3J5 and A3J1-5. They are those of Mr. & Mrs. Pac-Man's sheet and have no load on the playfield sheet. It also prints the knocker at J2-5, against the J2-6 of the cabinet sheet and of the driver list.

## ASSEMBLY COILS (manual PDF page 24, whole table)

| coil | Midway part number | Bally part number |
| --- | --- | --- |
| Coin Lockout | A360-00208-000 | FO-36-7000 |
| Flipper (2) Bottom | A360-0045-0000 | AQ-25-500/34-4500 |
| Flipper (2) Top | A365-00052-0000 | AQ-26-600/34-4500 |
| Drop Target Reset (1) | A360-00209-0000 | NO-26-1900 |
| Knocker | A360-00046-0000 | AR-26-1200 |
| Outhole Kicker | A360-00044-0000 | AN-26-1200 |
| Thumper Bumper (1) | A360-00044-0000 | AN-26-1200 |
| Saucer | A360-00211-0000 | AO-27-1300 |
| Gate | A390-00027-0000 | GA-34-4000 |
| Slingshot | A360-00046-0000 | AO-26-1200 |

## ASSEMBLY SWITCHES (manual PDF page 24, whole table)

| switch | Midway part number | Bally part number |
| --- | --- | --- |
| Rebound | A360-00069-0000 | ASW-A10-0047 |
| Roll Over Button (9) | A390-00022-0000 |  |
| Saucer | A967-00075-0000 | ASW-A1-0209 |
| Credit (Door) | A360-00068-0000 | ASW-A10-0046 |
| Spinner | A360-00058-0000 | ASW-A1-0151 |
| Outhole | A360-00055-0000 | ASW-A1-0143 |
| Coin (3) (Door) | 0017-00005-0195 |  |
| Lane Change (Cabinet) | A370-00078-0000 | ASW-A10-0056 |
| Left Sling Shot (2) | A360-00069-0000 | ASW-A10-0047 |
| Thumper Bumper | A967-00074-0000 |  |
| Tilt (Cabinet) | A360-00057-0000 | ASW-A1-0145 |
| Slam (Cabinet) | A360-00076-0000 | ASW-A2-0073 |
| Slam (Door) | A360-00076-0000 | ASW-A2-0073 |
| Drop Targets (4) | A360-00062-0000 | ASW-A1-0168 |
| Lanes (Outlane & Return Lane) | A360-00069-0000 | ASW-A10-0047 |
| Shooter Lane | A360-00069-0000 | ASW-A10-0047 |
| Flipper-Double Sw.—Make (2) | A365-00046-0000 |  |
| Flipper-Double Sw.—Break (2) | A365-00045-0000 |  |
| Flipper-Break (2) | A365-00045-0000 |  |
| Flipper-Make (2) (Cabinet) | A360-00071-0000 | ASW-A10-0061 |

## Other parts on that page

| part | Midway part number | Bally part number |
| --- | --- | --- |
| Transformer (Domestic or Export) | MT00-00115-A000 | E-122-142 |
| Bulbs, #555 | 0017-0003-0484 | E-125-73 |
| Fuse, 1 Amp. 3 AG Slow Blow (Playfield Solenoid Protection) | 0017-00003-0103 | E-133-44 |
| Back Glass | OA17-00903-00XF |  |
| Ball Shooter Rod Assy. (Cabinet) | A360-00280-000 | ASE-2378-5 |
| "Shot" Target & Switch Assy. (4) | A360-00029-0000 |  |
| Top Target & Switch Assy. (7) | A360-00029-0000 |  |
| Boop-Ball Target & Switch Assy. | A967-00019-0000 |  |
| Lamp Driver A5 | A084-91613-A000 | AS-2518-23 |
| Display Driver A1 (4 used) | A084-91617-A000 | AS-2518-58 |
| Display Driver A1 (1 used) | A084-91491-A000 | AS-2518-21 |
| MPU A4 | A084-91624-AA17 |  |
| Transformer & Rectifier A2 | A365-00040-0200 |  |
| Rectifier Board (Part of A2) | A084-91616-A000 | AS-2518-54 |
| Cheap Squeak | A084-91603-AA17 |  |
| Auxiliary Lamp Driver A9 | A084-91614-A000 | AS-2518-43 |
| G1 Flash | A084-91620-A000 | AS-2518-68 |

## Figure II, assemblies on the playfield (manual PDF page 13)

| no. | part | part number |
| --- | --- | --- |
| 1 | Ball Rebound | AA17-00023 |
| 2 | Spinner & Gate | AA17-00025 |
| 3 | Drop Target Assy., 4-target | AA17-00026 |
| 4 | Switch, diode and cap. (Boop-Ball target) | AA17-00027 |
| 5 | Eject Hole | A331-00035 |
| 6 | Side gate & wire | A360-00212 |
| 7 | Wire Actuator, right | A360-00215 |
| 8 | Wire Actuator | A360-00217 |
| 9 | Top Mounted Kicker, Ball Return | A360-00234 |
| 10 | Switch & Diode | A360-00239 |
| 11 | Switch & Diode | A360-00241 |
| 12 | Ball gate, wire | A360-00297 |
| 13 | Switch, diode & cap. target | A360-00603-0005 |
| 14 | Ball gate & wire | A371-00040 |
| 15 | Switch & Diode with Rollover Button 0017-00042-0681 | A390-00023 |
| 16 | Free Gate Relay | A390-00032 |
| 17 | Wire actuator, left | A390-00044-0100 |
| 18 | Gate bracket | A391-00027 |
| 25 | Slingshot kicker coil | A967-00059 |

The numbers 19 to 24 are the flippers and the thumper bumper (A967-00053), 26 to 29 wires.
