# Six Million Dollar Man (Bally 1978)

The record is `author_ready`. The machine came out in October 1978; the identifier keeps the 1977 of its project date, because published identifiers do not change. Every address of the production ROM has a purpose or a stated reason why nothing is fitted. Every device on the playfield is placed from a picture of one board and checked on at least one other. Twenty measured places lie outside the controls and are extrapolated from photographs of two boards, with their figures. The [spatial audit](../../reports/spatial/bally/six-million-dollar-man-1977.md) lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1138-E for six players, 10,320 units ([IPDB 2165](../../evidence/excerpts/bally.six-million-dollar-man.1977/identity.md)). IPDB has a pilot run of about 100 games with wedge sockets and #444 bulbs; production used bayonet sockets and #44 bulbs. It names no other change. The MPU is the AS-2518-35. The sound module AS-2888-1 has no processor and no test button.

The pinned PinMAME has four sets for this one machine. All eight scenarios ran on each of them:

- `smman` is the production program, with six-digit displays.
- `smmanb` is Oliver's conversion to seven-digit displays, with the same results.
- `smmanc` is a free-play program of 2008, with the same results.
- `smmand` is a free-play program of 2008 that scores a tenth of every value.

## Six displays

The player displays 5 and 6 are extra to the board set. Their latch strobes come from lines that other games use otherwise. The line of player 6 is the one PinMAME also shows as solenoid output 20, which has no load here ([displays](../../evidence/excerpts/bally.six-million-dollar-man.1977/displays.md)). Ignore 20. The maximum of five credits, PinMAME's default, stops a six-player start from one coin-up: add coins during the first ball, or raise S17 to S19.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls, and novelty awards: 20,000 points for a special or an extra ball).

- **Bonus:** starts at 1,000 and ends at 29,000, on the lamps 1, 17, 33, 49, 2, 18, 34, 50, 3 and 19 for 1,000 to 10,000 and 35 for 20,000; the lit ones add up. One step for each top lane, each left target and each full round of the spinner lamps, three for the saucer, five for the bionic number. The drain pays it times the multiplier. A tilt forfeits it.
- **5-0-0-0-0, the bionic number:** the lanes 18 (5) and 17 (0) and the targets 24, 23 and 22 (0, from the rear to the front), 500 each. A made part goes out (7, 54, 38, 22, 6) and lights its digit in the center (9, 56, 40, 24, 8). The set is kept from ball to ball by the manual. Complete, it pays 50,000 and five bonus steps and opens the free-ball gate. With S29 off the third completion on one ball also gives the special; 55 is lit before it.
- **Saucer (32):** pays the lit value and moves on: 3,000 (51), 5,000 (37), then 30 points with the 2X (58), 3X (42) and 5X (26) bonus, then 10,000 each time (10). The visit that sets 5X also lights the outlane special.
- **Drop targets:** 30 each and 3,000 more for the last. The first bank of a ball lights both spinners (25, 57) for 1,000 a turn, the second gives an extra ball, every later one the special (12, 28, 44).
- **Spinners (20, 21):** 10 each time, and the lit pair of 4, 20, 36, 52 and 5 moves one step.
- **Outlanes (14, 15):** 1,000, or the special with 23 or 39 lit. With S22 off the special changes sides. The manual has every 10-point score do that. In the runs the awards of 500 points did, and scores of 10 and 100 did not.
- **Others:** center target and flipper feed lanes 500, top targets and thumper bumpers 100, slingshots, rollover buttons and the rebound 10.

The manual's text and tables are in [rules](../../evidence/excerpts/bally.six-million-dollar-man.1977/rules.md) and [options](../../evidence/excerpts/bally.six-million-dollar-man.1977/options.md).

## The Play-More post

A post stands in the gap between the flippers. Coil 13 lifts it, and it stays up by itself until coil 1 releases it.

