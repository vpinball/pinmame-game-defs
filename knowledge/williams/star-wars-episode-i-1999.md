# Star Wars Episode I (Williams, 1999) - recreation knowledge

Williams model 50069, June 1999, the second and last Pinball 2000 game, 3,525 made (IPDB 4458). Design by John
Popadiuk. It was also sold as a conversion kit for Revenge From Mars. PinMAME has 15 drivers for this
playfield; `swep1_150` is the last factory version and the parent. The 0.40 prototype code has its own record,
`williams.star-wars-episode-i-prototype.1999`.

Four balls, two flippers, three jet bumpers, two slingshots, two saucers, two single drop targets, a lifting shield
with a popper behind it, a captive ball, two ramps, a skill-shot ramp and a magnet. The player launches with a hand
plunger. A monitor in the head reflects its picture onto the rear of the playfield glass.

## Sources and how far they go

- The factory operations manual (136 scanned pages) gives names, wiring, parts, assembly drawings and four location
  drawings. The factory parts list settles quantities, and the schematics the loads of the board's own outputs.
- The game's own service tests in 1.50 name every playfield switch, lamp and drive, and the retained runs show which
  public address each one uses. The same tests were run in 0.40 and 2.10.
- Photographs of two bare playfields check the positions, and photographs of complete machines show the shield, the
  light tunnels and the neon saber.
- Three rule sheets by players of the finished game settle the ball paths that the drawings leave open: which arm each
  ramp entrance feeds, where a skill shot lands and what the saucers and the magnet do.
- No table of this game with usable geometry is publicly available. Every position comes from the manual's drawings,
  except the slingshot contacts, which the drawing leaves out and two photographs show.

## Driving the game through PinMAME

- **Switches** are numbered column then row. Direct switches D1-D8, D9-D16 and D17-D24 are 1-8, 101-108 and 111-118.
  Everything is active-high, the optos included: 1 means a ball in the beam, a closed contact or a pressed button. Do
  not invert anything.
- **Always Closed (24)** stays at 0. The matrix and the ROM name it, but it reaches only connector J6 of the coin-door
  board, which the manual lists as not used. The interlock part printed beside it belongs to the coin door (112). 1.50
  serves and plays a ball with 24 at 0.
- **Coin door (112)**: 1 means closed. The game expects it closed; with the door open the ROM refuses the coil tests
  and does not recover balls.
- **Service buttons**: 101 Escape, 102 Down, 103 Up, 104 Enter.
- **Coins** are the one group outside the column-and-row numbers: public 1 to 8 are D1 to D8. The USA door has two
  slots, left (1) and right (3); the center input 2 and the fourth, 4, are for other doors, and 7 is for a bill
  validator. If the host passes key states to PinMAME, PinMAME rewrites all eight in every frame from its own three
  coin keys, which reach 2, 3 and 8. If the host does not, it writes them itself: in 1.50 a pulse on 1, 2, 3, 7 or 8
  earns half a credit, and 4, 5 and 6 earn nothing. 91 to 94 do nothing.
- **Drives 1-32** keep their numbers. 33, 34, 35 and 36 (flippers) are public 45, 46, 47 and 48; 37 to 48 are public
  51 to 62. The hold outputs 46 and 48 also follow the power outputs.
- **Lamps**: public = (column - 1) x 16 + row, plus 8 for matrix B. 11A is 1 and 88B is 128. All general illumination
  hangs on the lamp matrix, so there is no separate G.I. output.
- **Public 29-32** belong to the power driver board. 29 blinks a health LED on the board. 30 is the relay that gives
  every coil and flasher its power: it comes on when the coin door closes. PinMAME does not switch the other drives
  off with it, so a table must do that: while 30 is 0, no coil moves and no flasher lights. The Switch Test pulses the
  jets and slingshots in just that state. 31 pulses an optional coin meter once per coin; it is not on that relay. 32
  is a control line of the lamp test and 29 is inside the cabinet, so a table can leave both out.
- **Video**: one 640 x 480 frame, 16-bit, with every line doubled from 240. It is already the right way round for the
  player.

## Power-up and start

