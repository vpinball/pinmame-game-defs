# Sega Mary Shelley's Frankenstein (1995)

Mary Shelley's Frankenstein is Sega model 36 (IPDB 947, January 1995, about 3,000 units), on the Data East/Sega CPU revision 3b with DE2 sound and the 192 × 64 backbox DMD. It has three flippers, four turbo bumpers, two slingshots, twelve FRANKENSTEIN letter stand-ups and a Move Jackpot stand-up, two scoops with kick-big coils, the North Pole vertical up-kicker, the Ice Cave eject, a large ramp with entrance and exit gates, an upper level ramp with two trap doors into the creature's hands, the creature's throwing arms, a right orbit diverter and spinner, the Laser Kick under the left arch, a six-ball trough and a lever-fired autolaunch ("The Switch"). A servo board moves the creature's head. The verified identity is IPDB 947 and OPDB GRB7E-MP3rR. The exact evidence is linked by source IDs and complete excerpts in the [definition](../../machines/partial/sega/mary-shelley-s-frankenstein-1995.json).

All three pinned PinMAME drivers stay on this record: `frankst` (USA), `frankstg` (German) and `franksti` (Italian). They share `init_frankst`, the CPU ROM `franka.103` and the sound ROMs, and differ only in their display ROMs (A1.03, German 1.01, Italian 1.03). The root's catalog year 1994 is the driver's date. All three match PinMAME's Frankenstein brightness model, which types G.I. output 11 as a bulb and only seven of the eight muxed flasher outputs (25-31) as #89 flashers; that affects emulated brightness only.

## Controller contract

Read the public state as PinMAME delivers it. The 8 × 8 switch matrix uses sequential addresses 1-64, column-major, with no inversion. With every switch open the ROM's ACTIVE SWITCH TEST reads NONE, so every fitted matrix contact rests open.

Drive the cabinet flipper buttons at 84 (left) and 82 (right). PinMAME copies them into matrix 63 and 64 on every update and overwrites any direct write there; the table's direct writes to 63/64 are commented out and its de.vbs call writes 84/82. The ROM's switch test names those copies LEFT and RIGHT END OF STROKE, while the manual lists them as the cabinet flipper switches; both describe the same button input. Outputs 45/46 and 47/48 are paired synthetic states fabricated from the buttons, not independent windings. The left button enables the lower left flipper; the right button enables both the lower right and the upper right flipper on the solid state 3-flipper board, which takes no CPU driver. The lower flippers have board-local E.O.S. switches; the upper flipper's is printed Not Used.

The service buttons are Black (-7, step) and Green (-6, forward/reverse). This driver's Green input toggles (`DE_COMPORTS`); PinMAME notes that later games used a non-toggling switch, and the table's de.vbs toggles -6 too. Its contact is closed in Forward (button up, public 0) and open in Reverse (button down, public 1). Switch 62 is "The Switch", the cabinet lever that fires the autolaunch.

The PPB's A/B relay at 10 switches the eight drives 1-8 between the coil loads 1L-8L and the flasher circuits 1R-8R (public 25-32). 8R has no load: the driver table prints it "Not Used in this Game." with dashes in every wiring cell, the wiring diagram prints "(4) NOT USED", and the ROM's coil test prints "#8R FLASH:NOT USED". The diagnostics still pulse 32 behind relay 10. Special solenoids follow the Data East permutation, and the ROM's coil test confirms the order: top, middle left, middle right and bottom turbo bumpers 17-20, left and right slings 21-22. Output 23 is the virtual game-on enable.

PinMAME publishes port B of the CPU board's PIA 2 at 37-44 for `S11_PRINTERLINE`. The wiring sheets lead these lines from CN3 to the plug of an optional printer, but this ROM also uses three of them for the creature's head: 37 is the clock, 38 the data and 44 the enable of the servo board. 39-43 belong to the printer alone and stay 0, because the printer routine waits for a busy signal that PinMAME never gives.

