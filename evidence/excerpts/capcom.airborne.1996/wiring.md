# Wiring diagrams

`Capcom_1996_Airborne_Schematic_Diagrams_paginated_includes_PB_4_wiring_diagrams.pdf`, wiring diagram PB-4, 12/11/95, sheets 6-10. The colours and pins of every
switch, coil and lamp are those the ROM prints (`service-tests.md`); this is what the sheets add or print otherwise.

| Sheet | Subject | Read |
| ---: | --- | --- |
| 6 | Cabinet | Coin door, flipper, start and door switches on CPU J9 pins 1-7 and 9; slam, tilt and buy-in on J7 pins 1-3, common pin 10 BLK/WHT. J7 pin 7 WHT/BLU goes to a switch SW12 "BALL SAVER" |
| 7 | Coils | Driver connectors J14 (S1-S8), J17 (S9, S10), J18 (S11-S16), J21 (S17, S19-S24), J25 (S25-S32). Power from the power board: flippers GRY/RED and GRY/GRN on J17 pins 2 and 6; J16 pin 1 VIO/BRN feeds S1-S8, pin 3 VIO/RED S12-S16 and S19, pin 5 VIO/ORG S11, S17 and S29-S32; flashers RED from J11 pin 1 (S21-S26) and pin 3 (S20, S27, S28). S22 carries the label "TWR" |
| 8 | Playfield switches | Switch board J2 (25-32), J3 (33-40), J4 (41-48), J5 (49-56), J6 (57-64), J7 (65-72), J8 (73-80), commons on pin 10 from BLK/RED to BLK/GRY. The opto transmitters are fed from power board J13 pins 8 and 9 |
| 9 | Lamp matrix A | Rows on J2, columns on J7; `X2` at 11, 12, 23, 24, 37, 38, 45 and 66 |
| 10 | Lamp matrix B | Rows on J5 and J4, columns on J10 and J9; `X2` at 37, 58, 65, 66, 73, 74, 81 and 82 |

Differences from the ROM and the manual:

- SW12 "BALL SAVER" is drawn on sheet 6; the ROM and the manual have 12 unused.
- Sheet 8 draws SW60 with the word OPTO; it is the drop target H, a micro switch. It draws SW75 as a contact named "UPPER ORBIT" and SW64 as "TOWER EXIT". It labels two
  switches SW77 in column 8. It names 67 "UP/DWN MECH" and 40 "LOCK L OPTO 2".
- Sheet 9 has no `X2` at 53 (LEFT GI 3); the ROM's name, the lamp drawing and the parts list give it two bulbs like the others.
