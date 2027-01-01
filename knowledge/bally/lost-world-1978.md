# Lost World (Bally 1978)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other board's photograph. Nine places lie outside the controls of their photographs; their figures are in the device notes and in the [spatial audit](../../reports/spatial/bally/lost-world-1978.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1119-E for four players, 10,330 units, manufactured in August 1978 ([IPDB 1476](../../evidence/excerpts/bally.lost-world.1978/identity.md)). It was the first machine with the AS-2518-35 processor board and with electronic sounds instead of chimes. The 1977 in the name of the retained table is the year of Bally's project date.

The pinned PinMAME has two sets for this one machine, both with six-digit player displays:

- `lostwrld` is the production program.
- `lostwldb` is Oliver's set of 2008, which the driver source calls Free Play. Run through the same eight scenarios, it answered every switch, coil, lamp and score like the production program. With empty memory and PinMAME's default option switches it did not start a game without a coin either.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls and points instead of specials):

- **A to F:** two top lanes (A and B) and four standup targets (C and E at the left, D and F at the right), one letter each. Every hit scores 300 and advances the bonus. The first puts out the letter's lamp. All six light again when the ball drains.
- **What the letters light:** A and B light 5,000 (53) at the Dragon's Den. C and D light 2X (54). A to D light the extra ball (37) at the Dragon's Den instead of 53, which comes back when it is taken. All six light 5X (22) and the outlane special. The manual has C to F light 3X (38); the runs completed the letters in the order A to F and went from 2X to 5X.
- **Dragon's Den:** the target at the end of the lane (22) scores 500, 5,000 or the extra ball. With S14 and S15 off the ROM gave 10,000 for the extra ball, where the manual prints 15,000.
- **Saucers:** the two share one value: 1,000, 2,000, 4,000, 6,000, 8,000, 10,000 and the special (7, 23, 39, 55, 8, 24, 40). A visit scores the lit value and lights the next one. With nothing lit it scores 100 and lights 1,000. With S22 off the special gives way to 10,000 after it is taken.
- **Feeder lanes:** 500 points. The lit one (12 or 28) also moves the saucer value on.
- **Outlanes:** 1,000, or the special with 44 or 60 lit. With S14 and S15 off the special scored 50,000 and stayed lit.
- **Alternating lamps:** 12 and 28, and 44 and 60 once they are lit, change sides at every hit of a slingshot, rebound, bumper or saucer and at every turn of the spinner. S29 and S24 light both sides instead.
- **Spinner:** 10 points a turn. Five lamps in the lane count the turns (4, 20, 36, 52, 5); every fifth turn advances the bonus.
- **Top rollover button and right top target (5):** 50 points and a bonus step.
- **Bonus:** starts at 1,000 and ends at 29,000, shown by the lamps for 1,000 to 10,000 and 20,000. The drain pays it times the multiplier.
- The left and right thumper bumpers score 100, the bottom one 1,000, as their caps say. Rebounds and slingshots score 10.

The manual's rule text is in [rules](../../evidence/excerpts/bally.lost-world.1978/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/bally.lost-world.1978/options.md).

## Ball path and mechanisms

One ball in play, and a second one that stays in the Dragon's Den lane. The first rests in the outhole on 8. Coins and the credit button start the game: the ROM raises the flipper relay 19 and pulses 7, which kicks the ball into the shooter lane. The player launches it with the plunger. It passes a one-way gate on the arch at the right rear and comes down to the top lanes. A second one-way gate stands at the left end of the arch.

- **Dragon's Den:** a lane at the right with a loose ball at its front end. A ball in play strikes the loose one, which rolls to the rear, hits the red target (22) and rolls back. IPDB calls it a messenger ball. No coil takes part.
- **Saucers:** the ROM pulses 8 and 13 together for a ball in either saucer, so both coils fire each time. Hold 23 or 24 closed until the ball has left.
- **Spinner lane:** at the left rear. In the retained table the ball comes up through the spinner and passes the left gate to the top lanes.
- **Thumper bumpers:** three: left 40, right 39, bottom 38. Their caps are always lit.
- **Slingshots:** two, each with a leaf contact toward either end of its rubber and the kicking arm between them. The rear post of each can be set in three positions, which opens or closes the outlane's mouth.
- **Rebounds:** two long rubbers, 1 at the right and 2 at the left, with two leaf contacts behind each.
- **Flippers:** wired through the buttons and relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right one, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12 to 15, 18 to 21 and 33 to 35 have no contact. 41 to 48 have no strobe. −7 and −6 are the service buttons, 82 and 84 the flipper buttons. −5 would be a button on the sound module, which this module lacks.
- 5 is two different contacts, a button and a target. 7 is three: the panel tilt under the playfield at the right front, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- The manual's location drawing exchanges 04 and 26 at the left front and prints a second 23 at the spinner. Its table and the script have 4 in the left outlane, 26 in the left feeder lane and 17 at the spinner.
- Coils: 6 to 14, 18 and 19 have loads ([coil sheets](../../evidence/excerpts/bally.lost-world.1978/coils.md)). One sheet draws a coil without a name on output 15; two other sheets print its pin unused, the coil list has none for it, and the ROM never fires it. At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 8 and 13 and raises 18. A slam (16) restarts the program.
- One 1 A slow-blow fuse under the playfield feeds all playfield coils except the flippers.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; six of its outputs have no lamp. The public number is 16 × decoder + output + 1, not the transistor's number. The program keeps outputs 10 and 26 lit during play although nothing is connected to them.
- 43 is the insert on the playfield, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.

## General illumination

The playfield string has 27 bulbs, always lit: 24 sockets in the panel and one bulb in each thumper bumper. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.lost-world.1978/general-illumination.md)). The back box has two strings of 16 and 14 lamps, the coin door three lamps.

## Defects of the retained table

These concern the table, not the machine:

- It lights the thumper bumpers with lamps 10 and 26, which have no bulb. The real ones belong to the general illumination.
- Its rollover button sets a lamp 65, an address the lamp driver does not have.
- It lacks the panel tilt. `gi1`, `gi18`, `Drain` and `l59` stand away from the real places.
- Its spinner object hangs over the lane; the contact is worked through a hole beside it. The targets C to F and the right top target are walls.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.lost-world.1978/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.lost-world.1978/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.lost-world.1978/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.lost-world.1978/cabinet-wiring.md) are transcribed from the manual. The [photo register](../../evidence/excerpts/bally.lost-world.1978/photo-register.md) describes the pictures. Sixteen harness runs are summarized in `evidence/runtime/by35/lost-world-1978-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
