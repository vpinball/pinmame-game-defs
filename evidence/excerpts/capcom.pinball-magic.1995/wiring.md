# Wiring diagrams PB-1

`Capcom_1995_Pinball_Magic_Manual.pdf`, PDF pages 190-197: sheets 7 to 10 of "PB-1 WIRING", drawn 8/22/95, ECN 327. Each sheet covers two pages. Names are literal, misspellings included.

## Sheet 7, solenoids, motors and flashers (PDF pages 190 and 191)

Output, wire and driver board pin. The ROM prints the same wires and pins and two connector numbers for each (`service-tests.md`).

- J14: S1 BRN/BLK 1, S2 BRN/RED 2, S3 BRN/ORG 3, S4 BRN/YEL 4, S5 BRN/GRN 5, S6 BRN/BLU 6, S7 BRN/VIO 7, S8 BRN/GRY 9 (backbox knocker).
- J17: S9 GRN/BRN 1, S10 GRN/RED 2. J18: S11 GRN/ORG 3, S12 GRN/YEL 4, S13 GRN/BLK 5, S14 GRN/BLU 7, S15 GRN/VIO 8, S16 GRN/GRY 9.
- J21: S17 VIO/BRN 1, S18 VIO/RED 2, S19 VIO/ORG 3, S20 VIO/YEL 4, drawn with two coils, and S24 VIO/GRY 9, a lamp on the playfield.
- J25: S26 GRY/RED 2, S27 GRY/ORG 3, S28 GRY/YEL 5, S29 GRY/GRN 6, S30 GRY/BLU 7, S31 GRY/VIO 8, S32 GRY/BLK 9, lamps on the playfield.
- Backbox lamps: J20 with S21 VIO/GRN 5, S22 VIO/BLU 6, S23 VIO/BLK 8, S24 VIO/GRY 9; J24 with S25 GRY/BRN 1, S27 3, S28 5, S32 9.
- Power board: flippers J10 pin 2 GRY/RED and pin 6 GRY/GRN; coils J13 pin 1 VIO/BRN and pin 3 VIO/RED; magnet J13 pin 5 VIO/ORG; motors J13 pin 9 YEL; flashers J18 pins 1 and 3 RED; backbox J20 pin 1 RED.

So S24, S27, S28 and S32 each feed a lamp on the playfield and one in the backbox; S21, S22, S23 and S25 only one in the backbox.

## Sheet 8, playfield switches (PDF pages 192 and 193)

| Switch board connector | Switches | Names | Key pin |
| --- | --- | --- | ---: |
| J1 | 17-24 | 17 MIRACULOUS SAVE, 18 L INLANE, 19 L SLINGSHOT, 20 L FLPR EOS, 21 R FLPR EOS, 22 R SLINGSHOT, 23 R INLANE, 24 R OUTLANE | 8 |
| J2 | 25-32 | 25 LOCK 1 (OPTO), 26 LOCK 2 (OPTO), 27 LOCK 3 (OPTO), 28 GENIE 1 (OPTO), 29 GENIE 2 (OPTO), 30 GENIE 3 (OPTO), 31 BONUS, 32 UNUSED | 7 |
| J3 | 33-40 | 33 SHOOTER, 34 PRESTO, 35 VANISH (OPTO), 36 DROPHOLE TOP, 37 DROPHOLE BOT, 38 ORBIT-RIGHT, 39 UNUSED, 40 ORBIT-CENTER | 5 |
| J4 | 41-48 | 41 DROP C, 42 DROP I, 43 DROP G, 44 DROP A, 45 DROP M, 46 UPPER SLINGSHOT, 47 UNUSED, 48 UNUSED | 6 |
| J5 | 49-56 | 49 RAMP N, 50 UNUSED, 51 WAND N, 52 WIREFORM N, 53 UNUSED, 54 UNUSED, 55 UNUSED, 56 UNUSED | 4 |
| J6 | 57-64 | 57 LIFT N, 58 LIFT UP, 59 LIFT DOWN, 60 STAGE (OPTO), 61 DOOR L (OPTO), 62 DOOR R (OPTO), 63 UNUSED, 64 UNUSED | 2 |
| J7 | 65-72 | 65 CAPTIVE BALL, 66 SPINNER, 67 WAND L, 68 WAND R, 69 BUMPER, 70 STANDUP 3, 71 STANDUP 2, 72 STANDUP 1 | 3 |
| J8 | 73-80 | 73 BALL OUT, 74 TROUGH 3 (OPTO), 75 TROUGH 2 (OPTO), 76 TROUGH 1 (OPTO), 77 UNUSED, 78 UNUSED, 79 UNUSED, 80 UNUSED | 9 |

Every switch without the word OPTO, the unused ones included, is drawn as a contact that is open at rest, from C to N.O., with a 2.2K ohm resistor across it. Pin 10 of each connector is the common: BLK/BRN, BLK/RED, BLK/ORG, BLK/YEL, BLK/GRN, BLK/BLU, BLK/VIO, BLK/GRY.
The optos are the eleven of PinMAME's mask and the two doors. `NOTE: ALL OPTOS SHOWN ARE RECEIVER SIDE ONLY. TRANSMITTER POWER COMES FROM POWER BOARD J13 PINS 8-9`.

## Sheet 9, lamp matrix "A" (PDF pages 194 and 195)

Lamp numbers are column and row; public lamp = 8 x (column - 1) + row.

