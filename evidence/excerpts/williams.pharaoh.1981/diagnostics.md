# Pharaoh — Diagnostic Procedures (`16P-504-103`, PDF pages 6-13)

- **Display Digits Test** (p. 6): AUTO-UP/MANUAL-DOWN to MANUAL-DOWN and depress ADVANCE -> all 0's; AUTO-UP cycles all 0's thru all 9's with comma segments on odd digits.
- **Sound Test** (p. 7): From Display Digits Test, AUTO-UP + ADVANCE -> Test `00` in Credits display, Match display sequences `00` thru `06`; different sounds for `00`-`04`.
- **Lamp Test** (p. 7): AUTO-UP + ADVANCE -> Test `01` in Credits display; all multiplexed lamps flash.
- **Solenoid Test** (p. 7): AUTO-UP + ADVANCE -> Test `02` in Credits display; display sequences `01` thru `25`; solenoids `01` thru `24` are pulsed; flipper relay is de-energized with subtest `25`. MANUAL-DOWN holds a single step and ADVANCE steps one at a time.
- **Switch Test** (p. 9): AUTO-UP + ADVANCE -> Test `03` in Credits display; stuck switches cycle in Master/Match display; operating a switch sounds and momentarily displays its switch number in the ball in play display. Rectangle example names switches 26, 27, 43 and 42 (Playfield Tilt).
- **Auto-Cycle Mode** (p. 11-12): Test `04`, Function `50`, Credit button to `15`, ADVANCE -> sequences Display Digits, Sound (`00`), Lamp (`01`), Solenoid (`02`).
- **CPU Board Self-Test** (p. 12): Depress DIAGNOSTIC pushbutton on left side of CPU Board: `0` Test Passed, `1` IC13 RAM, `2` IC16 RAM, `3`/`4` IC17 ROM 2, `5` IC20 ROM 1, `6` IC14 Game ROM 1, `7` IC26 Game ROM 0, `8` IC19 CMOS RAM or Memory Protect, `9` Coin-door closed / Memory Protect / IC19 CMOS RAM.
- **Sound Board Self-Test** (p. 12-13): Depress DIAGNOSTIC pushbutton on top of Sound Board; plays electronic sounds then PHARAOH vocabulary across 5T-5041 (IC7), 5T-5042 (IC5), 5T-5043 (IC6), 5T-5044 (IC4), repeating until power cycled.
