# Star Trek (Bally 1979)

Coverage: **author ready.** Every device on the playfield is placed from a picture of one board and checked on at least one other. Eleven measured places, which carry twelve placements because the outhole switch and its kicker share one, lie outside the controls and are extrapolated from photographs of two boards, with their figures. The [spatial audit](../../reports/spatial/bally/star-trek-1979.md) lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1148-E for four players, 16,842 units ([IPDB 2355](../../evidence/excerpts/bally.star-trek.1979/identity.md)). It was manufactured in April 1979. The first back glasses show the crew in the uniforms of the television series, later ones in those of the film, and two plastics changed with them. IPDB names no change of the playfield. The MPU is the AS-2518-35. The sound module has no processor and no test button.

The pinned PinMAME has four sets for this one machine:

- `startrek` is the production program, with six-digit displays.
- `startreb` is Oliver's conversion to seven-digit displays. All nine scenarios ran on it with the same results.
- `startrec` is a free-play program of 2008. Three scenarios ran on it with the same results.
- `startred` is a free-play program of 2008 that scores a tenth of every value. Three scenarios ran on it: same coils and lamps, a tenth of each score.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls, and novelty awards: 50,000 points for specials).

- **Bonus:** 1,000 to 29,000, on the lamps 1, 17, 33, 49, 2, 18, 34, 50, 3 and 19 for 1,000 to 10,000 and 35 for 20,000; the lit ones add up. One step for the two rear lanes, the three targets at the right, the drop targets, the feeder lanes and the two left middle lanes; three steps for the saucer and the lit center target. The drain pays it times the multiplier. A tilt forfeits it.
- **B-A-L-L-Y:** the lanes B (31) and A (30), the targets L (29), L (28) and Y (27), or the saucer's lit letter. Made letters light in the center (14, 30, 46, 62, 58). The set pays the lit value 10,000, 25,000, 50,000, then special (12, 28, 44, 60). Special also lights an outlane (26 or 42).
- **Drop targets:** 500 and one step each, 5,000 more for the last. Each completed bank gives the lit award: 2X (52), 3X (36), special (20). The bank comes up at once.
- **Hyper Space:** the two star buttons (22, 18) and a lit feeder lane score the lit value and light the next: 2,000, 4,000, 6,000, 8,000, 10,000, extra ball (5, 21, 37, 53, 6, 22), then 10,000 each time. In novelty play the extra ball pays 30,000; the manual prints 25,000.
- **Saucer (32):** 3,000, three steps and the lit letter (7, 23, 39, 55, 8).
- **Alternating lamps:** every 10 points exchange 24 (center target 3,000), 54 (left middle outside lane 5,000) and 56 (left feeder lane) for 38 (inside lane 5,000) and 40 (right feeder lane).
- **Others:** lanes and targets of B-A-L-L-Y 300, unlit center target 300, unlit left middle lanes 500, top left target 500, unlit feeder lanes 300, outlanes 1,000, thumper bumpers 100, rebounds and slingshots 10.

The manual says that a thumper bumper scores 10 when it is not lit. The machine has no bumper lamp output, and the ROM always pays 100. The manual's text and tables are in [rules](../../evidence/excerpts/bally.star-trek.1979/rules.md) and [options](../../evidence/excerpts/bally.star-trek.1979/options.md).

## The Warp Speed lane

This is the machine's special shot. The lane runs up between the right thumper bumper and the long plastic at the right, turns right and opens into the shooter lane below its gate.

1. The ball drops into the shooter lane and closes 5, at (0.94, 0.328).
2. The ROM pays the bonus times the multiplier. Bonus and multiplier stay lit.
3. The ball rolls down to the plunger, and the player launches it again. It is still the same ball.

Every launched ball passes 5 on its way up. The ROM ignores the contact until the ball has scored something, so a launch pays nothing. Keep 5 as a real contact in the shooter lane; do not block it in a script.

## Ball path and other mechanisms

One ball. It rests in the outhole on 8. At a game start the ROM pulses 14, raises relay 19 and kicks the ball out with 7. The player launches it with the plunger.

- **Gates:** two one-way gates hang at the ends of the top arch. The launched ball passes the right one and cannot fall back into the shooter lane. In the retained table the left one stops it, so that it drops toward the lanes B and A and the saucer; a ball that comes up the Hyper Space lane at the left passes that gate toward the right.
- **Drop targets:** one bank of four at the left, A at the top to D at the bottom (4, 3, 2, 1). A contact stays closed while its target is down. 14 lifts all four, also at power-on, at a game start and for each new ball.
- **Saucer:** the ROM scores first and then kicks with 8. If the letter completes the set, the kick waits until the award has been paid.
- **Slingshots:** each has a leaf contact toward each end of its rubber, and the kicking arm between them.
- **Rebounds (23):** four contacts behind rubbers, one of them behind the drop targets.
- **Flippers:** the buttons drive the coils through relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right button, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

A ball that drains before it has scored is served again on the same ball.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12 to 15, 17 and 33 have no contact. 41 to 48 have no strobe. −7 and −6 are the service buttons, 82 and 84 the flipper buttons. −5 would be a button on the sound module, which this module lacks.
- 7 is three contacts: the panel tilt under the wood at the right front, and the plumb bob and the ball tilt in the cabinet. 23 is four contacts; 16, 36 and 37 are two each.
- Coils: 6 to 14, 18 and 19 have loads. 1 to 5, 15, 17 and 20 have none ([coil sheet](../../evidence/excerpts/bally.star-trek.1979/coils.md)). The playfield sheet draws a coil without a name at the pin of 15, but no list, plug sheet or self-test has one. At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 14 and 8 and raises 18. A slam (16) restarts the program and repeats this.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; 4 and 51 have no lamp. The public number is 16 × decoder + output + 1, not the transistor's number.
- 43 is the shoot-again insert on the playfield, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.
- 20 and 36 feed two inserts each, one beside the drop targets and one above the bonus lamps. 20 is SPECIAL and 3X, 36 is 3X and 2X.

## General illumination

The playfield string has 26 bulbs, always lit: 20 sockets in the panel, one in the slot of the top left target, one beside each of the two star buttons and one in each thumper bumper. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.star-trek.1979/general-illumination.md)). The two back box strings have 14 and 13 bulbs, the coin door three.

## Defects of the retained table

These concern the table, not the machine:

- It lights the shoot-again insert of the playfield with 11, the back-glass text, and sends 43 to a text box.
- Its light for lamp 59 stands beside the hole. Its lights at the star buttons stand beside the sockets.
- It has two lights of the general illumination without a socket: in front of the center target and at the lower right.
- Its wall for the top left target stands beside the slot. It lacks the panel tilt.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.star-trek.1979/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.star-trek.1979/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.star-trek.1979/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.star-trek.1979/cabinet-wiring.md) are transcribed from the manual and its schematic sheets. The [photo register](../../evidence/excerpts/bally.star-trek.1979/photo-register.md) describes the pictures. Twenty-four harness runs are summarized in `evidence/runtime/by35/star-trek-1979-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
