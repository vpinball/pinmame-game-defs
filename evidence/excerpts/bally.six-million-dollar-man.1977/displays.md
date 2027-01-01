# Six Million Dollar Man displays

Sources: manual PDF page 49, the A1 INSERT and MPU A4 blocks of the plug sheet W-1187-6c; page 15 (printed 10), Figure III; page 25, "Display Driver A1 (7 Used)"; page 35, the bulletin on the six-player displays.

Seven display drivers AS-2518-21 share their segment and digit lines. Each has its own latch strobe at J1 pin 15:

| driver | display | strobe from | wire |
| --- | --- | --- | --- |
| 1A1 | PLAYER 1 | A4J1-20 | 85 |
| 2A1 | PLAYER 2 | A4J1-21 | 31 |
| 3A1 | PLAYER 3 | A4J1-22 | 72 |
| 4A1 | PLAYER 4 | A4J1-23 | 67 |
| 5A1 | PLAYER 5 | A4J1-8 | 41 |
| 6A1 | PLAYER 6 | A4J4-8 | 57 |
| 7A1 | CREDIT DISPLAY | A4J1-24 | 18 |

The strobes of players 5 and 6 come from lines that other games use otherwise. PinMAME's public solenoid output 20 is the line of player 6 ([driver source](driver-source.md)).

Figure III draws player 1 to 4 down one side of the insert and player 5, the credit and match display and player 6 down the other.

> Because of the unique, Six-player nature of this game, the following display differences are normal and occur during the Self-Diagnostic Tests indicated. 1) LAMP DRIVER MODULE TEST: Fifth and sixth player displays light '000000' when feature lamps are ON, blank when feature lamps are OFF. 2) SOLENOID DRIVER MODULE TEST: Fifth and sixth player displays are blank. Sixth player display has occasional digit flicker. 3) SOUND MODULE TEST: Sixth player has occasional digit flicker. 4) STUCK SWITCH TEST: A) No stuck switches: Sixth player display has occasional digit flicker. B) Stuck switch: Fifth and sixth player display blank. Sixth display has occasional flicker.
