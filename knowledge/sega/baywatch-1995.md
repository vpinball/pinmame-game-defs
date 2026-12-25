# Sega Baywatch (1995)

Baywatch uses Sega model 33, Data East CPU revision 3b, DE2 sound and the 192 × 64 backbox DMD. It is a five-ball machine with four flippers, three turbo bumpers, two slingshots, a three-target drop bank, twelve stand-up targets, a spinner, three distinct capture/eject devices, two launchers and a left-ramp trapdoor. The verified identity is IPDB 2848 and OPDB Grxvy-M4oZj. The exact evidence is linked by source IDs and complete excerpts in the [definition](../../machines/partial/sega/baywatch-1995.json).

All eight pinned PinMAME variants remain on this physical record. The language releases share the Baywatch initializer and I/O; the English release has a different sound-ROM population. The 2017 and 2025 unofficial firmware revisions remain firmware variants of the 1995 machine. No driver uses Whitestar, extra lamp columns, custom switch columns or custom solenoids. The older sample-game manual has different launch/flasher construction; its complete location legend is retained for comparison, while the production assemblies govern this record.

## Controller contract

Read the public state as PinMAME delivers it. The 8 × 8 matrix uses sequential 1–64 addresses; the driver mask is zero and the row read is not complemented. The production manual explicitly describes the trough VUK opto as an open matrix contact with the beam clear and a closed contact when blocked. Its public state is 1 when occupied, as in the table's separate ball stack. An opto's detector voltage does not imply an extra host inversion.

Drive cabinet flipper buttons 84 (left) and 82 (right). PinMAME overwrites matrix 63/64 with those button states every update. The table's own writes to 63/64 work only because it also calls de2.vbs, which writes the effective column. Outputs 45/46 and 47/48 are paired synthetic states; they do not report independent physical windings. The lower flippers have board-local EOS contacts; PinMAME exposes no physical EOS host input. Both upper bats also accept CPU output 13 through isolation diodes, independently of their cabinet-button path. The upper SSFB drawing explicitly shows the N.O. cabinet switches.

The PPB's A/B relay at 10 multiplexes the eight coil drives 1–8 with flasher circuits 25–32. Special-solenoid output order is derived through the Data East PIA permutation and checked in the ROM's cycling test: left/bottom/right bumpers 17/18/19, left/right slings 20/21, Laser Kick 22. Enable 23 is virtual game-on state. Reserved gaps and absent custom slots have no load.

Outputs 37–44 are the CPU board's printer port, bits 0 to 7. The game's wiring diagrams lead these lines to the plug of a printer board, which was an option; no part of the game hangs on them. They stay 0: the ROM sends a character only when the printer reports ready on a line that PinMAME does not model. See the [printer port excerpt](../../evidence/excerpts/sega.baywatch.1995/printer-port.md).

Output 15 has no coil and its connector pin no wire, but it pulses in play, because the ROM's coil table still has an entry for it that fires while the G.I. relay flickers. Ignore it. See the [driver 15 excerpt](../../evidence/excerpts/sega.baywatch.1995/driver-15.md).

Public DIP 0 is one jumper on the CPU board, J8 there and W7 in PinMAME's comment. It is fitted and reads 0, PinMAME's default, and the ROM never tests it. It selects no country.

## Ball handling and mechanisms

The trough has five mechanical switches, 10 at the left through 14 at the right, and one separate up-kicker opto at 15. Output 1 operates the 25-1240 lock-ball cam; output 2 lifts the released ball into shooter lane 16, where output 3 performs the separate launch onto the elevated wire ramp. The retained table represents these as two ball stacks. Initialize five balls in the mechanical trough and leave 15 clear until the cam transfers a ball. Ball-transfer timing and the table's 250 ms timer are recreation tuning, not factory measurements.

Output 3 fires the lower-right automatic launcher at shooter-lane switch 16, feeding the shooter wire ramp toward the three rear SPF lanes. Output 4 drives a separate mid-right Upper Ball Launch / Kick Big with rollover 47. They are separate mechanisms and routes. The automatic-launch assembly and upper-launch assembly settle the coil schematic's swapped/mistyped labels and parts; the complete printed disagreements remain in the excerpt.

The rear-left upper VUK is switch 44/output 5. The under-arch front-left Super VUK is switch 46/output 6 and receives the under-playfield return detected at 55. The left mid-playfield Shark Super Scoop is switch 56/output 7. Keep all three ball stacks distinct. Completing drop targets 22/23/24 lights the tower lock. Output 12 opens the left metal ramp's trapdoor, diverting a ball into the under-playfield return; otherwise the ramp continues to exit 26. Tower indicators 33/34/35 are three #555 sockets with teal covers; the table exposes no three individual tower-ball sensors.

Upper gate 9 and lower gate 14 are separate mini-coils; the upper gate lies near the rear lanes under the left ramp, the lower near the upper launch and Shark Fin route under the butyrate. They have ball-route sensors, not measured gate-limit switches. The drop bank resets through output 16. Its physical switches remain closed while targets are down and clear when the bank rises.

