# Baby Pac-Man coils

Sources: manual PDF page 39, W-1279 revision c, lamp/solenoid driver AS-2518-107; PDF page 40, W-1280 revision c, playfield; PDF page 22, parts list.

| public | line | transistor | pin | wire | W-1279 | W-1280 | coil |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | U4-0 | A3Q37 | A3J6-3 | 74 | OUTHOLE KICKER | OUTHOLE KICKER | AO-27-1300 |
| 2 | U4-1 | A3Q36 | A3J6-4 | 78 | 5 DROP TARGET RESET | 5 DROP TARGET RESET | NO-26-1900 |
| 3 | U4-2 | A3Q35 | A3J6-7 | 71 | NO. 1 DROP TARGET (LEFT SIDE) | #1 DROP TARGET | CJ-31-2000 |
| 4 | U4-3 | A3Q34 | A3J6-8 | 91 | [blank] | a coil without a name |  |
| 5 | U4-4 | A3Q33 | A3J6-11 | 81 | NO. 3 DROP TARGET | #3 DROP TARGET | CJ-31-2000 |
| 6 | U4-5 | A3Q32 | A3J6-12 | 85 | [blank] | a coil without a name |  |
| 7 | U4-6 | A3Q31 | A3J5-4 | 83 | NO. 5 DROP TARGET (RIGHT SIDE) | #5 DROP TARGET | CJ-31-2000 |
| 8 | PB6 | A3Q40 | relay K1, fed from A3J7-2 |  | FLIPPER ENABLE RELAY |  | K1 |
| 9 | PB5 | A3Q39 | A3J6-2 | 67 | LEFT MAZE SAUCER | LEFT MAZE SAUCER | AO-27-1300 |
| 10 | PB4 | A3Q38 | A3J6-1 | 18 | RIGHT MAZE SAUCER | RIGHT MAZE SAUCER | AO-27-1300 |

4 and 6 are the drivers of the targets 2 and 4. W-1280 draws a coil for each without a name, as it does with the contacts of the switch matrix that are not fitted. The self-test table leaves both numbers blank and the parts list has three individual drop target coils, for 1, 3 and 5. In the runs 4 and 6 fire in the solenoid test and never in play. So no coil is fitted there.

W-1279 prints more pins for three drivers: J5-1 (Q36) and J5-2 (Q37) are N/U, and so is J7-6 (Q39).

## Supply

+43 VDC from A2J1-7, wire 60, feeds the flippers directly. All other playfield coils are behind a 1 A slow blow fuse on the wire 30. The flipper, outhole kicker, saucer and drop target coils have a diode 1N4004 (E-587-6) across them, the outhole kicker and the reset coil another one in series. A capacitor of .01 mfd at the flippers is for Germany only.

## Flippers

| flipper | coil pin | wire | button pin | wire | button return |
| --- | --- | --- | --- | --- | --- |
| left | A3J10-5 | 40 | A3J11-3 | 20 | A2J2-2, wire 70 |
| right | A3J10-4 | 70 | A3J11-5 | 10 | A2J2-2, wire 70 |

Relay K1 on the driver board closes both lines between J10 and J11. Each flipper has a power and a hold winding and a contact that opens the power winding at the end of the stroke. The right flipper has one more contact, the switch 1 of the matrix.
