# Stern Shrek (2008) — the ROM's own service-test names (visual reading of retained DMD frames)

Status: **read from the harness's retained 128x32 DMD frames by eye; not independently reviewed.** Every name below is a curator's reading of the frame whose pixel SHA-256 the runtime summary records, so a misreading cannot change those hashes. The frames were read on contact sheets that upscale each frame three times without filtering.

## Envelope

| Field | Value |
| --- | --- |
| Drivers | `shr_130` (Shrek V1.3) and `shr_141` (Shrek V1.41) |
| ROM archives | `shr_130.zip` (member `shr_130.bin`, 29,034,532 bytes, CRC `0c4efde5`, SHA-1 `58e156a43fef983d48f6676e8d65fb30d45f8ec3`, both matching pinned `sam.c`) and `shr_141.zip` (member `shr_141.bin`, 29,708,944 bytes, CRC `362f3a3b`, SHA-1 `3de2cc7ddafaf818216a56d33314e08241d61bf0`; pinned `sam.c` lists CRC `f4f847ce` and SHA-1 `d28f9186bb04036e9ff56d540e70a50f0816051b` for the same size, so the retained V1.41 image is a different dump from the one PinMAME pins) |
| Emulator | `pinmame64.dll` built from PinMAME revision `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, SHA-256 `8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5` |
| Runs | fresh isolated state directories; service menu entered with the named Back key and Select presses; scenarios `tools/harness-scenarios/stern/nba-2009-switch-test-sweep.json`, `nba-2009-coil-sweep.json` and `nba-2009-lamp-sweep.json` (game-agnostic S.A.M. sweeps) |
| Retained | raw runs and frames under the working root's `review-artifacts/shrek-2008/harness/`, sealed by `tools/build_external_evidence_manifest.py`; summaries in `evidence/runtime/sam/shrek-shr_*-*.json` |

The two firmware revisions draw the same frame, pixel for pixel, at every switch, coil and lamp test position below; they differ only in the version text of the power-up and service-menu screens (`SHREK / U.S.A. V1.3 / ENGLISH` and `SHREK / U.S.A. V1.41 / ENGLISH`) and in one `shr_130` frame for public 81 whose switch grid was captured with the marker blinked off (its text is the same).

## Switch test, matrix switches 1–64

Each row is the frame captured while the public address was held at 1. The third display line reads `LAST SW. #n`; the fourth prints the drive and return wire colours (the drive colour is shared by each run of 16 switches and the return colour by every switch at the same position in its run). With every switch at 0 the test prints `NONE`.

