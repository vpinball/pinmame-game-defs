# Batman Forever: the Batwing Cannon's safety switch 45

Curator; the manual is `Sega_1995_Batman_Forever_Manual_with_schematics_duplicate_pages_33_34_missing_pages_143_144.pdf` (SHA-256 `e4ffe85699953dcaa7f1882eae8d0e3b4d01926d60039800965d62616d34d3d4`). ROM places are addresses only, in the CPU ROM of `batmanf`, `batnova.401`, CRC32 4e62df4e.

## GAME SPECIFIC (Batwing Cannon: Test & Adjustment) (PDF 39 / printed 33)

"The feature is the Batwing Cannon. Press the Start Button to move position of Cannon to the Safety Position (the display will indicate the position of the cannon). With the cannon in the Safety Position, place a pinball into the opening and pull the Gun Trigger. The ball should be shot out. All coils should operate."

So the Safety Position is a position of the cannon, as the home position is, and the switch reports it. The manual does not say where in the swing it lies.

## The ROM's own test

The screen BATWING CANNON TEST reads RUN MOVES CANNON, TRIGGER FIRES CANNON and has a box for each of SWITCH #44 - CANNON LOADED, SWITCH #45 - CANNON SAFETY and SWITCH #46 - CANNON HOME, which is crossed while the switch is closed. RUN pulses output 14. The trigger, switch 49, fires output 15 whether 45 is open or closed.

## The rule in play

| Place | What it does |
| --- | --- |
| 8BD4 | handler of 44: a ball loads the cannon |
| 8DFF | runs the motor and waits until neither 45 nor 46 is closed; the masks are `$20` and `$10` of one matrix column |
| 8E39 | then sets the flag `$12E3` once: the cannon is armed |
| 894F | handler of the trigger 49: fires only while `$12E3` is set |
| 8CB8 | handler of 45: clears `$12E3` |
| 8CC4 | handler of 46: clears `$12E3` and the flag beside it |

The two retained game runs show both halves. In the first, 45 closes before home 46 opens and opens later: the trigger does nothing while 45 is closed and fires the cannon after it has opened. In the second, the cannon has left home with 45 open, and 45 then closes for 3 s and opens again: the trigger does nothing in either state, because one closing ends the shot for this swing. The ROM waits before it accepts this switch: in the retained switch test it names 45 after 0.9 s closed and not yet after 0.6 s, so the runs hold it closed longer than that.

## Reading

45 is closed while the cannon stands where it must not shoot in play. The safe order of a swing is: home 46 and 45 open, the cannon is armed, the player shoots; when 45 closes again the chance is over.