Put four balls in the trough: 42 to 45 at 1. When the coin door closes the ROM tests the drop targets and the shield:
with both targets up it pulses the release coils about five times, with both down the lift coils, and it lifts and
releases the shield. It gives up after those tries if the switches do not follow. At game start it fires each release
coil once if the tries at the door were to lift the targets, and neither if they were to release them. In attract mode
it also empties the saucers and the popper, again and again until their switch opens.

Start needs credits or free play. The trough coil serves a ball and the neon saber goes dark. When the ball leaves
the shooter-lane switch (18), the saber lights again and play begins.

If no switch changes for about 44 seconds during a ball, the ROM searches: it fires the kickers, jets, slingshots,
drop targets, shield and magnet in turn. Report every ball movement, or the search starts. With the factory setting
(Allow Chase Ball: Yes) the ROM gives up after several searches that find nothing. The manual says that it then ends
the ball with a bonus award and serves a new one, the chase ball, or ends the game if that was the last ball. So it
can serve while a ball is still missing.

## Mechanisms

- **Shield.** At rest the shield stands on the playfield as a wide rubber-faced target and closes the way to the
  popper. The coil lifts it, and the ball then rolls under it into the popper. The power winding (public 51) gives the
  pull and the hold winding (52) keeps it up; without power it falls back. Close 57 when it reaches the top and open
  it when 52 goes off and the spring has pulled the shield down. The ROM then fires the power winding once per lift.
  In a retained run it raised the shield when the right target bank was completed, held it while a ball rolled under
  it and was kicked out of the popper, and let go about three seconds after the ball drained. If 57 stays open the ROM
  pulses the power winding again about five times and gives up. The long beam in front (58) reports a ball at the
  shield. If the operator disables the shield it stays down and no ball reaches the popper.
- **Shield popper.** A wire gate (A-23403) spans the opening between the shield and the cup; it has no switch, and no
  source says which way it swings. A ball in the cup blocks 51. Coil 8 throws it up into the metal scoop and onto the
  clear ramp; it comes down on either arm, depending on how level the machine stands. During a game the kick comes
  after the video scene, 4.8 seconds after the beam broke in the retained run with the shield up.
- **Saucers.** Left (37, coil 1) is Watto's Junk Shop, right (38, coil 16) is Mos Espa Market. Both are the ball
  locks. A lit saucer keeps its ball and the trough serves the next one. When both hold a ball, multiball starts, a
  third ball is served, and both saucers kick out once it is in play. An unlit saucer just ejects the ball.
- **Drop targets.** One stands in front of each ramp entrance. 15 and 25 are 1 while the target is down. Coils 2 and 7
  raise them, 3 and 6 release them.
- **Ramps.** The two entrances have optos (46 and 47). The sides mirror each other and do not cross: left is 46, then
  the reed 55 at the head of the left arm, then the left inlane 26; right is 47, 56 and 17.
- **Skill shot.** The plunged ball climbs a clear ramp on the right and passes a one-way gate. A good plunge falls
  through a hole at its end into the Sneaky Lane (28), beside the lower jet bumper. A plunge that is too hard runs on
  into the right ramp's return. The gate has no switch.
- **Jets and slingshots** fire during a game on their own switches: 63, 64 and 65 fire 12, 13 and 14; 61 and 62 fire
  10 and 11. Each slingshot has two switches on one address, one on either side of the kicker arm. The Switch Test
  pulses the same five drives, but with the coin door open the coil power relay (30) is off and the real coils stay
  still.
- **Trough.** 42 is the ball nearest the exit, 45 the last. Coil 9 throws one ball past the jam beam (41) into the
  shooter lane. After a drain the ROM waits for 45 before it serves. In the retained shield run 41 pulsed, 45 opened
  and 18 closed within a second of each eject, and the coil fired once per serve. Those are the host's times, not
  times measured on a machine. In another retained run the host opened 45
  2.5 seconds after the first eject, and coil 9 fired again 5.1 seconds after that. No run shows what limit the ROM uses.
- **Flippers.** Buttons 116 (left) and 115 (right). The end-of-stroke switches 106 and 105 are normally open. PinMAME
  never closes them by itself, and if the host passes key states it sets them back to 0 in every frame. In the
  retained runs 1.50 plays with both at 0. The manual says that a failed one is reported to the operator and the game
  goes on. What closing them changes in the coil timing was not tested.
