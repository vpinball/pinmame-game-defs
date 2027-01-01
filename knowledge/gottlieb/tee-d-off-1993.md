# Tee'd Off (Gottlieb 1993)

Coverage: **partial, 94 %.** One thing is missing: the place of switch 80, the optical switch of the right ramp. Everything else is settled: all addresses, names, wiring, mechanisms and the other 170 placements. The [spatial audit](../../reports/spatial/gottlieb/tee-d-off-1993.md) lists the retained artifacts, fits and projections.

## Open question: switch 80

The manual prints the number on the ramp's channel behind the billboard, without a leader and without the part, and numbers on that drawing stand up to 0.15 from their parts. The retained table has its trigger near the number. Two complete machines show a metal bracket with a round fitting more than 0.1 further right, which may carry the opto ([what the sources show](../../evidence/excerpts/gottlieb.tee-d-off.1993/ramp-optical-switch.md)). A photograph of the ramp from the rear, or with the billboard off and the bracket in place, would settle it. The order of events does not depend on it: a ball that climbs the right ramp passes 80 before the center rollover 33.

## Identity and variants

Premier Technology sold it under the Gottlieb name as game #736, System 3, for four players: 3,500 units, May 1993 ([IPDB 2508](../../evidence/excerpts/gottlieb.tee-d-off.1993/identity.md)). The pinned PinMAME has three sets ([driver source](../../evidence/excerpts/gottlieb.tee-d-off.1993/driver-source.md)): `teedoff`, `teedoff1` (rev. 1) and `teedoff3` (rev. 3). They differ in the program ROM, the first one also in the display ROM. The tests of all three name every switch, lamp and solenoid alike, so they run on the same machine. The games were run on `teedoff3`.

## Ball path

- **Serve:** four balls. Three rest in the trough (14), the fourth in the outhole (24). The ROM releases one to the shooter lane (34) with 28 and then refills the trough from the outhole with 29. Close 14 and 24 at power-up.
- **Plunge:** up the right edge, past the optical switch 90, around the rear. A good plunge reaches the top hole (23), the "mean hole green": hole-in-one and mystery.
- **Right ramp:** up behind the captive ball, to the left behind the billboard past 80, back to the front onto the center rollover 33, and down to a post. The ROM drops the post with solenoid 6 for about half a second after 33, and the ball rolls slowly to the top flipper. While the game is tilted it drops the post about every 4.75 s.
- **Top flipper:** it points to the left, left of the middle. Its shots are the volcano (16), the top left spot target (83), the Pitch 'n Putt ramp to the top hole, and the lane behind the three left targets to the left side rollover (113).
- **Volcano:** solenoid 8 throws the ball out of the crater onto a wireform to the right flipper.
- **Center upkicker** (26): solenoid 9, a wireform to the left flipper. The ROM keeps the ball here while the gopher wheel spins.
- **Bottom upkicker** (36): at the right edge in front of the bullseye, solenoid 10.
- **Captive ball:** rear right; it hits the pop bumper (10), the top kicking rubber (13) and the top right spot target (93).

The wireform ends are the retained table's; the manual lists the wireforms but does not draw their course.

## Gopher wheel

A plate with twelve holes turns under a window in the middle of the board. The letters G O P H E R stand on it twice, clockwise, and a switch sits under each: 40 to 45 and 50 to 55. A 3/4 inch ball lies in one of the holes.

- The ROM pulses 25 for about 0.4 s. This is only the start signal: the wheel must spin, throw the ball out and come to rest by itself. In the same moment it turns the playfield's general illumination off for about 2.9 s.
- The wheel switch must open during the spin, and the one of the new letter close. In the run the ROM freed the ball in the center upkicker 5.9 s after the start signal, once the new letter's switch had closed. Without a switch it gave up 12.5 s after the start signal. At the end of the game the run left a switch closed: the ROM waited 12.5 s with the lights off, spun again and waited as long.
- "If the game does not see a ball in any hole after a timed period, then a new letter is spotted."
- At the end of each player's game it spins once more: 5,000,000 if the ball lands next to the displayed letter. Game adjustment 62 turns this off.

## Rules that a recreation needs

