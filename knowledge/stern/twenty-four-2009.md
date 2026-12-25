# 24 (Stern, 2009)

Coverage: **partial - every address, name, wire, mechanism and firmware revision is settled; the places of the parts above the playfield, on the back panel and in the trough are observed only**

## Identity and sources

This is Stern's S.A.M. machine of February 2009 (IPDB 5419, OPDB `GrEkZ-ML13O`) with a 128x32 dot-matrix display. The drivers `twenty4_130`, `twenty4_140`, `twenty4_144` and `twenty4_150` are firmware revisions of this one machine. PinMAME dates V1.5 2010, which is the date of the software.

Stern offers only the parts pages of the service manual, 72 pages without the switch, lamp and coil charts. The gaps are filled this way:

- The names and wire colours of all switches, coils and lamps come from the ROM's own tests, run on V1.5.
- The coil chart is page 8 of the complete manual, from an owner's photograph.
- The connector pins that every S.A.M. board shares come from the manual of a later machine with the same boards.
- The known-working table script 2.3.1 shows what each output does in play.

## Balls, trough and shooter

Four balls rest in the trough. Roller microswitches 18, 19 and 20 report the three to the left, and the dual opto at the up-kicker reports the fourth (21) and a ball lying on top of it (22). Q1 lifts the ball at 21 into the shooter lane, where it holds switch 23. The player plunges it, or Q2 fires the autoplunger.

Switch 15 is the Tournament Start button in the cabinet. The table's script pulses 15 whenever it releases a ball; that is a shortcut, and the trough has no fifth switch.

## Suitcase

The suitcase opens and closes over a ball guide that holds up to three balls one behind the other. They press microswitches 43 (bottom, the first ball), 44 and 45 (top). Q28 pulls the lock post back and releases them. The table's trigger names run the other way round (its `sw43` is the top one), but since version 2.3.1 its script publishes 45 for `sw43` and 43 for `sw45`, so the ROM gets the right addresses.

A stepper motor (511-5072-00) turns a crank, and a linkage turns that into the suitcase's swing. Its windings are on four outputs:

| Output | Chart name | ROM name | Drive wire |
| --- | --- | --- | --- |
| Q21 | Stepper motor A | BLACK | VIO-GRN |
| Q23 | Stepper motor B | RED | VIO-BLK |
| Q25 | Stepper motor C | BLUE | BLK-BRN |
| Q30 | Stepper motor D | GREEN | BLK-BLU |

The bytes that the ROM writes to its output latches give the order. Two windings are always on, one step lasts 10 ms, and the pairs follow each other as Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25 and round again. The order is the same for opening and closing, so the motor always turns one way. A cam on its shaft closes switch 48 while the suitcase is closed. A closing movement runs until 48 closes; the opening movement of the retained test took 91 steps, just under a second. At power-up the ROM runs the motor for two seconds.

PinMAME smooths these outputs: a consumer sees all four on from the start of a movement to its end. A recreation can do what the table does, move the suitcase as long as public 21 is on and close 48 when it arrives home. If 48 never closes, the ROM reports the suitcase's position as unknown.

The Suitcase Motor Test is under GAME-SPECIFIC TESTS in the ROM's service menu: from the game press Select three times, Plus four times and Select twice. Plus opens the suitcase and Minus closes it. The ordinary coil test skips the four outputs. The coil chart gives 12 V for the motor and the parts page calls it a 24 V motor.

## Safe House and House drop targets

A ball in the eject hole holds switch 3 closed, and Q3 kicks it out. Q12 throws the house open: a coil with plunger and link (511-5099-00) lets the front fall and shows the inside, and the house closes when Q12 is off. The ROM holds Q12 on while a ball sits in the hole. It also throws the house open for a moment when stand-ups 1 or 2 or drop targets 11 or 13 are hit. The three lamps of Q19 flash with it.

The two drop targets 11 and 13 stand in a frame for three. Each interrupts an opto while it is down, and Q13 raises both. In the gameplay probe the ROM did not fire Q13 in the seconds after both had gone down.

## Sniper House and single drop targets

Q14 opens the door of the Sniper House, and target 62 stands behind it. Q29 raises the up-post in front of it. The first hit of 62 switches Q14 on; the second switches Q14 off and starts Sniper Multiball. Both fire the post. The lamps of Q20 flash behind the house and in the back panel. IPDB says that the figure moves as it fires; it has no actuator of its own.

The single drop targets 60 (left) and 61 (right) are separate assemblies with one opto each, raised by Q4 and Q5. The chart calls them the terrorist drops.

## Gates, ramps, lanes and targets

