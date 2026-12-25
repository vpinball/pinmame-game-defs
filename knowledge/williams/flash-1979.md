# Flash (Williams, 1979)

Coverage is **author ready**. The definition covers every switch, lamp, coil, display and mechanism of Williams model 486 and places each playfield part, including the 31 bulbs of the illumination string, from photographs of two machines and a reproduction board.

## Machine and firmware

Williams made a sample run of Flash in late 1978 and the production from January to July 1979, 19,505 units by the pinball database. The first machines have a System 4 CPU board. Later ones are reported to have System 6 boards. Both boards publish the same addresses in PinMAME, so one record on the System 6 profile holds all five sets:

| Set | Program | Board |
| --- | --- | --- |
| `flash_l1` | game PROM 1486 1, green flipper ROMs | System 6 |
| `flash_l1ff` | L-1 with a patched green ROM 1 that keeps the knocker in free play | System 6 |
| `flash_l2` | game PROM 0486 2, yellow flipper ROMs | System 4 |
| `flash_t1` | L-1 with Ted Estes's green ROM 2 | System 6 |
| `flash_t1ff` | T-1 with the patched green ROM 1 | System 6 |

L-1, L-2 and T-1 were run here and show the same inputs, lamps, coils and scoring. L-1FF and T-1FF were not run because the ROM library used does not hold them. PinMAME's notes name one more early program, 0486 1, which it does not include.

L-2 differs from the others in two harmless ways. Its solenoid test pulses public 18 at step 17 and 17 at step 18. And it uses the unfitted lamp position 46 for the outer special lanes, where the others use 47 for all four front lanes.

## Ball path

One ball rests in the outhole, a slanted opening at the front edge right of the middle, and closes switch 48. At the start of a game the ROM lifts both target banks with 2, 3 and 4 and then serves the ball with coil 1. The player shoots it with a manual plunger into the top arch, past the two star buttons at the upper left, 9 outside and 10 inside, or into the four lanes 12 to 15. A drain counts the bonus down, lifts the banks and serves the next ball.

The eject hole 27 lies at the right edge behind the rail with the three standups 24 to 26. Coil 5 throws the ball back into play.

## Target banks

The 5-bank on the left rail counts from the rear: 32 to 36, with 37 as the series contact. Coil 2 lifts targets 1 to 3 and coil 3 lifts 4 and 5; the ROM fires both together. The 3-bank above the middle counts from the right: 28, 29, 30, with 31 as the series contact and coil 4. Keep each target's switch closed while it is down, close the series switch when all are down, and open them all when the coil fires.

A rubber stands behind the 5-bank. Two leaf contacts, at the rear and the front half of the bank, share switch 38. A ball that passes over the lowered targets scores 10 points there.

## Rules that a table can check

- Bonus: any lane, any 5-bank target one step, an outer lane two, a lit return lane three; at most 30,000. The ladder is 2 to 10, then 12 and 13. The multiplier 2X (14) comes with the third of the lanes 1 to 4, 3X (15) with the fourth.
- 5-bank completion: the first lights the upper left arrows, the spinner, the three right stars and the eject hole's 10,000 (34, 43, 44, 45), the second the eject hole's Extra Ball (35), the third both outer lanes (21, 22) and all five arrows.
- 3-bank completion: 1,000, 5,000, 10,000 and 20,000 light Thunder (17), Lightning (18), Tempest (19) and Super Flash (20). The fifth scores 50,000 and puts them out.
- The left target 39 lights the three bumper caps, the right target 40 both return lanes (23, 24).
- The eject hole pays 5,000 or its highest lit value, and an extra ball when lit; the ROM then lights both Shoot Again lamps, 16 and 63.
- While a ball is in play the ROM steps one lit arrow along each bank. Hitting the lit target scores 5,000 at the 5-bank and 3,000 at the 3-bank.
- The playfield tilt 47 drops the flipper enable relay at once and lights 61.

