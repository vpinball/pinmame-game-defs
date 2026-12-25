# Monopoly (Stern, 2001)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Stern's Whitestar machine of September 2001, model 75, IPDB 4505, OPDB `G48w3-Mq1Zk`, designed by Pat Lawlor. The Monopoly coin
dropper of 2002 is another machine with a separate record.

The ten drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `monopoly` (3.20 English), `monopolf`, `monopolg`,
`monopoli` and `monopoll` (the same 3.20 CPU ROM with French, German, Italian and Spanish display ROMs), `monopole` (3.03), `monop301`,
`monop251`, `monoi251` (2.51 Italian) and `monop233`. The pinned source notes that the 3.20 CPU ROM always rolls the same dice and can
crash.

- The Stern game manual (169-page scan) settles construction, wiring, parts and the factory location drawings. Service bulletin 130
  adds the inside of the Water Works mechanism, bulletin 135 a known jam of the centre ramp.
- Fourteen harness runs of `monopoly` and one of `monop233` settle runtime behavior. The ROM's own service tests name every coil, lamp and
  switch, and they agree with the manual's tables.
- The retained table by JPSalas supplies many coordinates and corroborates the bindings, apart from the defects listed below.
- Pinned PinMAME settles the address topology.

## Addresses a table author needs to know

- **Flippers.** Bind the lower left flipper to public 48 and the lower right to 46. 47 and 45 are their drive states, not
  second coils. The upper right flipper is a plain solenoid at public 14.
- **Upper flipper button.** The right cabinet button is double-stacked. Half-way it closes public 82 (lower flipper), all the way
  also public 88 (upper flipper). In the runs 82 alone never fired 14, and 88 alone fired only 14. `sega.vbs` has no constant for 88;
  its staged right key writes 81, which is an end-of-stroke input here. A table must write 88 itself. With a single-stage key, write 82 and
  88 together.
- **End-of-stroke inputs 81 and 83.** PinMAME overwrites them from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15. Only driver `monopoly` publishes it. A table that waits for 15 to enable
  its flippers has dead flippers with the other nine drivers.
- **Water Works home switch.** It is 30. The ROM's own test, manual page 26 and bulletin 130 call it SW.40, but 40 is an unused
  matrix position and the ROM ignores it. LibPinMAME writes 30 itself from a simulated flipper, so a host's writes to it do not last. In
  VPinMAME that part is compiled out, and the script must write 30: 1 at home, 0 elsewhere.
- **Bank optos 33-36** are normally closed: 1 while the beam is clear, 0 while a ball blocks it. Set all four to 1 at the start.
- **Trough optos 14 and 15** are the other way round: 1 while a ball blocks the beam. Keep 15 at 0 except while two balls are stacked at the
  up-kicker. Held at 1 with a full trough, it makes the ROM fire the up-kicker again and again.
- **Start state.** Four balls close 11, 12, 13 and 14. 33-36 are 1, 30 is 1, the cop drop target is up (38 at 0) and -3 (memory protect,
  coin door closed) is 1.
- **Lamps 47 and 49** each light two bulbs: one below the COMMUNITY CHEST or CHANCE field in the middle of the board, one on the sign over the Chance scoop.
- **Flashers 20, 21 and 22** each have one bulb under a dome above the playfield and one below an insert. Flasher 20 and lamp 50 light the same
  insert, 3000 WHEN FLASHING, from two sockets.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 22 playfield sockets, ten bulbs of the
  cabinet light board and two in the coin door.
- **UK options.** The two outlane posts (33 and 35), the centre post (34) and the two extra cabinet buttons (1 and 8) were fitted on UK games
  only. PinMAME publishes 33-35 for every driver. A table of any other version leaves them out. The posts of 33 and 35 are not the
  adjustable outlane posts: those are fixed posts with a rubber, which stand in the short slot at each outlane.
- The start button has no lamp of its own.

## The Electric Company sign

The sign on the speed bump ramp has a display of 15 columns by 7 rows, built from three 5x7 blocks. It has one color, and each
dot is on or off. PinMAME describes it as display 1 beside the 128x32 display 0.

LibPinMAME announces display 1 but delivered no frame for it, not even in the ROM's own sign test. The dots reach other consumers
in two ways: PinMAME submits them as frames to the Controller Plugin API, and VPinMAME gets them as segment data. There,
`ChangedLEDs` numbers 0 to 14 are the columns from left to right, and every second bit of the value is one dot of the column, from the bottom up. A
host that only uses LibPinMAME's display callback shows an empty sign.

## Ball paths and mechanisms

**Trough and launch.** Balls rest on roller switches 11, 12 and 13 and in front of opto 14. Q1 lifts the ball at 14 into the shooter
lane (16). The player uses the plunger or the ROM fires the auto launch Q2. In the retained table the lane ends at a one-way gate
beside the Water Works hole. That hole is the skill shot.

**Water Works.** A small flipper bat turns full circles beside the hole (29). The hole has no coil: a ball in it waits until the bat passes and
knocks it out. Motor Q25 drives the bat through a rubber-ringed wheel, so a blocked bat slips. Relay Q27 sets the direction, off for
counter-clockwise and on for clockwise. One turn took about a second in the ROM's test. During play the ROM starts, stops and reverses the motor often. PinMAME
gives the simulated position as `GetMech(0)` (0 to 999, home at 0) and its speed as `GetMech(1)`. The lower bumpers raise the
Water Works value.