The CPU board has one jumper that PinMAME exposes as DIP bank 0, J8 (Jumper W7 in PinMAME's source). It is installed on every board and reads 0. The ROM never tests it, so it selects no country and no option.

## Ball handling and mechanisms

Six balls rest in the trough under the metal arch on 9 (left) to 14 (right). Output 1, the lock-out, releases the ball at 14 to the up-kicker position 15 (the ROM's 6-BALL TROUGH #7 (VUK)), and output 2, the Trough Up-Kicker, lifts it into the shooter lane 16. The lever 62 fires the autolaunch 3 under the butyrate; the skill shot ("Throw The Switch") awards the value highlighted in the display. In the harness the ROM fired 1 after Start, 2 once 15 closed, and 3 on the first lever pull with the ball at 16. In the LASER KICK TEST a ball at 16 fired 3 without the lever.

The upper (Sarcophagus) scoop 31 kicks out with output 5 and the lower (Geneva) scoop 32 with output 4. Both are kick-big scoops on the 50v and 32v buses respectively. The Ice Cave saucer 55 at the upper left, behind a one-way gate, ejects with output 6, and the North Pole VUK 53 at the upper right lifts the ball with output 7 to the upper level ramp. That ramp carries the two trap doors to the creature's hands and continues as a wire ramp to the right return lane.

The large ramp has an entrance gate 45, which flashed output 15 in the harness, and an exit gate 46 at the upper left. Shooting it lights lock; locks are made at the North Pole, starting 2-ball play and relocking up to 6-ball play. The creature "can hold 1 ball in each hand to throw": output 9 opens the right trap door and 12 the left, dropping a ball into the hand below, and output 13 swings both arms to throw the held balls. Output 9's door feeds the creature's left hand, which is on the player's right, so the table names its callback after the left hand. Adjustment 51 set to NO disables the arms and the trap doors; Adjustment 52 sets the throw pulse. The five service-test runs, booted with an empty trough, saw the ROM pulse 13 once about 3.8 s after power-up; the gameplay run, booted with six balls in the trough, did not. One coil swings both arms through a link plate.

The ROM uses them in this order. Four ramp shots (45, then 46) make Creature 2 Ball ready. The next ball in the North Pole VUK fires 12, and half a second later 7 lifts the ball, so it drops through the left door into the hand on the player's left. The ROM serves and launches a second ball and fires 13 about half a second after the launch and again 2.4 s later. While LOCK LIT shows, the next ball in the VUK fires 9 and then 7 and drops into the hand on the player's right; the display reads BALL LOCKED and the arms stay still. The third ball fires 7 with both doors shut, 13 throws the held ball 0.3 s later, and the ROM serves three more balls for Creature Multiball, 5 ball play. In the table, 9 and 12 each open a door so the ball falls into a hand kicker, and 13 swings both arms, kicks each hand's ball at the top of the swing and closes both doors.

The right orbit diverter 14 sits under the ramps; one spin of the Ingolstadt spinner 54 fired it in the harness. The table makes its diverter ramp collidable while 14 is on. The Laser Kick under the left arch fires output 16 when a ball crosses left outlane 37 with Alive (lamp 33) lit; the Ice Cave relights it. Adjustment 47 decides whether Alive starts each ball lit, and Adjustment 46 serves a machine without the coil by returning the ball to the shooter lane. The platform's cabinet sheet shows a shaker motor board on the same PPB output; this game's tables, its ROM and the table bind 16 to the kickback. Bumpers 41-44 and slings 47/48 fire their own coils within milliseconds.

A servo motor turns the creature's head from the Monster Head Motion Board (PN. 520-5113-00), which uses only its servo output #1. The CPU sends 8-bit command words serially at 125 BPS with a transition-sensitive clock and an active-high enable, and each word starts a routine stored in the board's micro-controller; the CPU never positions the head itself. The servo pulse runs from 0.3 to 1.7 ms every 16.3 ms and centres the head at 1 ms. At power-up the board blinks its LED and holds the head centred until the first command.

The ROM sends only two words, lowest bit first. `$22` goes out when a ball starts and at the first press of Start in the Creature Head Motion Test. `$21` goes out at power-up, at the end of a game, when the test is entered or left, and at the second press. So `$22` starts the movement and `$21` ends it. PinMAME updates its outputs about every 16 ms and a bit lasts about 19 ms, so decode the words by their first bit: while 44 is on, 38 rises together with the first change of 37 for `$21` and one step later for `$22`. No source describes the shape of the movement or reports the head's position, so the movement itself belongs to the table. The retained table does not use these outputs and moves the head from its own timers (`AnimateFranksHead`).

## Lighting and positions

52 of the 64 lamp addresses are fitted, one bulb each: 49-54 and 57-62 are Not Used in the chart, the location list and the ROM's lamp test. 63 and 64 are the cabinet buttons. Lamps 31, 32 and 56 are the three VUK entrance bulbs and 13-16 sit in the bumper caps. The manual gives the lamp board's bulb types but no per-lamp bulb, so no bulb part is asserted.

Each flasher circuit 1R-7R has four No. 89 sockets (6R has three No. 89 and one No. 906), split between the playfield and the backbox insert per the driver table. Output 15 is an additional flasher circuit, four No. 89 bulbs around the VUK, on its own CPU driver and the same +32V flasher bus. Flash lamps have an orange supply wire and larger sockets than the matrix lamps.

G.I. is one relay at output 11 on the power supply board; the lamps are lit while 11 is off. The bare underside of a playfield has 32 lamp sockets with a G.I. wire: 28 in holes and four beside the slingshots. The table draws 22 of them. Bulbs on plastics and in the backbox come on top. At least one machine has spotlights on posts, which turn by hand and are not placed.

Coordinates use x=0 left, x=1 right, y=0 rear and y=1 apron, divided by the retained table's exact 952 × 2080 bounds. The places were measured on the table's playfield picture, a scan of a real board, and checked on photographs of three bare boards, a bare underside and two wired undersides, on the manual's location drawings and against the table's objects. 142 of the 163 placements are validated.

- The coils of the scoops are placed at the scoops' cut-outs; the table holds the ball farther inside.
- The arms coil is placed at the round cut-out below the creature, and the diverter at the hole of its shaft. The trap-door coils are placed at the doors.
- The place of the Laser Kick coil rests on the manual's drawing alone. The ball lies on rollover 37, about 0.06 nearer the rear.
- The table's insert light for lamp 40 is bound to lamp 39 by its TimerInterval, so the table never lights lamp 40.

See the spatial report ([text](../../reports/spatial/sega/mary-shelley-s-frankenstein-1995.md), [data](../../reports/spatial/sega/mary-shelley-s-frankenstein-1995.json)) for coordinates, checks and hashes.

## Where the printed sources disagree

None of these disagreements changes what a recreation consumes, so each is recorded on its device and none is a conflict:

- Coil part numbers: the Ice Cave eject (6) prints 24-940 in the driver table and Tech Chart but 26-1200 on the wiring sheets; the VUK (7) prints 24-940, 24-1240 and 25-1240; the bottom bumper (20) prints 23-800 where the special coil diagram prints 23-700 like the other bumpers. No part number is asserted for those three.
- The arms coil (13): the Tech Chart alone prints a 50v circuit on the PPB; the manual's table, the wiring diagram and the ROM agree on 32v from the power supply.
- Wire colours: the ROM's coil test prints BRN-BLU VIO-YEL for the diverter and RED VIO-YEL for the right slingshot, where the tables print power RED with control BRN-BLU and power RED with control BLU-BLK. For flasher 15 the driver table prints power RED from the power supply, but the coil wiring diagram and the ROM agree on the orange flasher bus, which the record follows. For the Laser Kick the driver table and the cabinet sheet print PPB J8-12 and the playfield coil diagram draws J8 pin 10. The ROM spells orange ORG where the manual prints ORN; the record keeps the manual's spelling.
- Names: the ROM calls the middle bumpers LEFT and RIGHT TURBO BUMPER and the arms CREATURE THROW; the manual says Monster Arms.
- The driver table's board cells for 5L/5R and 6L/6R look swapped against their transistors; they are kept as printed.

## Service tests and remaining requirements

Fresh-state runs with the frankst ROM (USA CPU 1.03, display A1.03) exercised the ACTIVE SWITCH TEST (every address, with the ROM printing each switch's name, wires and number), the SINGLE LAMP TEST (each step lit exactly one lamp), the COIL TEST (each entry fired only its own address), CYCLING FLASHERS and COILS, the Creature Head Motion Test and the LASER KICK TEST. A gameplay run passed same-run checkpoints for the trough, lever autolaunch, both scoops, the VUK, the Ice Cave, four bumpers, two slings, the Laser Kick and the spinner-fired diverter, and observed both paired flipper states. Every cited frame is pinned to its pixel digest. See [runtime evidence](../../evidence/runtime/data-east/mary-shelley-s-frankenstein-frankst-service-tests.json).

A further run played Creature 2 Ball and Creature Multiball and shows the trap doors, the throws and the servo words. See [its evidence](../../evidence/runtime/data-east/mary-shelley-s-frankenstein-frankst-creature-throw.json).

This record remains partial for spatial placement only. 21 placements are observed, not confirmed:

- The trough switches 9-14 and the lock-out coil 1 sit under the board, where no photograph shows them. A photograph of the trough from below with its cover off would settle them.
- The raised lamps 29, 30, 31, 32, 48 and 56 and one bulb of flasher 26 stand on plastics, on the North Pole sign and in a dome. Photographs of two machines, read through fitted cameras, would settle them.
- The four bulbs of flasher 15, one of the four of flasher 28 and two of the three of flasher 30 have sources that disagree about their places. Following the wires (BRN-VIO, BLK-YEL and BLK-BLU) to their sockets on an open machine would settle them.

No ROM, manual, VPX, NVRAM or photograph is redistributed in Git.
