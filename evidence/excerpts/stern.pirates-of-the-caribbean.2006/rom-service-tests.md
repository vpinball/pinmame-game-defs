# The ROM's own service-test names (visual reading of retained DMD frames)

Read by eye from the harness's retained 128x32 DMD frames; not independently reviewed. Each reading is pinned to its frame's pixel SHA-256 in the runtime summaries.

| Field | Value |
| --- | --- |
| Driver | `potc_600af`; the power-up screen reads `PIRATES / U.S.A. V6.0 / ENGLISH, FRANCAIS` |
| ROM archive | `potc_600af.zip` (member `potc0600af.bin`, 28,126,016 bytes, CRC `39a51873`, SHA-1 `9597d356a3283c5a4e488a399196a51bf5ed16ca`, both as pinned `sam.c` lists them) |
| Emulator | `pinmame64.dll` built from PinMAME revision `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, SHA-256 `8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5` |
| Runs | fresh isolated state directories; scenarios `tools/harness-scenarios/stern/nba-2009-switch-test-sweep.json`, `nba-2009-coil-sweep.json` and `nba-2009-lamp-sweep.json` (game-agnostic S.A.M. sweeps) |
| Retained | `review-artifacts/stern/pirates-of-the-caribbean-2006/harness-2026-12-25/` under the working root; summaries in `evidence/runtime/sam/pirates-of-the-caribbean-potc_600af-*-sweep.json` |

## Switch test, matrix switches 1-64

Each row is the frame captured while the public address was held at 1. The third display line reads `LAST SW. #n`. An address the ROM has no name for prints `SWITCH #n`.

| Public | Name the ROM prints | Drive / return wires |
| ---: | --- | --- |
| 1 | LEFT LANE | GRN-BRN / WHT-BRN |
| 2 | RIGHT LANE | GRN-BRN / WHT-RED |
| 3 | HIT CHEST | GRN-BRN / WHT-ORG |
| 4 | PLUNDER EXIT | GRN-BRN / WHT-YEL |
| 5 | SWITCH #5 | GRN-BRN / WHT-GRN |
| 6 | CHEST LOCK | GRN-BRN / WHT-BLU |
| 7 | SWITCH #7 | GRN-BRN / WHT-VIO |
| 8 | LEFT ORBIT | GRN-BRN / WHT-GRY |
| 9 | TOP CENTER VUK | GRN-BRN / TAN-BLK |
| 10 | LEFT RAMP ENTER | GRN-BRN / TAN-RED |
| 11 | PLUNDER ENTER | GRN-BRN / TAN-ORG |
| 12 | LEFT TOP LANE | GRN-BRN / TAN-YEL |
| 13 | MIDDLE TOP LANE | GRN-BRN / TAN-GRN |
| 14 | RIGHT TOP LANE | GRN-BRN / TAN-BLU |
| 15 | TOURNAMENT START | GRN-BRN / TAN-VIO |
| 16 | START BUTTON | GRN-BRN / TAN-WHT |
| 17 | SWITCH #17 | GRN-RED / WHT-BRN |
| 18 | TROUGH #4 (L) | GRN-RED / WHT-RED |
| 19 | TROUGH #3 | GRN-RED / WHT-ORG |
| 20 | TROUGH #2 | GRN-RED / WHT-YEL |
| 21 | TROUGH #1 (R) | GRN-RED / WHT-GRN |
| 22 | TROUGH JAM | GRN-RED / WHT-BLU |
| 23 | SHOOTER LANE | GRN-RED / WHT-VIO |
| 24 | LEFT OUTLANE | GRN-RED / WHT-GRY |
| 25 | LEFT INLANE | GRN-RED / TAN-BLK |
| 26 | LEFT SLING | GRN-RED / TAN-RED |
| 27 | RIGHT SLING | GRN-RED / TAN-ORG |
| 28 | RIGHT INLANE | GRN-RED / TAN-YEL |
| 29 | RIGHT OUTLANE | GRN-RED / TAN-GRN |
| 30 | LEFT BUMPER | GRN-RED / TAN-BLU |
| 31 | RIGHT BUMPER | GRN-RED / TAN-VIO |
| 32 | BOTTOM BUMPER | GRN-RED / TAN-WHT |
| 33 | SWITCH #33 | GRN-ORG / WHT-BRN |
| 34 | SWITCH #34 | GRN-ORG / WHT-RED |
| 35 | SWITCH #35 | GRN-ORG / WHT-ORG |
| 36 | SWITCH #36 | GRN-ORG / WHT-YEL |
| 37 | LOWER LEFT TARGET | GRN-ORG / WHT-GRN |
| 38 | SWITCH #38 | GRN-ORG / WHT-BLU |
| 39 | LOWER RIGHT TARGET | GRN-ORG / WHT-VIO |
| 40 | SWITCH #40 | GRN-ORG / WHT-GRY |
| 41 | SWITCH #41 | GRN-ORG / TAN-BLK |
| 42 | PLUNDER TARGET #1 | GRN-ORG / TAN-RED |
| 43 | PLUNDER TARGET #2 | GRN-ORG / TAN-ORG |
| 44 | PLUNDER TARGET #3 | GRN-ORG / TAN-YEL |
| 45 | PLUNDER TARGET #4 | GRN-ORG / TAN-GRN |
| 46 | PLUNDER TARGET #5 | GRN-ORG / TAN-BLU |
| 47 | PLUNDER TARGET #6 | GRN-ORG / TAN-VIO |
| 48 | SWITCH #48 | GRN-ORG / TAN-WHT |
| 49 | KRAKEN MADE | GRN-YEL / WHT-BRN |
| 50 | PIRATE 1 (LEFT) | GRN-YEL / WHT-RED |
| 51 | PIRATE 2 | GRN-YEL / WHT-ORG |
| 52 | PIRATE 3 | GRN-YEL / WHT-YEL |
| 53 | PIRATE 4 | GRN-YEL / WHT-GRN |
| 54 | PIRATE 5 | GRN-YEL / WHT-BLU |
| 55 | PIRATE 6 (RIGHT) | GRN-YEL / WHT-VIO |
| 56 | POP EJECT | GRN-YEL / WHT-GRY |
| 57 | JACK SCOOP EXIT | GRN-YEL / TAN-BLK |
| 58 | RIGHT ORBIT | GRN-YEL / TAN-RED |
| 59 | SWITCH #59 | GRN-YEL / TAN-ORG |
| 60 | SKILL HOLE MADE | GRN-YEL / TAN-YEL |
| 61 | SHIP MADE | GRN-YEL / TAN-GRN |
| 62 | SHIP SUNK | GRN-YEL / TAN-BLU |
| 63 | SHIP HOME | GRN-YEL / TAN-VIO |
| 64 | SWITCH #64 | GRN-YEL / TAN-WHT |

