# Mr. & Mrs. Pac-Man (Bally 1982)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other picture or the table's object. The places that lie outside the controls of their photographs carry their figures in the device notes and in the [spatial audit](../../reports/spatial/bally/mr-mrs-pac-man-1982.md), which also lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1283 for four players, 10,600 units, manufactured in April 1982 ([IPDB 1639](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/identity.md)).

The pinned PinMAME has three sets for this one machine, all with the same boards, displays and sound ROMs:

- `m_mpac` is the production program. `m_mpaca` is Oliver's free play set; in the same solenoid test, switch test and game it answered like the production program.
- `m_mpacb` is another dump with one other program ROM. Its ROM was not available, so no run covers it.

## Rules that a recreation needs

The values are from the ROM runs with PinMAME's default option switches (only S20 and S21 on, so 3 balls and 15 seconds for the maze). The manual's text is in [rules](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/rules.md), its tables for the option switches and the self-test adjustments in [options](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/options.md).

- **Moves:** the playfield display counts moves for the maze. A bank of four drop targets gives 5, the top bank 3, a lit back target 1, the right return lane 2, the other lanes and the roll-over button 21 one each. The right saucer gives 10 while lamp 26 flashes.
- **Saucers:** with fewer than six moves the saucer scores the value of the lit lane arrows and kicks the ball out. The arrows 9, 25, 41 and 57 add up from 10,000 to 100,000, one step per visit. After the tenth visit 10 lights, and the next visit lights the extra ball (11 and 43).
- **Maze:** with six or more moves the arrows 42 flash and a ball in either saucer starts the maze. The general illumination (71) goes out and the flippers lose power. The left flipper button turns Pac-Man's direction clockwise, the right one moves him one space; if the player waits, he moves by himself. Each new space scores 2,000 and every step uses a move. The yellow lamps show Pac-Man and the spaces he has been to, the red ones the monster. Pac-Man starts on the middle space, which the monster never enters. He can leave at one side and come in at the other. The left pair of the display counts down meanwhile.
- **Maze completed:** the middle pair of the display counts it and the knocker fires if time is left. According to the manual each completed maze gives 250,000 points at the last ball's drain.
- **Pac-Man aggressive:** lamp 8 in the maze. He can then wipe out the monster, for 50,000 points according to the manual.
- **Drop targets of four:** 3,000 each. With both banks down the arrows at the six back targets light: 24, 40 and 56 at P, A and C, 31, 47 and 63 at M, A and N. Each scores 5,000 and a move. All six light the next of the five Pac-Men (14, 30, 46, 62, 15) and raise both banks. Three Pac-Men are lit at the start. With all five lit the next set gives the special (103), the one after that the extra ball.
- **Top bank:** 2,000 per target. The first bank lights 7, the next scores 20,000 and lights 23, the next 30,000 and lights 39. By the manual the one after that makes Pac-Man aggressive. The second bank opens the gate in the left outlane; the third did not in the runs. The values start over with each ball.
- The thumper bumpers score 1,000, each spinner closure 500, the slingshots and rebounds 30. The right return lane scores 5,000, the left one and the right outlane 500, the left outlane 300, or 3,000 with the gate open.

## Ball path and mechanisms

One ball, three flippers, no trough. Between games the ball lies in the outhole on 5. Coil 7 kicks it over into the shooter lane, which has no switch, and the player launches it with the plunger.

- **Solenoid expander:** lamp output 87 is a relay, not a lamp. It gives the drivers 9 to 15 a second coil and 8 its only one. At rest 9 and 10 are the bumpers, 11 and 12 the slingshots, 13, 14 and 15 the resets of the left, right and top banks. Energized, 8 to 15 knock down the targets 1, 2, 3, 4, 25, 26, 27 and 28, one each. Look at 87 when one of the eight fires: it goes off as the pulse ends.
- **Drop target memory:** the two banks of four stay down until the six back targets have been hit. The ROM remembers them for each player. At the start of a ball it raises the banks and knocks this player's fallen targets down again before it serves.
- **Left outlane gate:** solenoid 17 is held on from the start of a game and keeps the gate closed. The second top bank of a ball drops it: the gate then lies across the left outlane and turns the ball into the return lane, and lamp 58 flashes. The left outlane switch 14 or the drain raises it again. So the gate is open while 17 is **off** during play.
- **Top left saucer** 7: coil 2 kicks the ball to the right, 1 to the left. The ROM uses 2 without a maze and 1 after one. **Right saucer** 8: coil 3. Hold the contact closed until the ball has left.
- **Flippers:** two at the front and one at the right side near the rear. The right button drives both right ones through relay K1 (19); the upper one hangs behind a contact that the lower one closes at its stroke, so it moves a little later. No CPU output drives them. PinMAME raises 45 and 46 together for the right pair, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84. 19 drops while the maze is played.
- **Slingshots** 19 with 11 and 20 with 12, each with a contact toward either end of its rubber. **Thumper bumpers** 17 with 9 and 18 with 10.

## Address inventory

- Switches: 1 to 48 are the matrix, in six strobes of eight. 31, 32 and 41 to 48 have no contact. −7 to −5 are the service buttons.
- Each flipper button has a second contact in the matrix, 33 left and 37 right, with which the ROM reads the maze controls. PinMAME copies 84 to 33 and 82 to 37 on every update, so a host writes only 84 and 82.
- 12 is two lanes, the left return lane and the right outlane. 30 is both spinners, 29 two rebounds. 15 is three tilts: the panel tilt under the playfield at the right front, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- Coils: 1 to 3, 6 to 15 and 17 to 19 have loads ([coil sheets](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/coils.md)); 4, 5 and 20 have none.
- Lamps 1 to 63 without 16, 32 and 48 are the lamp driver A5, 65 to 119 the auxiliary lamp driver A9 ([sheet](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/auxiliary-lamp-driver.md)). The [maze table](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/maze.md) gives the yellow and the red lamp of each of the 25 spaces; the red one is always 64 above the yellow one.
- PinMAME shows 72, 88, 104 and 120 as on, but no output exists there.

## Displays

Four players with seven digits, credits, ball in play, and a six-digit display in front of the maze ([displays](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/displays.md)). PinMAME gives its three pairs as areas of two digits: time to beat from segment 42, mazes completed from 44, Pac-Man moves from 46.

## General illumination

The playfield has one string of 27 bulbs, switched by lamp output 71 ([general illumination](../../evidence/excerpts/bally.mr-mrs-pac-man.1982/general-illumination.md)). The manual prints no count; it is taken from photographs of a bare and of two wired undersides. The back box has a fluorescent tube and the coin door three bulbs, both always on.

## Defects of the retained table

These concern the table, not the machine:

- Its playfield picture is redrawn and compressed at the apron.
- Its light `L59` stands 0.021 from the hole of the credit indicator and `L28` 0.016 from its insert. Its lane triggers `sw12` and `sw14` lie 0.02 behind their slots, and several targets up to 0.017 behind the photographed ones.
