# Literal transcription — ROM summary, operation, game play and diagnostics

`reviewed: true`; transcribed by the curator from native 300 dpi renders and visually checked against them on 2026-12-23
`source: Instruction Manual PDF pages 2, 7-10, 12-13, 18 and 21 (printed folios 1-4, 6-7, 12, 15) and the one-page Manual Supplement for the Game Adjustment Table`

Retained renders: `external:pinmame-manuals/by-machine/williams.comet.1985/rendered-native/` and `rendered-100/`. `[...]` marks omitted text.

## ROM summary (PDF pages 2 and 7)

| ROM | Size | Type | Location | Board | Part no. |
| --- | --- | --- | --- | --- | --- |
| Game ROM 1 | 16Kx8 | 27128 | U20 | CPU | A-5343-10840 |
| Game ROM 2 | 4Kx8 | 2732 | U19 | CPU | Not Used |
| Sound ROM | 16Kx8 | 27128 | U49 | CPU | A-5343-10841 |
| Speech ROM | 4Kx8 | 2732* | U4 | Speech | A-5343-10842 |
| Speech ROM | 4Kx8 | 2732* | U5 | Speech | A-5343-10843 |
| Speech ROM | 4Kx8 | 2732* | U6 | Speech | A-5343-10844 |
| Speech ROM | 4Kx8 | 2732* | U7 | Speech | A-5343-10845 |

## Control locations and circuit boards (PDF page 8, printed folio 2)

> DIAGNOSTIC/GAME-SETTING SWITCHES. ADVANCE, AUTO-UP/MANUAL-DOWN, and HIGH-SCORE RESET switches are located on the
> inside of the coin door.
>
> THE MEMORY-PROTECT SWITCH is on the inside of the coin-door frame. This switch must be open to clear bookkeeping
> totals and to make game adjustments. It automatically opens when the coin door opens.
>
> ALL CIRCUIT BOARDS are in the backbox.
>
> THE CPU-DIAGNOSTIC SWITCH is on one edge of the CPU Board near a microprocessor (large, socketed) chip. This switch
> operates the Memory-Chip Test [...]
>
> THE SOUND DIAGNOSTIC-SWITCH is on the CPU Board near the batteries [...]
>
> CPU BOARD. Your System-9 CPU Board (D-10535) must be equipped with the ROMs specified in the ROM Summary. Only
> jumpers W2, W5, W6, W7 and W9 should be connected. [...]
>
> DISPLAY BOARDS. Use the D-10749 Master Display Board with C-8364 7-digit Slave Displays. One C-8365 4-digit Slave
> Display is also necessary.
>
> POWER-SUPPLY BOARD. Use the D-8345 board (equipped with a relay).

## Game play (PDF page 9, printed folio 3)

> Top Lanes 1-9-8-6 & Playfield Scoring Multiplier (red x2, x3, x5): Making 1-9-8-6...scores 50,000 and lights
> playfield multiplier for an adjustable timed (20 sec) interval. The following scoring can occur then: 1st ball red x2;
> 2nd ball red x3; 3rd ball red x5. Also, when Extra Ball play occurs: 4th ball red x3; 5th ball red x5.
>
> Dunk the Dummy & Bonus Multiplier (green 2x, 3x, 4x, 5x): Hitting "Dummy" drop target exposes its bullseye for a
> timed interval. Hitting bullseye, before drop target resets, advances bonus multiplier: First time—2x; second
> time—3x; third time—4x; fourth time—5x;...thereafter, scores 20,000 for each additional hit.
>
> Corkscrew: Making 4 Duck Bank...lights CORKSCREW. "Ride" the Corkscrew to collect DUCK Bonus.
>
> Funhouse: Making 4 Rabbit Bank...lights FUNHOUSE. "Drop" into Funhouse Eject hole to collect RABBIT Bonus.
>
> COMET Ride: Completing BOTH Ducks and Rabbits Banks...activates COMET ramp for higher scores, EXTRA BALLS, and
> SPECIALS. "Riding" the COMET, when lit, scores 30,000 and advances scoring to 50,000. The second COMET ride scores
> 50,000, lights 100K and EXTRA BALL. Third COMET ride scores 100K and lights EXTRA BALL. Fourth COMET ride scores 100K
> and lights SPECIAL. Each scoring advance must be achieved within its time limit, or the scoring advance resets itself
> to 30K.
>
> Cycle Jump & Playfield Multiplier: Landing in Lower Ring scores 10,000 (or 20,000, when lit). Landing in the Center
> Ring scores 20,000 (or 50,000, when lit). Landing in the Upper Ring scores 30,000 (or 200,000, when lit). Passage
> through the LEFT Flipper return lane lights all three rings. On the last ball, if x5 Playfield Multiplier is lit,
> landing in the lighted Upper Ring scores 1,000,000.
>
> Cycle Jump & Extra Ball: Completing BOTH Ducks and Rabbits Banks the 2nd time...activates the Cycle Jump for EXTRA
> BALL action: (A) Lights Lower Cycle Jump Ring for 5 sec; (B) Then, lights Center Ring for 10 sec; (C) Finally, the
> Upper Ring for 15 sec. If EXTRA BALL is not made within specified time(s), the sequence starts over again.
>
> Corkscrew & Special: Completing BOTH Ducks and Rabbits Banks the 3rd time...lights SPECIAL. "Ride" the Corkscrew to
> score the SPECIAL or the EXTRA BALL, when lit.

