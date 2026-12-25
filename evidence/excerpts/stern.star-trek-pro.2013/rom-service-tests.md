# Star Trek Pro (Stern 2013): the names the ROM prints in its own service tests

Read by eye on the retained 128x32 display frames; not independently reviewed. The Pro's published manual prints the Premium/Limited Edition's lamp and coil pages, so these screens are the source for the Pro's own names, numbers and wire colours.

| Field | Value |
| --- | --- |
| Driver | `st_161` |
| Emulator | `pinmame64.dll` built from PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450` |
| Summaries | `evidence/runtime/sam/star-trek-pro-st_161-{lamp-test-sweep,coil-test-sweep,switch-test-sweep}.json`, with each frame's pixel hash |
| Retained runs | `review-artifacts/star-trek-pro-2013/harness/` under the working root |

## Single lamp test

Each step lights only the public lamp address with the number shown. After #80 the test returns to #1.

| Lamp | Name | Wires |
| ---: | --- | --- |
| 1 | START BUTTON | YEL-BRN / RED-BRN |
| 2 | TOURNAMENT START BUTTON | YEL-RED / RED-BRN |
| 3 | FIRE | YEL-ORG / RED-BRN |
| 4 | (T)REK | YEL-BLK / RED-BRN |
| 5 | T(R)EK | YEL-GRN / RED-BRN |
| 6 | BOTTOM SPOTLIGHTS (X2) | YEL-BLU / RED-BRN |
| 7 | TR(E)K | YEL-VIO / RED-BRN |
| 8 | TRE(K) | YEL-GRY / RED-BRN |
| 9 | PRIME DIRECTIVE | YEL-BRN / RED-BLK |
| 10 | SPACE JUMP | YEL-RED / RED-BLK |
| 11 | SAVE THE ENTERPRISE | YEL-ORG / RED-BLK |
| 12 | THE CAPTAIN'S CHAIR | YEL-BLK / RED-BLK |
| 13 | SHOOT AGAIN | YEL-GRN / RED-BLK |
| 14 | DESTROY THE DRILL | YEL-BLU / RED-BLK |
| 15 | KLINGON BATTLE | YEL-VIO / RED-BLK |
| 16 | NERO | YEL-GRY / RED-BLK |
| 17 | STATUS 1 (BOTTOM) | YEL-BRN / RED-ORG |
| 18 | STATUS 2 | YEL-RED / RED-ORG |
| 19 | STATUS 3 | YEL-ORG / RED-ORG |
| 20 | STATUS 4 | YEL-BLK / RED-ORG |
| 21 | STATUS 5 | YEL-GRN / RED-ORG |
| 22 | STATUS 6 | YEL-BLU / RED-ORG |
| 23 | STATUS 7 | YEL-VIO / RED-ORG |
| 24 | STATUS 8 (TOP) | YEL-GRY / RED-ORG |
| 25 | L. EJECT EMBLEM (RED) | YEL-BRN / RED-YEL |
| 26 | L. ORBIT EMBLEM (RED) | YEL-RED / RED-YEL |
| 27 | R. ORBIT EMBLEM (RED) | YEL-ORG / RED-YEL |
| 28 | R. RAMP EMBLEM (RED) | YEL-BLK / RED-YEL |
| 29 | L. RAMP EMBLEM (RED) | YEL-GRN / RED-YEL |
| 30 | CENTER LANE EMBLEM (RED) | YEL-BLU / RED-YEL |
| 31 | WARP RAMP EMBLEM (RED) | YEL-VIO / RED-YEL |
| 32 | LEFT EJECT ARROW (RED) | YEL-GRY / RED-YEL |
| 33 | L. EJECT EMBLEM (GRN) | YEL-BRN / RED-GRN |
| 34 | L. ORBIT EMBLEM (GRN) | YEL-RED / RED-GRN |
| 35 | R. ORBIT EMBLEM (GRN) | YEL-ORG / RED-GRN |
| 36 | R. RAMP EMBLEM (GRN) | YEL-BLK / RED-GRN |
| 37 | L. RAMP EMBLEM (GRN) | YEL-GRN / RED-GRN |
| 38 | CENTER LANE EMBLEM (GRN) | YEL-BLU / RED-GRN |
| 39 | WARP RAMP EMBLEM (GRN) | YEL-VIO / RED-GRN |
| 40 | LEFT 2 BANK (BOTTOM) | YEL-GRY / RED-GRN |
| 41 | L. EJECT EMBLEM (BLU) | YEL-BRN / RED-BLU |
| 42 | L. ORBIT EMBLEM (BLU) | YEL-RED / RED-BLU |
| 43 | R. ORBIT EMBLEM (BLU) | YEL-ORG / RED-BLU |
| 44 | R. RAMP EMBLEM (BLU) | YEL-BLK / RED-BLU |
| 45 | L. RAMP EMBLEM (BLU) | YEL-GRN / RED-BLU |
| 46 | CENTER LANE EMBLEM (BLU) | YEL-BLU / RED-BLU |
| 47 | WARP RAMP EMBLEM (BLU) | YEL-VIO / RED-BLU |
| 48 | LEFT 2 BANK (TOP) | YEL-GRY / RED-BLU |
| 49 | L. ORBIT ARROW (RED) | YEL-BRN / RED-VIO |
| 50 | RED TARGET 1 | YEL-RED / RED-VIO |
| 51 | MISSION START | YEL-ORG / RED-VIO |
| 52 | LEFT EJECT LOCK | YEL-BLK / RED-VIO |
| 53 | CENTER 3 BANK (BOTTOM) | YEL-GRN / RED-VIO |
| 54 | CENTER 3 BANK (CENTER) | YEL-BLU / RED-VIO |
| 55 | CENTER 3 BANK (TOP) | YEL-VIO / RED-VIO |
| 56 | L. RAMP ARROW (RED) | YEL-GRY / RED-VIO |
| 57 | RED TARGET 2 | YEL-BRN / RED-GRY |
| 58 | TOP SPOTLIGHT | YEL-RED / RED-GRY |
| 59 | RED TARGET 3 | YEL-ORG / RED-GRY |
| 60 | ARROW (PURPLE) | YEL-BLK / RED-GRY |
| 61 | RED TARGET 4 | YEL-GRN / RED-GRY |
| 62 | CENTER LANE ARROW (RED) | YEL-BLU / RED-GRY |
| 63 | CENTER LANE ARROW (LOCK) | YEL-VIO / RED-GRY |
| 64 | EXTRA BALL | YEL-GRY / RED-GRY |
| 65 | (BEAM) ME UP | YEL-BRN / RED-WHT |
| 66 | BEAM (ME) UP | YEL-RED / RED-WHT |
| 67 | BEAM ME (UP) | YEL-ORG / RED-WHT |
| 68 | RED TARGET 5 | YEL-BLK / RED-WHT |
| 69 | RED TARGET 6 | YEL-GRN / RED-WHT |
| 70 | R. RAMP ARROW (RED) | YEL-BLU / RED-WHT |
| 71 | R. ORBIT ARROW (RED) | YEL-VIO / RED-WHT |
| 72 | AWAY TEAM | YEL-GRY / RED-WHT |
| 73 | SPECIAL | YEL-BRN / RED |
| 74 | RIGHT 3 BANK (TOP) | YEL-RED / RED |
| 75 | RIGHT 3 BANK (CENTER) | YEL-ORG / RED |
| 76 | RIGHT 3 BANK (BOTTOM) | YEL-BLK / RED |
| 77 | WARP RAMP (RED) | YEL-GRN / RED |
| 78 | VENG. SAUCER LED | YEL-BLU / RED |
| 79 | VENG. NACELLE LEDS (X2) | YEL-VIO / RED |
| 80 | ENTERPRISE (OPTIONAL X3) | YEL-GRY / RED |

## Single coil test

The selector steps through these numbers and returns to #1. It never shows #17, #18, #22 or #32. SELECT fires the public solenoid with the number shown; only #24 fires none.

| Coil | Name | Power wire / control wire |
| ---: | --- | --- |
| 1 | TROUGH UP-KICKER | YEL-VIO / BRN-BLK |
| 2 | AUTO LAUNCH | YEL-VIO / BRN-RED |
| 3 | MAGNET | VIO-YEL / BRN-ORG |
| 4 | CENTER DROP TARGET UP | YEL-VIO / BRN-YEL |
| 5 | CENTER DROP TARGET DOWN | YEL-VIO / BRN-GRN |
| 6 | LEFT EJECT | YEL-VIO / BRN-BLU |
| 7 | VENGEANCE KICK BACK | YEL-VIO / BRN-VIO |
| 8 | SHAKER MOTOR (OPTIONAL) | RED-WHT / BRN-GRY |
| 9 | LEFT POP BUMPER | YEL-VIO / BLU-BRN |
| 10 | RIGHT POP BUMPER | YEL-VIO / BLU-RED |
| 11 | BOTTOM POP BUMPER | YEL-VIO / BLU-ORG |
| 12 | UPPER RIGHT FLIPPER | YEL-VIO / BLU-YEL |
| 13 | LEFT SLINGSHOT | YEL-VIO / BLU-GRN |
| 14 | RIGHT SLINGSHOT | YEL-VIO / BLU-BLK |
| 15 | LEFT FLIPPER | GRY-YEL / ORG-GRY |
| 16 | RIGHT FLIPPER | BLU-YEL / ORG-VIO |
| 19 | FLASH: LEFT RAMP (TOP) | ORG / VIO-ORG |
| 20 | FLASH: RIGHT RAMP (TOP) | ORG / VIO-WHT |
| 21 | FLASH: KICK BACK | ORG / VIO-GRN |
| 23 | FLASH: RAMP (LEFT) | ORG / VIO-BLK |
| 24 | OPTIONAL COIL | RED / VIO-GRY |
| 25 | FLASH: POP BUMPER | ORG / BLK-BRN |
| 26 | FLASH: WARP RAMP ENTRANCE | ORG / BLK-RED |
| 27 | FLASH: CENTER 3 BANK | ORG / BLK-ORG |
| 28 | FLASH: RAMP (RIGHT) | ORG / BLK-YEL |
| 29 | FLASH: LEFT LOOP | ORG / BLK-GRN |
| 30 | FLASH: UPPER RIGHT FLIPPER | ORG / BLK-BLU |
| 31 | FLASH: VENGEANCE SHIP | ORG / BLK-VIO |
| 51 | ORBIT CONTROL GATE (LEFT) | YEL-VIO / YEL-BRN |
| 52 | ORBIT CONTROL GATE (RIGHT) | YEL-VIO / YEL-GRY |
| 53 | VENGEANCE SHIP | YEL-VIO / YEL-ORG |

## Switch test

Each row is the frame shown while the public address was held at 1. `D-` numbers are dedicated switches. While 82, 84, 86 or 88 is held, PinMAME also closes the end-of-stroke bit below it, and the test names that one.

| Public | Printed number | Name | Wires |
| ---: | --- | --- | --- |
| 1 | #1 | (BEAM) ME UP | GRN-BRN / WHT-BRN |
| 2 | #2 | BEAM (ME) UP | GRN-BRN / WHT-RED |
| 3 | #3 | NOT USED | GRN-BRN / WHT-ORG |
| 4 | #4 | BEAM ME (UP) | GRN-BRN / WHT-YEL |
| 5 | #5 | NOT USED | GRN-BRN / WHT-GRN |
| 6 | #6 | NOT USED | GRN-BRN / WHT-BLU |
| 7 | #7 | R. 3 BANK TARGET-TOP | GRN-BRN / WHT-VIO |
| 8 | #8 | R. 3 BANK TARGET-CEN | GRN-BRN / WHT-GRY |
| 9 | #9 | R. 3 BANK TARGET-BOT | GRN-BRN / TAN-BLK |
| 10 | #10 | LEFT EJECT | GRN-BRN / TAN-RED |
| 11 | #11 | CENTER DROP TARGET | GRN-BRN / TAN-ORG |
| 12 | #12 | SPINNER | GRN-BRN / TAN-YEL |
| 13 | #13 | WARP RAMP ENTRANCE | GRN-BRN / TAN-GRN |
| 14 | #14 | LEFT RAMP ENTRANCE | GRN-BRN / TAN-BLU |
| 15 | #15 | TOURNAMENT START | GRN-BRN / TAN-VIO |
| 16 | #16 | START BUTTON | GRN-BRN / TAN-WHT |
| 17 | #17 | NOT USED | GRN-RED / WHT-BRN |
| 18 | #18 | TROUGH #4 (L) | GRN-RED / WHT-RED |
| 19 | #19 | TROUGH #3 | GRN-RED / WHT-ORG |
| 20 | #20 | TROUGH #2 | GRN-RED / WHT-YEL |
| 21 | #21 | TROUGH #1 (R) | GRN-RED / WHT-GRN |
| 22 | #22 | TROUGH JAM | GRN-RED / WHT-BLU |
| 23 | #23 | SHOOTER LANE | GRN-RED / WHT-VIO |
| 24 | #24 | (T)REK | GRN-RED / WHT-GRY |
| 25 | #25 | T(R)EK | GRN-RED / TAN-BLK |
| 26 | #26 | LEFT SLINGSHOT | GRN-RED / TAN-RED |
| 27 | #27 | RIGHT SLINGSHOT | GRN-RED / TAN-ORG |
| 28 | #28 | TR(E)K | GRN-RED / TAN-YEL |
| 29 | #29 | TRE(K) | GRN-RED / TAN-GRN |
| 30 | #30 | LEFT BUMPER | GRN-RED / TAN-BLU |
| 31 | #31 | RIGHT BUMPER | GRN-RED / TAN-VIO |
| 32 | #32 | BOTTOM BUMPER | GRN-RED / TAN-WHT |
| 33 | #33 | CENTER LOCK (BOT) | GRN-ORG / WHT-BRN |
| 34 | #34 | CENTER LOCK (TOP) | GRN-ORG / WHT-RED |
| 35 | #35 | LEFT RAMP EXIT | GRN-ORG / WHT-ORG |
| 36 | #36 | WARP RAMP EXIT | GRN-ORG / WHT-YEL |
| 37 | #37 | RIGHT RAMP ENTRANCE | GRN-ORG / WHT-GRN |
| 38 | #38 | RIGHT RAMP EXIT | GRN-ORG / WHT-BLU |
| 39 | #39 | C. 3 BANK TARGET-TOP | GRN-ORG / WHT-VIO |
| 40 | #40 | C. 3 BANK TARGET-CEN | GRN-ORG / WHT-GRY |
| 41 | #41 | C. 3 BANK TARGET-BOT | GRN-ORG / TAN-BLK |
| 42 | #42 | L. 2 BANK TARGET-TOP | GRN-ORG / TAN-RED |
| 43 | #43 | L. 2 BANK TARGET-BOT | GRN-ORG / TAN-ORG |
| 44 | #44 | UPPER FLIPPER LANE | GRN-ORG / TAN-YEL |
| 45 | #45 | RED TARGET 1 | GRN-ORG / TAN-GRN |
| 46 | #46 | RED TARGET 2 | GRN-ORG / TAN-BLU |
| 47 | #47 | RED TARGET 3 | GRN-ORG / TAN-VIO |
| 48 | #48 | BLACK HOLE TARGET | GRN-ORG / TAN-WHT |
| 49 | #49 | RED TARGET 5 | GRN-YEL / WHT-BRN |
| 50 | #50 | RED TARGET 6 | GRN-YEL / WHT-RED |
| 51 | #51 | RIGHT ORBIT | GRN-YEL / WHT-ORG |
| 52 | #52 | LEFT ORBIT | GRN-YEL / WHT-YEL |
| 53 | #53 | NOT USED | GRN-YEL / WHT-GRN |
| 54 | #54 | NOT USED | GRN-YEL / WHT-BLU |
| 55 | #55 | NOT USED | GRN-YEL / WHT-VIO |
| 56 | #56 | NOT USED | GRN-YEL / WHT-GRY |
| 57 | #57 | NOT USED | GRN-YEL / TAN-BLK |
| 58 | #58 | NOT USED | GRN-YEL / TAN-RED |
| 59 | #59 | NOT USED | GRN-YEL / TAN-ORG |
| 60 | #60 | NOT USED | GRN-YEL / TAN-YEL |
| 61 | #61 | NOT USED | GRN-YEL / TAN-BLU |
| 62 | #62 | NOT USED | GRN-YEL / TAN-BLU |
| 63 | #63 | NOT USED | GRN-YEL / TAN-VIO |
| 64 | #64 | NOT USED | GRN-YEL / TAN-WHT |
| 65 | D-1 | LEFT COIN SLOT | PNK-BRN / BLK |
| 66 | D-2 | CENTER COIN SLOT | PNK-RED / BLK |
| 67 | D-3 | RIGHT COIN SLOT | PNK-ORG / BLK |
| 68 | D-4 | FOURTH COIN SLOT | PNK-YEL / BLK |
| 69 | D-5 | FIFTH COIN SLOT | PNK-GRN / BLK |
| 70 | D-6 | NOT USED | PNK-BLU / BLK |
| 71 | D-7 | FIRE BUTTON | PNK-VIO / BLK |
| 72 | D-8 | NOT USED | PNK-GRY / BLK |
| 81 | D-12 | RIGHT FLIPPER E.O.S. | GRY-YEL / BLK |
| 82 | D-12 | RIGHT FLIPPER E.O.S. | GRY-YEL / BLK |
| 83 | D-10 | LEFT FLIPPER E.O.S. | GRY-RED / BLK |
| 84 | D-10 | LEFT FLIPPER E.O.S. | GRY-RED / BLK |
| 85 | D-16 | NOT USED | GRY-BLK / BLK |
| 86 | D-16 | NOT USED | GRY-BLK / BLK |
| 87 | D-14 | NOT USED | GRY-BLU / BLK |
| 88 | D-14 | NOT USED | GRY-BLU / BLK |
| -7 | D-17 | TILT PENDULUM | LGN-BRN / BLK |
| -6 | D-18 | SLAM TILT | LGN-RED / BLK |
| -5 | D-19 | TICKET NOTCH | LGN-ORG / BLK |
| -4 | D-20 | NOT USED | LGN-YEL / BLK |
