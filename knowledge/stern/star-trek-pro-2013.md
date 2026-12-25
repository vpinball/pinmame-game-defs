# Star Trek Pro (Stern, 2013)

Coverage: **partial**. Every address is named. Open are what the Vengeance ship's coil moves, how the orbit gates behave in detail, and several places; the spatial report lists them.

## Which source says what

This record covers every Star Trek driver without `h` in its name. PinMAME declares them as clones of an `h` set, but they run the Pro's own playfield.

The PDF that Stern publishes as the Pro's manual is largely the Premium/Limited Edition's. Its lamp pages (67-71), its coil chart and coil drawing (73, 74), its auxiliary board (117) and its general illumination drawing (150) describe the other edition. They list two asteroid flashers and a laser that the Pro does not have. The switch matrix on page 66 does hold for the Pro.

The names, numbers and wire colours of lamps, coils and switches therefore come from the ROM's own service tests, run on `st_161`. Each step of the lamp test lit only the lamp it named, and each step of the coil test fired the solenoid it named, except the optional coil 24.

## Outputs

| Outputs | What they drive |
| --- | --- |
| 1-7 | trough, auto launch, magnet, drop target up and down, left eject, Vengeance kickback |
| 8, 24 | optional shaker motor, optional coil such as a coin meter |
| 9-11, 13, 14 | bumpers and slingshots |
| 12, 15, 16 | upper-right, left and right flippers |
| 19-21, 23, 25-31 | flashers |
| 51, 52 | left and right orbit control gates |
| 53 | Vengeance ship |
| 17, 18, 22, 32 | nothing: no asteroid flashers, no laser motor, and the bottom spotlights are lamp 6 |
| 54-66 | nothing on the Pro |

Outputs 51-53 are easy to miss, because the coil chart in the PDF ends at 32. Owners of Pro machines describe both gates and the ship's coil. PinMAME publishes them where the Limited Edition's 12-transistor board stands. Which driver board the Pro carries for them is not known.

## Lamps

All 80 addresses are used; 80 is an option.

- Seven tri-color emblems use one address per color: red 25-31, green 33-39, blue 41-47. In order they are left eject, left orbit, right orbit, right ramp, left ramp, center lane and warp ramp. The first six are inserts. The seventh is the sign on the warp ramp, with a red lens of its own, lamp 77.
- The Enterprise arrows under the emblems are 32, 49, 56, 62, 70 and 71.
- The purple arrow is 60. The round insert in front of it is 61, which the ROM calls red target 4. Its target is switch 48, the black hole target.
- Lamp 6 lights both reflector lamps above the slingshots. Lamp 58 is the reflector lamp above the right ramp. Lamp 78 is the LED on the saucer's neck, and 79 lights both nacelles of the Vengeance.
- Lamps 1, 2 and 3 are the start, tournament and fire buttons.
- Lamp 80 is named `ENTERPRISE (OPTIONAL X3)`. No picture of a Pro shows it. The retained table draws a blue spotlight for it at the right orbit; that is the table's own idea.

The retained table names no lamps. A recreation that follows its artwork must still bind the addresses above.

## Switches

The trough holds four balls on switches 18-21, with the jam opto 22 on the ejection path. Switches 1, 2 and 4 are the BEAM ME UP lanes, and 24, 25, 28 and 29 the TREK lanes: rollovers, not targets. Switch 44 is the lane right of the upper-right flipper. Switch 53, the Limited Edition's crash opto, is unused.

Public addresses of the cabinet switches differ from the printed numbers: fire 71 (D-7), left flipper 84 (D-9) with end-of-stroke 83, right flipper 82 (D-11) with 81, upper-right flipper 86 (D-15). The end-of-stroke contacts are normally closed.

## Center lane, magnet and Vengeance

The drop target reports switch 11; output 4 raises it and 5 lowers it. Behind it the magnet, output 3, holds balls that optos 33 and 34 see. The Vengeance stands above on a spring and shakes when it is hit; it does not dive as the Limited Edition's does. Output 7 kicks back the ball under it.

Output 53 is named after the ship. An owner fired the Vengeance through its connector. In the retained game the ROM pulses it only when it searches for a lost ball. What it moves has not been seen.

## Orbit gates

The ROM pulses the left gate, 51, when a ball enters the right orbit, and the right gate, 52, when it enters the left orbit. The opened gate lets the ball run through. With the left gate closed, balls from the right orbit and the plunger drop into the bumpers. The left gate stands behind the Vengeance. On a machine whose gate has failed, the shot no longer returns to the flippers.

## Upper-right flipper

It has its own coil, output 12, and its own button contact, switch 86, the second stage of the right button. The retained table moves it with output 16 and writes switch 90. Use 12 and 86.

## Recreation checklist

- Bind lamps, coils and switches by the ROM's names in `evidence/excerpts/stern.star-trek-pro.2013/rom-service-tests.md`, not by the PDF's lamp and coil pages.
- Build the two orbit gates on 51 and 52, and give the Vengeance its coil on 53.
- Leave out the asteroid flashers, the laser, the diving Vengeance with its latch and crash opto, the rotating kicker and the bottom-drain kickback.
- The retained table's kick angles, forces and times are good starting values. They are that table's tuning, not measurements.
