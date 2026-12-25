# Flash rules, switches and service functions

Williams Flash instruction manual, March 1979, PDF and printed pages 5 to 18 and 21 to 24, and operators handbook 16P-486-102, January 1979. This is a factual summary of the pages read. An asterisk in the manual marks what the operator can change.

## Start, end and tilts

- The credit button starts a game and the outhole kicker serves the ball. Player 1's lamp flashes until the first switch or bumper is made. Pressing the credit button before ball 2 adds players.
- A background sound rises in pitch while switches are made and falls back after about two and a half minutes. There is none when the sound board is set to musical notes.
- When the ball leaves the playfield the bonus is collected and returns to 1000.
- Match, high score and credits are shown on the display and lamps. When the credits reach the maximum, the coin lockout coil is released.
- The plumb bob tilts on the third closure*. The ball roll and playfield tilts act at once. The slam tilt on the coin door clears all scores and ends the game.

## Playfield

- Any wire rollover and any target of the 5-bank advances the bonus by one, the outer special lanes by two, and the return lanes by three when lit. The right target lights the return lanes for three.
- The 5-bank targets score 1000, or 5000 when their arrow is lit. The first completion* lights the upper left arrows, the spinner's arrow, the three stars on the right and the eject hole's 10,000 lamp; the second* lights the eject hole's Extra Ball lamp; the third* lights the special lanes and all arrows of the bank.
- The 3-bank targets score 1000, or 3000 when lit. Its completions score 1000, 5000, 10,000 and 20,000 and light THUNDER, LIGHTNING, TEMPEST and SUPER FLASH; the fourth lights all arrows of the bank. The fifth scores 50,000* and turns these lamps off. Progress is kept for the next ball*.
- Rollovers 1, 2 and 3 light 2X, all four 3X. The left target lights the jet bumpers.
- Standups and kickers score 10. Spinner, jet bumpers and right star rollovers score 100, or 1000 when lit. The return lanes and the outside upper left star score 1000, or 3000 when lit; the inside upper left star 1000, or 5000 when lit.
- The eject hole scores 5000 or its highest lit value.
- Function 27, "Play", sets how the eject hole's lamps start and whether they come back for the next ball; factory setting is 11, 5000 lit at the start and no lamp restored.

## Switches of the operator

- Coin door: Auto-Up/Manual-Down toggle, Advance button, High Score Reset button.
- CPU board: the MASTER COMMAND bank of eight slide switches, the MASTER COMMAND ENTER button and the DIAGNOSTIC button. The lower bank of eight is not used. Switch 8 on zeroes the audit totals, 7 restores the factory settings, 6 starts the auto-cycle test, each when MASTER COMMAND ENTER is pressed.
- Sound board (Figure 4): one switch SW1 that "selects synthesized sounds or musical notes", a volume control and a diagnostic button. No speech board belongs to the game.

## Tests

1. Manual-Down and Advance in game over: the displays go blank.
2. Auto-Up and Advance: display digits. Advance: Test 01, all lamps.
3. Manual-Down and Advance: Test 02, solenoid 01 on the ball-in-play display. Each further Advance pulses the next solenoid.
4. Auto-Up and Advance: Test 03. The ball-in-play display shows the number of each switch that closes.

## Upper right flipper

The troubleshooting chart on page 24 checks for a dead upper flipper: the contact on the lower right flipper that is open or out of adjustment, then the wiring from the lower right to the upper right flipper coil. The catalog supplement lists the assembly A-8160 for that contact.
