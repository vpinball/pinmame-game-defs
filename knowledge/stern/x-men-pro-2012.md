# X-Men Pro (Stern, 2012)

Coverage: **author ready.**

## Identity and sources

This record covers Stern model I-00D1, IPDB 5822, with the drivers `xmn_100`, `xmn_104`, `xmn_105`, `xmn_130`, `xmn_150`, `xmn_151` and `xmn_151c`. The last one only changes the ROM's colours. The two Limited Editions have their own record, playfield, auxiliary board and drivers.

The Pro has its own service book. Its switch, coil and lamp charts and its three location drawings decide what is fitted. The combined Pro and Limited Edition manual prints the Limited Edition's charts, so its lamp names, low-current outputs and general illumination maps do not describe this game. The table `XMen FS (physmod5).vpt` decides how the ROM's outputs and switches behave in play. The V1.51 ROM's own name tables and its lamp and coil tests agree with the Pro's charts on every fitted lamp and output.

## Controller

The game runs on Stern S.A.M. hardware. The switch matrix is public 1-64. The cabinet switches are 65-72, 81-88 and -7 to 0, and the DIP switches are 1-8. Lamps are 1-80, coils and flashers 1-32, the general illumination is output 0. Output 33 is PinMAME's own game-on state. The display is a 128 by 32 dot matrix in four shades. The Limited Edition's outputs 51-58 do not exist here.

Start with four balls in the trough: switches 18-21 closed, 22 clear, and all other ball switches open.

## Switches

- The ramp gates 11, 13, 48 and 52 are microswitches. The lock has three opto beams, 38, 39 and 40, and a rollover, 53, at its open end.
- The matrix prints a left spinner at 12. No Pro has one: the location drawing has no 12 and the ROM calls the address unused. The one spinner is 47, in front of the right inner loop.
- Switch 36 is the Wolverine figure. The matrix calls it DISK MAGNET SW. 1. Its part is a leaf switch. No page shows whether the six stand-up targets have leaf switches or microswitches.
- The tournament button, switch 15 with lamp 2, is optional. The factory cabinet has a black plug in its hole.
- The lower flippers have end-of-stroke contacts 83 (left) and 81 (right), both closed at rest. The buttons are 84, 82 and, for the upper flipper, 86.

## Lamps

The matrix has 61 lamps. Two are in the cabinet, 1 (Start) and 2 (optional tournament button). Three are LED boards in the pop bumpers, 60-62. Lamp 59, LEFT EJECT TOP, is a bulb over the scoop; the table draws only its reflection. All others stand under inserts, one bulb each. Lamps 50-57 form the ring of characters between the slingshots. Lamps 11 and 38 carry Nightcrawler artwork, but they mark the ramp entrances. Lamps 28 and 29 are LIGHT LOCK in the ROM and CENTER TARGETS in the chart.

The table shows each insert with two layers, `lN` and `lNa`. They are one lamp.

## Flashers

| Output | Flasher | Bulbs |
| ---: | --- | ---: |
| 17 | Two domes on the left side | 2 |
| 18 | Two domes on the right side | 2 |
| 21 | WOLVERINE insert, beside lamp 31 | 1 |
| 22 | Left and right of the entry of Magneto's lock | 2 |
| 25 | Between the pop bumpers | 1 |
| 27 | Spotlight aimed at Magneto, #161 | 1 |
| 28 | Back panel, left half | 3 |
| 29 | Back panel, right half | 3 |
| 31 | Inside the Magneto figure | 1 |

All but the spotlight have #89 bulbs. The table draws fewer: one glow for 22 and two for 29.

Outputs 19, 20, 23 and 30 drive nothing. The chart leaves their functions blank. Row 20 repeats the supply and bulb cells of the flasher rows, but the ROM has no device there, its coil test steps over the address, and the drawing has no 20.

## General illumination

Output 0 lights 38 bulbs at once and is on when the state is 1:

- two under each slingshot plastic, and a spotlight behind each slingshot
- three by the HELLFIRE targets, four by the BROTHERHOOD targets, two by the BEAST insert
- eleven under the plastics at the rear
- four #44 bulbs at the return lanes and outlanes
- six #44 bulbs behind the slot in the back panel
- two in the coin door

An owner's list has a fourth bulb by the HELLFIRE targets. All three location drawings show three sockets there, and a photograph shows a plain hole in the fourth place.

## Mechanisms