## Switch test, dedicated switches

The third display line reads `LAST SW. D-n`, and the last one ends in `BLK`. Holding either address of a flipper pair shows the end-of-stroke switch.

| Public | Name the ROM prints | Number | Wire |
| ---: | --- | --- | --- |
| 65 | LEFT COIN SLOT | D-1 | PNK-BRN |
| 66 | CENTER COIN SLOT | D-2 | PNK-RED |
| 67 | RIGHT COIN SLOT | D-3 | PNK-ORG |
| 68 | FOURTH COIN SLOT | D-4 | PNK-YEL |
| 69 | FIFTH COIN SLOT | D-5 | PNK-GRN |
| 70 | DEDICATED SW. #6 | D-6 | PNK-BLU |
| 71 | L. POST SAVE | D-7 | PNK-VIO |
| 72 | R. POST SAVE | D-8 | PNK-GRY |
| 81 | RIGHT FLIPPER E.O.S. | D-12 | GRY-YEL |
| 82 | RIGHT FLIPPER E.O.S. | D-12 | GRY-YEL |
| 83 | LEFT FLIPPER E.O.S. | D-10 | GRY-RED |
| 84 | LEFT FLIPPER E.O.S. | D-10 | GRY-RED |
| 85 | DEDICATED SW. #16 | D-16 | GRY-BLK |
| 86 | DEDICATED SW. #16 | D-16 | GRY-BLK |
| 87 | DEDICATED SW. #14 | D-14 | GRY-BLU |
| 88 | DEDICATED SW. #14 | D-14 | GRY-BLU |
| -7 | TILT PENDULUM | D-17 | LGN-BRN |
| -6 | SLAM TILT | D-18 | LGN-RED |
| -5 | TICKET NOTCH | D-19 | LGN-ORG |
| -4 | DEDICATED SW. #20 | D-20 | LGN-YEL |

## Single coil test

SELECT at each position fired the public solenoid with the number on display, and no other; positions 33 to 35 changed no public solenoid. The selector leaves out 7, 8, 12, 13, 14, 17 and 24.

