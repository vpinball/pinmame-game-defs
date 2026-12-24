# Gorgar: spatial method and retained table geometry

## Frame

The frame is drumndav/daveboy6's Gorgar v1.0 table (SHA-256 `0aaa39e3661d041bc0592d03fd49cb0dfc84283ba5968eeb51e28b8d1f12ac13`, extraction manifest `6c8ac9ab13d97dee93b859f48dab3bf72cd72c90d3dcbd81b25914d21b7b001f`). Its bounds are 0, 0 to 952, 1974. Its playfield picture `images/playfield.png`, 2036 x 4096 pixels, is drawn edge to edge. It is a scan of a real bare board and shows the drilled holes, slots, windows and edges, without lamps or parts. A black patch covers the corner in front of the shooter lane, so nothing is read there.

## Method

`tools/seeds/williams/gorgar-1979-photo-register.json` holds every read, control and check. Independent readers measured the pictures without seeing table or definition data. Eleven photographs and the booklet's Figure 4 are fitted to the playfield picture through parts visible in both. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

`tools/seeds/williams/gorgar-1979-spatial.json` holds the table objects, their file hashes and their points. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

Figure 4 is not to scale everywhere: its parts lie up to 0.04 from their holes. It names the parts and checks one position, the magnet.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 10, 11, 34, 35 | the rollover's slot | `sw10`, `sw11`, `sw34`, `sw35` check it |
| switches 26, 27, 28 | the slot of lanes A, B and C | `sw24`, `sw27`, `sw28` check it; the script writes 26 for `sw24` |
| switches 13, 16, 17, 24, 25 | the hole behind the rubber in which the leaf switch stands | none in this table |
| switches 14, 31, 32, 33 | the opening in which the round target stands | `sw14`, `sw31`, `sw32`, `sw33` check it |
| switches 18, 19, 20 and 41, 42, 43 | the raised target | `sw18` ... `sw20`, `sw41` ... `sw43` |
| switches 21, 44; solenoids 4, 3 | the middle target of the bank, the middle of the bank | `sw19`, `sw42` |
| switches 22, 40 | the notch behind the bank's slot, in which the leaf switch stands | none |
| switch 15, solenoid 2 | the eject hole | `sw15` checks it |
| switch 23 | the hole in which the magnet switch stands | none; the table's trigger `sw23` lies in front of it |
| solenoid 5 | the milled pocket of the magnet that this relay grounds | `sw23` checks it |
| solenoid 6 | the two large bulb holes beside the magnet switch | none |
| switch 9, solenoid 1 | the outhole opening | none |
| switches 12, 36; solenoids 20, 21 | the slot of the left and right kicker arm | none |
| switches 37, 38, 39; solenoids 18, 17, 19; lamps 39, 38, 40 | the left, top and bottom jet bumper | `LeftJet`, `TopJet`, `BottomJet` check it |
| switch 29 | the base of the tilt switch below the board | none |
| switch 30 | the hanging spinner plate | `sw30` |
| lamps 1-16, 18-37, 41-46, 48 | the window in the board; the bulb stands in a socket below it | none; the table's lights are image overlays |
| lamp 56 | the round bulb hole at the front left, under the apron's round window | none |

## Which hole is which

- The three standups 13, 16, 17 on the left and 24, 25 at the rear left come from Figure 4, which numbers one small circle inside each rubber ring. Beside each of those holes lies an illumination bulb hole. The assembled playfield and the undersides show which one holds the leaf switch.
- The lamp windows carry their value or letter in the artwork: 1 to 10 and 20, A to E, the snake's 5,000 to 50,000, GOR, GAR, 10,000, 15,000, X-TRA BALL, 2x, 3x and SPECIAL. The matrix names give suns and arrows by their target number: 1 on the left, 2 to 4 on the right from rear to front. Star 1 is the left of the two stars, Star 2 the right.
- The archive table's script binds public lamps 1 to 46 and 48 to lights by number. Each light is drawn within 0.007 of the window measured for that lamp. So is each light of the RetroRitchie table that carries the lamp's number.

## Extrapolated positions

The left bank's targets 18 to 20, the spinner 30 and the tilt 29 lie outside the controls of the photographs that show them. Each is accepted because photographs of two different machines agree on it within 0.02, and each photograph predicts controls held out over at least twice the distance.

## Not used

- The RetroRitchie and Darth Vito table v2.0 (SHA-256 `9c36151d78c3fda2bf999628feeb4852d1e949663aff9118fbfa91a50da882ac`, extraction manifest `af2b4035b2ea6a3da051b61b446fba8ee954c6b70a26ba24190d80730d69b9d2`) places standups 13, 22 and 24 as walls and its lamps as hidden light sources without bulbs. No coordinate comes from it. Its script confirms the handlers of 13, 22 and 24 and lamp 56.
- The script's `BallRelease` is a ball creation point in the shooter lane, not the outhole.

## General illumination

The strings run from the 6.3 VAC winding and have no controller address, so the definition holds no device for them. The wiring sheet draws no socket count for the playfield.

The scan of the board has 23 small round holes in which the RetroRitchie table models an illumination bulb. Each modelled bulb stands within 0.0015 of its hole. On the assembled playfield of post 6706293 a small bulb was read in the holes marked with an asterisk; the other holes were not read there.

(0.778, 0.046)*, (0.929, 0.077)*, (0.364, 0.108)*, (0.049, 0.142), (0.449, 0.152), (0.560, 0.152), (0.670, 0.152), (0.780, 0.152), (0.057, 0.194)*, (0.802, 0.208)*, (0.053, 0.236), (0.056, 0.348)*, (0.853, 0.406)*, (0.528, 0.415), (0.047, 0.487)*, (0.046, 0.589)*, (0.856, 0.590)*, (0.170, 0.703)*, (0.731, 0.704)*, (0.200, 0.738)*, (0.701, 0.739)*, (0.123, 0.776), (0.778, 0.777).

## Not applicable

Lamps 50-55 and 57-64 are on the backbox insert board; lamps 17, 47 and 49 are unfitted. Switches 1-8, the flipper buttons and the service inputs are cabinet or service devices; 45-64 are unused. Solenoids 7, 8, 15 and 22 are unused; 9-13 are sound lines; 14 is the knocker, 16 the coin lockout and 23 the game-on relay; 45-48 are PinMAME's fabricated flipper outputs.