- Q6 and Q7 open the left and right control gates on the back panel. When a ball enters the orbit on one side, the ROM opens the gate on the other: Q7 after left orbit switch 46, Q6 after right orbit switch 54.
- Q22 raises the post in front of the left ramp. No switch reports it.
- Wire gates report the right orbit (54), the right ramp's entrance (58) and a ball that has climbed the left ramp (14). Switch 14 keeps the id `switch.14-left-control-gate` from an earlier misreading; it has nothing to do with Q6.
- The left loop has the spinner 10. Top lanes 55 to 57, left orbit 46, outlanes 24 and 29 and return lanes 25 and 28 are microswitches with a wire through a slot. All three top lanes give a CTU award and raise the bonus multiplier.
- The stand-up targets are the House pair 1 and 2, Cell Phone 4, C-H-L-O-E 5 to 9, the MOLE pair 33 and 34 and the right three-bank 39 to 41.

Pop bumpers pair Q9 with 30 (left), Q10 with 31 (right) and Q11 with 32 (bottom). The parts page calls them top, right and left; the ROM's names fit their places. Slingshots pair Q17 with 26 and Q18 with 27, and each has two blade switches on its one address. The flippers are Q15 and Q16 with buttons 84 and 82 and normally closed end-of-stroke contacts 83 and 81.

Q8 runs an optional shaker motor, which the ROM supports since V1.44, and Q24 an optional coin meter.

## Lamps

Lamps 1 to 80 are fitted except 9. Lamps 1 and 2 light the cabinet buttons, 60 to 62 are LED modules in the bumper caps, and the others are inserts. The ROM's test names 72 to 74 (C)TU, C(T)U and CT(U), and 75 to 78 (M)OLE, M(O)LE, MO(L)E and MOL(E).

The flash lamps are #89 bulbs: Q19 (three, Safe House), Q20 (two), Q26 (three, bumpers), Q27 (one, under the red cover on the right lane's ball guide), Q31 (two, slingshots) and Q32 (three, left spinner and left ramp). Pinned PinMAME also types Q28 and Q29 as #89 bulbs. They are coils, so their public level fades where a coil would switch.

One relay switches the general illumination, public G.I. 0. Its record has 38 lamps: 24 sockets in the playfield, four under the slingshots' plastics, seven in the back panel and three reflector lamps.

## Address notes

- PinMAME publishes a synthetic game-on state as solenoid 33. It knows the address for it in V1.5 only.
- Public 51 to 66 belong to auxiliary boards that this game does not have.
- Held in the ROM's switch test, the flipper buttons 84 and 82 show the name of the end-of-stroke contact, because PinMAME copies the button into that bit.
- The chart and the ROM differ in the drive wire of Q20 (VIO-WHT and VIO-YEL) and in the supply wires of Q3 and Q28. The chart also misprints some supply connectors and gives a #89 bulb for the coils of Q28 and Q29. Each device's note has the details.

## Placements

`tools/twenty_four_register.py` measures the places. The table's picture of the playfield is a photograph of a drilled bare board, and every other page is fitted to it:

| Page | Controls | Worst residual | Worst leave-one-out |
| --- | ---: | ---: | ---: |
| a photograph of one machine's underside | 15 | 0.0123 | 0.0209 |
| the manual's rubber parts drawing (PDF page 13) | 45 | 0.0065 | 0.0077 |
| the manual's drawing of the top (PDF page 6) | 21 | 0.0055 | 0.0075 |
| the manual's drawing of the underside (PDF page 7) | 32 | 0.0092 | 0.0098 |

A place counts as validated when it is a hole, slot or shaft of the bare board that a drawing or a photograph shows again within .025, or the centre of a table object that a drawing puts at the same place. That holds for the lane switches, targets, drop targets, bumpers, slingshot coils and switches, flippers, both up-posts, all insert lamps, 24 G.I. sockets and four flash lamps.

These places are observed only, because one weak source gives them:

| Parts | Source | What would settle it |
| --- | --- | --- |
| Gates 14, 54 and 58, control gates Q6 and Q7 | the table | photographs from above |
| Suitcase with 43 to 45, 48, Q28 and its motor; Safe House Q12 and Q19; Sniper House Q14 | the table | photographs from above |
| Covered flash lamps Q27, Q31 and one of Q32 | the table | photographs from above |
| Trough switches 18 to 22 and up-kicker Q1 | counted along the trough's slot, one ball diameter apart | an underside whose controls enclose the trough |
| Two sockets of Q26 between the bumpers | the drawing, which shows three where four machines have two | reads on two undersides |
| Four G.I. lamps under the slingshots' plastics | the table | reads on two undersides |
| Seven G.I. lamps and one lamp of Q20 in the back panel | the panel's drawing | a photograph of the panel with controls on both sides |
| Three reflector lamps | the drawing of the top | photographs from above |

The parts list has four reflectors and the drawing shows three; the fourth has no place here. That the reflector lamps are general illumination follows from the ROM, which names no lamp for them.

## Firmware

Stern's list of changes says that V1.3 made the suitcase's stepper go to the correct position at power-up and in the test, that V1.44 added the shaker and that V1.5 changed how long the posts are held. The tables of names in the four images are the same except for switch 56, MIDDLE TOP LANE in V1.3 and V1.4 and CENTER TOP LANE after that. Only V1.5 was run.
