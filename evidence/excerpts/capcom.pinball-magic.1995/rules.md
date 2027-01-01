# Game rules

`Capcom_1995_Pinball_Magic_Manual.pdf`, PDF pages 9 to 24 (printed 5 to 20), in short form. Names and values are as printed.

## Tricks

| Round | Magician | Shot | Trick |
| ---: | --- | --- | --- |
| 1 | Nostradamus | left loop | Bend the Spoon |
| 1 | Shaman | captive ball | Swallow the Sword |
| 1 | Great Hansen | stage ramp | Showtime (Float the Ball) |
| 1 | Mr. Mystique | left ramp | Trunk Escape |
| 1 | Kenzo | left loop | Linking Rings |
| 1 | Jadugar | left ramp | Magic Carpet Ride |
| 1 | Queen Matra Magna | left ramp | Silence the Critics |
| 2 | Nostradamus | morph chamber | Transform the Beasts |
| 2 | Shaman | magic hat | Vanishing Act (disappearing snakes) |
| 2 | Great Hansen | captive ball | Sword Trick |
| 2 | Mr. Mystique | right loop 2 | Nothing Up My Sleeve |
| 2 | Kenzo | under the magic hat | Vanishing Elephant |
| 2 | Jadugar | genie bottle | Make Three Wishes |
| 2 | Queen Matra Magna | trunk, three balls | Triple Power Play |
| 3 | Nostradamus | vanishing act | Vanish the World |
| 3 | Shaman | five magic targets | Spell the Secret Word |
| 3 | Great Hansen | left ramp | Locked Ball Trick |
| 3 | Mr. Mystique | showtime stage | Levitate the Ball |
| 3 | Kenzo | morph and magic targets | Magic Eight Trick |
| 3 | Jadugar | color ball | Presto-Changeo |
| 3 | Queen Matra Magna | entire playfield | Defeat Matra's Power |

## Paths and what the system does

| Printed page | Shot | System controls as printed | Result |
| ---: | --- | --- | --- |
| 11 | Skill shot into the hat, or a ball under the hat | `Genie Bottle is illuminated. Ball is ejected.` | Through the hidden tunnel to the genie bottle |
| 12 | Up the showtime ramp onto the stage | `Stage Diverter Gate open.` `Stage Doors open. One ball kicks out` | Into the star bumper |
| 12 | Up the showtime ramp, behind the stage | `Stage Diverter Gate closed.` | Down the long wireform to the flippers |
| 13 | Up the left ramp, behind the stage | `Diverter Gate open. Magic Wand magnets off. Ring Lamp extinguished.` | Down the long wireform to the flippers |
| 13 | Up the left ramp, under the hand | `Diverter Gate closed. Hand position left. Magic Wand magnets on. Ring Lamp illuminated.` | Into the locked trunk |
| 13 | Up the left ramp, under the hand | `Diverter Gate closed. Hand position right. Magic Wand magnets on.` | `Right flipper drops ball from Magic Wand.` Into the critic's triangle |
| 14 | Color target | the ball's color changes slowly | The player times the hit; in round 3 each hit turns one color off |
| 15 | Stage shot with Showtime lit | doors open, ball ejected, timer | Amateur Hour: hit targets until the time or the number runs out |
| 16 | Three-bank or five-bank | lights the trunk | Balls collect in the trunk, then Magic Mayhem; `Trunk unlocks.` |
| 17 | Target under the trunk, next to the bottle | timer | Extra Ball when lit |
| 18 | Either loop behind the stage | `Spinner is always active when game is in play.` | Super Spinner when lit by the captive ball |
| 18 | Launch | starts a timer | Reappearing Ball: a ball lost early comes back |
| 19 | Left ramp behind the stage, right loop 2 | `Diverter Gate open.` | Build and collect the jackpot during Mayhem |
| 20 | Left outlane | `Kicker solenoid returns ball to playfield if SAVE is lit.` | The three-bank lights the save |
| 20 | Inlanes | `Kick slings alternate.` | Light loop 1 or loop 2 |

The printed words "gate open" and "gate closed" name the way the ball takes, not the coil: in the ROM runs the coil of a diverter was off for the first and on for the second (`service-tests.md`).

## Adjustments that change a mechanism (PDF pages 31 and 32)

| Number | Name | Range and factory setting |
| --- | --- | --- |
| B1-14 | flipper strength | 1 to 16, factory 12 |
| B2-02 | ball saver | factory 7 seconds |
| B2-03, B2-04, B2-05 | lock, captive ball and save difficulty | |
| B2-06 | stage kickout | automatic or manual; pull 10 ms, hold 700 ms, duty 2 of 16 |
| B2-07 | stage delay, up | factory 265 ms |
| B2-08 | stage delay, down | factory 0 ms |
| B2-09 | wand delay, critic | factory 90 ms |
| B2-10 | wand delay, lock | factory 50 ms |

The delays are the motor's further travel after its limit switch has closed. The bulletins print 256 ms for B2-07.