| Public | Name the ROM prints | Drive / return wires |
| ---: | --- | --- |
| 1 | BALL SAVER UP | GRN-BRN / WHT-BRN |
| 2 | BALL SAVER DOWN | GRN-BRN / WHT-RED |
| 3 | LEFT ORBIT S/U | GRN-BRN / WHT-ORG |
| 4 | R. 2-BANK BOTTOM | GRN-BRN / WHT-YEL |
| 5 | R. 2-BANK TOP | GRN-BRN / WHT-GRN |
| 6 | LT NEWTON ROLLOVER | GRN-BRN / WHT-BLU |
| 7 | RT NEWTON ROLLOVER | GRN-BRN / WHT-VIO |
| 8 | GODMOTHER TARGET | GRN-BRN / WHT-GRY |
| 9 | 1-BANK DROP TARGET | GRN-BRN / TAN-BLK |
| 10 | FIONA TARGET | GRN-BRN / TAN-RED |
| 11 | SWITCH #11 | GRN-BRN / TAN-ORG |
| 12 | SWITCH #12 | GRN-BRN / TAN-YEL |
| 13 | SWAMP EJECT | GRN-BRN / TAN-GRN |
| 14 | SWITCH #14 | GRN-BRN / TAN-BLU |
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
| 25 | LEFT RETURN | GRN-RED / TAN-BLK |
| 26 | LEFT SLING | GRN-RED / TAN-RED |
| 27 | RIGHT SLING | GRN-RED / TAN-ORG |
| 28 | RIGHT RETURN | GRN-RED / TAN-YEL |
| 29 | RIGHT OUTLANE | GRN-RED / TAN-GRN |
| 30 | TOP BUMPER | GRN-RED / TAN-BLU |
| 31 | RIGHT BUMPER | GRN-RED / TAN-VIO |
| 32 | BOTTOM BUMPER | GRN-RED / TAN-WHT |
| 33 | LEFT RAMP MADE | GRN-ORG / WHT-BRN |
| 34 | SWITCH #34 | GRN-ORG / WHT-RED |
| 35 | CASTLE GUARD | GRN-ORG / WHT-ORG |
| 36 | SWITCH #36 | GRN-ORG / WHT-YEL |
| 37 | SWITCH #37 | GRN-ORG / WHT-GRN |
| 38 | SWITCH #38 | GRN-ORG / WHT-BLU |
| 39 | RIGHT ORBIT SPINNER | GRN-ORG / WHT-VIO |
| 40 | PINOCCHIO RETURN | GRN-ORG / WHT-GRY |
| 41 | 3 BANK BOT | GRN-ORG / TAN-BLK |
| 42 | 3 BANK MID | GRN-ORG / TAN-RED |
| 43 | 3 BANK TOP | GRN-ORG / TAN-ORG |
| 44 | BABY 4 (BOT) | GRN-ORG / TAN-YEL |
| 45 | BABY 3 | GRN-ORG / TAN-GRN |
| 46 | BABY 2 | GRN-ORG / TAN-BLU |
| 47 | BABY 1 (TOP) | GRN-ORG / TAN-VIO |
| 48 | SNEAK RAMP | GRN-ORG / TAN-WHT |
| 49 | MAGIC MIRROR | GRN-YEL / WHT-BRN |
| 50 | MINI MAN TARGET | GRN-YEL / WHT-RED |
| 51 | MINI SHREK TARGET | GRN-YEL / WHT-ORG |
| 52 | MINI RIGHT ORBIT | GRN-YEL / WHT-YEL |
| 53 | MINI LEFT ORBIT | GRN-YEL / WHT-GRN |
| 54 | MINI RAMP | GRN-YEL / WHT-BLU |
| 55 | MINI TROUGH | GRN-YEL / WHT-VIO |
| 56 | SWITCH #56 | GRN-YEL / WHT-GRY |
| 57 | RIGHT ORBIT | GRN-YEL / TAN-BLK |
| 58 | SWITCH #58 | GRN-YEL / TAN-RED |
| 59 | SWITCH #59 | GRN-YEL / TAN-ORG |
| 60 | SWITCH #60 | GRN-YEL / TAN-YEL |
| 61 | SWITCH #61 | GRN-YEL / TAN-GRN |
| 62 | SWITCH #62 | GRN-YEL / TAN-BLU |
| 63 | SWITCH #63 | GRN-YEL / TAN-VIO |
| 64 | MERLIN EJECT | GRN-YEL / TAN-WHT |

## Switch test, dedicated switches

| Public held | Display while held (name / LAST SW line / wires) |
| ---: | --- |
| 65 | LEFT COIN SLOT / LAST SW. D-1 / PNK-BRN / BLK |
| 66 | CENTER COIN SLOT / LAST SW. D-2 / PNK-RED / BLK |
| 67 | RIGHT COIN SLOT / LAST SW. D-3 / PNK-ORG / BLK |
| 68 | FOURTH COIN SLOT / LAST SW. D-4 / PNK-YEL / BLK |
| 69 | FIFTH COIN SLOT / LAST SW. D-5 / PNK-GRN / BLK |
| 70 | DEDICATED SW. #6 / LAST SW. D-6 / PNK-BLU / BLK |
| 71 | L. POST SAVE / LAST SW. D-7 / PNK-VIO / BLK |
| 72 | R. POST SAVE / LAST SW. D-8 / PNK-GRY / BLK |
| 81 | RIGHT FLIPPER E.O.S. / LAST SW. D-12 / GRY-YEL / BLK |
| 82 | RIGHT FLIPPER E.O.S. / LAST SW. D-12 / GRY-YEL / BLK |
| 83 | LEFT FLIPPER E.O.S. / LAST SW. D-10 / GRY-RED / BLK |
| 84 | LEFT FLIPPER E.O.S. / LAST SW. D-10 / GRY-RED / BLK |
| 85 | U.R. FLIPPER E.O.S. / LAST SW. D-16 / GRY-BLK / BLK |
| 86 | U.R. FLIPPER E.O.S. / LAST SW. D-16 / GRY-BLK / BLK |
| 87 | U.L. FLIPPER E.O.S. / LAST SW. D-14 / GRY-BLU / BLK |
| 88 | U.L. FLIPPER E.O.S. / LAST SW. D-14 / GRY-BLU / BLK |
| -7 | TILT PENDULUM / LAST SW. D-17 / LGN-BRN / BLK |
| -6 | SLAM TILT / LAST SW. D-18 / LGN-RED / BLK |
| -5 | TICKET NOTCH / LAST SW. D-19 / LGN-ORG / BLK |
| -4 | DEDICATED SW. #20 / LAST SW. D-20 / LGN-YEL / BLK |