| Column | Lamps |
| ---: | --- |
| 1 | 11 COIN DOOR 1&2, 12 COIN DOOR 3&4, 13 START, 14 BUY-IN (CONTIUE), 15 LEFT INLANE, 16 MIRACULOUS SAVE, 17 GENIE (BOTTLE), 18 EXTRA BALL |
| 2 | 21 RIGHT OUTLANE (JINX), 22 GI 1 A&B, 23 GI 2 A&B, 24 RIGHT INLANE, 25 SHE A&B (MAGNA MARTA), 26 SHE 3 (MAGNA MARTA), 27 SHE 2 (MAGNA MARTA), 28 SHE 1 (MAGNA MARTA) |
| 3 | 31 CB 6 (LITE EXTRA BALL), 32 CB 5 (ADVANCE TRICK), 33 GI 3 A&B, 34 GI 4 A&B, 35 CB 4 (LITE SHOWTIME), 36 CB 3 (LITE SPINNER), 37 CB 2 (LITE LOOPS), 38 CB 1 (RED) |
| 4 | 41 CABALL BLUE, 42 CABALL GREEN, 43 CABALL WHITE, 44 GI 5 A&B, 45 GI 6 A&B, 46 CABALL ORANGE, 47 CABALL YELLOW, 48 CABALL RED |
| 5 | 51 HANSEN 3, 52 HANSEN 2, 53 HANSEN 1, 54 HANSEN H, 55 GI 7 A&B, 56 GI 8 A&B, 57 NOST 3, 58 NOST H |
| 6 | 61 SHAMAN 1, 62 SHAMAN 2, 63 SHAMAN 3, 64 SHAMAN H, 65 SHOOT AGAIN, 66 GI 9 A&B, 67 NOST 1, 68 NOST 2 |
| 7 | 71 JADUGAR 3, 72 JADUGAR 2, 73 JADUGAR 1, 74 JADUGAR H, 75 MYST 3, 76 MYST H, 77 GI 10 A&B, 78 GI 11 A&B |
| 8 | 81 KENZO 1, 82 KENZO 2, 83 KENZO 3, 84 KENZO H, 85 MYST 1, 86 MYST 2, 87 BALL SAVER, 88 GI 12 A&B |

`X2` stands beside 11, 12, 22, 23, 25, 33, 34, 44, 45, 55, 56, 66, 77, 78 and 88. Rows go to driver board J2: RED/BRN 1, RED/BLK 2, RED/ORG 3, RED/YEL 5, RED/GRN 6, RED/BLU 7, RED/VIO 8, RED/GRY 9.
Columns go to J7: YEL/BRN 1, YEL/RED 2, YEL/ORG 3, YEL/BLK 4, YEL/GRN 5, YEL/BLU 7, YEL/VIO 8, YEL/GRY 9. 11 to 14 stand in a frame "COIN DOOR / CABINET".

## Sheet 10, lamp matrix "B" (PDF pages 196 and 197)

Public lamp = 64 + 8 x (column - 1) + row.

| Column | Lamps |
| ---: | --- |
| 1 | 11 BB 1 A&B, 12 BB 2 A&B, 13 BB 1, 14 BB 2, 15 BB 3, 16 BB 4, 17 BB 5, 18 BB 6 |
| 2 | 21 BB 7, 22 BB 3 A&B, 23 BB 8, 24 DROP M, 25 DROP A, 26 DROP G, 27 DROP I, 28 DROP C |
| 3 | 31 MAYHEM, 32 VANISH, 33 BB 4 A&B, 34 BB 9, 35 LITE JACKPOT, 36 SLEEVE, 37 CRITIC TOP, 38 CRITIC BOT |
| 4 | 41 ALADDIN, 42 JACKPOT, 43 CRITIC, 44 BB 10, 45 BB 11, 46 STANDUP 3, 47 STANDUP 2, 48 STANDUP 1 |
| 5 | 51 RAMP LOCK 2, 52 ESCAPE, 53 RAMP LOCK 1, 54 SWORD TRICK, 55 BB 12, 56 BB 13, 57 SPINNER, 58 RINGS |
| 6 | 61 MAIN RAMP GI 1, 62 MAIN RAMP GI 2, 63 PRESTO CHANGEO GI, 64 UNUSED, 65 SHOWTIME, 66 BB 14, 67 BB 15, 68 SPOON |
| 7 | 71 SIGN 1, 72 SIGN 3, 73 SIGN 5, 74 SIGN 4, 75 SIGN 2, 76 WAND RING, 77 BB 16, 78 BB 17 |
| 8 | 81 PRESTO, 82 BB 18, 83 BB 19, 84 BB 20, 85 BB 21, 86 BB 22, 87 BB 23, 88 BB 24 |

`X2` stands beside 11, 12, 22 and 33. Rows go to driver board J5: ORG/BRN 1, ORG/RED 2, ORG/BLK 4, ORG/YEL 5, ORG/GRN 6, ORG/BLU 7, ORG/VIO 8, ORG/GRY 9.
Columns go to J10: BLU/BRN 1, BLU/RED 2, BLU/ORG 3, BLU/YEL 4, BLU/GRN 5, BLU/BLK 6, BLU/VIO 8, BLU/GRY 9. Both connectors carry the note "BB LAMPS TO DRIVER BOARD".

## Against the ROM

Names, wires and bulb counts agree with the ROM's Lamp Test except 44A and 45A: the sheet writes GI 5 A&B and GI 6 A&B with `X2`, the ROM writes GI 5 and GI 6, where every other pair has the suffix AB.
The machine has one bulb each (`playfield-photographs.md`).
