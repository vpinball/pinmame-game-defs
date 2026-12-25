# Orbitor 1 photographs

Pictures are named by their Pinside number. All are retained outside Git with page, user and hash.

## Positions

No flat picture of the board exists. Every photograph is fitted to the table's lights with a homography, and the inserts are measured on it. The reads, controls and checks are in `tools/seeds/stern/orbitor-1-1982-photo-register.json`, and `tools/playfield_register.py` evaluates them. The photographs agree with each other within 0.014 at the inserts and within 0.021 at the bulbs of the path. They miss the table's lights by up to 0.022, which is the error of the lights. The limit is therefore 0.035.

| Page | Picture | What it shows |
| --- | --- | --- |
| `top` | 1468487, Isochronic_Frost | An original playfield from above, without targets and rotors |
| `underside` | 1468495, Isochronic_Frost | The same playfield from below, with its lamp and switch harness |
| `second-top` | 4723704, BladeFury | The playfield of a second machine from above |
| `second-top-lit` | 4723702, BladeFury | The same machine with its lamps lit |
| `film-hibler`, `film-tour`, `film-tnt` | Frames of three films | Three machines with bulbs of the path lit ([films](films.md)) |

## What the photographs show

- The clear playfield is a contoured sheet over a painted moon surface. The inserts are printed discs on the surface with paper tubes and sockets below. The board has 19 of them, and the lamp table names them all.
- Rubber-covered plates carry leaf switches on brackets below (1468495). The front left, front right and rear right plates have two contacts each, joined by jumper wires; the rear left plate has one. No plate has a coil.
- The base board (1468494) carries the three target banks, a strip with six bulbs (also on 3744824), the openings for the rotor motors and the ball channel under the front edge. The reset coil of the seven targets is at the right end of the bank. Each of the seven stand-up targets behind them has its own socket.
- The ball channel lies below the front edge of the playfield. Its switches sit right of the middle, and the kicker is at its right end (1468494, 3744825).
- A yellow window in the right side panel reads `BALL IN SHOOTER LANE` (1468487). Below it the playfield has a bulb of its own on the feature lamps' harness (1468495). The colour of its wire cannot be read.
- One fluorescent tube on the base board lights the moon surface from below. It runs front to rear, just right of the rotor motors (3744822 to 3744825). A tube on 5119703 is marked `F20T12/WW 20 WATTS WARM WHITE USA`. The sockets on 1468494 and 1468495 are those of the feature lamps; none was found for the 6 VAC lamp symbol of the playfield sheet.
- The two bulbs of the long light box on the back-box panel stand behind 100TH GAME SPECIAL (1686848 and [film sfxKhzj3A-Q](films.md)).

## The lamp driver's J2 plug

The plug hangs free on 1685797, 1685802 and 1685805. Its wires have the colours of the lamp table. On 1685797 the distance along the plug from the wire at its end (pin 1) to the orange one (pin 20) is 19 pins. On that scale the others enter at 5.8 (yellow, printed pin 6), 9.8 and 11.2 (two grey ones, printed 10 and 11) and 14.0 (red-white, printed 14). More grey and dark wires stand beyond the orange one, where the table prints 21 to 23.

No wire enters between those places, so pins 2 to 5, 7 to 9, 12, 13 and 15 to 19 are empty. Four driver outputs end only there: Q31 at pin 2, Q43 at pin 7, Q19 at pin 15 and Q5 at pin 16. The second lines of seven more, at pins 3, 4, 5, 8, 9, 12 and 13, end in empty places too. Stern's [standard wiring diagram](wiring.md) has wires for these four pins; this machine does not.

A cable of a red-white and a dark wire leaves the bundle for a two-pin plug of its own, away from the lamp panel. The red-white one feeds the playfield's EXTRA BALL insert, which the lamp table also lists on J2.
