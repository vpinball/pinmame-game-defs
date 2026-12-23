# Devil's Dare: harness runs

Source: sixteen LibPinMAME runs at revision 46e1a01a0f73dc5ce163d98db1ae435883ecc450, each from an empty state directory with default DIPs, mechanics off and binary output mode. Nine scenarios; seven of them ran on dvlsdre and on the sound-only dvlsdre2 with the same results. Raw traces and logs are retained outside the repository. `tools/devil_s_dare_runtime_evidence.py` recomputes every result marked "checked" from the raw traces. dvlsdrea was not run because the ROM library does not hold it.

The host set every switch. The runs show which output the ROM drives, not where a part is.

## Service tests

- Step 17 fires solenoids 1 to 9 in order while the status display shows 17 and the solenoid number (checked). After 9 it shows 10, drives lamp output 12, the ball release, and then lamp output 9, Sound 16 (12 checked).
- The lamp test drives every latch from 0 to 47, including the unfitted 8, except 12 (checked). Lamp 8 never changes in a game (checked).

## Switches and lamps (checked)

The lamps of the right bottom targets and of the three drop banks flash while their target is still to be hit and stay on after the hit. The other lamps in this table are dark before.

| switches closed in turn | result |
| --- | --- |
| 03, 13, 23, 33 | lamps 4, 5, 6, 7 in that order; the fourth also fires solenoid 4 and lights 43 |
| 02, 12, 22, 32, once each | lamps 44, 45, 46, 47 start flashing in that order |
| 46, then 45 | lamp 41, then lamp 17 |
| 16 with lamp 43 lit | a burst of pulses on solenoid 8; the runs sample 3 to 5 of them |
| 43 with lamp 41 lit | lamp 42 |
| 53 with lamp 17 lit | lamp 33 |
| 04, 14, 24 | lamps 23, 24, 25; then solenoids 1 and 4, and lamp 40 |
| 54, then 44, with lamp 40 lit | lamp 31, then lamp 32 |
| 00, 10, 20, 30, 40 | lamps 18 to 22; then solenoids 5 and 4, and lamp 38 |
| 01, 11, 21, 31, 41 | lamps 26 to 30; then solenoids 6 and 4, lamp 38 off and 39 on, and lamp 34 flashing |

## Ball handling

- Game start: solenoids 1, 5 and 6 pulse, lamp output 12 pulses to release a ball, solenoid 10 comes on.
- 05 or 06 held without a lit capture: solenoid 2 or 3 fires after about 1.2 s (checked).
- Right bank, 06 held, left bank, 05 held: both balls stay. The first pop bumper hit then fires solenoids 2 and 3 (checked). From then on the Multi-Ball Bonus lamp 13 flashes.
- 43 with lamp 41 lit, or 53 with lamp 17 lit, then 06 held: the ball stays, lamp 34 comes on and lamp output 12 serves another ball. The next switch fires solenoid 3 and puts out lamp 42 or 33 (checked). The first bonus target then adds 2000 on display 9 (checked).
- 05 held before 06 with only the right bank done: solenoid 2 keeps ejecting.
- Drain, with 51 and then 55 closed: solenoid 9 fires, solenoids 1, 5 and 6 reset the banks and lamp output 12 releases the ball again (checked).
- 112 gives solenoids 45 and 46, 114 gives 47 and 48. Tilt 57 drops solenoid 10 and raises lamp 1 and solenoid 11, while lamp 0 stays on; the flipper outputs then stay off (checked).
- Attract mode flashes lamp 11. Display 8, the backglass's Bonus, counts up as drop targets fall. Display 9, captioned Multi-Ball Bonus and Multi-Mode Timer, stays at zero until multiball starts and then reads 003000, 006000 and 009000 after one hit each on 03, 02 and 01 (checked). No run reached the timed multi-mode, so the timer itself was not seen.
