# Spy Hunter (Bally 1984)

Coverage: **author ready.** Every device on the playfield but one is placed, each from a picture and at least one other picture or the table's object. The one without a place is the panel tilt under the right front, which the ball never touches. The places that lie outside the controls of their photographs carry their figures in the device notes and in the [spatial audit](../../reports/spatial/bally/spy-hunter-1984.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally Midway model 0A17 for four players, 2,300 units, manufactured in October 1984 ([IPDB 2328](../../evidence/excerpts/bally.spy-hunter.1984/identity.md)).

- `spyhuntr` is the production program. `spyhunta` is Oliver's free play set with one other program ROM; in the same solenoid test, switch test and two games it answered like the production program.
- PinMAME's `saturn2` and `saturnfp` are clones of `spyhuntr`, but they belong to another machine: Saturn 2, a conversion kit by Bell Games with boards, sound and artwork of its own. They have [their own record](../bell-games/saturn-2-1985.md).

## Rules that a recreation needs

The values are from the ROM runs with PinMAME's default option switches (only S20 and S21 on): 3 balls, and version B of the two game styles, where the saucer has to be qualified (S14 off). The manual's text is in [rules](../../evidence/excerpts/bally.spy-hunter.1984/rules.md), its tables for the option switches and the self-test adjustments in [options](../../evidence/excerpts/bally.spy-hunter.1984/options.md).

- **Shooter lane:** while the ball waits the lamps 5, 21 and 37 strobe. The one lit when the ball passes 33 is awarded: 10,000, 25,000 or 50,000. By the manual the last one also opens the gate and qualifies the saucer.
- **Weapons warehouse:** each of the nine roll-over buttons scores 3,000 and lights its lamp, 1,000 once it is lit. The general illumination blinks with them. The right flipper button moves the lit lamps on by one place. The first complete set lights 90,000 (1), and every later one scores it. The second also gives the extra ball (11), the third the special. Lamp 6 flashes during the second set and the lamps 2 and 3 during the third to show what comes next.
- **S-H-O-T:** a flashing target scores 5,000 and stays lit, a lit one 2,000. All four light the spinner (1,000 instead of 100) and the 25,000 arrow, both on 53, and qualify the saucer.
- **Bonus saucer:** it pays the lit center bonus if it is qualified, and the next value lights: 65, 81, 97, 113, 66, 82, 98 and 114 for 25,000, 50,000, 75,000, 100,000, 125,000, 150,000, 200,000 and the special. The light beside the value (8, 24, 40, 56, 9, 25, 41, 57) shows that the saucer is qualified. After the special the value goes back to 200,000. 53 goes out.
- **Drop targets:** 500 each. The bank scores the lit value, 14, 30, 46, 62, 15, 31 and 47 for 10,000 to 70,000, and lights the next one; with S15 and S16 off the special (63) comes with 70,000. Each bank also raises the outhole multiplier, 4, 20, 36 and 52 for 2X to 5X, and opens the gate.
- **AGENT G-K:** the one lit target scores 5,000 and hands on to the next, 22, 38, 54, 7, 23, 39 and 55 in turn; the others score 1,000. After three of them the arrow 43 flashes, and the lamps wait until the captive ball has been hit. A complete set of seven lights 70,000 (10), then 140,000 (26), then the special (42).
- **Boop-Ball:** the captive ball scores 5,000, or the lit bonus while 43 flashes: 25,000 (67), 50,000 (83), 100,000 (99) and the special (115) on top. After the first one all playfield scores are doubled, after the second tripled. 83 and 99 also light the inserts that say so.
- **End of the ball:** according to the manual the outhole scores 10,000 for each lit roll-over button and each lit AGENT G-K target, the lit drop target value and the AGENT G-K bonus, times the multiplier.
- The thumper bumper scores 100, the slingshot and the rebound 10. Either left lane scores 1,000, as the playfield prints; the manual has 100.

## Ball path and mechanisms

One ball, four flippers, no trough. Between games the ball lies in the outhole on 8. Coil 14 kicks it over into the shooter lane, and the player launches it with the plunger past 33.

- **Free ball gate:** solenoid 17 is held on from the start of a game and keeps the gate closed. A completed bank of drop targets drops it: the gate then lies across the inner left lane and rolls the ball over to the lower left flipper. The lane switch 25 or the drain raises it again. So the gate is open while 17 is **off** during play. The outer left lane has no gate and always drains.
- **Gate arrow:** the insert GATE OPEN has a bulb but no lamp output. A contact beside the relay coil of the gate lights it, so it follows 17: lit while 17 is off.
- **Saucer** 5 with coil 10: hold the contact closed until the ball has left. The ROM scores first, which takes up to five seconds. The ball leaves toward the lower right flipper.
- **Drop targets** 17 to 20, counted from the front left end to the rear right one. The ROM raises the bank with 11 as soon as the last target is down.
- **Captive ball** at the rear right in front of 37.
- **Flippers:** each button drives a lower and an upper flipper through relay K1 (19); the upper one hangs behind a contact that the lower one closes at its stroke, so it moves a little later. No CPU output drives them. PinMAME raises 45 and 46 together for the right pair, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.
- **Lane change:** the right flipper button has a second contact, 12. PinMAME does not copy 82 to it, so a host writes both.
- **Left slingshot** 13 with coil 13, with a contact toward either end of its rubber. The right triangle looks the same but has only the rebound contact 1. **Thumper bumper** 14 with 12.

## Address inventory

- Switches: 1 to 48 are the matrix, in six strobes of eight. The sixth strobe, 41 to 48, is not used. −7 to −5 are the service buttons.
- 25 is both left lanes. 15 is three tilts: the panel tilt under the playfield, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- Coils: 10 to 15 and 17 to 19 have loads ([coil sheets](../../evidence/excerpts/bally.spy-hunter.1984/coils.md)); 1 to 9 and 20 have none.
- Lamps 1 to 63 without 16, 32 and 48 are the [lamp driver A5](../../evidence/excerpts/bally.spy-hunter.1984/lamp-driver.md), 65 to 115 the [auxiliary lamp driver A9](../../evidence/excerpts/bally.spy-hunter.1984/auxiliary-lamp-driver.md). 11 is an insert and a text on the back glass.
- PinMAME shows 68, 84, 100 and 116 as on, but no output exists there.

## Displays

Four players with seven digits, credits and ball in play ([displays](../../evidence/excerpts/bally.spy-hunter.1984/displays.md)).

## General illumination

The playfield has one string of 17 bulbs, switched by lamp output 58 ([general illumination](../../evidence/excerpts/bally.spy-hunter.1984/general-illumination.md)). The manual prints no count; it is taken from photographs of a bare playfield and of three wired undersides. The back box and the three bulbs of the coin door are always on. The sheets leave the count of the back box blank.

## Defects of the retained table

These concern the table, not the machine:

- Its S-H-O-T target event `sw31_Hit`, for the AGENT G-K target 31, pulses 21 instead.
- Its light for the gate arrow is toggled with each change of solenoid 17, so its state depends on where it started.
- It does not bind 13, 27, 29, 45, 58 and 61, and its general illumination is always on.
- Its playfield picture is redrawn. The lower flippers stand 0.016 and 0.011 from the photographed pivots.
