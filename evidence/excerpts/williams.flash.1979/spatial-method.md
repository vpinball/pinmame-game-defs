# Flash: spatial method and retained table geometry

## Frame

The frame is JPSalas's Flash table 1.3.0 (SHA-256 `88e561ba0dbdd42ad3fe12682184c7997f14c8de353efc7788ed750e208e89a8`, extraction manifest `c6bb6dfc2ea42082ba443db01680b00927c0c076cc89e48efa2930bd796d5e84`). Its bounds are 0, 0 to 952, 1974. Its playfield picture `images/pf.jpg`, 1976 x 4096 pixels, is drawn edge to edge. It is a redrawn image of a bare board and shows the drilled holes, slots, windows and the screw holes along the edges. Those edge holes were read on this picture, on the stripped original board and on the reproduction board, and agree within about 0.003.

## Method

`tools/seeds/williams/flash-1979-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Eight photographs are fitted to the playfield picture through parts visible in both. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

`tools/seeds/williams/flash-1979-spatial.json` holds the table objects, their file hashes and their points. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

The factory drawing (Figure 8 of the manual, Figure A of the handbook) names the parts. No coordinate comes from it.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 9, 10, 21, 22, 23 | the round hole of the star rollover | `sw9`, `sw10`, `sw21`, `sw22`, `sw23` check it |
| switches 12 to 15 and 43 to 46 | the rollover's slot | `sw12` ... `sw15`, `sw43` ... `sw46` check it |
| switches 11, 16, 24, 25, 26 | the hole behind the rubber in which the leaf switch stands | walls of the table, not used |
| switch 17 | the middle of the bar that carries the spinner, between its two post screws | `sw17` checks it |
| switches 18, 19, 20; solenoids 18, 17, 19; lamps 40, 41, 42 | the rear left, rear right and front jet bumper | `Bumper1`, `Bumper2`, `Bumper3` check it |
| switch 27, solenoid 5 | the eject hole | `sw27` checks it |
| switches 28, 29, 30 and 32 to 36 | the raised target | `sw28` ... `sw30`, `sw32` ... `sw36` |
| switch 31, solenoid 4 | the middle target of the 3-bank | `sw29` |
| switch 37 | the middle target of the 5-bank | `sw34` |
| solenoid 2 | the middle one of the three rear targets it lifts | `sw33` |
| solenoid 3 | the point between the two front targets it lifts | none |
| switch 38 | the middle of each pair of screw holes behind the 5-bank, two contacts | none |
| switches 39, 40 | the opening of the round target | `sw39`, `sw40` check it |
| switches 41, 42 | the hole at each end of the kicker's slot, two contacts each | none |
| solenoids 20, 21 | the slot of the right and left kicker arm | none |
| switch 47 | the leaf switch below the board | none |
| switch 48, solenoid 1 | the outhole opening | none |
| solenoid 6 | the two sockets below the crescent | none; the table's lights `f1` and `f1c` stand .03 beside them |
| lamps 2 to 10, 12 to 39, 43 to 45 | the window in the board; the bulb stands in a socket below it | none; the table's lights are image overlays |
| lamp 56 | the bulb hole at the front left, under the apron's round window | none |
| illumination sockets 1 to 29 | the bulb hole in the board | none |
| illumination below the stars of switches 9 and 10 | the round hole of the star rollover; the bulb reaches in at its edge | `sw9`, `sw10` check it |

## Extrapolated positions

Seven parts lie outside the controls of the photographs: shoot again (lamp 16), the credit lamp 56, the outhole (switch 48 and solenoid 1), the playfield tilt 47, and the illumination sockets 1, 3 and 5. Each is accepted because photographs of two different boards agree on it, by 0.0102 at the tilt and by 0.007 or less at the others, and each photograph predicts controls held out over a longer distance.

## Which address belongs to which lamp

The table's light for a matrix lamp lies within 0.014 of the measured window for every lamp that its script binds to the address the manual gives it. Its script differs from the manual at four places:

- It lights the left bumper cap from 41, the right one from 42 and the lower one from 40. The manual gives 40, 41 and 42 in this order, and the ROM lights all three together in play.
- It has 44 at the center right and lower right stars and 45 at the spinner's arrow and the upper right star, the reverse of the manual. In all runs the ROM keeps the two in the same state during a game and lets them differ only while the attract mode steps through the lamps.
- It lights the two upper left stars from 43 together with the two arrows. On the boards those two stars hang on the illumination string.
- It leaves out 56.

The record follows the manual in all four.

## Not used

- The table's `sw38a` stands behind the 3-bank. Neither factory drawing shows a contact there, and no board has a hole for one.
- The table's `Drain` is a kicker at the front edge. The outhole is measured on the boards.
- A third playfield from advertisement 44028 shows too few reference points to be fitted.

## Not applicable

Lamps 50 to 55 and 57 to 64 and one illumination string are on the back box insert door, another string on the coin door. Lamps 1, 11 and 46 to 49 are unfitted. Switches 1 to 8, the flipper buttons and the service inputs are cabinet or service devices; 49 to 64 are unused. Solenoids 7, 8, 15 and 22 are unused, 9 to 13 are sound lines, 14 is the knocker, 16 the coin lockout and 23 the game-on relay; 45 to 48 are PinMAME's fabricated flipper outputs.
