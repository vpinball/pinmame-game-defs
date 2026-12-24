# X-Men Limited Edition (Stern, 2012)

Coverage: **partial. Two questions are open: which two of the four flashers at the Magneto disc belong to output 19 and which to output 20, and where exactly the twelve bulbs of the back panel are.**

## Identity and evidence

This definition covers both artwork packages of the Limited Edition: Magneto LE (IPDB 5823, 250 units) and Wolverine LE (IPDB 5824, 300 units), Stern model I-00D2. They share playfield and I/O and differ in trim, such as a red or a blue bottom arch. Drivers `xmn_*h`/`xmn_*hc` are their firmware, and PinMAME names early `xmn_102` a Limited Edition ROM too. The Pro has other hardware and its own record.

The known-working `X-Men LE (Stern 2012) VPW v1.0.6.vbs` decides public addresses, callbacks, initial states and causality. The manual decides the physical inventory, wiring and assemblies; the V1.51 ROM's own name tables confirm every switch, lamp and output name and the number of bulbs per flasher output. Positions are measured on the manual's drawings, on a scan of a bare Limited Edition board and on photographs of real machines, not copied from a table. The drawings are wrong about two places: SHOOT AGAIN (lamp 32) is at (.424, .854), and the spotlight behind the right slingshot stands at its front post, at (.620, .739), not at the rear post as on the Pro. The machine has I/O Power Driver board 520-5317-00, not the Pro's 520-5249-00.

## Controller and start

Switches are 1-64; cabinet switches use PinMAME's 65-72, 81-88 and -7 to 0; the DIP switches are 1-8. The four-ball trough closes 18-21 at the start: 21 is the lower opto at the up-kicker, 20, 19 and 18 are microswitches, and opto 22 above 21 sees a ball that leaves or is stuck. The ROM's transistors 1-32 are public outputs 1-32, and those of the auxiliary board, 41-48, are public 51-58. Output 33 is PinMAME's flipper-enable state and no transistor.

## What only this edition has

Switches 12, 34, 35, 50, 51 and 56; outputs 19, 20, 23, 27 and 51-58; the disc, the Iceman ramp, both Nightcrawlers and the coloured general illumination. Do not carry them over to a Pro.

## Magneto disc and its flashers

A relay on output 23 runs the disc's motor. There is no index switch. Output 4 works the magnet under the disc, whether the disc turns or not.

Four flashers stand around the disc: two red and two blue bulbs, each pair on opposite corners. The red pair is at the front left and the rear right. The chart calls output 19 DISC CLEAR and 20 DISC BLUE, the ROM calls 19 DISC (RED) and 20 DISC (BLUE), so by the names 19 is the red pair. The coil drawing prints the two numbers the other way round, and no source shows an output number and a lit bulb at once. The record follows names and bulbs and keeps the question open. In play it hardly shows: the ROM lights both pairs together, except in a chase at the start of the multiball with the fourth locked ball, where the flashers come on one by one.

## Magneto's lock

The orbit diverter on output 26 sends a ball into the rear of the lock. Four balls stand in line behind two linked posts. Output 6 raises the posts and a latch holds them up. Output 7 pulls the latch, the posts drop and the balls roll out; the proven table drops them 500 ms after the output. Switch 53, a rollover, is the first place at the posts; optos 38, 39 and 40 are the places behind it.

## Nightcrawlers

Output 52 raises the left figure and 53 the right one, and a latch holds the figure up; no switch reports the upper end. Switches 12 and 56 are closed only while a figure is fully down. A leaf switch behind each figure, 50 and 51, sees a ball strike it. Outputs 57 and 58 pull the latches and the figures fall. Move a ball that rests on the opening out of the way before a figure rises, as the proven table does.

## Iceman ramp

Output 27 works the relay board of a motor under the board. A pin on the motor's wheel runs in a slotted arm on the ramp's shaft, so the motor always turns the same way and the ramp swings to and fro. Home, switch 34, has the ramp parked along the right side, 14 degrees in the proven table; away, switch 35, has it across the playfield, 60 degrees. Both are open on the way. The relay shorts the motor at rest, so the ramp stops at once. A ball on the ramp moves with it.

## Wolverine, ejects and the rest

The Wolverine figure does not move away; it wobbles when a ball hits it and works leaf switch 36 through a lifter. Its head is lit by lamp 63, a double LED. The magnet in front of it is public output 51. Lamp 37 and flasher 21 stand side by side under the WOLVERINE insert.

The scoop at switch 4 kicks out with output 3; lamp 59 above it lights it. The up-kicker at switch 55 lifts a ball onto the left ramp with output 5. Output 2 launches from switch 23. The four ramp gates 11, 13, 48 and 52 are microswitches with a wire, not optos. Each slingshot has two contacts on one switch address. The spotlight on output 30 stands on a post by the right pop bumper and points at the Magneto figure, whose own bulb is output 32. Outputs 17 and 18 are two blue domes on the left and one yellow dome on the right.

The machine has four balls, three flippers with the upper right one on output 12 and button 86, three pop bumpers, two slingshots, one spinner (47), two ramps and seven stand-up targets: Hellfire 1 and 2, Brotherhood 7 and 8, Light Lock 41 and 42, Wolverine 36. None of them drops. The shaker on output 8 is optional.

## Lamps and general illumination

Lamps 17-80 are used but for 44, 61, 62 and 64; 1-16 are blank. Lamp 39 is the Start button and 40 the tournament button.

GI 0 switches all strings. Outputs 54, 55 and 56 each work a relay whose normally closed contact carries the white, red or blue string: a string is lit while GI is on and its output is off, which is why the proven table draws each colour as `255 - output`. The three G.I. maps of the manual lead from each colour to its sockets. Three sockets whose line is not clear, at (.186, .022), (.776, .122) and (.875, .465), and the two spotlights behind the slingshots have no colour in this record.

Six G.I. bulbs sit at the slot in the back panel, and three flash bulbs of output 28 and three of output 29 hang behind it. They lie on the rear edge, and their places along it are observed: the manual draws this edition's panel, but the scale of that drawing on the board was measured on photographs of a Pro. The row at the slot runs from .20 to .81, the hanging row from .24 to .78. A ruler laid along the panel of a Limited Edition, or two or three photographs of a lit one from clearly different heights, would settle them.

Eight outputs and two switches have places that rest on one drawing alone: the launcher (2), the slingshot coils (13 and 14), the right one of each pair of disc flashers (19 and 20), the diverter (26), the ramp's motor (27) with its limit switches (34 and 35), and the two bulbs in the bottom arch (31).