1. The saucer (32) or the center target (29) raises it. The two bulbs of lamp 53 beside it light the red disc around it.
2. A rollover button (25), a flipper feed lane (35), the drain or a tilt lowers it.

No contact reports its position. The ROM pulses 13 again when the post is already up.

## The free-ball gate

A wire gate on a pivot stands at the foot of the right outlane. Without power it is upright and closes the way to the shooter lane, so the ball rolls to the outhole. Coil 17 opens it after 5-0-0-0-0. Then a ball from the right outlane rolls into the shooter lane and the player launches it again. The ROM turns 17 off as soon as the ball closes 14. Let that ball pass before the gate closes. A drain also closes it.

## Ball path and other mechanisms

One ball. It rests in the outhole on 8. At a game start the ROM pulses 15, raises relay 19 and kicks the ball out with 7. The player launches it with the plunger. The ball runs over the top rollover button (26), which stops the flashing of the player's score.

- **Gates:** one-way gates hang at both ends of the rear arch and beside the right top lane.
- **Drop targets:** one bank of five at the right, A at the top to E at the bottom (5, 4, 3, 2, 1). A contact stays closed while its target is down. 15 lifts all five, also at power-on, at a game start and for each new ball.
- **Slingshots:** each has a leaf contact toward each end of its rubber, and the kicking arm between them.
- **Rebound:** a contact behind the drop targets shares address 26 with the top button.
- **Flippers:** the buttons drive the coils through relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right button, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

A ball that drains before it has scored is served again on the same ball. In two of the runs the first slingshot hit of a ball fired its coil without adding its 10 points.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12, 13, 19, 30, 31, 33 and 34 have no contact. 41 to 48 have no strobe. −7 and −6 are the service buttons, 82 and 84 the flipper buttons. −5 would be a button on the sound module, which this module lacks.
- 7 is three contacts: the panel tilt under the wood at the right front, and the plumb bob and the inclined tilt in the cabinet. 16, 25, 26, 35, 36 and 37 are two each.
- Coils: 1, 6 to 15 and 17 to 19 have loads. 2 to 5 and 20 have none ([coil sheet](../../evidence/excerpts/bally.six-million-dollar-man.1977/coils.md)). At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 15, 13, 1 and 8 and raises 18. A slam (16) restarts the program.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; 21, 41, 43, 47, 60 and 63 have no lamp. 41 still switches, with every award of 500 points. The public number is 16 × decoder + output + 1, not the transistor's number.
- 11 is the shoot-again insert on the playfield and, through a second plug pin, the text on the back glass. 59, the credit indicator, shines through a lens in the apron at the left.
- 4, 20, 36, 52 and 5 feed one insert at each spinner lane. 10, 26 and 42 feed one insert at the saucer and one at the bonus lamps.

## General illumination

The playfield string has 33 bulbs, always lit: 27 sockets in the panel, one beside each of the three star buttons and one in each thumper bumper. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.six-million-dollar-man.1977/general-illumination.md)). The two back box strings have 16 and 12 bulbs, the coin door three.

## Defects of the retained table

These concern the table, not the machine:

- It sends 38 from the left bumper and 40 from the bottom one, and 20 from the left spinner and 21 from the right one. Both pairs are the wrong way round.
- It pulses 26 at the top button only and has no contact behind the drop targets.
- It lacks eight sockets of the general illumination, sets the bulbs of the star buttons at the buttons' centres, and its light for lamp 59 stands beside the hole.
- It flashes lights with the bumper coils, which the machine does not have. It lacks the panel tilt.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.six-million-dollar-man.1977/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.six-million-dollar-man.1977/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.six-million-dollar-man.1977/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.six-million-dollar-man.1977/cabinet-wiring.md) are transcribed from the manual and the schematic sheets bound into it. The [photo register](../../evidence/excerpts/bally.six-million-dollar-man.1977/photo-register.md) describes the pictures. Thirty-two harness runs are summarized in `evidence/runtime/by35/six-million-dollar-man-1977-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
