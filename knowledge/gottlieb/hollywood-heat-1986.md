# Hollywood Heat (Gottlieb 1986)

Coverage: **author ready.** Every contact, coil, controlled lamp and illumination bulb of the playfield is placed, each from a picture and at least one other board's photograph. One place, the ball release, lies outside the controls of its photographs; its figures are in the device note and in the [spatial audit](../../reports/spatial/gottlieb/hollywood-heat-1986.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Premier Technology sold it under the Gottlieb name as game #703, System 80B, for four players: 3,400 units, June 1986 ([IPDB 1219](../../evidence/excerpts/gottlieb.hollywood-heat.1986/identity.md)).

The pinned PinMAME has six sets for this one machine ([driver source](../../evidence/excerpts/gottlieb.hollywood-heat.1986/driver-source.md)): `hlywoodh`, the production program, the German `hlywodhg` (#703Y), the French `hlywodhf` (#703X), and a free-play conversion of each (`hlywdhfp`, `hlywhgfp`, `hlywhffp`). All six use the same board declaration and sound ROMs. Only `hlywoodh` was run. The sets `bubba`, `beachbms` and `tomjerry` are unofficial rethemes and not recorded.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (3 balls):

- **Top rollovers** (42, 52, 62): 1,000, or 10,000 while the lane's lamp (48, 49, 50) is lit. A made one puts its lamp out and lights the large number (44, 45, 46). A lit one adds a letter to PINBALL. All three move the multiplier and start again. The right flipper's contact 71 moves the lit lane.
- **PINBALL** (37 to 43): each letter pays 10,000 times the multiplier at the outhole. The ramp exit adds a letter too. All seven light the special of the bottom rollunder (11).
- **Multiplier:** the lit lamps add up. 1X and 2X lit together (5 and 6) mean 3X; 5, 6 and 7 mean 7X.
- **Spot targets** (43, 53, 63, 73, 44, 54, 64): 10,000 while the lamp flashes (20 to 26), then 1,000. The left side rollover counts as target 4. All seven move the multiplier and start again.
- **Drop targets:** 3,000 each. The third one pays the bank's highest lit value, 10,000, 15,000, 30,000 or 50,000, and the ROM raises the bank. Both banks completed raise the values, up to the extra ball.
- **Bottom rollunder** (74): 5,000. The right outside rollover (75) makes lamp 9 flash for a time; it then pays 50,000. With 11 lit it gives the special.
- **Top rollunder** (72): 3,000, special when 10 is lit.
- **Holes and multi-play:** a hole whose CAPTIVE lamp (17, 18) flashes keeps its ball, and the ROM feeds another. With both full, RELEASE (19) flashes, and the ramp exit throws both balls out. Three balls are then in play, IN SYNC (47) flashes, and every contact adds 1,500 times the multiplier to a multi-bonus, which is paid at the turn's end.
- **In sync:** during multi-play a drop target that falls takes the same target of the other bank with it. The ROM does it with the trip coils: lamp output 2, solenoid 4, solenoid 7.
- **Ramp exit** (70): 50,000. **Lanes at the left:** 45 pays 1,000, 55 10,000, 65 3,000. **Right outside** (75): 3,000.
- **Heat bumper** (30): 300 for the first hit, 300 more for each further one. Nothing is paid until the outhole.
- **Rubbers** (32): 30 points; they move a lit extra ball or special.
- **Special:** with PinMAME's defaults option switch S28, novelty, is on; the special then paid 500,000 and fired the knocker five times.

The manual's own text, with the values for five balls, is in [rules](../../evidence/excerpts/gottlieb.hollywood-heat.1986/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/gottlieb.hollywood-heat.1986/options.md).

## Ball path and mechanisms

Three balls in play and a fourth, captive one.

- **Trough:** a drained ball falls into the outhole (66). Solenoid 9 kicks it up a metal channel under the apron, to the right, where the three balls rest one behind the other. At the channel's rear end, beside the shooter lane, the ball release pushes the first one into the lane. Its coil hangs on lamp output 12, not on a solenoid output.
- **Trough contact 76:** the ROM starts no game while it is open. It takes the credit, shows THE HEAT IS ON and waits. Hold it closed while all three balls are home. Once a game runs the ROM does not look at it.
- **Shooter lane** (31): the player launches with the plunger. The ball goes up the right side, under the wire gate of the top rollunder (72), around the arch and down through the top rollover lanes.
- **Left hole** (46, solenoid 1): at the left edge beside the top lanes. **Right hole** (56, solenoid 2): behind the left drop targets. Keep the contact closed until the ball has left: the ROM fires again about every 0.7 s.
- **Drop targets:** two banks of three. Each has one reset coil (5 left, 6 right) and three trip coils, which drop single targets. Each pair of trip coils, one in each bank, has one output. The ROM raises both banks at power-on and at every new ball.
- **Captive ball:** it stays in a closed field under the ramp, rests at the left edge of the ramp's entrance and is struck there by the ball in play. Only it can reach the pop bumper and spot target 4.
- **Ramp:** colored plastic, in an arc around the rear of the pop bumper. The ball drops off its end into a lane, rolls over 70 and comes out at the left, behind the top right flipper.
- **Bottom rollunder** (74): a wire gate over the passage between the two rows of spot targets.
- **Kicking rubbers:** four, top, center right, bottom left and bottom right. A contact behind the rubber fires the coil directly, another one reports to the ROM as 32.
- **Flippers:** four, two for each cabinet button, wired through the buttons. A host must close 71 together with the right flippers; PinMAME does not derive it from the button 112.
- **Gates:** the retained table has three one-way gates, at the end of the shooter lane (0.92, 0.35), on the arch beside the third top rollover lane (0.46, 0.03) and in front of the right center lane (0.21, 0.73). Both rollunder gates swing either way in it.
- **Relay Q** (lamp output 0, repeated as solenoid 10): supplies the flippers, kicking rubbers and the pop bumper. All of them are dead while it is off.
- **Relay T** (lamp output 1, repeated as solenoid 11): puts the playboard illumination out. The ROM pulses it in play as an effect.

## Address inventory

- Switches: strobe and return give the number, 00 to 77 ([switch matrix](../../evidence/excerpts/gottlieb.hollywood-heat.1986/switch-matrix.md)). On the playboard 30 to 32, 40 to 46, 50 to 57, 60 to 66 and 70 to 76 have contacts. 07, 17, 27, 37 and 47 are in the cabinet ([cabinet](../../evidence/excerpts/gottlieb.hollywood-heat.1986/cabinet.md)). 06 and 16 are the advance buttons, which PinMAME replaces with copies of the flipper buttons 114 and 112.
- 32 is five contacts, 73 two, 57 three. −1 is the slam switch, normally closed: public 1 is the slam.
- Solenoids: 1, 2 and 4 to 9 have loads, 3 has none ([coils](../../evidence/excerpts/gottlieb.hollywood-heat.1986/coils.md)).
- Lamp outputs 0, 1, 2, 4 and 12 are no lamps: the relays Q and T, the trip coils of target 1, a sound command bit, and the ball release. 13 to 16 are #67 flash lamps behind transistors. 51 has no load ([lamps](../../evidence/excerpts/gottlieb.hollywood-heat.1986/lamps.md)).
- Outputs 48 to 51 are always the opposites of 44 to 47, as the driver board takes them from the same latch.
- Nine coils and ten lamp pairs have no output. They carry bindings of this record, `physical.output.direct` and `physical.output.direct-lamp`, which no controller drives.
- The sound board's test button is option input 33. Leave it at 0.

## Chaser lamps

An auxiliary board steps through ten pairs of lamps, AL1 to AL10, one pair at a time, as long as the machine is on. No output of the CPU reaches it. The printed parts give about 0.09 s for a step; no machine was timed. One lamp of each pair stands in the ring of red inserts around the pop bumper. The others are six in the lane in front of the ramp and four at the left edge.

## General illumination

Thirteen bulbs, lit unless relay T is on. The sheet prints no count; it was made on photographs of bare, wired and lit boards ([general illumination](../../evidence/excerpts/gottlieb.hollywood-heat.1986/general-illumination.md)). The lightbox has a fluorescent lamp, which nothing switches, and the coin door three lamps.

## Defects of the retained table

These concern the table, not the machine:

- Spot target 4 never reports. Two procedures have the name of the left side rollover, `sw73_Hit`; the target's object is called `sw73a` and has none. The second procedure, which pulses 73, replaces the one that holds it.
- It closes the addresses 10 and 20 for balls in the trough. The machine has no contacts there.

## Evidence

The [driver board](../../evidence/excerpts/gottlieb.hollywood-heat.1986/driver-board.md) and the [sound board's option port](../../evidence/excerpts/gottlieb.hollywood-heat.1986/sound-board.md) are transcribed from the manual; [a scan of the sound ROMs](../../evidence/excerpts/gottlieb.hollywood-heat.1986/sound-dip-scan.md) shows which bits of the port the program reads. The [photo register](../../evidence/excerpts/gottlieb.hollywood-heat.1986/photo-register.md) describes the pictures, the [script excerpt](../../evidence/excerpts/gottlieb.hollywood-heat.1986/retained-script.md) the table. Seven harness runs are summarized in `evidence/runtime/gts80/hollywood-heat-1986-harness.json`. They began from empty memory with a host closing the contacts; no ball was simulated.
