# Comet (Williams, 1985)

Williams model 540, June 1985, System 9 (PinMAME `GEN_S9`), 8,100 units (IPDB 548). Design Barry Oursler, art
Python Anghelo, software Brian Dolatowski and Bill Pfutzenreuter. Two production game ROMs exist in PinMAME,
`comet_l4` and `comet_l5`; both run the same machine. One ball, two flippers, no multiball.

Sources: Instruction Manual 16-540-101 with schematics and its one-page adjustment supplement, the Williams parts
catalog's Comet page, the pinned PinMAME driver, the known-working VPX script v2.3, the retained VPX table v1.0.1 it
grew from, IPDB's and owners' photographs, and LibPinMAME harness runs of both ROMs. The excerpts under
`evidence/excerpts/williams.comet.1985/` quote every table and drawing relied on here.

## Controller and addressing

- System 9 is the System 11 controller family in PinMAME: an 8x8 switch matrix at public 1-64, an 8x8 lamp matrix at
  1-64, solenoids 1-16 (controlled) and 17-22 (special), the game-on enable at 23, four 7-digit score displays and a
  4-digit credit / ball-in-play display.
- The manual's printed switch, lamp and solenoid numbers are the public addresses. The ROM's own tests prove it for
  switches 1-50 (Test 03 shows each closure's number) and solenoids 1-16 (Test 02 pulses the number it shows). The
  specials 17-21 are proved by their trigger switches.
- The switch matrix reads uninverted: every switch is normally open and active at public 1.
- Display order in LibPinMAME: index 2 is player 1, 3 player 2, 0 player 3, 1 player 4; 4 and 5 are the credit digits,
  6 and 7 the ball-in-play / match digits.
- DIP 0 is CPU jumper W5 on PIA U5 PA7, which the manual says is fitted; it reads 0.

## Playfield and rules

- **1-9-8-6** (top lanes 20-23, lamps 20-23) scores 50,000 and lights All Scores 2X on ball 1, 3X on ball 2 and 5X on
  ball 3 (lamps 53-55) for 20 s. The right flipper button moves the lit lane one to the right.
- **Ducks** (left standups 10-13, lamps 10-13) light the Corkscrew's duck-bonus collect (19); **rabbits** (right
  standups 14-17, lamps 14-17) light the Funhouse's rabbit-bonus collect (24). Lamps 48 and 40 show a finished bank.
  At the factory setting one target can spot a second one (adjustment 34).
- **COMET ramp.** Finishing both banks lights the ramp: 30K, 50K, then 100K with extra ball, 100K with special
  (lamps 49-52), each step on a 15 s timer.
- **Dunk the Dummy.** The drop target (29) exposes a bull's-eye (18) that advances the bonus multiplier 2X-5X
  (lamps 61-64).
- **Cycle Jump.** Lower, center and upper ring score 10,000 / 20,000 / 30,000, or 20,000 / 50,000 / 200,000 after the
  left return lane (44) has lit them (lamps 25-27). Finishing both banks a second time adds a moving extra ball
  (lamps 28-30).
- **One Million.** With 5X lit on the last ball, the lit upper ring scores 1,000,000. The million run shows exactly
  that amount.
- **Specials** at the Corkscrew (9) and the two drains (31, 32) follow the third completion of both banks.
- The ball scores the duck bonus (33-39) when balls 1 and 3 drain and the rabbit bonus (41-47) when ball 2 drains.

## Ball path and mechanisms

- **Outhole and shooter lane.** The one ball rests in the outhole (45); initialize it closed. The kicker (1) sends it
  straight to the shooter lane, where it rests on the plunger switch (46). There is no trough.
- **Corkscrew.** An orange spiral ramp in the rear left corner. The shot goes up the long lane on the left edge, through
  the wire gate 19, up the spiral round its flash-lamp post and out over the star rollover 9 beside the top lanes.
  Pulse 19, then 9. The switch list calls 19 the "Exit Switch", but the ROM scores 20,000 on 19 and collects the lit
  duck bonus on 9 only when 19 closed first; in the reverse order the bonus stays lit. A failed shot rolls back out
  over 19.
- **COMET ramp.** A clear ramp from the center of the playfield, round the top above the jet bumpers and back down to
  the right wall. Its entrance gate is **50** and its exit gate **28**. The manual's switch list and drawing print the
  two names the other way round; its matrix, the parts catalog, an owner's connector test and the ROM's scoring agree
  on this order. 50 scores 10 points; 28 scores the ride. Scripts that pulse 28 at the mouth follow the misprint.
- **Cycle Jump.** A jump ramp throws the ball into one of three plastic rings in line over a sloping lane. The upper
  ring has rollover 27, the center ring 26, and the lower ring a kick-out hole (25, coil 6). The ball always ends in
  the hole: 27, 26, 25 from the upper ring and 26, 25 from the center one. Hold 25 until 6 fires.
- **Funhouse** kick-out hole on the right (24, coil 3). Hold 24 until 3 fires.
- **Dummy drop target.** One coil (2) raises it, at game start, with each new ball, after the bull's-eye is hit, and
  when its 20 s timer runs out. Hold 29 closed while it is down.