| Number | Name the ROM prints | Power / control wires |
| ---: | --- | --- |
| 1 | TROUGH UP-KICKER | YEL-VIO / BRN-BLK |
| 2 | AUTO LAUNCH | YEL-VIO / BRN-RED |
| 3 | TOP CENTER VUK | YEL-VIO / BRN-ORG |
| 4 | CHEST LID | YEL-VIO / BRN-YEL |
| 5 | RAISE SAILS | YEL-VIO / BRN-GRN |
| 6 | PLUNDER DISK MOTOR | BRN / BRN-BLU |
| 9 | LEFT BUMPER | YEL-VIO / BLU-BRN |
| 10 | RIGHT BUMPER | YEL-VIO / BLU-RED |
| 11 | BOTTOM BUMPER | YEL-VIO / BLU-ORG |
| 15 | LEFT FLIPPER | GRY-YEL / ORG-GRY |
| 16 | RIGHT FLIPPER | BLU-YEL / ORG-VIO |
| 18 | POP BUMPER EJECT | BRN / VIO-RED |
| 19 | CHEST KICKER | BRN / VIO-ORG |
| 20 | FLASH: CHEST | ORG / VIO-GRN |
| 21 | SHIP MOTOR | BRN / VIO-GRN |
| 22 | FLASH: REAR CENTER (X2) | ORG / VIO-BLU |
| 23 | PLUNDER PIN | BRN / VIO-BLK |
| 25 | LEFT SLINGSHOT | BRN / BLK-BRN |
| 26 | RIGHT SLINGSHOT | BRN / BLK-RED |
| 27 | SHIP MOTOR RELAY | BRN / BLK-ORG |
| 28 | LOWER SAILS LATCH | BRN / BLK-YEL |
| 29 | SHIP PIN | BRN / BLK-GRN |
| 30 | FLASH: BACK RIGHT (X3) | ORG / BLK-BLU |
| 31 | FLASH: BACK LEFT | ORG / BLK-VIO |
| 32 | FLASH: SHIP | ORG / BLK-GRY |
| 33 | AUX 1: TICKET ADVANCE | BRN / WHT |
| 34 | AUX 2: TICKET METER | BRN / RED |
| 35 | AUX 3: TICKET ENABLE | BRN / ORG |

The ROM prints VIO-GRN for coil 20, where the manual's chart prints VIO-WHT; VIO-GRN is also coil 21's control wire on both. All the other wires agree with the chart.

## Single lamp test

