# Vector (Bally 1982)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other picture or the table's object. Twenty places lie outside the controls of their photographs; their figures are in the device notes and in the [spatial audit](../../reports/spatial/bally/vector-1981.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1247 for four players, 3,500 units, manufactured in February 1982 ([IPDB 2723](../../evidence/excerpts/bally.vector.1981/identity.md)). The 1981 in this record's ID is the year of Bally's project date.

The pinned PinMAME has five sets for this one machine, all with the same boards, displays and sound ROMs:

- `vector` is the production program. `vectora` is Oliver's free play set.
- `vectorb` has modified rules, rev. 5. In the same solenoid test, switch test and game it answered like the production program.
- `vector4` (rev. 4) and `vectorc` (rev. 10, one 32 KB ROM) have modified rules too. Their ROMs were not available, so no run covers them.

## Rules that a recreation needs

The values are from the ROM runs with PinMAME's default option switches (only S20 and S21 on, so 3 balls). The manual's text is in [rules](../../evidence/excerpts/bally.vector.1981/rules.md), its tables for the 32 option switches and the self-test adjustments in [options](../../evidence/excerpts/bally.vector.1981/options.md).

- **Vectorscan speed:** a shot up the left ramp passes gate 14, and the left half of the playfield display counts down from 999. The top right lane (13) stops it. The right half keeps the fastest value. A record gives a special; in a fresh memory the record is 0 and the first ball through 13 fires the knocker. The lane scores 5,000, and 3,000 for each lit arrow at the rear.
- **Capture:** the two drop target banks at the left qualify it. The three arrows 60, 44 and 28 show the targets that are due, first of the upper bank (31, 30, 29), then of the lower one (28, 27, 26). The upper bank brings the lower one up. With S6 on the upper bank in order is enough. Qualified, the lower lighting (33) goes out, the upper (49) and the ring on the back glass (1) flash, and a light runs through the arrows. The next ball in the top captive saucer is then kept and another one served.
- **Return lanes:** the lamps 56 and 24 are lit. A pass puts out the lamp of its lane. With both made, the next standing target of the two banks falls by its own coil and both lamps come on again.
- **H-Y-P-E:** four standup targets, 3,000 each, their arrows flash. In order they give 10,000 more, light the eight arrows at the rear and the scan multiplier 2X (115), the next time 3X (99), and release the captured balls. In the wrong order the remaining arrows stay lit and the multiplier is not given.
- **X-Y-Z:** three drop targets, 3,000 each. In order they give 10,000 more and knock down the next target of the left banks. Every other bank spots a bonus multiplier while 47 is lit: 2X (30), 3X (46), 5X (62), then 25,000 (15) and the special (31). S7 makes each bank count.
- **Readout bonus:** the whole playfield display shows it while 58 is lit; 58 alternates with 26 and 42, which mark the speeds. Targets, lanes and the bumper add to it. The drain collects it.
- **Vector bonus:** the lamps 2, 18, 34, 50, 3, 19, 35, 51, 4, 20 and 36 (1,000 to 10,000 and 20,000) and the special 52. The two bottom saucers score it without the multiplier, the drain with it.
- **Roll-over button** 37 scores 5,000, 10,000, 15,000, 20,000 and then 25,000 for the rest of the ball.
- The thumper bumper scores 5,000, each outlane and return lane 1,000.

## Ball path and mechanisms

Three balls, four flippers, two levels. Between games the balls lie under the apron on 3, 2 and 1. Coil 7 serves the one in the outhole into the shooter lane 12. The player launches it with the plunger around the right side to the rear.

- **Solenoid expander:** lamp output 63 is a relay, not a lamp. It gives the drivers 7 and 9 to 12 a second coil and 8 its only one. At rest 7 is the outhole kicker, 9 to 12 empty the captive saucers. Energized, 7 to 12 knock down the targets 31, 30, 29, 28, 27 and 26. Look at 63 when one of the six fires: it goes off as the pulse ends.
- **Captive ball store:** three saucers one below the other at the upper right, 19, 18 and 17. The top right lane leads into the top one. 9 kicks the ball back up into play, 10 down to the middle one, 11 from there to the bottom one, 12 out of the bottom one. The first captured ball stays in the bottom saucer, the second in the middle one. A release fires 12, then 11 for the ball behind it.
- **Drop target banks:** upper left 31, 30, 29 with reset 4; lower left 28, 27, 26 with reset 2; X-Y-Z 48, 47, 46 with reset 1. Each contact stays closed while its target is down.
- **Bottom saucers:** one at the end of each return path, 5 with coil 3 and 4 with coil 5. Hold the contact closed until the ball has left.
- **Flippers:** two at the front, one at the left side, one at the upper right. A button drives the two of its side through relay K1 (19). The upper flipper hangs behind a contact that the lower one closes at its stroke, so it moves a little later. No CPU output drives them. PinMAME raises 45 and 46 together for the right pair, 47 and 48 for the left pair; bind the flippers to 46 and 48 or to the buttons, 82 and 84. The upper right flipper is a 2-inch one on most machines and a 3-inch one in the catalog.
- **Slingshots** 39 with 14 and 38 with 15, each with a contact toward either end of its rubber. **Thumper bumper** 40 with 13.

## Address inventory

- Switches: 1 to 48 are the matrix, in six strobes of eight. The sixth, 41 to 48, is special to this game and carries the X-Y-Z targets. 7, 20, 25, 32 and 41 to 45 have no contact. −7 to −5 are the service buttons.
- 1 is two contacts of the trough, left and right of the outhole. 15 is three: the panel tilt under the playfield at the right front, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts. 8 is a button under the front edge of the panel that clears the speed record.
- Coils: 1 to 15, 18 and 19 have loads ([coil sheets](../../evidence/excerpts/bally.vector.1981/coils.md)); 17 and 20 rise only during power-on.
- Lamps 1 to 63 without 16, 32 and 48 are the lamp driver A5; 5 and 17 have no lamp. 65 to 119 are the auxiliary lamp driver A9 ([sheet](../../evidence/excerpts/bally.vector.1981/auxiliary-lamp-driver.md)). Seven of its outputs light two things on the playfield, and 83 two bulbs at the plunger.
- 68 to 71, 84 to 87, 100 to 103 and 116 to 119 are the door frame around the back glass, two bulbs each. The ROM runs chases through them.
- PinMAME shows 72, 88, 104 and 120 as on, but no output exists there.

## Displays

Four players with seven digits, credits, ball in play, and a six-digit display in the middle of the playfield ([displays](../../evidence/excerpts/bally.vector.1981/displays.md)). PinMAME gives its halves as two areas of three digits, from segment 42 (left) and 45 (right). For the readout bonus the two halves are one number.

## General illumination

The playfield has two switched strings of seven bulbs: the lower panel on lamp output 33 and the top panel on 49 ([general illumination](../../evidence/excerpts/bally.vector.1981/general-illumination.md)). The drawings print no count; it is taken from photographs of the wired underside of two boards. The cabinet sheet draws the triac of 33 in the return of both strings. The rules and the ROM have the top panel flash while the lower one is dark, so the two are treated as independent. The back box has 18 bulbs that are always on, besides the ring of eight on lamp output 1, and the coin door three.

## Defects of the retained table

These concern the table, not the machine:

- Its gate object for 14 stands along the ramp, 0.094 from the hole the contact works in.
- Its lights `l59` and `l83` stand beside the holes of the credit indicator and of the two plunger bulbs, and its upper right flipper 0.015 beside the pivot.
