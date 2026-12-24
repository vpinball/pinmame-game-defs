# TRON: Legacy Limited Edition (Stern, 2011)

Coverage: **partial - physical inventory, PinMAME bindings, custom mechanisms, wiring, initial state and recreation behavior are validated; the places of the ramps' light tubes, of the parts on the back panel and of the two slingshot reflectors are open**

## Identity and evidence precedence

This definition covers `trn_100h`, `trn_110h`, `trn_130h`, `trn_140h`, and `trn_174h`. The known-working `trn_174h` script is ground truth for controller callbacks, initial state, motion, and ball routing. The official LE service charts govern physical inventory and wiring; the manual calls this edition TRON PREMIUM on its assembly pages. The ROM's own names and tests settle the points where charts, scripts and tables disagree. Pinned PinMAME governs public SAM serialization, the custom tricolor column, GI 0, synthetic game-on 33, and the native 128x32 four-bit DMD. IPDB 5707 identifies the Limited Edition as model I-00C2.

## Initial balls, launcher, and eject

Four balls initialize on trough switches 18-21. Output 1 ejects through jam opto 22, output 2 auto-launches from shooter switch 23, and the manual plunger remains functional. Flynn's video-game eject holds at switch 11; output 4 uses the proven 200-degree, force-24, Z-0.4 path with variance 2.

## Four-drop bank and motorized Recognizer systems

TRON switches 1 to 4 are a bank of four drop targets, read by one opto board and raised together by output 3. The targets stand at the left edge and face right; from the player's end they read T (switch 1), R (2), O (3), N (4). The LE ROMs name the switches in that order, a photograph of an LE shows it, and in ROM 1.74 each target completes the insert of its own letter: switch 1 lamp 4, 2 lamp 3, 3 lamp 2, 4 lamp 1. The manual's LE switch chart and map still print the Pro's order, N on switch 1. When all four are down the ROM fires output 3.

Output 6 works the relay of the motor that raises and lowers the three-target Recognizer bank, switches 49 (left), 50 and 51 (right). Limit switch 52 closes when the bank is down and 53 when it is up. The proven 29-step model initializes down, removes collisions near Z -76, and restores targets at Z -20.

Output 23 works the relay of a second motor, on the back panel, that swings the Recognizer model over the disc on a long arm through a slot in the panel. Three switches on the motor's bracket report its position: 54 near +18 degrees, 55 near the centre, and 56 near -18, while the toy oscillates between about ±20. Initialize the toy centered on 55 and the target bank down on 52. The two motors are independent. Each has its own relay, 190-5004-00, which switches 16 VAC to it (wiring diagram, PDF page 104).

## Spinning disc and orbit post

Output 5's driver runs the Rinzler disc's motor through the contacts of two relays: the relay of output 30 closes the motor's circuit and the relay of output 22 swaps the motor's leads for the direction (wiring diagram, PDF page 104, read by its wire colours). The working table simplifies output 30 to a visual effect, but a physical recreation must retain it. Use the proven maximum speed 8, ±40 direction steps, 10 ms updates, and 0.1 coast-down as a motion baseline. The disc must impart velocity to balls; switch 41 is an opto that looks across the front edge of the disc, between the disc and the target bank. Output 7 raises the unsensed orbit post while active and drops it when clear.

## Three flippers and edition-specific controls

Outputs 15/16 drive lower left/right and output 12 drives upper-left. Lower button/EOS inputs are 84/83 and 82/81 with normally-closed EOS contacts. The official LE dedicated-switch chart on PDF page 55 leaves D13/D14 blank despite the upper flipper; the Pro chart on PDF page 49 explicitly populates them. The proven table stages the LE upper flipper from the left control by default or a separate authoring key. Its `SolCallback(34)` line is commented out and the key handlers call `SolULFlipper` directly, so public 34 is retained only as an explicit unused compatibility artifact. Do not invent physical public 88/87 contacts or a second output-34 coil for LE.

