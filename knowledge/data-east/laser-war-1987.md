# Data East Laser War (1987)

Machine definition: `machines/author-ready/data-east/laser-war-1987.json`

## Identity

Laser War was Data East's first pinball machine: May 1987, 2,569 units (IPDB 1415). PinMAME has three programs for it, `lwar_a83` (the root), `lwar_a81` and the European `lwar_e90`, which prints German. They share the hardware block, the display layout and the sound ROMs, and their service tests name the same device at every address.

`INITGAMES11(lwar, GEN_DE, de_dispAlpha1, FLIP4746, SNDBRD_DE1S, 0, 0)` sets generation `0x1000` and relay output 10. The display board has two rows of seven letters, two rows of seven digits and four single digits for credits and ball in play. PinMAME publishes them as eight displays.

## What a recreation drives and reads

- **Flippers:** drive 82 (right) and 84 (left), never 46 and 47. PinMAME copies the buttons into 46 and 47 on every update and makes 45/46 and 47/48 from them.
- **Pop bumpers and slingshots:** fire them from their own switches. Public 17 to 22 always read 0 (see below).
- **Relay 10** moves the eight shared drives from 1-8 to 25-32. PinMAME has already applied it. 30, 31 and 32 have no load but can come on for a moment when output 6, 7 or 8 overlaps the relay: ignore them.
- **General illumination:** output 11 turns it **off** while it is on.
- **Kickback:** output 15 fires it. The program decides, from switch 17 and lamp 47.
- **Trough:** start with 10, 11 and 12 closed.
- **Service:** the Forward/Reverse button (-6) stays up or down. Forward is a closed contact and reads 0; Reverse reads 1. The diagnostics need 1. Step (-7) is 1 while pressed.

## The switched coils

| Public | Coil | Transistor | Fires from switch | Number on the wiring page |
| ---: | --- | --- | ---: | --- |
| 17 | Red pop bumper | Q11 | 43 | L17 |
| 18 | Yellow pop bumper | Q9 | 44 | L18 |
| 19 | Blue pop bumper | Q8 | 45 | L19 |
| 20 | Left slingshot | Q10 | 15 | L20 |
| 21 | Right slingshot | Q12 | 14 | L21 |
| 22 | not fitted | Q13 | | |

Transistor, switch and printed number are this game's. The public number is a convention of this project (docs/PLATFORMS.md). On the CPU board only the trigger contact and the enable line reach a coil's gate, so the wiring gives the coils no public address. This record uses the order of Data East's later REV.B board, whose PIA lines do reach the gates. The wiring page counts the five coils in the same order, L17 to L21. A community chart counts by transistor instead, Q8 to Q13 as 17 to 22. An earlier version of this record used the order of the comments in `s11.c`, which fits no Data East board.

PinMAME would publish the six PIA lines here. All three programs set these lines high at start-up and never let one fall, so nothing ever appears at 17 to 22.

## Playfield

- **Lanes and saucers.** Left lane: red spinner (27), star 26, red eject (25, output 12). Lane right of the ramp: yellow spinner (51), star 34, then below the ramp the yellow eject (33, output 13). Right edge: star 39, then the blue eject (38, output 14).
- **Ramp.** It rises from the middle of the board and turns around the cannon. Switch 29 is on its falling end. A wire ramp takes the ball across the board to the right edge and lets it go behind the right slingshot.
- **Plunger.** A second wire ramp takes the ball up the right edge, through the back panel and out above the W lane.
- **Targets.** Three banks of three fixed targets: red 22-24, yellow 30-32, blue 35-37. Each target has a lamp, and each bank a hot dog insert with a lamp and two flash bulbs.
- **Left outlane.** Switch 17 and the kickback.
- Nothing on the playfield is driven by a motor or a magnet, and there are no drop targets and no diverter.

The cannon is a fixed toy. Lamps 9, 10 and 11 and flash output 5 shine through its cover, and lamp 49 is the tip of the barrel. The round cover carries the barrel and turns with it by hand, so the barrel points a different way on every machine: on those photographed its tip lies up to 0.1 of the board apart.

Lamp 49, in the tip of the cannon's barrel: the round cover carries the barrel and turns with it by hand. It stands differently on 4 machines, up to 0.097 apart by the second reader and 0.091 by the first; the limit is 0.02. The bulb at (0.247, 0.193) is the middle of these machines, and they stand 0.009 (machine 140894), 0.049 (machine 195043), 0.042 (machine 254e2675a91c), 0.003 (machine c3e3ddf88116) from it. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the rear of the two screws in the middle of the cannon's cover, at (0.21, 0.15), which doesn't move when the lamp is turned. Two readers put it up to 0.009 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.008 from the placement with the two readers' own points, which decides, and up to 0.011 with all reads moved the worst way at once. At any height from 170 to 200 VPX units the machines are at most 0.014 apart and 0.011 from the placement, which is taken at 186. The bulb lies 0.059 (machine 140894), 0.092 (machine 195043), 0.047 (machine 254e2675a91c), 0.055 (machine c3e3ddf88116) from the placement. The screw stands close to the middle about which the cover turns: on the machine of advertisement 195043 the barrel points far more to the right than on the others, and its screw is still where theirs are. Lamps 9, 10 and 11 and flash output 5 are placed by the same screw.

The large insert in the middle carries lamp 8, RETURN TO BASE, and the four bulbs of the explosion flash.

## Flash lamps

| Output | Bulbs |
| ---: | --- |
| 1 | four below the large insert |
| 2, 3, 4 | two below the red, yellow and blue hot dog |
| 5 | two below the cannon's cover |
| 6 | the two yellow domes |
| 7 | the two red domes |
| 8 | the blue dome, and the right lens on the back panel |
| 25 | the Ramp Multiplier insert, and the middle lens |
| 26 | the Green Shield insert, and the left lens |
| 27, 28 | the back glass |

## Where the sources differ

- Lamps 1 and 2: the manual has them the wrong way round. 1 is Match, 2 is Ball in Play. The programs say so, and a retained game shows it.
- Output 6, Mars Yellow: the manual's chart prints a coil type. It is two flash lamps.
- Lamp 49: the program calls it CANNON BASE, the chart Ion Cannon (Tip). It is the tip.
- Switch 8: the cabinet page draws a high score reset button, the chart prints Not Used and the program UNUSED.
- Switches 46 and 47: the manual prints the flippers' end-of-stroke contacts. PinMAME delivers the cabinet buttons there.
- CN10 and CN14: the wiring pages number some pins differently. Wires and functions agree.

## Rules that a table author meets

- The program serves a ball with output 9 and takes a drained one with 16 as soon as switch 13 closes.
- It fires all three ejects together at the start of a game and at the end of each ball.
- Adjustment 45 lights the kickback at the start of each ball; the factory setting is on.
- Adjustment 20 lets an eject light one target of its colour (on). 21, 22, 23 and 38 keep the lit W-A-R lanes (on), the special (off), the targets (on) and the arrows (on) from ball to ball.

## The retained table

Its script has no callback for lamps 8 and 49; its `l8` lights belong to the cannon flash. It writes 46 and 47 itself, without effect, since PinMAME overwrites them. It fires the bumpers and slingshots from their switches and the kickback from output 15.

## Placements

All placements are `validated`. Those on the board come from photographs of four bare boards and two undersides; those above the board and on the back panel from photographs of assembled machines through cameras. The spatial report has the measure of each. Some lamps share a place because their bulbs stand below one insert or one cover, and their notes say so.