**Trough.** Four balls lie in line. The first rests on the up-kicker and is seen by opto 21, the others press microswitches 20, 19 and 18. Output 1 lifts the first ball into the shooter lane. Opto 22 is stacked above 21 and sees a ball that is on its way out or stuck.

**Shooter lane.** Switch 23 sees the waiting ball. The game has a plunger and an auto launcher, output 2.

**Magneto lock.** The lock holds up to four balls in line, over switches 53, 38, 39 and 40, with 53 at the open end and 40 at the far end. Two posts at the open end hold the balls. Output 6 raises the posts and output 7 releases their latch. The diverter, output 26, turns an orbit shot into the far end of the lock. The table raises the posts at once and lets them drop 500 ms after the latch. Keep the four switches true to the balls: the ROM uses them for retries and ball search.

**Magneto magnet.** Output 4 drives the magnet under the ball path in front of the lock. The ROM pulses it to hold a ball or to throw it. The Pro has no spinning disc.

**Wolverine.** A figure that wobbles when hit, with switch 36. The magnet in front of it, output 32, deflects the ball. The table turns off centring, so the magnet does not pin the ball.

**Scoop.** Switch 4 is closed while a ball rests in the scoop on the left. Output 3 ejects it with a coil on a plate under the board in front of the scoop.

**Up-kicker.** Switch 55 is closed while a ball rests in it. Output 5 throws the ball up onto the left ramp.

**Flippers.** Output 15 is the left flipper, 16 the lower right, 12 the upper right. The upper flipper has its own coil and its own button contact, 86, on the second stage of the right button. The table ignores output 12 and turns the upper flipper together with the lower one. Do not copy that.

**Bumpers and slingshots.** Bumpers pair switch and output as 30 and 9 (left), 31 and 10 (right), 32 and 11 (bottom). Slingshots pair 26 and 13 (left), 27 and 14 (right); each has two contacts on one address.

**Targets.** Seven fixed targets: 1 and 2 (HELLFIRE), 7 and 8 (BROTHERHOOD), 41 and 42 (beside the lock) and the Wolverine figure, 36. None of them drops.

**Shaker.** Output 8 drives an optional shaker motor. Output 24 is an optional coin meter.

## What the Pro does not have

The Limited Editions add a moving Iceman ramp, two pop-up Nightcrawler figures, a spinning disc under Magneto, general illumination in three colours and an auxiliary board. None of these is on a Pro. The same output number often has another load there: 27 is the Iceman motor, and 32 a flasher in the Magneto figure.

## Wiring

The Pro uses I/O Power Driver board 520-5249-00, the Limited Editions 520-5317-00. The coil chart repeats the connector of outputs 1-8 for outputs 9-16; the schematic of the Pro's board puts them on J9. The chart and the ROM's coil test name different wire colours for outputs 12, 14, 15, 16 and 32. The record follows the chart and keeps both readings in the notes.

## Placement

Coordinates run from 0 at the left to 1 at the right and from 0 at the rear to 1 at the apron. The board of the table is the frame. Its inserts, slots, posts, pivots and corners fit the service book's three location drawings to within .021. These are one drawing printed three times, so they do not confirm each other. The table's picture of a bare Pro board, the table's objects and photographs do: they put nearly every part within .025 of the drawing. SHOOT AGAIN (lamp 3) follows the board, (.423, .849): the drawings put it .02 farther to the front.

Four coils rest on one drawing alone: the auto launcher (output 2), the slingshot coils (13 and 14) and the diverter (26).

Four parts stand high above the board: the spotlight, the bulb over the scoop, and the Wolverine and Magneto figures. They are triangulated from photographs and recorded as seen from above. Three trough balls are projected along the trough from its exit.

The twelve bulbs of the back panel are why this record is still partial. They lie on the rear edge, and their places along it are observed. The drawing of the Limited Edition's panel shows them, and two photographed screws of the printed sheet put that drawing on the board. The row of six at the slot runs from .20 to .81, the hanging row from .24 to .78. Photographs of a lit Pro agree with the first, third and fourth bulb of the slot within .02 along the panel, but they do not settle the depth of any. No photograph shows the hanging ones. Two or three photographs of one lit Pro from clearly different heights, with the whole panel and the inserts in view, would settle the slot row; the hanging row needs the same from behind.

`reports/spatial/stern/x-men-pro-2012.json` lists every position with its checks.
