# Dolly Parton (Bally 1979)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other board's photograph. Five places lie outside the controls of their photographs; their figures are in the device notes and in the [spatial audit](../../reports/spatial/bally/dolly-parton-1978.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1162-E for four players, 7,350 units, manufactured in November 1979 ([IPDB 698](../../evidence/excerpts/bally.dolly-parton.1978/identity.md)). The 1978 in this record's ID is the year of Bally's project date.

The pinned PinMAME has two sets for this one machine:

- `dollyptn` is the production program, with six-digit player displays.
- `dollyptb` is Oliver's seven-digit conversion of 2004. It needs seven-digit player displays. Run through the same six scenarios, it answered every switch, coil, lamp and score like the production program. The retained table runs this set.

## Rules that a recreation needs

The game is about the eleven letters of DOLLY PARTON in the middle of the playfield. The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls):

- **DOLLY:** five standup targets at the left rear, one letter each, 400 points. A target puts out its own lamp and lights its letter. With all five made (36) each scores 1,000.
- **PARTON:** one of the six letters around the saucer is lit. A ball in the saucer scores 500, lights that letter in the middle, and the next one lights at the saucer. With all six made (20) the saucer scores 5,000. Nothing but the saucer moves the lit letter, unless S14 lets the drop targets spot it too.
- **Both words:** the first completion lights the 22K bonus (21) and the left feed lane's 5,000 (38). The second exchanges 21 for the 44K bonus (37) and lights the DOLLY PARTON special (53) and the right outlane special (6). The third is the special. Each completion puts out the letters in the middle and lights the targets and the P at the saucer again. With S6 and S7 both off the special gave nothing.
- **Bonus:** the drain scores 2,000 for each lit letter, times the multiplier, and the 22K or 44K bonus. The lit letters, 20, 36, 38 and the bonus and special lamps are there again for the player's next ball.
- **Drop targets:** four in line at the right, behind the spinner: 200, 400, 600 and 800 points. The first lights the spinner (1,000 a turn instead of 100), the second 2X, the third 3X, the fourth 5X and the extra ball lamp (42). The superstar target behind them takes the extra ball and lights the special (58), then takes the special and lights the 20,000 lamp (5), and scores 20,000 from then on. The ROM raises the bank only when the ball drains, so one ball can play it once.
- **Side lane:** the rollover at the right (35) always scores 5,000, and the lane gives the ball back to the plunger.
- **Lanes at the front:** the outlanes score 1,000, the feed lanes 600, or 5,000 when lit.
- Thumper bumpers score 100, the rebounds 30, the slingshots 10, the white target at the left 500. None of them changes a lamp.

The manual's rule text is in [rules](../../evidence/excerpts/bally.dolly-parton.1978/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/bally.dolly-parton.1978/options.md). S6 and S7 choose between replay, extra ball and points for the specials; both on is the recommended replay setting. Page 9 prints the points setting as S6 on and S7 off, page 17 as both off. With both off the superstar target gave 27,000 for the extra ball and 2,000 for the special, and the lit right outlane nothing.

## Ball path and mechanisms

One ball. It rests in the outhole on 8. Coins and the credit button start the game: the ROM pulses 15, raises the flipper relay 19 and pulses 7, which kicks the ball into the shooter lane. The player launches it with the plunger. It leaves the lane through a one-way gate at the right and follows the arch, whose own one-way gate stands at the right of the saucer's letters.

- **Drop targets:** one behind the other in a lane at the right. 4 is the first, then 3, 2 and 1. The ball reaches a target only when those before it are down. Each contact stays closed while its target is down. Coil 15 lifts all four at power-on, at a game start and when a ball drains.
- **Saucer:** at the rear center. The ROM scores and fires 13. Hold 24 closed until the ball has left.
- **Side lane:** a lane at the right side opens toward the middle and leads back into the shooter lane. The ball closes 35 on its way and comes to rest at the plunger. Neither the outhole contact nor a coil takes part.
- **Thumper bumpers:** three: top 38, left 40, bottom 39. Their caps are white, blue and red, and always lit.
- **Slingshots:** two, each with a leaf contact toward either end of its rubber and the kicking arm between them. The rear post of each can be set in three positions, which opens or closes the outlane's mouth.
- **Rebounds:** five leaf contacts on 34, behind four rubbers. No coil answers them.
- **Flippers:** wired through the buttons and relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right one, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12 to 15, 18, 25 to 27 and 33 have no contact. 41 to 48 have no strobe. −7 and −6 are the service buttons, 82 and 84 the flipper buttons. −5 would be a button on the sound module, which this module lacks.
- 7 is three contacts: the panel tilt under the playfield at the left front, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- Coils: 6 to 13, 15, 18 and 19 have loads ([coil sheets](../../evidence/excerpts/bally.dolly-parton.1978/coils.md)). One sheet draws a coil without a name on output 14; two other sheets print its pin unused, the coil list has none for it, and the ROM never fires it. At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 15 and 13 and raises 18. A slam (16) restarts the program and repeats this.
- One 1 A slow-blow fuse under the playfield feeds all playfield coils except the flippers.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; fourteen of its outputs have no lamp. The public number is 16 × decoder + output + 1, not the transistor's number. The program works output 51 although no lamp is connected to it.
- 43 is the insert between the flippers, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.

## General illumination

The playfield string has 26 bulbs, always lit: 23 sockets in the panel and one bulb in each thumper bumper. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.dolly-parton.1978/general-illumination.md)). The back box string and the three coin-door lamps are recorded without a playfield place. The count of the back box is not printed and not recorded.

## Defects of the retained table

These concern the table, not the machine:

- Its rear and front bumpers are exchanged: `Bumper2` at the rear pulses 39 and `Bumper3` in front 38. The machine has 38 at the rear and 39 in front.
- It lights the insert between the flippers with 11, the back-glass lamp, and leaves out 43.
- Its option switch form gives S21 the meaning of six or seven digits. The manual has S21 and S22 together for the high score award.
- It pulses 34 from six walls; the machine has five contacts.
- It lacks the panel tilt and five bulbs of the general illumination. `gi16`, `Drain` and `l59` stand away from the real places.
- Its spinner object hangs over the lane; the contact is worked through a hole beside it.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.dolly-parton.1978/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.dolly-parton.1978/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.dolly-parton.1978/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.dolly-parton.1978/cabinet-wiring.md) are transcribed from the manual. The [photo register](../../evidence/excerpts/bally.dolly-parton.1978/photo-register.md) describes the pictures. Twelve harness runs are summarized in `evidence/runtime/by35/dolly-parton-1978-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