## Game operation (PDF page 10, printed folio 4)

> CREDIT POSTING. [...] If maximum credits* are exceeded by coin (or high score), credits are posted correctly. But the
> coin-lockout coil de-energizes until the remaining credits are below the maximum. [...]
>
> TILT. With the first closure of the ball-roll or playfield tilts, or the third* closure of the plumb-bob tilt, the
> player loses the rest of that turn. Activating the slam tilt on the coin door ends the entire game and starts the
> Game-Over Mode.
>
> END OF GAME. Match digits* appear in the Ball-In-Play display. [...]

## Game adjustments that set the feature timers (PDF pages 12-13 and the supplement)

| Function | Meaning | Factory setting |
| --- | --- | --- |
| 29 | Maximum plumb-bob tilts | 03 |
| 30 | Balls per game | 03 |
| 31 | Dunk the Dummy time | 20 s (range 10-30) |
| 32 | Cycle Jump extra-ball timing | 01 Moderate: 08/10/15 s (00 Liberal 10/15/20, 02 Conservative 05/08/10) |
| 33 | Multiple-scoring (and One Million) time | 20 s |
| 34 | Background/Attract Mode Sound; settings 00-03 also "Spot Ducks/Rabbits Double Target" On, 04-07 Off; 1x-5x "Knocker used in some fireworks" / "more fireworks" | 00 |
| 35 | Time to make "Roller-Coaster" bonus | 15 s (range 10-20) |
| 36 | Memory for "Cycle-Jump" Extra Ball shot; lit by hitting all ducks and all rabbits 2 times per game | 01 |
| 37 | Memory on "Corkscrew" Extra Ball shot | 01 |
| 38 | Memory for the three Special lamps; lit by hitting all ducks and all rabbits 3 times per game | 01 |
| 39 | "Cycle-Jump" memory and score lamps; bonus advance for bottom, middle, top ring | 00 (lamps start when turn begins; 3, 5, 10) |

Note 1 of the table: "The second factory-setting value is with jumper W5 on the CPU Board removed." The supplement says
of function 33: `This is also the time that the "ONE MILLION" scoring chance is available.` Game
play prints 5/10/15 s for the Cycle Jump sequence where the factory setting of function 32 is 08/10/15.

## Tests (PDF pages 18 and 21, printed folios 12 and 15)

> LAMP TEST [...] Test 01 should be indicated in the Credits display and all feature-lamps should flash.
>
> SOLENOID TEST [...] Test 02 should be indicated in the Credits display. The Ball-In-Play display sequences from 01
> through 25. Corresponding solenoids are pulsed. The flipper relay is de-energized with sub-test 25.
> Special solenoids (jet bumpers, kickers, etc.) are not pulsed during the Solenoid Test. Instead, you must check these
> solenoids manually [...]
> To continuously pulse a single solenoid, use MANUAL-DOWN [...]
>
> SWITCH TEST [...] 2. (From Solenoid Test) Use AUTO-UP and press ADVANCE. Test 03 should be indicated in the Credits
> display with the switch numbers sequencing in the Ball-In-Play display. As a switch number is displayed, a sound is
> produced. As a switch is opened, its number is removed from the sequence.