The manual's own list is in [rules](../../evidence/excerpts/gottlieb.tee-d-off.1993/rules.md). The most important:

- **Golf holes 1 to 9** must be made in order; the lamp of the active one flashes. 1, 6 and 9 are at the volcano, 2, 4 and 8 at the right ramp, 3, 5 and 7 at the bottom upkicker.
- **TEE:** the right ramp lights it with 34; the volcano then begins the round that the billboard indicates. The bumper, the rubbers, the bullseyes' rings and the two groups of targets at the right change that round.
- **Drop targets:** a target changes the light at the center upkicker from HOLE-IN-ONE (60) to SPIN (62). The fourth one raises the bank again, and the ROM goes back to HOLE-IN-ONE.
- **S-K-I-N-S-!** stands on the left cardholder, **G-O-P-H-E-R** on the right one, each letter a LED.
- **Pitch 'n Putt:** the post holds the ball for an aimed shot into the top hole.

## Address inventory

- Switches: strobe and return give the number. A0 to B7 are public 100 to 117 ([switch matrix](../../evidence/excerpts/gottlieb.tee-d-off.1993/switch-matrix.md)).
- 21 and 31 are the inner and the outer target of the left bullseye, 22 and 32 of the right one. 11 and 12 are two contacts each.
- 10, 83, 84, 91 to 94, 101 to 104 and 111 to 114 are "smart switches", piezo films that answer a movement. Pulse them. The manual's list leaves the mark off at 101 to 104, but gives them the part numbers of the marked ones.
- 80 and 90 are light beams: closed while a ball breaks the beam.
- 6 is the front door, 1 = closed. Hold it at 1 in play; at 0 the tournament button opens its menu.
- The flipper buttons are 141 (right) and 143 (left). PinMAME copies them into 82 and 81.
- Solenoids: the manual and the tests count from 0, PinMAME from 1. Public 1 to 10, 28 and 29 are coils, 11 to 19 flash lamps on the playfield, 20 to 23 pairs of flash lamps in the lightbox, 24 the motor of the gopher in the lightbox, 25 the wheel ([coils and playboard](../../evidence/excerpts/gottlieb.tee-d-off.1993/coils-and-playboard.md)).
- Relay A (26) and relay T (31) turn lights **off** while they are on: the lightbox insert and the playfield's twenty bulbs. Relay Q (32) feeds the flippers, the bumper and the three kicking rubbers.
- Lamps 100 to 104 are the billboard's golf balls, 90 to 93 the wheel's ([lamp matrix](../../evidence/excerpts/gottlieb.tee-d-off.1993/lamp-matrix.md)).

## Brightness in PinMAME

With modulated outputs the pinned PinMAME treats lamps 15 to 17 and 20 to 22 as the GOPHER LEDs, but the letters are 12 to 17. So 12 to 14 get the slow response of a bulb, and 21 and 22, two bulbs at the volcano, that of a LED. On and off are right.

## Defects of the retained table

These concern the table, not the machine:

- Its nudge pulses switch 151, which System 3 does not have. The tilt is -7.
- Its trigger for the right lane's light beam, sw90, stands 0.04 further left and 0.05 further back than the real one.
- Its lights for the flash lamps 13 and 15 stand 0.016 and 0.018 from their holes.
- It leaves switch 6 at 0, so the ROM believes that the front door is open.
- It has no callback for the lightbox lamps 20 to 23 and the gopher motor 24.

## Evidence

The [photo register](../../evidence/excerpts/gottlieb.tee-d-off.1993/photo-register.md) describes the pictures, the [script excerpt](../../evidence/excerpts/gottlieb.tee-d-off.1993/retained-script.md) the table, [parts](../../evidence/excerpts/gottlieb.tee-d-off.1993/parts.md) the assemblies and the spin unit, [cabinet and lightbox](../../evidence/excerpts/gottlieb.tee-d-off.1993/cabinet-and-lightbox.md) the rest of the machine, [general illumination](../../evidence/excerpts/gottlieb.tee-d-off.1993/general-illumination.md) the two strings. The harness runs are summarized in `evidence/runtime/gts3/tee-d-off-teedoff3-service-tests.json`. They began from factory settings with a host closing the contacts; no ball was simulated.
