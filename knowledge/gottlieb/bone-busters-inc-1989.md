# Bone Busters Inc. (Gottlieb 1989)

Coverage: **partial.** Every switch, lamp, relay, coil and mechanism that the sources name is described. Three drivers have no known load (solenoids 4 and 7, lamp output 48), and the places come from one table that was looked at on one picture of a bare board, without a second measurement. The [spatial audit](../../reports/spatial/gottlieb/bone-busters-inc-1989.md) lists what is missing and what would settle it.

## Identity and variants

Premier Technology sold it under the Gottlieb name as game #719, System 80B, for four players: 2,000 units, August 1989 ([IPDB 347](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/identity.md)).

The pinned PinMAME has six sets for this one machine ([driver source](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/driver-source.md)): `bonebstr`, the production program, the German `bonebstg` (#719Y), the French `bonebstf` (#719X), and a free-play conversion of each (`bonebsfp`, `bonebgfp`, `bonebffp`). All six use the same board declaration and sound ROMs. Only `bonebstr` was run.

## Rules that a recreation needs

One page of the manual's rules is available ([rules](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/rules.md)). The ROM runs gave the following, with PinMAME's default option switches:

- **Start:** the ROM starts a game only with all four balls home, 55 and 56 both closed.
- **Cars:** the right spot target (51) pays 5,000 and moves the light among the cars, 7, 8, 5, 6. The five drop targets pay 5,000 each; the complete bank takes the award of the lit car and comes up again.
  - Pink car (7): lights the Opera Jackpot for a time. Lamp 29 and the relay A (lamp output 14) go on, and the left spot target (01) then collects it.
  - Blue car (8): Liz's Surprise, 100,000 in the run.
  - Police car (5): the extra ball flashes at the rollunder. Yellow car (6): the special does.
- **Opera Jackpot:** each of the four center spot targets (11, 21, 31, 41) adds 50,000. The run collected 250,000.
- **Spinners** (14, 24): 1,000 a turn, 20,000 while 49 is lit. The left spot target lights 49 when 45 is lit; in one run 45 came back by itself 15 s later.
- **Jogging path** (32 to 44): a turn of the spinner whose ADV. lamp is lit (47 left, 51 right) moves the light one step. The kicking targets choose the side.
- **Top right rollunder** (44): 50,000, 100,000, 200,000, then the extra ball and the special. It opens the right ball gate, as the right ramp rollover (25) does.
- **Outer lanes** (02, 03): 50,000. Every bank scoring contact (50) moves the lights between 30 and 31 and between 46 and 50.
- **Locks:** the top wire ramp (04) pays 50,000 and readies a lock: first the bottom hole (10) and the upkicker (11), then the left shooter (9), for which the left ball gate opens. Each capture pays 50,000 and releases a new ball.
- **Multiball:** after the third capture come the flashes of solenoids 5, 1, 3 and 2, and then the balls in this order: bottom hole, upkicker, left shooter together with its gate. Last, solenoid 2 fires for the top hole, which holds no ball for a lock.
- **Bonus round:** after the last ball the player gets fresh balls for the time that was collected. The ROM keeps releasing them through lamp output 2 until the time is up.
- **Extra ball:** with PinMAME's defaults option switch S28, novelty, is on; it then paid 500,000 and fired the knocker.

## Relay S turns coils into flash lamps

Solenoids 1, 2, 3, 5 and 6 each have two loads, and the relay S, lamp output 13, chooses between them ([lamps and relays](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/lamps-and-relays.md)):

| solenoid | S off | S on, two #67 lamps each |
| --- | --- | --- |
| 1 | bottom hole | top right domes |
| 2 | top hole | right side |
| 3 | skull, two #67 lamps | left shooter and top left flipper |
| 5 | upkicker | both sides of the top center rollover |
| 6 | drop target reset | top left spot target and center ramp |

A host that ignores lamp output 13 kicks balls out during every light show.

## The other lamp outputs that are no lamps

- 0, relay Q: on during a ball and in the bonus round. Repeated as solenoid 10.
- 1, relay T: darkens the playfield lighting and the topper. Repeated as solenoid 11. The ROM pulses it as an effect.
- 2, ball release. 4, a bit of the sound command.
- 12, the coil of the left shooter, through a driver board of its own. 16 and 17, the left and the right ball gate.
- 14, relay A: lets the chaser light the left lane. 15, relay B: the sweep in the backglass.
- 18, relay C, and 19, the jaw relay: the skull on top of the backbox. The jaw follows the words.

## Ball path and mechanisms

Four balls in play, and a fifth, captive one.

- **Outhole and trough:** solenoid 9 kicks a drained ball from the outhole (56) into the trough, whose third position has the contact 55. With three balls in the trough the fourth rests in the outhole. Lamp output 2 releases one into the shooter lane (43), where the player has a plunger. The ROM repeats solenoid 9 while 56 stays closed and the trough has room.
- **Left ball gate and left shooter:** with the gate open a ball from the left outer lane comes to rest in the left shooter (42). If no lock is ready there, the ROM shoots it back at once.
- **Right ball gate:** with the gate open a ball from the right outer lane returns to the shooter lane. The right side rollover (15) closes it.
- **Holes:** the top hole (26), the bottom hole (36) and the upkicker (46). While a contact stays closed without a lock, the ROM fires its coil again and again.
- **Messenger ball:** a captive ball in front of the left spot target.
- **Flippers:** four, switched by the cabinet buttons without the CPU. The left button works the bottom left one and the one at the left edge. The right button works the bottom right one. The small one at the right has a button of its own above the right flipper button, which PinMAME does not have. A host must close 53, 45 and 35 together with the bottom left, the bottom right and the small flipper; nothing in the runs reacted to them.
- **Pop bumper and kicking targets:** fired by contacts of their own, with a second contact to the CPU.
- **Talking skull:** a head on top of the backbox with a moving jaw, lamps in the eyes, and a geared motor that turns it from side to side ([photographs](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/photographs.md)). Which output starts the motor is known only from the name that the table scripts give the relay C.

## Chaser

An auxiliary board steps ten lamps as long as the machine is on, one step about every 0.089 s: two buses, the four arrows of the center lane, the four arrows of the left lane. No output of the CPU steps it. The left lane stays dark in its turn unless relay A is on, which the ROM does exactly while the Opera Jackpot can be won. Two videos show this frame by frame ([videos](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/videos.md)).

## Address inventory

- Switches: strobe and return give the number, 00 to 77 ([switch matrix](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/switch-matrix.md)). 54 is spare; the strobes 6 and 7 have no contact on the playfield. 07, 17, 27, 37 and 47 are in the cabinet. 06 and 16 are the advance buttons, which PinMAME replaces with copies of the flipper buttons 114 and 112. -1 is the slam switch, normally closed: public 1 is the slam.
- 21 and 22 are two inserts each: SPECIAL and 100 Thousand, X-TRA BALL and 50 Thousand. Two table scripts light one of each pair while the relay S is on and the other while it is off, without saying which. The ROM holds S on while the extra ball or the special flashes and off while the pair marks a value of the rollunder, so SPECIAL and X-TRA BALL belong to S on. No wiring sheet that shows it is available.
- Outputs 48 to 51 are always the opposites of 44 to 47, as the driver board takes them from the same latch. So 49, the spinners' 20,000, is lit exactly while 45 is not.
- Seven coils and eleven lamp circuits have no output. They carry bindings of this record, `physical.output.direct` and `physical.output.direct-lamp`, which no controller drives.
- Option inputs 33 to 42 belong to older sound boards. This one has no option port, and [a scan of its program](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/sound-dip-scan.md) finds no read of one.
- The coin table and the cabinet wiring are those of System 80B in general, as Robo-War's manual prints them. The other option switches have their meaning from the table scripts.

## What is open

- **Solenoids 4 and 7.** They drive the transistors Q2 and Q1 of the board A16, and the solenoid test names nothing more ([solenoids](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/solenoids.md)). The ROM pulses 4 at power-on and both in its test, never in the runs of play. The lower part of the playboard wiring sheet, or the plug A16P1 of a machine, would show whether anything is connected.
- **Lamp output 48.** No insert is left for it, and no page says that it is not used.
- **Places.** A second picture of the board with controls of its own would validate them.

## Defects of the retained table

These concern the table, not the machine:

- It lights the center lane with lamp output 15 and the buses with 18. On the machine both belong to the free-running chaser.
- It has one scoring wall for the two bank scoring contacts.

## Evidence

[Playboard wiring](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/playboard-wiring.md) holds what owners' pictures show of that sheet. The [retained script](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/retained-script.md) belongs to the table that gives the places, the [newer script](../../evidence/excerpts/gottlieb.bone-busters-inc.1989/corpus-script.md) to a later table that names the relays. Eight harness runs are summarized in `evidence/runtime/gts80/bone-busters-inc-1989-harness.json`. They began from empty memory with a host closing the contacts; no ball was simulated.
