# Gold Wings (Gottlieb 1986)

Coverage: **author ready.** Every contact, coil, controlled lamp and illumination bulb of the playfield is placed, each from a picture and at least one photograph of another board or machine. The three domes, which stand on plastics, are placed by the manual's drawing and confirmed by photographs solved as cameras. The [spatial audit](../../reports/spatial/gottlieb/gold-wings-1986.md) lists the retained artifacts, fits and projections.

## Identity and variants

Premier Technology sold it under the Gottlieb name as game #707, System 80B, for four players: 3,260 units, October 1986 ([IPDB 1043](../../evidence/excerpts/gottlieb.gold-wings.1986/identity.md)).

The pinned PinMAME has six sets for this one machine ([driver source](../../evidence/excerpts/gottlieb.gold-wings.1986/driver-source.md)): `goldwing`, the production program, the German `gldwingg` (#707Y), the French `gldwingf` (#707X), and a free-play conversion of each (`goldwgfp`, `gldwggfp`, `gldwgffp`). All six use the same board declaration and sound ROMs. Only `goldwing` was run.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (3 balls):

- **Top rollovers** (53, 63, 73): 10,000 while the lane's lamp (44, 45, 46) is lit, which then goes out, and 1,000 otherwise. The third one moves the multiplier and lights all three again. The right flipper's contact 76 moves the lit ones.
- **Multiplier:** the lit lamps add up. 1X and 2X lit together (33 and 34) mean 3X.
- **Spot targets** (60, 70, 51, 61, 71, 52, 62, 72 for 1 to 8): a lamp goes from lit to flashing to out. The hits score 15,000, 10,000 and 5,000. With all eight out the extra ball comes on at the right loop and the eight start again.
- **Loops** (40, 41): 50,000, and lamps 47 and 51 change over. Each of the two lamps lights 50,000 at one loop and TOP, which spots a top rollover, at the other. A lit extra ball (10 left, 11 right) changes sides with each contact of a bumper, the kicking target or a rubber.
- **Left return rollover** (50): 5,000. Lamp 20 flashes for a time; the left loop then moves the multiplier.
- **Vertical loop:** the entrance 44 scores nothing. Only after it does the exit 54 pay, in turn 50,000, 100,000, 150,000, 200,000 and the special (lamps 5 to 9).
- **Bottom return rollunder** (65): 3,000. Lamp 23 flashes for a time; the **top right rollunder** (64) then pays 100,000 instead of 10,000.
- **Two-ball play:** with CAPTURE (21) flashing, the hole (74) keeps its ball and the ROM feeds the second one. After 65, RELEASE (22) flashes too, and 64 frees the first ball. With both in play the ROM shows MULTI-MULTIPLIER and multiplies every score by the multiplier.
- **Shooter lane** (42): 500,000 and the siren while lamp 24 is lit, for a ball that falls back onto the contact. The lamp is out at the serve.
- **Others:** ramp 10,000, hole 10,000, bumpers and kicking target 1,000, each closure of the spinner 100, rubbers and kicking rubber 30.
- **Extra ball and special:** with PinMAME's defaults option switch S28, novelty, is on. Both then paid 500,000, fired the knocker five times and ran the siren.

The manual's own text, with the values for five balls, is in [rules](../../evidence/excerpts/gottlieb.gold-wings.1986/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/gottlieb.gold-wings.1986/options.md). For the spinner the manual promises 100 times the number of consecutive spins; the run with separate closures added 100 for each.

## Ball path and mechanisms

Two balls.

- **Trough:** a drained ball falls into the outhole (66). Solenoid 9 kicks it to the right into the trough under the apron, where the balls rest on 46 and 56. At the trough's end beside the shooter lane the ball release lets the first one into the lane. Its coil hangs on lamp output 12, not on a solenoid output.
- **Hole** (74, solenoid 1): at the left edge, beside the lane to the vertical loop.
- **Vertical loop:** a metal track at the rear left that turns the ball once around upright. The ball enters from the lane at the left edge, under the gate 44, and leaves it to the right. The address 54 has two contacts: a wire gate over the arch at the rear and a rollover in the lane beside the top left bumper. No motor or coil takes part.
- **Ramp:** clear plastic. It starts right of the spinner with a metal flap, passes under the gate 45, climbs to the rear right, turns left over the rear of the top right bumper and comes down between the bumpers to its end left of the center bumper. There the ball drops behind the top left flipper.
- **Loops:** two lanes under the plastics in the left half, each with a wire gate.
- **Kicking rubber and kicking target:** contacts behind them fire the coils directly. Each kicker then closes its scoring switch, 30 for the rubber and 55 for the target. The two rubber switches on 75 have no coil.
- **Pop bumpers:** four, all on the address 55, each with a driver board of its own. Three stand at the rear, the fourth, with the yellow cap, in the front half.
- **Flippers:** four. The left button works the bottom left and the bottom center one, the right button the bottom right and the top left one. They are wired through the buttons. A host must close 76 together with the right flippers; PinMAME does not derive it from the button 112.
- **Outlanes:** none. The lane at the left edge ends at the bottom left flipper.
- **Post:** a post near the tip of the bottom left flipper can be moved. The manual calls the smaller opening the liberal one.
- **Relay Q** (lamp output 0, repeated as solenoid 10): supplies the flippers, the bumpers, the kicking rubber and the kicking target. All of them are dead while it is off.
- **Relay T** (lamp output 1, repeated as solenoid 11): puts the playboard illumination out. The ROM pulses it in play as an effect.
- **Siren** (lamp output 2, relay B): a real air siren in the cabinet, not a sound of the sound board. It ran for about 4.4 s.

## Address inventory

- Switches: strobe and return give the number, 00 to 77 ([switch matrix](../../evidence/excerpts/gottlieb.gold-wings.1986/switch-matrix.md)). On the playboard 30, 40 to 46, 50 to 57, 60 to 66 and 70 to 76 have contacts. 07, 17, 27, 37 and 47 are in the cabinet ([cabinet](../../evidence/excerpts/gottlieb.gold-wings.1986/cabinet.md)). 06 and 16 are the advance buttons, which PinMAME replaces with copies of the flipper buttons 114 and 112.
- 55 is five contacts, 57 three, 54 and 75 two each. −1 is the slam switch, normally closed: public 1 is the slam.
- Solenoids: 1, 8 and 9 are coils, 2, 5 and 6 are #67 flash lamps, 3, 4 and 7 have no load ([coils](../../evidence/excerpts/gottlieb.gold-wings.1986/coils.md)).
- Lamp outputs 0, 1, 2, 4, 12 and 13 are no lamps: the relays Q, T and B, a sound command bit, the ball release and relay A. 14 to 19 are #67 flash lamps behind transistors. 48 to 50 have no load ([lamps](../../evidence/excerpts/gottlieb.gold-wings.1986/lamps.md)).
- Output 51 is always the opposite of 47, as the driver board takes both from one latch.
- Ten coils and twelve lamp pairs have no output. They carry bindings of this record, `physical.output.direct` and `physical.output.direct-lamp`, which no controller drives.
- The sound board's test button is option input 33. Leave it at 0.

## Chaser lamps and the auxiliary lightbox

Two auxiliary boards step lamps by their own timers. No output of the CPU reaches them. The printed parts give about 0.09 s for a step; no machine was timed.

- On the playfield AL1 to AL5, five pairs behind oblong windows right of the painted aircraft's nose, run as long as the machine is on.
- On top of the lightbox stands a second, smaller one with the seven pairs AL11 to AL17, #67 flash lamps. They run only while the ROM holds relay A, lamp output 13. Three more bulbs there, behind two blue shields and a red one, belong to the playboard illumination.

## General illumination

Twelve bulbs on the playfield, lit unless relay T is on. The sheet prints no count; it was made on photographs of bare and wired boards ([general illumination](../../evidence/excerpts/gottlieb.gold-wings.1986/general-illumination.md)). The lightbox has a fluorescent lamp, which nothing switches, and the coin door three lamps.

## Defects of the retained table

These concern the table, not the machine:

- All three of its slingshots pulse 75. The one at the right is the machine's kicking rubber and belongs on 30; the other two are rubber switches without a coil.
- It hangs its illumination on lamp output 0, relay Q. The machine's depends on relay T, lamp output 1.
- It lights AL1 to AL5 with five of the bonus lamps, as they have no output, and has one light for each of the oblong windows.
- It has neither the siren relay nor relay A with the auxiliary lightbox. It plays a siren sound by itself when 42 closes with lamp 24 lit.

## Evidence

The [driver board](../../evidence/excerpts/gottlieb.gold-wings.1986/driver-board.md) and the [sound board's option port](../../evidence/excerpts/gottlieb.gold-wings.1986/sound-board.md) are transcribed from the manual; [a trace of the sound ROMs](../../evidence/excerpts/gottlieb.gold-wings.1986/sound-dip-scan.md) shows which bits of the port the program reads. The [photo register](../../evidence/excerpts/gottlieb.gold-wings.1986/photo-register.md) describes the pictures, the [script excerpt](../../evidence/excerpts/gottlieb.gold-wings.1986/retained-script.md) the table. Seven harness runs are summarized in `evidence/runtime/gts80/gold-wings-1986-harness.json`. They began from empty memory with a host closing the contacts; no ball was simulated.