## Lighting

LE ordinary lamps are factory LEDs with their own map: 1-40, 42-43, and 45-66 are populated; 41, 44, and 67-80 are unused. Bumper lamps 46, 47 and 48 are left, right and bottom, like switches 30, 31, 32.

Each ramp carries light tubes along its sides that can take any colour. One board with two tri-color LEDs under the playfield feeds the two tubes of a ramp. Public lamps 101, 102 and 103 are blue, green and red of the left ramp, and 104, 105 and 106 blue, green and red of the right ramp. ROM 1.74's own light tube test shows this, and the known-working script agrees. PinMAME's source comments have the two sides the other way round, and so do the device IDs, which were published from them. The left ramp starts at the left (switch 35), crosses the playfield and ends at the right (switch 37); the right ramp starts at 38 and ends at the left (34).

Outputs 19 and 25 light the right and the left pair of domes. The ROM names the pairs after the ramps, `FLASH: LEFT RAMP` for 19 and `FLASH: RIGHT RAMP` for 25, and the V11 table lights the wrong pairs. Outputs 31 and 32 are not left and right as the manual's chart says: 31 lights the red lens and 32 the blue lens in both housings at the front corners of the disc. Outputs 26 and 27 light the areas left and right of the disc, 28 the two blue domes of the back panel, and 29 the RECOGNIZER insert in front of the target bank, which it shares with lamp 54.

One relay switches the general illumination: 25 #44 bulbs in the playfield, two #555 bulbs in the reflectors on the slingshot plastics, six bulbs on the back panel and the bulbs of the coin door.

## Routes and remaining devices

Ramps use 34/35/37/38, right inner loop 39, left/right orbits 43/46, and spinners 36/44. Rollovers 12, 14, 24, 25, 28, 29, 39, 43 and 46 are leaf switches under the board; the ramp switches are microswitches above it. The physical location drawing and sustained VPX handlers identify CLU L/C/U 14/25/28 as lanes; ZUSE standup targets are 7/8/13/48, Zen rollover 12, and outlanes 24/29. Pops pair 9/30, 10/31, 11/32; slings 13/26 and 14/27. Output 8 is an optional 16 VAC shaker and output 24 an optional 5 V coin meter.

## Author construction checklist

- Build the typed four-ball state, launcher and manual plunger, Flynn eject, TRON drop bank, moving three-target bank, independent moving Recognizer with three sensors, disc power/direction/relay and physical ball contact, orbit post, three staged flippers, all routes/targets, flashers, ordinary LEDs, and both tricolor ramp assemblies.
- Preserve held-ball states, target-bank collision gating, endpoint cutoff, Recognizer transit, disc friction/throw and coast-down, and the upper-flipper shot. Do not collapse the two Recognizer mechanisms into one animation.
- Bind the complete explicit input/output spaces, including unused contacts, public RGB 101-106, synthetic game-on 33, GI 0, and the DMD.

## Sources

- `manual.tron-legacy-pro-le.2011`: official Stern manual, SHA-256 `1212d9f1f5bdb33e9b248299d0e1693ad1103f82129234a1348f0aa8edd47e84`; LE switches/coils/lamps PDF pages 55/57/59 and location maps 56/58/60.
- `vpx.tron-legacy-le-vpm-1.1.4`: exact known-working LE script at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `d257913fb05fa054bbf15a8605d4b9b3af2887514355784cbfbc5c92a36adfcc`.
- `runtime.tron-legacy-limited-edition.boot-start`: exact `trn_174h` harness, SHA-256 `92dee327b8700943e258f6ac6c0b7a2b8716b0070698069125cb2be5ed4b306f`.
- `runtime.tron-legacy-limited-edition.targets-and-light-tubes`: ROM 1.74 runs that tie targets to inserts and colours to public lamps.
- `rom.tron-legacy-limited-edition.names`: names in ROMs 1.74 and 1.40.
- `pinmame.core.4ec52ff0ac13`: pinned SAM transport, custom lamp column, driver family, DMD, GI, and game-on output.

