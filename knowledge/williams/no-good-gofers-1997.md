# No Good Gofers (Williams, 1997)

## Evidence and scope

This record describes the one physical Williams No Good Gofers playfield shared by `ngg_13`, `ngg_12`, `ngg_10`, and `ngg_p06`. The retained known-working VPX script binds `cGameName = "ngg_13"`; it is the runtime and recreation ground truth when it disagrees with lower-priority emulator scaffolding. The Williams operations manual is the physical-construction, wiring, part-number, quantity, and polarity authority. Pinned PinMAME source supplies WPC-95 public address topology. Positions come from two independent tables, the location drawings of the manual and photographs of owners' machines.

The manual SHA-256 is `736657e3a0d9c41faa5f6941e3d736ebfcbd66d2649af9dd9798d251df9cb58d`. The retained table and embedded script are respectively `9f5b44285e3a10155fb0bf33a84626df45cc305f193d15963e39228355b91e59` and `fbb6914941bd542f38e1ae9c15a6147b552cd33a22f586c85c3139da08aee766`. The full `vpxtool` extraction is pinned by a 927-file, 127,738,302-byte canonical manifest (`caf93fabeb7b697f65f3314425286a1f8fa96a37811b51f1abc357eb176ead66`).

## WPC-95 controller contract

No Good Gofers is `GEN_WPC95`, with the standard 8x8 switch and lamp matrices, five GI strings, Fliptronic, the WPC-95 LPDC mirror behavior, and eight custom outputs. Its four ROM entries all describe the same physical machine. The manual's printed lower-right flipper circuits 29/30 appear at public outputs 45/46 and lower-left 31/32 at 47/48. Upper-right 33/34 already equal their public addresses. Printed upper-left power 35 is deliberately repurposed for the Ball Launch (slam) Ramp; printed hold 36 is unfitted. There is no physical upper-left flipper: F7/F8 are explicitly `NOT USED`.

All 64 matrix cells are enumerated, including the four manual `NOT USED` positions (11, 43, 87, 88). Switch 24 is a real printed `ALWAYS CLOSED` controller input, so a recreation must establish it active rather than treat it as an ordinary hit switch. The fifteen matrix optos are exactly 31-38, 41/42, 44-46, and 63/64. That exactly matches `nggGameData`'s inversion mask: column 3 `0xff` for 31-38, column 4 `0x3b` for 41/42/44-46, and column 6 `0x0c` for 63/64. The mask leaves the flipper column at zero, so the cabinet button optos F2, F4 and F6 read as normally open contacts: a pressed button is active. They must not be inverted.

## Ball handling and headline mechanisms

- The **six-ball trough** has eject opto 31 plus ball positions 32-37. The retained `bsTrough` helper uses positions 32-37 and solenoid 9 (`Trough Eject`) pulses 31 before firing the `BallRelease` kicker. The opto boards stand on both sides of the trough.
- **Auto Fire** (1) serves the shooter groove (18); the **Kickback** (2) returns from the left outlane. The **Clubhouse Kicker/Putt Out** (3) and **Underground Pass** (24) share the Putt Out route (44), with hole-in-one (68) and Behind Left Gofer (67) feeding that progression.
- **Bud** at left and **Buzz** at right are coupled gofer/ramp assemblies. Their high-power Up coils are 4/5, their low-power Down coils 15/16, and ramp-down coils 27/28 only act after their gofer is down. Respect the state ordering: the retained script and PinMAME both clear the down sensors before lifting and set them when lowering.
- The **Jet Popper** (6, switch 38), **Sand Trap/Left Eject** (7, switch 78), and **Upper Right Eject** (8, switches 45/46) are captured-ball kickers. The script has a separate right-popper jam transition rather than treating it as an additional generic target.
- The **Ball Launch Ramp** is a transient slam-ramp diverter driven through the repurposed upper-left Fliptronic power circuit 35. The script drops its collision surfaces and returns them after a timer; do not model it as a fourth flipper.
- The **wheel** is a reversible 14-7955-1 motor controlled through A-16120: 37 is counter-clockwise and 38 clockwise. A-22026 is one two-channel Motor 2-Opto Board for inner/outer wheel switches 63/64. The golf cart and its path switches 71/72/74 are separate physical/recreation behavior, not aliases for motor state. Switch 74 is a pair of targets under the cart.
- The two lower flippers and one upper-right flipper use the printed power/hold pairs. The physical cabinet opto boards share lower/upper channels by side, but only F6's right-hand upper channel is fitted; F8 is only a generic template channel and is not a machine device.