| Number | Name the ROM prints | Column / row wires |
| ---: | --- | --- |
| 1 | START BUTTON | YEL-BRN / RED-BRN |
| 2 | TOURNAMENT START BUTTON | YEL-RED / RED-BRN |
| 3 | SHOOT AGAIN | YEL-ORG / RED-BRN |
| 4 | LEFT OUTLANE | YEL-BLK / RED-BRN |
| 5 | LEFT INLANE | YEL-GRN / RED-BRN |
| 6 | RIGHT INLANE | YEL-BLU / RED-BRN |
| 7 | RIGHT OUTLANE | YEL-VIO / RED-BRN |
| 8 | FOUR WINDS (X2) | YEL-GRY / RED-BRN |
| 9 | COMPASS - NORTH | YEL-BRN / RED-BLK |
| 10 | COMPASS - SWORD FIGHT | YEL-RED / RED-BLK |
| 11 | COMPASS - DAVY JONES | YEL-ORG / RED-BLK |
| 12 | COMPASS - EAST | YEL-BLK / RED-BLK |
| 13 | COMPASS - HEART SJP | YEL-GRN / RED-BLK |
| 14 | COMPASS - ALL PIRATES | YEL-BLU / RED-BLK |
| 15 | COMPASS - SOUTH | YEL-VIO / RED-BLK |
| 16 | COMPASS - PORT ROYAL | YEL-GRY / RED-BLK |
| 17 | COMPASS - KRAKEN | YEL-BRN / RED-ORG |
| 18 | COMPASS - WEST | YEL-RED / RED-ORG |
| 19 | COMPASS - JACK/MONKEY | YEL-ORG / RED-ORG |
| 20 | COMPASS - SHIP SUNK | YEL-BLK / RED-ORG |
| 21 | RIGHT BONUS TREASURE | YEL-GRN / RED-ORG |
| 22 | LEFT SIDE LANE ARROW | YEL-BLU / RED-ORG |
| 23 | SHIP JACKPOT | YEL-VIO / RED-ORG |
| 24 | (H)EART | YEL-GRY / RED-ORG |
| 25 | DAVY JONES | YEL-BRN / RED-YEL |
| 26 | TIMED BALL LOCK | YEL-RED / RED-YEL |
| 27 | POP BUMPER (X3) | YEL-ORG / RED-YEL |
| 28 | LEFT ORBIT ARROW | YEL-BLK / RED-YEL |
| 29 | LEFT ORBIT JACKPOT | YEL-GRN / RED-YEL |
| 30 | RIGHT ORBIT JACKPOT | YEL-BLU / RED-YEL |
| 31 | RIGHT SPECIAL | YEL-VIO / RED-YEL |
| 32 | H(E)ART | YEL-GRY / RED-YEL |
| 33 | BACKPANEL #1 (L) | YEL-BRN / RED-GRN |
| 34 | BACKPANEL #2 | YEL-RED / RED-GRN |
| 35 | BACKPANEL #3 | YEL-ORG / RED-GRN |
| 36 | BACKPANEL #4 | YEL-BLK / RED-GRN |
| 37 | BACKPANEL #5 | YEL-GRN / RED-GRN |
| 38 | BACKPANEL #6 | YEL-BLU / RED-GRN |
| 39 | BACKPANEL #7 (R) | YEL-VIO / RED-GRN |
| 40 | HE(A)RT | YEL-GRY / RED-GRN |
| 41 | PIRATE 6 | YEL-BRN / RED-BLU |
| 42 | LEFT SPECIAL | YEL-RED / RED-BLU |
| 43 | LEFT BONUS TREASURE | YEL-ORG / RED-BLU |
| 44 | CHEST ARROW | YEL-BLK / RED-BLU |
| 45 | LEFT RAMP ARROW | YEL-GRN / RED-BLU |
| 46 | PORT ROYAL | YEL-BLU / RED-BLU |
| 47 | TORTUGA | YEL-VIO / RED-BLU |
| 48 | HEA(R)T | YEL-GRY / RED-BLU |
| 49 | PIRATE 1 | YEL-BRN / RED-VIO |
| 50 | PIRATE 2 | YEL-RED / RED-VIO |
| 51 | PIRATE 3 | YEL-ORG / RED-VIO |
| 52 | PIRATE 4 | YEL-BLK / RED-VIO |
| 53 | PIRATE 5 | YEL-GRN / RED-VIO |
| 54 | HEART MULTIBALL | YEL-BLU / RED-VIO |
| 55 | KE(Y) | YEL-VIO / RED-VIO |
| 56 | HEAR(T) | YEL-GRY / RED-VIO |
| 57 | SCOOP ARROW | YEL-BRN / RED-GRY |
| 58 | (J)ACK | YEL-RED / RED-GRY |
| 59 | J(A)CK | YEL-ORG / RED-GRY |
| 60 | JA(C)K | YEL-BLK / RED-GRY |
| 61 | JAC(K) | YEL-GRN / RED-GRY |
| 62 | (K)EY | YEL-BLU / RED-GRY |
| 63 | K(E)Y | YEL-VIO / RED-GRY |
| 64 | HEART 1 | YEL-GRY / RED-GRY |
| 65 | SHIP ARROW | YEL-BRN / RED-WHT |
| 66 | INTERCEPTOR | YEL-RED / RED-WHT |
| 67 | DAUNTLESS | YEL-ORG / RED-WHT |
| 68 | EDINBURGH TRADER | YEL-BLK / RED-WHT |
| 69 | TERPSICHORE | YEL-GRN / RED-WHT |
| 70 | AWARD COMPASS | YEL-BLU / RED-WHT |
| 71 | RIGHT ORBIT ARROW | YEL-VIO / RED-WHT |
| 72 | HEART 2 | YEL-GRY / RED-WHT |
| 73 | KRAKEN MOUTH | YEL-BRN / RED |
| 74 | CENTER ARROW | YEL-RED / RED |
| 75 | CENTER JACKPOT | YEL-ORG / RED |
| 76 | EXTRA BALL | YEL-BLK / RED |
| 77 | LIARS DICE | YEL-GRN / RED |
| 78 | LEFT TOP LANE | YEL-BLU / RED |
| 79 | MIDDLE TOP LANE | YEL-VIO / RED |
| 80 | RIGHT TOP LANE | YEL-GRY / RED |

## Ship test (diagnostics menu icon GAME)

The frame shows the two limit switches with a box around each number; the box is lit while the ROM reads the switch closed. The run went through the cycle twice with the same result.

| State set by the host | Frame | Public solenoids |
| --- | --- | --- |
| 63 at 1, 62 at 0 | `SHIP TEST` / `63 SHIP HOME` (lit) / `62 SHIP SUNK` / `SELECT: SINK SHIP` | none |
| SELECT pressed, then 63 and 62 at 0 | `SHIP TEST` / `63 SHIP HOME` / `62 SHIP SUNK` / `SELECT: RAISE SHIP` | 5 comes on with 21 and 27; 28 comes on while 5 is on and goes off after it; 21 and 27 stay on |
| 62 at 1 | `62 SHIP SUNK` (lit) / `SELECT: RAISE SHIP` | 21 and 27 go off |
| SELECT pressed, then both at 0 | both unlit / `SELECT: RAISE SHIP` | 21 alone, without 27 |
| 63 at 1 | `63 SHIP HOME` (lit) / `SELECT: SINK SHIP` | 21 goes off and 5 pulses |
