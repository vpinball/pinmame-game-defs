# Raven (Gottlieb 1986)

Coverage: **author ready.** Every contact, coil, controlled lamp and illumination bulb of the playfield is placed, each from a picture of a bare board or a photograph and checked on at least one other photograph. The [spatial audit](../../reports/spatial/gottlieb/raven-1986.md) lists the retained artifacts, fits and projections.

## Identity and variants

Premier Technology sold it under the Gottlieb name as game #702, System 80B, for four players: 3,550 units, March 1986 ([IPDB 1922](../../evidence/excerpts/gottlieb.raven.1986/identity.md)).

The pinned PinMAME has six sets for this one machine ([driver source](../../evidence/excerpts/gottlieb.raven.1986/driver-source.md)): `raven`, the production program, `ravena`, its revision 1, the German `raveng` (#702Y), and a free-play conversion of each (`ravenfp`, `ravenafp`, `ravengfp`). All six use the same board declaration and sound ROMs. Only `raven` was run. The set `rambo` is an unofficial retheme and not recorded.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (3 balls):

- **Ramp:** it is up at the start of a ball. The three top rollovers (43, 53, 63) lower it; a lit side rollover raises it again.
- **Top rollovers:** 5,000 while the lane's lamp (9, 10, 11) is lit, and the lamp goes out. All three move the bonus multiplier and start again. The right flipper's contact 75 moves the lit lanes.
- **Multiplier:** the lit lamps add up. 1X and 2X lit together (34 and 35) mean 3X; 36 is 4X, 37 is 8X.
- **Side rollovers** (71, 72): 50,000 each. One of their lamps (51 left, 47 right) is lit, and every contact of a pop bumper (46) or rubber (45) moves the light to the other side. The lit one also moves the multiplier and raises the ramp.
- **Top spot targets** (40, 50, 60, 70): 10,000 while the lamp (5 to 8) flashes, then 1,000. With all four made the lamps strobe for a time. A target hit while its own lamp is lit then pays 10,000 and lowers the ramp, and gives the special when lamp 38 is lit.
- **Bottom spot targets** (41, 51, 61 left; 42, 52, 62 right): 10,000 while the lamp (41 to 46) flashes, then 1,000. Three on one side raise one of the four snipers, chosen at random.
- **Snipers** (44, 54, 64, 74): 50,000 for the raised one while its lamps (17 to 20) flash. The six bottom spot lamps then strobe for a time. A bottom target hit meanwhile lights EXTRA (39), the next time BALL (40), and gives the extra ball. Three snipers light the special; an option switch asks for all four.
- **Spinner** (76): 1,000 a turn. A return rollover (55) makes lamp 21 flash for a time; a turn then pays 10,000.
- **Helicopter:** three spinner turns about 0.12 s apart start its motor, lamp output 2. It stops within half a second after the last turn. Turns 0.3 s apart never started it.
- **Others:** pop bumper 1,000, rubber 30, top rollunder and star rollover (73) 3,000, outside rollover (65) 10,000.
- **Extra ball:** with PinMAME's defaults option switch S28, novelty, is on; it then paid 500,000 and fired the knocker.

The manual's own text, with the values for five balls, is in [rules](../../evidence/excerpts/gottlieb.raven.1986/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/gottlieb.raven.1986/options.md).

## Ball path and mechanisms

One ball, no kick-out hole, and no contact in a trough or in the shooter lane.

- **Outhole** (67): the drained ball rests here. Solenoid 9 kicks it to the right, over the ball return, into the shooter lane. The ROM fires it at the start of a ball and repeats it while the contact stays closed, so the contact is closed before the first game too.
- **Ramp:** a steel ramp at the left edge with a fixed platform at the rear. The coil on lamp output 16 holds its flap up; the ball then passes under it. With the coil off the flap lies on the board, and a ball from the lane climbs it, crosses the platform, passes the wire gate (73) and comes back over a clear plastic ramp between the top pop bumpers. The ROM has no contact for the ramp's position.
- **Snipers:** four single drop targets, which the ball rolls over when they are down. Each has a reset coil (solenoids 1, 2, 5, 6) and a trip coil (lamp outputs 12 to 15). Their contacts are closed while the target is down. The ROM drops all four at the start of each ball.
- **Spot targets:** ten standup targets, four yellow ones at the rear and three red ones on each side. Each group stands in one slot.
- **Kicking rubbers:** two, over the flippers. Two contacts behind the rubber fire the coil directly, a third one reports as 45. The rubbers of the two deflectors over the side rollovers have such a contact too, but no coil.
- **Pop bumpers:** four, each with a driver board of its own. All report as 46.
- **Flippers:** two, wired through the cabinet's buttons. A host must close 75 together with the right flipper; PinMAME does not derive it from the button 112.
- **Relay Q** (lamp output 0, repeated as solenoid 10): supplies the flippers, kicking rubbers and pop bumpers. All of them are dead while it is off.
- **Relay T** (lamp output 1, repeated as solenoid 11): puts the playboard illumination out. The ROM pulses it in play as an effect.

## Address inventory

- Switches: strobe and return give the number, 00 to 77 ([switch matrix](../../evidence/excerpts/gottlieb.raven.1986/switch-matrix.md)). On the playboard 40 to 46, 50 to 55, 57, 60 to 65, 67 and 70 to 76 have contacts. 56 and 66 are spare. 07, 17, 27, 37 and 47 are in the cabinet ([cabinet](../../evidence/excerpts/gottlieb.raven.1986/cabinet.md)). 06 and 16 are the advance buttons, which PinMAME replaces with copies of the flipper buttons 114 and 112.
- 45 and 46 are four contacts each, 57 three, 55, 65 and 73 two. −1 is the slam switch, normally closed: public 1 is the slam.
- Solenoids: 1, 2 and 4 to 9 have loads, 3 has none ([coils](../../evidence/excerpts/gottlieb.raven.1986/coils.md)). 4 and 7 are #67 flash lamps behind transistors. The chart of the solenoid test names 2 and 6 as trip coils; the wiring sheet, the table and the runs have reset coils there.
- Lamp outputs 0, 1, 2, 4 and 12 to 16 are no lamps: the relays Q and T, the helicopter's motor relay, a sound command bit, the four trip coils and the ramp coil. 48, 49 and 50 have no load ([lamps](../../evidence/excerpts/gottlieb.raven.1986/lamps.md)).
- Lamps 17 to 20 are two bulbs each: one below the long insert, one at the target.
- Outputs 48 to 51 are always the opposites of 44 to 47, as the driver board takes them from the same latch.
- Eight coils and eleven lamp circuits have no output. They carry bindings of this record, `physical.output.direct` and `physical.output.direct-lamp`, which no controller drives.
- The sound board's test button is option input 33; leave it at 0. Input 42 at 1 disables the background sound.

## Chaser lamps and ramp lamp

An auxiliary board steps through ten outputs, AL1 to AL10, as long as the machine is on. No output of the CPU reaches it. The printed parts give about 0.09 s for a step; no machine was timed. The dial in front of the flippers shows all ten. The lane at the left shows AL1 to AL9 from the front to the rear, but only while the ramp is down: a contact at the ramp coil supplies these nine bulbs. The same contact lights the bulb below the red star rollover.

## General illumination

Eighteen bulbs, lit unless relay T is on, four of them in the pop bumpers. The sheet prints no count; it was made on photographs of bare, wired and lit boards ([general illumination](../../evidence/excerpts/gottlieb.raven.1986/general-illumination.md)). The lightbox has a fluorescent lamp, which nothing switches.

## Defects of the retained table

These concern the table, not the machine:

- It switches its playfield lighting with lamp 4, which is a bit of the sound command. Relay T, lamp 1, does it in the machine.
- Its timer for the lane's chaser lamps is never enabled.

## Evidence

The [driver board](../../evidence/excerpts/gottlieb.raven.1986/driver-board.md) and the [sound board's option port](../../evidence/excerpts/gottlieb.raven.1986/sound-board.md) are transcribed from the manual; [a scan of the sound ROMs](../../evidence/excerpts/gottlieb.raven.1986/sound-dip-scan.md) shows which bits of the port the program reads. The [photo register](../../evidence/excerpts/gottlieb.raven.1986/photo-register.md) describes the pictures, the [script excerpt](../../evidence/excerpts/gottlieb.raven.1986/retained-script.md) the table. Seven harness runs are summarized in `evidence/runtime/gts80/raven-1986-harness.json`. They began from empty memory with a host closing the contacts; no ball was simulated.