- **Captive ball.** A fixed Newton ball stands behind the left saucer and also stops balls there. A hit on it sends
  the loose ball behind it up a short lane over switch 21. The loose ball is a fifth ball; it never reaches the
  trough.
- **Magnet (4).** Below the playfield in front of the right saucer; the surface above it is unbroken. Every hit on the
  right target bank (31, 32, 33) starts a train of short pulses. Its length varies: three to six seconds after a first
  or second target, and about seven seconds in one retained run and eleven in another after the hit that completes the
  bank. Single pulses lasted 0.1 to 1.25 seconds. The magnet is not on for the whole train.
- **Action buttons** 118 (left) and 117 (right) sit next to the flipper buttons.

## Lights

- **Laser flashers 39 and 40**: one bulb at the rear end of a white light tunnel under each row of nine red slots. The
  whole row lights from that end.
- **Back panel**: three yellow domes per side, one above the other, and one bare bulb behind the centre plastic.
- **Neon saber (41)**: a green tube above the right side from the back panel to a large hilt over the apron. On or off,
  no fading.
- **Upper hotdog flashers (15)**: one drive, two bulbs.
- **Spotlights 44B and 54B** are reflector lamps that shine on the playfield from outside.
- **58A and 27B** light the red saucer cups from below.

## Where the manual slips

- The Matrix A drawing points lamp 77A at the hole of lamp 78B. The real hole is at the upper left of the scoop.
- The switch drawing points 61 and 62 at the slots of the kicker arms. The contacts stand beside the slots.
- The lamp drawing gives lamp 37B two arrows, one of them to a loose socket. The parts list has one bulb for it, and the
  ROM's lamp test shows it at the other arrow, beside the plunger.
- The page on the shield opto is headed "switch #41"; the switch is 58.
- The drawings number the shield coil "center bumper". The ROM calls it Shield.
- The board's connector list calls drives 37 to 40 upper flippers, which is the board's general use for them.
- The ROM's solenoid test prints power wires by a pattern that does not match the harness for drives 15, 39 and 40.

## Drives and switches that the factory left empty

Drive 5 is unused on a factory machine, though the ball search of 1.50 still pulses it. Other code gives it a load: an
auto plunger in myPinballs 2.x, a shaker motor in hemtoni 1.66 (so never tie it to the plunger in general), and an
upper saucer in the 0.40 prototype. Drives 42, 43 and 44 are the knocker, shaker motor and topper of the myPinballs
kits. Switches 48 and 52 are trough balls 5 and 6 of their six-ball kit, and switch 23 with lamp 23A is their launch
button. Drive 48 and lamp 21A belong to a ticket dispenser. All of these are listed as optional. The dispenser's own
contacts, Ticket Notch (D25) and Ticket Low (D26), have no public address in PinMAME.

## Versions

- **0.40** is not a version for this playfield, although every machine carries it as the fallback in the Prism ROMs. It
  was written for a prototype with an upper saucer and has its own record.
- **1.00, 1.10, 1.20, 1.30** (1999), **1.40** (2000) and **1.50** (2003) are the factory releases. The rules, the
  languages and the operating system changed, the playfield did not.
- **1.60** (Tom Uban), **1.65**, **1.66** and **2.00 of 2016** (hemtoni), and **2.00 of 2025, 2.01 and 2.10**
  (myPinballs) are unofficial. The two lines called 2.00 are unrelated. All of them run on the factory playfield.

## What is still open

Three questions keep the record partial. The first two are about unofficial versions; the factory game has neither
device.

- PinMAME's notes say that 1.65 rev. 2 (`swep1_165r2`) can fire an optional knocker, but not on which drive. Its
  Solenoid Test, or the Test Knocker entry of its Audio Tests, would show it.
- PinMAME's notes disagree on whether 2.00 and 2.01 of myPinballs already drive the topper (44) that 2.10 has. Their
  Solenoid Test would show it.
- The bulb of lamp 37B (Shooter): the drawing and the ROM's lamp test agree on the opening beside the shooter gauge
  that it lights, but no picture shows where the bulb sits. A photograph with the apron off would settle it.

No image of the three versions was available.