**Bank and centre ramp.** The bank door stands in front of the entrance of the centre ramp. Q6 closes it and Q13 opens it. A spring-loaded toggle keeps
it where it was put, so both coils are only pulsed and the door does not move when they go off. No switch reports its position. Four optos (33-36, left to
right) cover the space in front of the door and see a ball that hits it. In the runs the ROM opened the door 0.2 to 1.5 s after a
beam had cleared, and it repeated Q6 now and then during play.

Service bulletin 135 describes a jam here. A hard shot through the open door can fly up, hit the bracket of gate 31 and roll back down, or stick behind the Free
Parking sign. Stern sold an optional clear plastic piece that covers the ramps at the rear edge (kit 502-5012-00), and later clear plastic sets include it. A game can therefore have it or not.

**Left plastic ramp.** It has two entrances: the left one beside the upper bumpers, gate 39, for shots from the upper right flipper, and the centre one behind the
bank door, gate 31. Both join in the left rear corner. At the front end diverter Q30 decides:

- At rest the ball drops into the lock lane.
- Energized it goes to the left return lane (58). The ROM energized Q30 for about 5 s after 39, and after 31 while LOCK (lamp 67) was dark.

**Locks and multiball.** The lock lane is the outermost lane on the left. The first ball rests on 22 against the lock kicker, the next ones on 21 and 20.
Moving the token past GO lights LOCK, and two shots up the centre ramp lock two balls. The ROM serves a new ball from the trough for each. The right ramp (48) then starts
multiball. In the run the ROM fired Q2 about 6 s later and Q8 1.4 s after that. One stroke of Q8 throws all locked balls rearward up the lane. In attract mode the ROM keeps firing
Q8 while a lock switch is closed and a ball is missing from the trough.

**Right plastic ramp.** Gate 48 is at its rear end. At the front end diverter Q31 decides:

- Energized the ball goes to the right return lane (61). The ROM does this for about 2 s after 48 in ordinary play.
- At rest it drops into the shooter lane. That happens when 48 starts multiball.

**Dice lane.** The lane to the left of the bank leads round behind it, over 27, to the eject hole at the rear right (52, Q28). This is the Roll & Collect
shot: the ROM rolls the dice while the ball waits, about 6.5 s in the run. The cop drop target (38) stands at the lane's mouth. Q7 raises it, and
only a ball can knock it down. In a Board Chase run with 38 held closed the ROM fired Q7 about three times a second for about 6 s. Start
a table with the target up.

**Chance scoop** (9, Q12) at the left holds the ball while a card is shown, about 11 s in the run. **Electric Company** (26, Q26) is an eject hole under the sign, reached over the speed bump ramp.

**Railroad ramp.** A metal ramp left of the middle, with gate 10 on its wire ramp. It has no coil. The wire lets the ball down above the left slingshot.

**Orbit and top lanes.** The outer loop passes 25 on the right and 28 on the left. The post of Q32 at the left end of the top arch rises about 0.2 s after 25 for
about 2 s, stops the ball and drops it into the top lanes 17, 18 and 19, which lead to the upper bumpers. A ball coming the other way, over 28, got no such response.

**Bumpers.** Six: the upper three on 49, 50 and 51 with coils 9, 10 and 11, the lower three on 43, 42 and 41 with coils 3, 4 and 5. Mind the crossed
numbers of the lower ones: left is switch 43, coil 3 and lamp 42; right is switch 42, coil 4 and lamp 46; bottom is switch 41, coil 5 and lamp 41.

**Flippers.** One coil each: 22-1080 for the lower ones, 23-1500 for the upper one. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. The
lower flippers have an end-of-stroke switch that repeats the 40 ms pulse if a ball pushes the bat back; the upper one has none.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and, with driver `monopoly`, public 15 fell.

## Rules in short

- The Roll & Collect shot moves the token round the board by a dice roll and collects the property it lands on. Each property starts its own mode. The right ramp lights the shot again.
- Reaching GO lights LOCK. In multiball the left ramp and the Electric Company score jackpots and the railroad ramp relights them.
- The left ramp closes the bank door. Hits on the closed door spell B-A-N-K, which starts Cash Grab.
- The upper bumpers raise the Electric Company's power, which awards the extra ball.
- Completing the lanes A-B-C raises the bonus multiplier; in the run it also advanced the token.
- All properties collected start Land Grab.

## Defects of the retained table

- The moving home position of the Water Works flipper is written to 40, and 30 stays at 1.
- The upper right flipper follows the right flipper; solenoid 14 is not used and 88 is never written.
- A magnet under the Water Works hole helps the ball in. The machine has none.
- The two cop stand-up targets of 46 are one target object.
- vpxtool cannot read the table as it is: one gate has the unknown type 0. The extraction comes from a copy in which that one field is 1.

## Positions

Switches in lanes, ejects, gates, bumpers and most coils are at the table objects' centres. Parts that the table does not model, or models elsewhere, are measured on
the factory drawings. That includes the lamp sockets: the table's lights sit on the insert artwork, while the drawings of the underside show the bulbs. The eight board
lamps 11, 15, 19, 23, 27, 31, 35 and 39 stand in the openings of their light cover brackets. All 22 general illumination sockets come from the wiring drawing.

183 of the 192 positions agree with a second reading on another factory drawing or on a scan of the bare playfield within 0.07 of the playfield's extent. The other nine
have no mark of their own: the stacking opto 15 beside 14, the four bank optos, which share one number box, one bulb of the sign over the Chance scoop, and the three UK posts, whose
places rest on the manual's drawing of the assemblies alone. The spatial report gives the reason for each.

Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, both bank coils at the door, the auto launch at the shooter lane switch, the Water Works motor
at the bat's shaft. Each bumper's blade switch stands at the end of its bracket, off the bumper's shaft; the ball closes it anywhere on the skirt.