- **Slingshots ("kickers")** 17 (left, switch 47) and 18 (right, 48) and **jet bumpers** 19 (upper, 40), 20 (left, 41)
  and 21 (lower, 42) are special solenoids: on the machine each device's own special switch fires its coil through the
  CPU board while the game-on enable is set; in PinMAME the listed matrix switch publishes the coil (`sxx.ssSw`). Both
  retained VPX tables exchange 41 and 42 between the left and lower bumpers.
- **Flippers.** Two 50 V flippers (FL23) wired to the cabinet buttons through the CPU board's flipper relay K1, so they
  work only while the game-on enable 23 is set. PinMAME fabricates 45/46 from button 82 and 47/48 from button 84.
- **Lane change.** Switch 30 is stacked on the right flipper and closes with it. PinMAME copies flipper-column button
  82 into 30 (`FLIP_SWNO(0,30)`), so a consumer drives 82. The left side has no matrix switch.

## Flashers, illumination and cabinet outputs

- **Flashers** are pairs of #63 lamps in series: 4 at the Corkscrew, 5 at the Cycle Jump, and 7-10 behind the backglass
  fireworks for players 3, 1, 4 and 2. One manual list exchanges 7 and 10.
- **Playfield, coin-door and insert illumination (11).** Solenoid 11 energizes relay K1 on the power supply, whose
  resting contact feeds all the 6.3 V AC illumination. Public 1 means lights off. The ROM holds it on while tilted.
  The playfield has 29 of these bulbs: 26 sockets in the board and one #44 bulb in each jet bumper. The coin door has
  three. The script uses 11 for the playfield lights only.
- **Backbox insert illumination (13).** The solenoid table names it; two of the manual's lists call it not used.
  Photographs show the relay on the edge of the insert board, switching the brown and green feed of the backbox bulbs.
  That feed comes from K1, so the backbox is dark while either 11 or 13 is on. Public 1 means backbox lights off. The
  ROM uses it for blackouts: from game start until the served ball rests on the plunger switch 46, with the slingshots,
  at the COMET ramp's mouth and at the drains.
- **Token dispenser (12)** exists on German games only; elsewhere nothing is fitted. The ROM pulses it with a credit
  award, together with the **knocker** (15).
- **Coin lockout (16)** stayed energized in attract mode and play in the observed runs; the diagnostics drop it.
  The manual says it also drops once the credits exceed the maximum, until they fall below it.
- Lamps 1-8 and 58 are in the backbox. **59** is the ONE MILLION WHEN LIT sign behind the Cycle Jump's upper ring, with
  two bulbs in parallel.

## Lamps 57 and 59

The lamp matrix prints One Million at both numbers. The lamp list gives 57 to the Cycle Jump sign and calls 59 not used.
Photographs of the backs of several signs show the reverse: both sockets hang on one yellow-grey and one red-orange wire, which
are column 8 and row 3 of the matrix, lamp 59. Row 1, lamp 57, has a red-brown wire, and no bulb is on it. The ROM switches
the two numbers together, so a table that lights the sign from 57 looks right as well; 59 is the lamp that exists.

## Spatial placement

The retained VPX table supplies the frame and the switch and coil positions. The manual's switch, solenoid and lamp drawings
were read independently: all 107 checked placements land within 0.07 normalized of their own callout. The lamp inserts, the
26 illumination sockets and the four playfield flash lamps are measured on the table's playfield picture and checked on
photographs of three bare boards, on which they agree within 0.01. An insert's position is its opening in the board; the bulb
stands in a socket below it.

The lane-change switch (30) and the playfield tilt (49) hang below the board and are measured on photographs of two
machines' undersides. The switch drawing puts callout 30 about 0.12 too far right. The tilt's position is good to about
0.05. The two bulbs of the ONE MILLION sign are projected from the sign the table models, and their place is observed
only: three photographs see it within 0.03 of the model, but only at the height that the model gives it. The record stays
partial for this lamp alone. `evidence/excerpts/williams.comet.1985/spatial-method.md` has the details.

## Attract, start and tilt

No solenoid moves in the observed attract mode except the coin lockout, which stays on. The credit button makes the
ROM kick the outhole (1), raise the drop target (2), black out the backbox (13) and enable play (23). One closure of
the playfield tilt (49) or the ball-roll tilt (2) ends the ball; the plumb bob (1) needs three at the factory setting.
While tilted, 23 is off, 11 is on and lamp 3 is lit until the ball drains.

## Diagnostics

Manual-Down (-6 at 0) plus Advance (-7) enters the display test; Auto-Up and Advance then step Test 00 (sound), 01
(lamps), 02 (solenoids) and 03 (switches), with the test number in the credit display. In Test 02 the match display
steps 01-16 and wraps to 01; the manual's "01 through 25 ... sub-test 25" does not happen on these ROMs. Specials are not stepped. In
Test 03 the ball-in-play display shows each closed switch, 1-50.

## Edition and ROM differences

`comet_l4` and `comet_l5` share all game data and the sound and speech ROMs; only the U20 game ROM differs. The L-4
solenoid test is identical to L-5's. The pinned catalog has no other edition, conversion or community firmware.
