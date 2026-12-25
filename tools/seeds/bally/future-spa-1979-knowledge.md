# Future Spa (Bally 1979)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other board's photograph. Six placements, at five places, lie outside the controls of their photographs; their figures are in the device notes and in the [spatial audit](../../reports/spatial/bally/future-spa-1979.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1173-E, a wide-body for four players, 6,400 units, manufactured in December 1979 ([IPDB 974](../../evidence/excerpts/bally.future-spa.1979/identity.md)). It was Bally's first game with a continuous background sound.

The pinned PinMAME has two sets for this one machine:

- `futurspa` is the production program, with six-digit player displays. All runs and rules below are from it.
- `futurspb` is Oliver's seven-digit conversion of 2004. It needs seven-digit player displays. Its ROM was not available and it was not run; that it fits this machine rests on the pinned driver source, which gives it the same hardware, inputs, lamp columns and sound ROM.

## Rules that a recreation needs

The game is about the nine letters of FUTURE SPA in the middle of the playfield. The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls):

- **FUTURE:** six lanes at the top, one letter each, 500 points. A lane lights its letter and puts out its own lamp.
- **SPA:** the center target spots S, P and A in this order, 500 points each. With all three lit (58) it scores 5,000, and the bottom left thumper bumper lights (56) and scores 1,000 instead of 100.
- **Both words:** the first completion lights the 18K bonus (19), the second exchanges it for the 36K bonus (35) and lights the special arrow (51). The third is the special. Each completion relights all lanes and letters. With S6 and S7 both off the special gave nothing.
- **Bonus:** the drain scores 2,000 for each lit letter plus the 18K or 36K bonus, times the multiplier. The letters and the 18K, 36K and special lamps stay for the player's next ball.
- **Drop targets:** four targets in line at the left, 400 points each. The first lights both spinners (1,000 a turn instead of 100), the second 2X, the third 4X, the fourth 6X and the extra ball lamp (26). The futurity target behind them then lights the special (42), after that the 20,000 lamp (10), and scores 20,000 from then on. The ROM raises the bank only when the ball drains, so one ball can play it once. With S6 and S7 off the target scored 25,500 for the extra ball and 500 for the special.
- **Green arrows (57, 9):** when F-U-T-U-R-E is complete, one of the two is lit, over the first U or the R lane. That lane scores 5,000.
- **Yellow arrows (41, 25):** one of the two is lit, over the T or the second U lane. That lane opens the gate at the lower left.
- **Spots-letter lamps:** the slingshot, the thumper bumpers and the rebounds step three states: none, drop targets (63), kickback (60). Lit, the drop targets or the kickback also spot the next letter.
- The slingshot and the thumper bumpers also exchange the two green and the two yellow arrows. The rebounds and the spinners do not.
- **Rollover button:** 2,000, 4,000, 6,000, 8,000, then 10,000, and it always spots a letter. **Saucer:** 3,000, 6,000, then 9,000. **Kickback:** 3,000, 5,000, 7,000, then 9,000. All three start again on the next ball.
- Thumper bumpers score 100, the rebounds 30, the slingshot 10, the three inner lanes at the lower left 500.

S16 lights both arrows of a pair at once, S24 keeps the spots-letter lamps on, S8 keeps lamp 56 on, and S32 lets the drop target special be collected again. The manual's rule text and tables are in [rules](../../evidence/excerpts/bally.future-spa.1979/rules.md) and [options](../../evidence/excerpts/bally.future-spa.1979/options.md). S14, S15 and S23 have no printed function.

## The gate and the four lanes at the lower left

This is the machine's special mechanism. From the outside in, four lanes stand side by side:

| lane | switch | leads to |
| --- | ---: | --- |
| kickback | 28 | the plunger of coil 9, which kicks the ball back up |
| left outlane | 27 | the outhole |
| gate lane | 26 | the outhole or the left flipper, by the gate |
| flipper feed lane | 25 | the left flipper |

The gate is a wire flap. Its pivot stands in the hole at (0.117, 0.733), at the foot of the divider between the outlane and the gate lane.