The operator's Play adjustment decides which eject hole lamps start lit and whether they return for the next ball.

## Flippers and special solenoids

There are three flippers. The upper right one has no button and no PinMAME output of its own: a contact on the lower right flipper's switch assembly A-8160 closes its circuit. Move it with public outputs 45 and 46, together with the lower right one. The pivots are measured at .281, .863 (left), .623, .863 (right) and .779, .446 (upper right).

The jet bumpers and kickers fire from their own contacts on the driver board while the game-on relay 23 is set. PinMAME derives 17 to 21 from the scoring switches 19, 18, 20, 42 and 41. The manual numbers the first special line on the board 18, Left Jet, and the second 17, Right Jet. In play, public 17 is always the right jet and 18 the left.

## Lamps and illumination

- The curved blue FLASH window below the 3-bank is lit by two No. 89 bulbs on solenoid 6. The ROM flashes them at every bank completion and in the attract mode, and the handbook says that they glow dimly all the time.
- Lamps 43, 44 and 45 have two bulbs each on the playfield: both upper left arrows; the spinner's arrow and the upper right star; the center right and lower right star. The backbox legends Game Over, Same Player Shoots Again and High Score have two bulbs each.
- Lamp 56 lights the credit window in the apron.
- The general illumination hangs on one 6.3 VAC feed that nothing switches. The playfield has 31 bulbs, the insert door 33 and the coin door two. The two star buttons at the upper left are lit from below by this string and not by the lamp matrix. An owner's reproduction board has one more bulb in the bore at the rear right; both machines leave that bore empty.
- Positions 1, 11 and 46 to 49 have no lamp. The ROM still moves some of them: 11 is the tenth step of the bonus ladder, 46 to 48 pulse with bonus steps. Ignore them in a table. The [ROM reading](../../evidence/excerpts/williams.flash.1979/rom-reading.md) lists what they do.

## Sound

The sound board has one option switch, which selects synthesized sounds or musical notes. PinMAME presents it as public DIP 2: 0 for notes, 1 for sounds. DIP 1 does nothing in this game, which has no speech board. With synthesized sounds a background tone rises in pitch over about two and a half minutes of play.

## What the retained table gets wrong

JPSalas's table 1.3.0 supplies the frame and checks most positions. Do not copy these points from it:

- It lights the bumper caps from the wrong lamps. 40 is the rear left bumper, 41 the rear right and 42 the front one.
- It has lamps 44 and 45 the other way round and lights the two upper left stars from 43. Those two stars burn all the time.
- Its script lifts targets 5, 4 and 3 with coil 2 and the rest with coil 3. The manual says 1 to 3 and 4, 5.
- It has a second wall behind the 3-bank that reports switch 38. The machine has both contacts of 38 behind the 5-bank.
- It leaves out the credit lamp 56. Its script gives the playfield tilt 47 to nudging (`vpmNudge.TiltSwitch = 47`), and no part on the table stands for it.

## Evidence

The [excerpts](../../evidence/excerpts/williams.flash.1979/) hold the matrices, solenoid table, connector charts, parts and rules of the March 1979 manual and the January 1979 handbook. The connector chart of plug 2P5 marks pin 8 "Not Used" although it carries lamp column 1; the excerpt explains why. The [runtime evidence](../../evidence/runtime/williams.flash.1979/) records the self tests and games of the three sets. The [spatial report](../../reports/spatial/williams/flash-1979.md) lists every position with its checks, and [the photographs](../../evidence/excerpts/williams.flash.1979/owner-photographs.md) are described apart.

Seven parts lie outside the reference points of the photographs: lamps 16 and 56, the outhole with switch 48 and coil 1, the playfield tilt 47, and illumination sockets 1, 3 and 5. Photographs of two boards agree on each, within 0.0102 at the tilt and within 0.007 at the others, and the report prints the errors of the control points that each photograph predicts over the same or a longer distance.