Holding 82, 84, 86 or 88 (the flipper buttons D-11, D-9, D-15, D-13) shows the EOS of its pair, with both grid cells marked, because pinned PinMAME's `samswitch_r` copies each flipper button bit into its EOS bit as the CPU reads the dedicated word; the cabinet buttons themselves print no name.

## Single Coil Test

The selector visits 31 positions in this order and wraps to #1 at the 32nd: #1–#19, #21, #23, #25–#32, then two auxiliary positions. It skips #20 (the Donkey stepper drive, which has its own Donkey Motor Test), #22 (printed NOT USED in the manual) and #24 (the optional coil). SELECT fires the displayed coil; at every numbered position the public solenoid whose number equals the displayed `#n` changed, and nothing else.

| `#` | Name the ROM prints | Power / control wires printed |
| ---: | --- | --- |
| 1 | TROUGH UP-KICKER | YEL-VIO / BRN-BLK |
| 2 | AUTO LAUNCH | YEL-VIO / BRN-RED |
| 3 | 4-BANK DROP TARGET | YEL-VIO / BRN-BLK (the manual's coil chart prints BRN-ORG) |
| 4 | BALL SAVER DOWN | YEL-VIO / BRN-YEL |
| 5 | MERLIN EJECT | YEL-VIO / BRN-GRN |
| 6 | 1-BANK DROP TARGET | YEL-VIO / BRN-BLU |
| 7 | LEFT SLINGSHOT | YEL-VIO / BRN-VIO |
| 8 | RIGHT SLINGSHOT | YEL-VIO / BRN-GRY |
| 9 | BOTTOM BUMPER | YEL-VIO / BLU-BRN |
| 10 | RIGHT BUMPER | YEL-VIO / BLU-RED |
| 11 | TOP BUMPER | YEL-VIO / BLU-ORG |
| 12 | BALL SAVER UP | YEL-VIO / BLU-YEL |
| 13 | SWAMP EJECT | YEL-VIO / BLU-GRN |
| 14 | UPPER LEFT FLIPPER | BLU-YEL / BLU-BLK |
| 15 | LEFT FLIPPER | GRY-YEL / ORG-GRY |
| 16 | RIGHT FLIPPER | BLU-YEL / ORG-VIO |
| 17 | LEFT MINI FLIPPER | BRN / VIO-BRN |
| 18 | RIGHT MINI FLIPPER | BRN / VIO-RED |
| 19 | CASTLE GUARD | BRN / VIO-ORG |
| 21 | MINI TROUGH | BRN / VIO-GRN |
| 23 | FLASH: LOWER LEFT | ORG / VIO-BLK |
| 25 | FLASH: BACK LEFT | ORG / BLK-BRN |
| 26 | FLASH: BACK CENTER | ORG / BLK-RED |
| 27 | FLASH: BACK RIGHT | ORG / BLK-ORG |
| 28 | FLASH: MIRROR | ORG / BLK-YEL |
| 29 | FLASH: FIONA | ORG / BLK-GRN |
| 30 | FLASH: RIGHT ORBIT | ORG / BLK-BLU |
| 31 | FLASH: POPS | ORG / BLK-VIO |
| 32 | FLASH: LOWER RIGHT | ORG / BLK-GRY |

The two auxiliary positions after #32 print `AUX 1: TICKET ADVANCE` / `#33` / `BRN / WHT` and `AUX 3: TICKET ENABLE` / `#35` / `BRN / ORG`; firing them changed no public solenoid.

## Single Lamp Test

Selector position *n* lights public lamp *n*; positions 81 and 82 wrap to lamps 1 and 2. Each frame prints the lamp name, `LAMP #n` and `YEL-xxx / RED-xxx`: the first colour by position within each row of eight (BRN, RED, ORG, BLK, GRN, BLU, VIO, GRY), the second by row (RED-BRN for 1–8, then RED-BLK, RED-ORG, RED-YEL, RED-GRN, RED-BLU, RED-VIO, RED-GRY, RED-WHT, and `RED` for 73–80). The mini-playfield LED-board addresses 81–128 keep the pattern they showed on entering the test throughout it.

| Lamp | Name the ROM prints |
| ---: | --- |
| 1 | START BUTTON |
| 2 | TOURNAMENT START BUTTON |
| 3 | SHREK |
| 4 | FIONA |
| 5 | PUSS IN BOOTS |
| 6 | GINGY |
| 7 | PRINCE CHARMING |
| 8 | DONKEY |
| 9 | (P)INBALL |
| 10 | P(I)NBALL |
| 11 | PI(N)BALL |
| 12 | PIN(B)ALL |
| 13 | PINB(A)LL |
| 14 | PINBA(L)L |
| 15 | PINBAL(L) |
| 16 | LEFT OUTLANE |
| 17 | LEFT RETURN |
| 18 | TELL A LIE |
| 19 | BRIDGE TO FIONA |
| 20 | DINNER THEATRE |
| 21 | WRESTLING MATCH |
| 22 | POTION PROBLEMS |
| 23 | OGRES ARE ONIONS |
| 24 | (1) |
| 25 | (2) |
| 26 | (3) |
| 27 | RIGHT RETURN |
| 28 | RIGHT OUTLANE |
| 29 | SWAMP |
| 30 | PINBALL |
| 31 | MULTIBALL |
| 32 | FIONA JACKPOT |
| 33 | FAIRY GODMOTHER |
| 34 | RIGHT NEWTON JACKPOT |
| 35 | BABY 1 (TOP) |
| 36 | BABY 2 |
| 37 | BABY 3 |
| 38 | BABY 4 (BOT) |
| 39 | LEFT ORBIT PUSS |
| 40 | LEFT ORBIT JACKPOT |
| 41 | PINOCCHIO LIES |
| 42 | SKILL SHOT |
| 43 | 200K |
| 44 | 300K |
| 45 | 400K |
| 46 | 500K |
| 47 | REPAY YOUR DEBT |
| 48 | VILLIANS |
| 49 | 3 LITTLE PIGS |
| 50 | UN-HAPPY HOUR |
| 51 | ONCE UPON A TIME |
| 52 | DRAGON MULTIBALL |
| 53 | EXTRA BALL |
| 54 | LEFT NEWTON JACKPOT |
| 55 | PUSS IN BOOTS JACKPOT |
| 56 | 3 BANK TOP |
| 57 | 3 BANK MID |
| 58 | 3 BANK BOT |
| 59 | NOT USED #59 |
| 60 | NOT USED #60 |
| 61 | BOTTOM & TOP BUMPERS |
| 62 | MERLIN |
| 63 | DONKEY |
| 64 | SHOOT AGAIN |
| 65 | RIGHT ORBIT GINGY |
| 66 | RIGHT ORBIT JACKPOT |
| 67 | SPINNER |
| 68 | MINI SHOOT AGAIN |
| 69 | BALL SAVER POST |
| 70 | DONKEY SPOT LIGHT |
| 71–80 | NOT USED #71 … NOT USED #80 (each prints its own number) |

Lamp 22 prints POTION PROBLEMS where the manual's lamp grid prints COOKIE CRUMBLES; the IPDB playfield photograph (image 22 of machine 5301) shows the insert between WRESTLING MATCH and OGRES ARE ONIONS reading "Potion Problems". Lamp 48 prints VILLIANS where the grid prints RALLY THE VILLIANS [MIRROR].