The ordinary but author-relevant scoring hardware remains explicit: left/right slings (10/11, 51/52), three jet bumpers (12-14, 53-55), three skill targets (56-58), two spinners (61/62), two cart paths (71/72), K-I-C-K Advance plus the four K-I-C-K letters (81-85), Advance Trap (77), and captive ball (86).

## Lamps, flashers, and GI

The printed lamp matrix has all 64 fitted addresses. Lamp quantities are physical, not effect counts: 13, 28, and 68 each have two lamps; 55 and 71 each have a #44 and a #555 assembly; the other positions have one. Lamp 88 is the illuminated cabinet start button and therefore deliberately has no playfield coordinate. The retained script's `UpdateLamps` maps each matrix address to its named lamp object; overlay lights are presentation effects and are not additional physical bulbs.

Main flashers are 17-21 and 25/26. Notice that printed controller-bank labels do not define device kind: 24 (`Underground Pass`) is in the manual's “Flasher” driver bank but is a coil, while 25/26 are in “Gen. Purpose” and are physical flashers. Drivers 22/23 are truly unfitted, not missing evidence.

Circuit 19 lights more than the manual counts: the bulb under the left spinner insert and the red dome beside it. Circuit 21 does so too: it feeds the clear dome on the right ramp and a bulb in the playfield, under the plastic behind the K-I-C-K targets. The manual counts one bulb. In the underside photograph two supply wires and two drive wires end on the playfield socket, so its circuit runs on to a second bulb. In a recording of an owner's machine both places light together on every pulse; the machine has an LED under the plastic and a filament bulb in the dome, and the dome glows on for about 0.1 s after the plastic is dark. Circuit 20 feeds an insert bulb and a #89 bulb, as printed. Each upper-playfield flasher (public 54 and 55) is a pair of bulbs under the clear deck.

GI is five physical circuits:

- GI 0 (`WHT-BRN`): the sockets on the right side of the playfield, 10;
- GI 1 (`WHT-ORG`): the sockets on the left side of the playfield, 15;
- GI 2 (`WHT-YEL`): the five spotlights on the playfield, and bulbs in the insert panel;
- GI 3 (`WHT-GRN`): insert panel, always on;
- GI 4 (`WHT-VIO`): insert panel and coin door, always on.

The manual names GI 0 "Left Side String" and GI 1 "Right Side String". The machine is wired the other way round: photographs show the brown pairs at the sockets on the right and the orange ones on the left. The older table's script handles G.I. twice: `UpdateGIOn` switches the sides as the photographs show them, and `UpdateGI` dims the opposite sides. The newer table's script follows the printed names. The labels keep the printed names. The ROM shows it too. In its jackpot show the display writes JACKPOT letter by letter, and one string goes dark for each letter: GI 0 for J, C, P and T, GI 1 for A, K and O. In recordings of three owners' machines the right side goes dark for the first letter and the left for the second. A recreation can use that show to test its G.I. wiring. GI 0 lights 10 sockets and GI 1 lights 15. The wire colours are readable at five of them, and the light around every socket in recordings of four machines names its string.

The five spotlights are one on the left ramp, a stack of three left of the slam ramp and one on the right ramp. Their sockets are clipped to brackets and can be turned, and the owners' machines don't have them turned alike, so their places are observed only (`tools/aimed_lamps.py` measures them):

- Left spotlight: its socket is clipped to a bracket, so it can be turned. It stands differently on 3 machines, up to 0.064 apart; the limit is 0.025. The machines stand 0.016 (machine 224124), 0.045 (machine 225173), 0.065 (machine 226749) from the place (0.116901, 0.299856). Its place is therefore observed only. The rivet in its holder is at (0.121, 0.314), up to 0.049 apart on 3 machines.
- Right spotlight: its socket is clipped to a bracket, so it can be turned. It stands differently on 4 machines, up to 0.070 apart; the limit is 0.025. The place (0.841, 0.442) is the middle of these machines, and they stand 0.050 (machine 224124), 0.020 (machine 226749), 0.013 (machine 225173), 0.019 (machine 225805) from it. The place that the record had before is 0.035 from it. Its place is therefore observed only. The rivet in its holder is at (0.874, 0.467), up to 0.024 apart on 3 machines.
- Upper left spotlight of the stack: its socket is clipped to a bracket, so it can be turned. It was measured on 2 machines, up to 0.025 apart by the second reader and 0.023 by the first; the limit is 0.025. The machines stand 0.016 (machine 224124), 0.031 (machine 225173) from the place (0.241568, 0.286829). Its place is therefore observed only. The top of the post is at (0.264, 0.306), up to 0.010 apart on 2 machines.
- Upper right spotlight of the stack: its socket is clipped to a bracket, so it can be turned. It was measured on 2 machines, up to 0.018 apart by the second reader and 0.015 by the first; the limit is 0.025. The place (0.326, 0.283) is the middle of these machines, and they stand 0.007 (machine 224124), 0.008 (machine 225173) from it. The place that the record had before is 0.034 from it. The upper left one on the same post points differently on the same two machines, 0.023 across and 76 VPX units in height, so their agreement doesn't settle this one. Its place is therefore observed only.
- Lower spotlight of the stack: its socket is clipped to a bracket, so it can be turned. One machine alone shows it, at the place (0.323, 0.302). It was read once on each photograph. The place that the record had before is 0.061 from it. The two others on the same post don't stand where the table has them, so one machine can't settle this one. Its place is therefore observed only.