## Placements

Coordinates use the frame of the retained Limited Edition table, 952 by 2115: x=0 is left, x=1 is right, y=0 is the rear and y=1 the front. The table supplies most of them, but only where the machine's own drawings or photographs put the same part. Where they do not, the measured place replaces the table's.

The measurement starts from the bare board of the Pro, which both editions share but for a few parts. The inserts and slots that the board and the table have in common carry it into this frame. The location drawings for this edition (PDF pages 56, 58 and 60) are the Pro's artwork with other numbers, so every part is looked up again on them; a photograph of the underside of a Limited Edition is a second witness for inserts, sockets and relays. The three inserts 51 to 53 exist only on this edition, and the table, the drawing and the photograph agree on them. The spatial report lists every check.

What the table has in another place than the machine:

- Lights 46 and 48 are swapped: lamp 46 is the left bumper, 48 the bottom one.
- Lights 39, 40, 42 and 45, trigger 43, and the lights of flasher 26, of the left rear dome and of several general illumination bulbs stand beside their part.
- The three targets of the Recognizer bank stand .05 apart, not .006.
- The disc's opto looks across the front of the disc; it is not at the disc's centre. The relays of outputs 6, 22 and 30 have their own boards behind and beside the disc.
- The lights for flashers 31 and 32 stand over the disc, not at the two housings at its front corners.

The ramps' tubes are placed as rows of points along the outlines that the table draws for them, down both sides of each ramp to the turn at its end, as a photograph of a lit Limited Edition shows them. The ramp switches lie between the two sides. The points show where the tube glows; they are not separate lamps, and the LEDs that feed the tubes stand under the board, near (.23, .29) for the left ramp and (.64, .30) for the right.

Projected places: trough balls 2 to 4, the disc's opto, and everything on the back panel, which is drawn at the rear edge of the board. The board of the Recognizer's relay is shown by no source, so output 23 has the place of its motor.

These places are observed, not validated, and they are why the record is partial:

- **The ramps' tubes.** Their course comes from one table alone. Photographs of three machines show tubes along both edges of both ramps, but every camera stood in front of the machine, so a tube that is higher and one that is farther back look the same. Of 122 points tried on them, 13 come out within .025 of the table, 5 lie .03 to .12 away, and the rest cannot be told. The spatial report gives both places of these 18.
- **The back panel:** six general illumination bulbs, the two domes of output 28, and the Recognizer's motor with switches 54 to 56 and output 23. The panel's drawing gives their order and spacing, and two photographs give it its scale. The photographs do not confirm the parts themselves: how far back a part seems to stand changes with the lens that is assumed, and for one of two machines the right dome's place along the panel changes too. No photograph shows the slot of the Recognizer's arm.
- **The two reflectors on the slingshots.** The manual's drawing and the table differ by more than .04. Two photographs put the lamp heads .01 to .03 from the drawing's place. The heads swivel, so their place also depends on how they are turned.

What would settle them: for the tubes, one lit photograph from straight above, or of a ramp lifted off with its tubes and laid flat, with the ramp's screw holes in view; for the panel, two photographs of one lit machine from clearly different sides that show the whole panel with its edges and the inserts; for the reflectors, a photograph from straight above a slingshot; and for the Recognizer, one from above with the arm in its slot and the ends of the panel in view.

The two bulbs behind the apron's windows, outputs 20 and 21, rest on the manual's drawing alone.

The retained table is `external:pinmame-vpx-sources/stern/tron-legacy-limited-edition-2011/VR Room Tron Legacy (Limited Edition) (Stern 2011) V11.vpx`, SHA-256 `56ad2f5318c33dbc12f3aa2515a41d819eb8b95b2ffcd94ebe1044cec4281ae5`. Its geometry is in `evidence/vpx/tron-legacy-limited-edition-2011-v11-spatial-candidates.json`.
