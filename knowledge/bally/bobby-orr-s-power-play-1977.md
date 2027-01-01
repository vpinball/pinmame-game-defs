# Bobby Orr's Power Play (Bally 1978)

Coverage: **author ready.** Every device on the playfield is placed, each from the table's picture or a wired underside and at least one other board's photograph, all inside the controls. The [spatial audit](../../reports/spatial/bally/bobby-orr-s-power-play-1977.md) lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1120-E for four players, 13,750 units ([IPDB 1858](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/identity.md)). The project is dated 24 February 1977, and the machine was manufactured in January 1978. The record's year is the year of manufacture; its identifier keeps the older date. The MPU is the AS-2518-17. There is no sound board: four chimes make the sound.

The pinned PinMAME has three sets for this one machine, all with six-digit displays:

- `pwerplay` is the production program.
- `pwerplab` is Oliver's free-play program of 2008. It was run with the same scenarios and drives the same coils, lamps and scores.
- `pwerplac` is a free-play program of 2018 with a later system ROM. Its ROM was not available and it was not run; that it fits this machine rests on the pinned driver source.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls, and novelty awards: 50,000 points for specials).

- **Bonus:** 1,000 to 29,000. Lamps 1, 17, 33, 49, 2, 18, 34, 50, 3 and 19 are 1,000 to 10,000, 35 is 20,000, and the lit ones add up. A ball starts at 1,000. The bonus goes up one step for 33, 26, 1 and a lit alley button, and three steps for the saucer and a completed bank. The drain pays it times the multiplier (57 2X, 41 3X, 25 5X); a tilt forfeits it.
- **Drop targets:** 300 each, and 3,000 more for the last of a bank. The completed bank, left or right, gives the lit award: 2X (5), 3X (21), 5X (37), extra ball (53), special (6). Special stays lit. Both banks then come up.
- **Top saucer (32):** 3,000, 6,000, 9,000, 12,000, then 15,000 each time (lamps 7, 23, 39, 55, 8). Scoring the lit 6,000 lights the left alley buttons (52, 36), scoring the lit 12,000 the right ones (20, 4).
- **Alley buttons:** 100 each, and one bonus step when lit. S15 on makes them 1,000.
- **Thumper bumpers:** 1,000 when lit, 100 otherwise. Either the bottom one (58) or the upper two (42) are lit; every score of several units, such as 300 points, exchanges them.
- **Play-More post:** up after 33, down after 25 or 1 (next section).
- **Others:** center rollover button 1,000, outlanes 1,000, rebound at the right rear 50, rebounds behind the targets 10, slingshots 10, feeder lanes 300.
- **Outlane specials (60 left, 44 right):** only with S29 or S30 on, after the saucer has reached 15,000. No run lit them.

Recommended settings are S31 and S32 on, for replays. The manual's text and tables are in [rules](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/rules.md) and [options](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/options.md). S24 has no function.

## The Play-More post

This is the machine's special mechanism: a post in the gap between the two lower flippers, at (0.448, 0.871).

1. At the start of a ball it is down, and a ball in the middle drains.
2. A ball over the top rollover button or on the center target closes 33. The ROM pulses 17, the post rises, and lamp 26, the two bulbs beside it, lights. The coil is off again at once; the post stays up by itself.
3. Up, the post closes the gap. A ball between the flippers bounces back to one of them.
4. A ball over one of the two buttons beside the bonus lamps (25) or through a feeder lane (1) makes the ROM pulse 1. The post drops and 26 goes out. A tilt, a game start and every new ball do the same.

No contact reports the post's position. A recreation must keep it from 17 and 1.

## The four flippers

Two long flippers at the bottom and two short ones at the sides, just below the drop target banks; Bally calls the upper pair Slap-Shot flippers. Each button drives the lower coil of its side through relay K1 (19). A contact at that flipper then closes the circuit of the upper one. So the upper flipper moves only after the lower one.

No CPU output drives them. PinMAME raises 45 and 46 together for the right button, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

## Ball path and other mechanisms

One ball. It rests in the outhole on 8. Coins and the credit button start the game: the ROM pulses 1, 13, 15 and the extra chime 5, kicks the ball out with 7 and raises relay 19. The player launches it with the plunger. It leaves the lane through a one-way gate at the right and follows the arch to the top.

- **Drop targets:** two banks of four at the sides, A at the top to D at the bottom: 24 to 21 at the left, 20 to 17 at the right. A contact stays closed while its target is down. 13 lifts the left bank, 15 the right one. By default both fire together.
- **Saucer:** in the middle of the top. The ROM scores first and then kicks with 8.
- **Alleys:** three star buttons one below the other on each side, beside the upper thumper bumpers.
- **Slingshots:** each has a leaf contact toward each end of its rubber, and the kicking arm between them.
- **Outlanes:** the manual says that the posts at their openings can be moved.

A ball that drains before it has scored is served again on the same ball.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12 to 15 and 31 have no contact. 41 to 48 have no strobe. −7 and −6 are the service buttons, 82 and 84 the flipper buttons. −5 belongs to a sound board, which this game lacks.
- 32 is the saucer, 33 the top rollover button and the center target. The location drawing on page 23 of the manual and the German manual exchange the two; the matrix sheet, the identification table and the ROM do not.
- 7 is three contacts: the panel tilt under the wood at the right front, and the plumb bob and the ball tilt in the cabinet. 1, 3, 16, 25, 33, 36 and 37 are two contacts each.
- Coils: 1 to 15 and 17 to 19 have loads, 20 has none ([coil sheet](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/coils.md)). At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 1, 13, 15 and 8 and raises 18. A slam (16) restarts the program and repeats this.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5. 9, 10, 12, 22, 24, 28, 38, 40, 51, 54 and 56 have no lamp. The public number is 16 × decoder + output + 1, not the transistor's number.
- 43 is the shoot-again insert on the playfield, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.
- 20 and 52 are two bulbs each, under the top and the center button of an alley; 4 and 36 are the bottom button alone. 42 is two bulbs, in the two upper thumper bumpers.

## General illumination

The playfield string has 25 bulbs, always lit: 21 sockets in the panel and one bulb under each of the top rollover button, the center rollover button and the two post-down buttons. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/general-illumination.md)). The thumper bumpers have no bulb of this string. The two back box strings have 15 and 16 bulbs, the coin door three.

## Defects of the retained table

These concern the table, not the machine:

- It binds alley-button lights to 12 and 28, which have no lamp, and puts the lights 4, 20 and 52 at other buttons than the wiring does.
- It lights the shoot-again insert of the playfield with 11, the back-glass text, instead of 43.
- It leaves 26, 36, 43 and 50 unbound. It lights the post by itself.
- It lacks the panel tilt and the bulb in the large hole at the right end of the rear arch. Its light for lamp 59 stands off the hole.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/cabinet-wiring.md) are transcribed from the manual and its schematic sheets. The [photo register](../../evidence/excerpts/bally.bobby-orr-s-power-play.1977/photo-register.md) describes the pictures. Fourteen harness runs are summarized in `evidence/runtime/by35/bobby-orr-s-power-play-1977-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