A Williams picture that shows how the factory turned them, or photographs of two machines that put the same mounting within the limit, would settle the places.

The manual's solenoid table transposes J105/J106 *designators* for the first three strings. Its wire colors and the complete interboard wiring list settle the physical destinations; do not copy the transposed connector names.

## Auxiliary eight-driver public mapping

The physical A-21773 auxiliary board's J4 drives manual solenoids 42-49: upper-right flashers 1/2/3, the two two-bulb upper-playfield flashers, then upper-left 3/2/1. The retained known-working script binds them sequentially to public callbacks 51-58 (and explicitly uses 54/55 for the upper-playfield pair). `nggGameData` declares eight custom outputs, also giving 51-58.

Pinned `wpc.c` separately assigns No Good Gofers *PWM flasher types* at `42 + 14` through `49 + 14`, or public 56-63. That block only calls `core_set_pwm_output_type`; it neither maps nor drives public state, and it extends beyond this driver's declared 58-output span. The actual public mapping is independently fixed at 51-58 by `hw.custSol = 8`, `CORE_CUSTSOLNO(1) = 51`, and `ngg_getSol` indexing `WPC_EXTBOARD2` from that boundary. The definition therefore preserves manual 42-49 as aliases and uses public 51-58. The 56-63 type table is retained as a pinned PinMAME metadata defect, not promoted to a false second address map or unresolved machine conflict.

## Positions

Positions use the frame of the newer table: 952.941 x 2164.706, x=0 left, y=0 rear. That table is built over a scan of a real playfield. The older table is a second opinion; its parts on the upper ramps sit about 80 units too far to the rear.

Every position was checked against its callout on the location drawings, the older table or a photograph of the wired underside, and most against two of them. The spatial report lists the checks for each part and the thirteen callouts that end somewhere else.

Points a recreation should know:

- The Putt Out popper is one assembly with two coils. The yellow AE-23-800 coil (3) kicks the ball back to the playfield; the cream AE-27-1200 coil (24) opens the way to the underground pass.
- Switches 67 and 68 are microswitches on the ball channel behind the gofers. Switch 25 is a microswitch near the Jet Popper, at the end of the underground pass.
- Switches 12 and 73 are on the ramps beside the flasher domes, not at the rear of the machine. The manual lists reed switch 20-10293 for 73; the owner of one machine found a microswitch there.
- The Underground Pass coil sits at the rear edge of the board, behind the popper it serves.
- The coils of the ball kickers (3 and 6 to 8) are placed where the ball rests, and the slingshot coils at the centre of the arm they drive. The coil bodies are below and beside those points.
- Each slingshot has two leaf switches, one on either side of the kicking arm.
- The trough switches and the second bulbs of lamps 13 and 68 and flasher 25 are projections.

## Sources

- `manual.williams.no-good-gofers.1997`: visual manual transcriptions under `evidence/excerpts/williams.no-good-gofers.1997/`.
- `vpx-table.ngg-bodydump` / `vpx-script.ngg-bodydump`: older known-working table and script, the runtime reference and second set of positions.
- `vpx-table.ngg-vpw-rawds` / `vpx-script.ngg-vpw-rawds`: newer table, the source of most positions.
- `drawing-callouts.ngg.2026-12-24`: every callout of the three location drawings.
- `photograph.ngg-underside-7991585` and `photographs.ngg-owners`: owners' photographs and posts.
- `pinmame.core.4ec52ff0ac13` and `controller-profile.pinmame-wpc-95`: WPC-95 topology, inversion, Fliptronic, LPDC, custom-output and display behavior.