Shark Fin rollover 54 is ahead of the upper-right bat. When Shark Flips is lit the ROM times output 13 to send the ball toward the left Super Scoop; the table moves both upper bats on this pulse, matching the physical dual enable wiring. The manual's Shark Fin test and Adjustment 50 tune the automatic shot. This switch is not EOS. Laser Kick 22 returns a ball up the left outlane when switch 57 closes and the feature is lit; the two stand-up targets 9/53 relight it. Bumper and sling switches pulse their own addresses; the ROM drives the PIA outputs.

## Lighting and positions

There are 64 matrix addresses. Address 25 has two outlane Special bulbs; the remaining matrix addresses each denote one bulb. Lamps 7/8/64 are cabinet buttons. Lamp 10 is the bulb of the left bumper. The signs carry their bulbs at the top: 11 DANGER! NO SWIMMING at the Shark Super Scoop, 12 TOURIST SEASON, 13 IRONMAN and 6 SEARCH AND RESCUE; names describing their shots in the manual do not turn them into floor inserts. Lamps 33/34/35 stand on the front of the lifeguard tower.

One rivet holds the socket of lamp 11 to its sign, so the bulb can be turned: on one machine it points to the front, on another, in the parts drawing and in the table to the rear. The two bulbs are 0.04 apart. This is the only open point, and it keeps the record partial; the spatial report gives the place of the socket and of the rivet too.

The TOURIST SEASON sign is bolted to the bracket of the right ramp's entry gate, switch 28. One photographed machine has the gate, its switch and the sign lower on the ramp, beside an empty screw hole at the factory's place.

Each of the eight flasher circuits has four bulbs, including its backbox bulbs. On the playfield:

| Output | Circuit | Bulbs on the playfield |
| --- | --- | --- |
| 25 | 1R | two red domes in front of the back panel |
| 26 | 2R | the red bar on the rescue truck and the slot between the SHARK S and H targets |
| 27 | 3R | a round hole right of the spinner lane and the dome beside the upper right flipper |
| 28 | 4R | the two domes on the left wire ramp and a slot below the left ramp |
| 29 | 5R | a second bulb inside the inserts of lamps 62 and 61 |
| 30 | 6R | the dome beside the spinner and a second bulb inside the insert of lamp 63 |
| 31 | 7R | an oval hole and two clear discs between the bumpers |
| 32 | 8R | the yellow bar on the lifeguard station and the dome in the middle of the ramps |

The five domes on the wire ramps hold #906 bulbs, all other flash lamps are #89. The [flasher bulb excerpt](../../evidence/excerpts/sega.baywatch.1995/flasher-bulbs.md) derives this from the parts list and the ramp assemblies; the driver table prints #89 everywhere, and the wiring diagram prints a #906 too many on 1R and 5R. PinMAME models all eight circuits as #89.

G.I. is one solenoid-controlled relay at 11. The table inverts this state into local lamp 200, so 200 is neither a real matrix address nor a separate hardware GI channel. 37 bulbs of it stand on the playfield: 33 in holes, slots and lane guides, one each in the front and the right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, for which the table has no light. The same supply lights the backbox and the coin door.

Coordinates use x=0 left, x=1 right, y=0 rear and y=1 apron. Holes, slots, inserts and cut-outs were read on photographs of bare boards and undersides that are registered to the table's playfield picture. Parts above the board and the trough below it were placed with photographs of whole machines, each part from several directions, and checked against the table or a second machine. The factory lamp drawing (PDF 41 / printed 37) prints lamps 12, 33, 34 and 35 farther to the front than they stand; the [comparison excerpt](../../evidence/excerpts/sega.baywatch.1995/lamp-drawing-comparison.md) has the figures. The [spatial report](../../reports/spatial/sega/baywatch-1995.md) lists every place with its evidence and its spread.

Some placements mark the point where a device acts and not the device itself. Launcher 3 and kicker 4 are placed where the ball lies in front of their plungers, on switches 16 and 47. Coil 1 is the notch beside the trough in which the bracket of the lock ball assembly shows. Coil 12 is the opening below the ramp's trapdoor. Coil 16 is the middle of the drop targets' slot, which the coil below it lifts. The spatial report names the point for every device.

## Service

The Portals ROM uses black Begin Test/Enter and green Service Credits/Select as momentary buttons. The cabinet wiring drawing (PDF 86 / printed 82) explicitly shows both STEP/FOR-REV contacts normally open. Bulletin 74, April 28, 1995, removes the green button's latching C-shaped wire form on early games so the menu stops scrolling. The earlier manual's FORWARD/REVERSE navigation text predates that behavior. The modification changes service-button mechanics, with no documented playfield change; it does not change their electrical contact construction.

Fresh-state runs with the verified USA 4.00 ROM exercised the switch matrix, all 64 single-lamp slots, the automatic coil cycle and printer interface. The ROM's printed number is paired with the public output trace; no press-count inference substitutes for the displayed state. A successful gameplay successor completed same-run checkpoints for trough serve, lower launch, all three capture/eject devices, Laser Kick, all bumpers and slings, and drop reset, then observed both cabinet flipper pairs. Shorter failed attempts remain external and their unexecuted actions are excluded. Adjustment 50 published output 13, but its delayed timing did not isolate rollover 54 as the cause; the physical wiring, manual and working script establish that route. Output 15 also pulses during gameplay, although nothing is connected to it. See [runtime evidence](../../evidence/runtime/data-east/baywatch-usa-400-service-tests.json).

No ROM, manual, VPX, NVRAM or photograph is redistributed in Git.
