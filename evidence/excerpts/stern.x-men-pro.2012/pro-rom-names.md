# X-Men Pro V1.51: names in the ROM's own tables

Source: the V1.51 game image, SHA-256 022cdc942c8f98425be3d951f6e198fd65172464caeccb9c2e8a41639728ece0, read with `tools/xmen_pro_rom_names.py`. Offsets count from the start of the image, which the game maps at 0x04000000. The service tests take their names from these tables. No ROM bytes are kept here.

## Outputs

Name records start at 0xd8320, 24 bytes each: five language pointers and one more word, record n for output n. Descriptor records start at 0xd8680, 28 bytes each: flag word, 0, handler, name record, 0x40, wire text, and a word with the output number in its low byte and the count above it.

| Output | Name | Count | Flag word |
| ---: | --- | ---: | --- |
| 1 | TROUGH UP-KICKER | 1 | 0x10040 |
| 2 | AUTO LAUNCH | 1 | 0x10040 |
| 3 | LOWER LEFT EJECT | 1 | 0x10040 |
| 4 | MAGNETO MAGNET | 1 | 0x0020 |
| 5 | LEFT UP KICKER | 1 | 0x10000 |
| 6 | CENTER LOCKUP UP | 1 | 0x10000 |
| 7 | CENTER LOCKUP LATCH | 1 | 0x10000 |
| 8 | SHAKER MOTOR (OPTIONAL) | 1 | 0x0100 |
| 9 | LEFT POP BUMPER | 1 | 0x12000 |
| 10 | RIGHT POP BUMPER | 1 | 0x12000 |
| 11 | BOTTOM POP BUMPER | 1 | 0x12000 |
| 12 | UPPER RIGHT FLIPPER | 1 | 0x10008 |
| 13 | LEFT SLINGSHOT | 1 | 0x18000 |
| 14 | RIGHT SLINGSHOT | 1 | 0x18000 |
| 15 | LEFT FLIPPER | 1 | 0x10008 |
| 16 | RIGHT FLIPPER | 1 | 0x10008 |
| 17 | FLASH: LEFT SIDE | 2 | 0x0004 |
| 18 | FLASH: RIGHT SIDE | 2 | 0x0004 |
| 19 | COIL #19 | 1 | 0x1a00 |
| 20 | COIL #20 | 1 | 0x1a00 |
| 21 | FLASH: WOLVERINE | 1 | 0x0004 |
| 22 | FLASH: MAGNETO (LEFT/RIGHT) | 2 | 0x0004 |
| 23 | COIL #23 | 1 | 0x1a00 |
| 24 | OPTIONAL COIL | 1 | 0x0082 |
| 25 | FLASH: POP BUMPER | 1 | 0x0004 |
| 26 | ORBIT DIVERTER | 1 | 0x10000 |
| 27 | FLASH: MAGNETO SPOT LIGHT | 1 | 0x0004 |
| 28 | FLASH: BACKPANEL (LEFT) | 3 | 0x0004 |
| 29 | FLASH: BACKPANEL (RIGHT) | 3 | 0x0004 |
| 30 | COIL #30 | 1 | 0x1a00 |
| 31 | FLASH: MAGNETO FIGURE | 1 | 0x0004 |
| 32 | WOLVERINE MAGNET | 1 | 0x0020 |

Outputs 19, 20, 23 and 30, and no others, have the flag word 0x1a00 and the placeholder name COIL #n in all five languages. The coil test steps over exactly these four: the retained runs show 28 entries and never pulse the four. Every count equals the X2 and X3 marks of the coil chart.

## Switches

Name records start at 0xebf14, same layout, record n for switch n.

| Switch | Name |
| ---: | --- |
| 1 | L. 2 BANK TARGET-BOT |
| 2 | L. 2 BANK TARGET-TOP |
| 3 | NOT USED |
| 4 | LEFT EJECT |
| 5 | NOT USED |
| 6 | NOT USED |
| 7 | R. 2 BANK TARGET-TOP |
| 8 | R. 2 BANK TARGET-BOT |
| 9 | NOT USED |
| 10 | NOT USED |
| 11 | L. RAMP EXIT |
| 12 | NOT USED |
| 13 | L. RAMP ENTRANCE |
| 14 | LEFT ORBIT |
| 15 | TOURNAMENT START |
| 16 | START BUTTON |
| 17 | NOT USED |
| 18 | TROUGH #4 (L) |
| 19 | TROUGH #3 |
| 20 | TROUGH #2 |
| 21 | TROUGH #1 (R) |
| 22 | TROUGH JAM |
| 23 | SHOOTER LANE |
| 24 | LEFT OUTLANE |
| 25 | LEFT RETURN LANE |
| 26 | LEFT SLINGSHOT |
| 27 | RIGHT SLINGSHOT |
| 28 | RIGHT RETURN LANE-L |
| 29 | RIGHT OUTLANE |
| 30 | LEFT BUMPER |
| 31 | RIGHT BUMPER |
| 32 | BOTTOM BUMPER |
| 33 | RIGHT RETURN LANE-R |
| 34 | NOT USED |
| 35 | NOT USED |
| 36 | WOLVERINE TARGET |
| 37 | NOT USED |
| 38 | CENTER LOCK 2 |
| 39 | CENTER LOCK 3 |
| 40 | CENTER LOCK 4 (TOP) |
| 41 | LIGHT LOCK TARGET-L |
| 42 | LIGHT LOCK TARGET-R |
| 43 | NOT USED |
| 44 | NOT USED |
| 45 | NOT USED |
| 46 | NOT USED |
| 47 | RIGHT SPINNER |
| 48 | R. RAMP ENTRANCE |
| 49 | RIGHT ORBIT |
| 50 | NOT USED |
| 51 | NOT USED |
| 52 | R. RAMP EXIT |
| 53 | CENTER LOCK 1 (BOT) |
| 54 | L. INNER LOOP |
| 55 | LEFT UP KICKER |
| 56 | NOT USED |
| 57 | NOT USED |
| 58 | NOT USED |
| 59 | NOT USED |
| 60 | NOT USED |
| 61 | NOT USED |
| 62 | NOT USED |
| 63 | NOT USED |
| 64 | NOT USED |
