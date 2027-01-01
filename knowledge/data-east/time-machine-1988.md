# Data East Time Machine (1988)

Machine definition: `machines/author-ready/data-east/time-machine-1988.json`

## Identity

Time Machine is a Data East game of December 1988, 2,896 units, model 500-5504-01 (IPDB 2565). PinMAME has three programs for it: `tmac_a24` (the root, version 2.4), `tmac_a18` and the German `tmac_g18`. They share the hardware block, the display layout and the sound ROMs, and their service tests name the same device at every address.

`INITGAMES11(tmac, GEN_DE, de_dispAlpha2, FLIP1516, SNDBRD_DE1S, 0, 0)` sets generation `0x1000` and relay output 10. The display board has two rows of seven letters and two rows of seven digits.

## What a recreation drives and reads

- **Flippers:** drive 82 (right) and 84 (left), never 15 and 16. PinMAME copies the buttons into 15 and 16 on every update and makes 45/46 and 47/48 from them.
- **Pop bumpers and slingshots:** fire them from their own switches. Public 17 to 22 always read 0 (see below).
- **Relay 10** moves the eight shared drives from 1-8 to 25-32. PinMAME has already applied it. Nothing is connected to 29, 30, 31 and 32, but they can come on for a moment when output 5, 6, 7 or 8 overlaps the relay: ignore them.
- **General illumination:** output 11 turns it **off** while it is on.
- **Kickback:** output 16 fires it. The program decides, from switch 17 and lamp 37.
- **Klacker and chimes:** outputs 1 to 4 are a knocking solenoid and three real chime bars in the cabinet. Sound them from the outputs. With adjustment 47 OFF the speakers play the chimes.
- **Trough:** start with 11, 12 and 13 closed.
- **Service:** the Forward/Reverse button (-6) stays up or down. Forward is a closed contact and reads 0; Reverse reads 1. The diagnostics need 1. Step (-7) is 1 while pressed.

## The switched coils

| Public | Coil | Transistor | Fires from switch | Printed |
| ---: | --- | --- | ---: | --- |
| 17 | Left pop bumper | Q11 | 46 | SP4 |
| 18 | Center pop bumper | Q9 | 47 | SP2 |
| 19 | Right pop bumper | Q8 | 48 | SP1 |
| 20 | Left slingshot | Q10 | 21 | SP3 |
| 21 | Right slingshot | Q12 | 22 | SP5 |
| 22 | not fitted | Q13 | | SP6 |

Transistor, switch and printed number are this game's. The public number is a convention of this project. On this CPU board only the trigger contact and the enable line reach a coil's gate, so the wiring gives the coils no public address. Data East's later REV.B CPU board, as in The Simpsons and Back to the Future, leads six PIA lines to the same six transistors, and PinMAME then publishes Q11, Q9, Q8, Q10, Q12 and Q13 at 17 to 22. This record uses that order.

Here all three programs set the six lines high at start-up and never let one fall, so nothing ever appears at 17 to 22.

## Playfield and ball paths

- **Top lanes:** 25, 26 and 27 from left to right, with lamps 49, 50 and 51. The plunger sends the ball there.
- **Pop bumpers:** left (46, red cap), centre (47, yellow), right (48, blue). Lamps 52, 53 and 54 are below their caps.
- **Left and right ramp:** switches 28 and 30. Both lead to one wire ramp along the left edge, which holds the lock.
- **Lock:** balls come to rest on 36, then 37, then 38, one behind the other. One coil (28) pulls one cam and lets the whole row go.
- **Centre ramp:** switch 29. The ball drops below the board onto a wire ramp, crosses 44 and lies in the cup of the Super Vertical Up Kicker on 45. Output 27 throws it up, and it comes out at the right edge.
- **Targets:** three banks of three fixed targets, each with a triangle (33, 41, 49), a circle (34, 42, 50) and a square (35, 43, 51). Nothing drops.
- **Star rollovers:** 31 and 32.
- **Left outlane:** switch 17 and the kickback.
- There is no diverter, motor or magnet.

## Flash lamps

| Output | Lamps |
| ---: | --- |
| 5, 6, 7 | the ten lamps in a row below the centre ramp, from the rear 7, 6, 5, 7, 6, 5, 7, 6, 5, 7; 5 and 6 have their fourth lamp below the large STARWARP insert |
| 8 | two below the left hot dog insert; the red dome in the rear left corner; the green dome at the left edge |
| 9 | two below the right hot dog insert; the yellow dome in the rear right corner; the blue dome at the right edge |
| 12 | below the inserts 1960 and Extra Ball (lamps 63 and 39), and two behind the back glass |
| 13 | below 1950 and Bonus Hold (64 and 40), and two behind the back glass |
| 14 | below 1970 and 2X All Scores (56 and 32), and two behind the back glass |
| 15 | below 1980 and Targets Light Special (55 and 31), and two behind the back glass |

## The back panel

Six legends stand in a row above the rear edge: 25K (lamp 30), 50K (29), 100K (28), BONUS HOLD (27), EXTRA BALL (26) and ALL SCORES DOUBLE (25). The program lights them in turn. Completing the top lanes gives the one that is lit; for the last three it lights the matching insert on the board, 40, 39 and 32.

## Where the sources differ

- SP1 and SP2: the coil table and the wiring page give SP1 to the right and SP2 to the centre pop bumper. Only the location drawing has them the other way round.
- Lamp 25: the list prints `2X All Scores Cntr Plyfld`, but the lamp is on the back panel. The one on the board is 32.
- Switch 2: PinMAME's shared ports have a ball roll tilt here. The manual says that the game has none.
- Switches 15 and 16: the manual prints the flippers' end-of-stroke and Instant Info contacts. PinMAME delivers the cabinet buttons there.
- The coils of the klacker and the chimes: the wiring page prints 29-900 and 27-1400, the tables of their assemblies 24-9000 and 29-2000.
- CN10 and CN14: the wiring pages number some pins differently. Wires and functions agree.

## Rules that a table author meets

- The program serves a ball with output 26 and takes a drained one with 25 as soon as switch 10 closes.
- Three triangles light 1970 on both ramps (lamps 12 and 61), three circles 1960 (13 and 60), three squares 1950 (14 and 59). The left or right ramp then takes the player back. In the retained game the program kept a ball in the lock after each of these shots and served the next one; the third opened the lock and began multiball, with the klacker and the chimes sounding.
- The centre ramp three times in a row scores the Mini Jackpot (lamps 20, 21 and 22). STARWARP, spelt with the top lanes and the ramps, starts a timed million shot there. In multiball it scores the jackpot.
- The pop bumpers raise an energy value. A return lane and then the opposite ramp collect it (lamps 19 and 58).
- The lit top lane moves with the right flipper.
- The program also fires output 27 when it looks for a ball.

## The retained table

Its script writes 15 and 16 itself, without effect, since PinMAME overwrites them. It fires the bumpers and slingshots from their switches. Its triggers for the lock stand about 0.05 to the right of the switches, where the ball is, and its trigger for switch 44 is not where the wire ramp has the switch. The light with index 65 is a helper of the table; PinMAME has no such lamp.

## Placements

All placements are `validated`. Those on the board come from photographs of bare boards and undersides; those above and below the board and on the back panel from photographs of assembled machines through cameras. The spatial report has the measure of each. Flash lamps and matrix lamps that stand below one insert share its place.