1. **At rest it is closed.** The flap stands slanted across the foot of the gate lane, from the pivot up to the post between the gate lane and the feed lane. A ball from 26 is turned into the outlane's path and drains. Photographs of machines switched off show it so, and the manual's parts drawing has it in the same place.
2. A ball through the top lane with the lit yellow arrow makes the ROM raise 17 and light 54. The coil (GA-34-4000) holds the flap upright along the divider. A ball from 26 now rolls down the feeder to the left flipper.
3. That ball closes 26: 3,000 points, and the ROM drops 17. The ball is already passing, so a recreation must not let the falling flap throw it back.
4. A drain also drops 17. The ROM lights a yellow arrow again when the gate closes.

No switch reports the gate's position. The retained table models it the same way: its diverter stands closed and opens while the output is on.

## Ball path and other mechanisms

One ball. It rests in the outhole on 8. Coins and the credit button start the game: the ROM pulses 2, raises the flipper relay 19 and pulses 7, which kicks the ball into the shooter lane. The player launches it with the plunger. It leaves the lane through a one-way gate at the right and follows the arch. A one-way gate stands on the arch rail at each end of the six top lanes.

- **Drop targets:** one behind the other in a lane at the left. The ball reaches a target only when those before it are down. Each contact (1 to 4) stays closed while its target is down. Coil 2 lifts all four.
- **Thumper bumpers:** five. Bally's names say where they stand to each other: "bottom left" (37) is at (0.77, 0.67), on the right half of the playfield. Its cap is the only one marked 1000 POINTS WHEN LIT and is lit by the matrix lamp 56; page 7 of the manual calls it the right bottom bumper by mistake.
- **Slingshot:** only one, at the left, with a leaf contact toward each end of its rubber and the kicking arm between them. The rubber opposite is passive and has one of the four 30-point contacts.
- **Flippers:** wired through the buttons and relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right one, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight, and 29 to 34 have no contact. 41 to 48 have no strobe. −7 to −5 are the service buttons, 82 and 84 the flipper buttons.
- 7 is three contacts: the panel tilt under the playfield at the right front, and the plumb bob and the ball tilt in the cabinet. 13 is four contacts; the matrix sheet prints three, the identification table four, and the photographs show four. 16 is two slam contacts.
- Coils: 2, 6 to 15 and 17 to 19 have loads; 1, 3, 4, 5 and 20 have none ([coil sheet](../../evidence/excerpts/bally.future-spa.1979/coils.md)). At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 2, 9 and 8 and raises 18. A slam (16) restarts the program and repeats this.
- One 1 A slow-blow fuse under the playfield feeds all playfield coils except the flippers.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; 31 and 47 have no lamp. The public number is 16 × decoder + output + 1, not the transistor's number.
- 43 is the insert between the flippers, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.

## Back-glass letters

The words Future Spa on the back glass are drawn as outlines with twelve bulbs behind them. The auxiliary lamp driver A9 lights them: 65 to 67, 81 to 83, 97 to 99 and 113 to 115 ([sheet and bulb chart](../../evidence/excerpts/bally.future-spa.1979/auxiliary-lamp-driver.md)). F and T of the upper word and S of the lower one have two bulbs each. The ROM chases the bulbs in the order of their printed numbers: 65, 81, 97, 113, 66, 82, 98, 114, 67, 83, 99, 115.

68, 84, 100 and 116 are the decoders' unused fourth outputs. PinMAME shows them on from power-on; no bulb is there. The board has two selector bits and the program never strobes a selector above 3, so the higher addresses of each group stay off.

## General illumination

The playfield string has 34 bulbs, always lit: thirty sockets in the panel and one bulb in each thumper bumper except the bottom left one. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.future-spa.1979/general-illumination.md)). The back box string and the three coin-door lamps are recorded without a playfield place. The count of the back box is not printed and not recorded.

## Defects of the retained table

These concern the table, not the machine:

- It resets the drop targets on 18, the coin lockout. The reset coil is 2.
- It lights the rollover button (`l45b`) with 45, which is GAME OVER.
- Its nudge list names `Bumper4` twice and leaves out `Bumper5`.
- It lacks the panel tilt, the bulb in the large hole at the right rear, and the twelve back-glass letters.
- `Drain` and `l59` stand away from the real outhole and credit lamp.
- Its spinner objects hang over the lanes; the contacts are worked through holes beside them.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.future-spa.1979/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.future-spa.1979/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.future-spa.1979/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.future-spa.1979/cabinet-wiring.md) are transcribed from the manual. The [photo register](../../evidence/excerpts/bally.future-spa.1979/photo-register.md) describes the pictures. Nine harness runs are summarized in `evidence/runtime/by35/future-spa-1979-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
