# Wheel of Fortune (Stern, 2007)

Coverage: **author-ready - every address, name, wire, mechanism, firmware revision and place is settled**

## Identity and sources

This is Stern's S.A.M. machine of October 2007 (IPDB 5254, OPDB `G417d-MJkXV`, model I-0098), designed by Dennis Nordman after the television game show. It has a 128x32 dot-matrix display in the backbox and a second small one in the playfield. The 21 `wof_` drivers are firmware revisions and languages of this one machine. There is no Premium or Limited Edition.

- The complete service manual gives the charts, the wiring, the parts and scaled drawings of the playfield and of the wheel's circuit board.
- The ROM's own tests, run on V5.0, print the name and the wire colours of every switch, coil and lamp and light each of the wheel's LEDs by name.
- Two probes show what the ROM does in a game.
- The retained VPX table, a known-working recreation, gives the runtime bindings and the places.

## Balls, trough and shooter

Four balls rest in the trough. Roller microswitches 18, 19 and 20 report the three to the left, and the dual opto at the up-kicker reports the fourth (21) and a ball stuck on top of it (22). Coil 1 lifts the ball at 21 into the shooter lane, where it holds switch 23. The player plunges it, or coil 2 fires it. The skill shot is the wire gate 50; the ROM then starts a TOSS UP round on the wheel.

The flippers stand far apart with two drain lanes between them, switches 1 and 2. Each side also has an outlane with two switches: 24 and 42 at the left, 29 and 43 at the right.

## The wheel

An upright wheel with 24 printed wedges stands at the rear and turns on the shaft of a stepper motor.

| Address | Part |
| --- | --- |
| Coils 4, 5, 6 and 7 | the four windings of the motor |
| Switch 47 | slotted opto behind the wheel, closed once a turn by a flag on the hub |
| Coil 25 | four bright white LEDs that light the wheel from behind |
| Lamps 81 to 128 | 38 LEDs on the board behind the wheel |

The ROM keeps two windings on at a time and steps them in the order 4, 6, 5, 7 for one direction and 4, 7, 5, 6 for the other. It counts its steps from the closure of 47: its Wheel Motor Test then shows STOPPED AT "500,000". According to the manual the machine lines the wheel up in the same way at power-up and whenever it uses the wheel. So a recreation has two choices:

- Run PinMAME with mechanics mask 1. PinMAME then turns a wheel of its own from the outputs 4 and 6, closes public 47 itself and gives the position, 0 to 359, as its first mechanism. The retained table does this.
- Step a wheel of its own from the four outputs, 400 half steps or so a turn, and close 47 at home. PinMAME's own wheel has 398 steps a turn and closes 47 at 358 and 359.

Clockwise, as the player sees it, the wedges are 500,000; 45,000; 90,000; 10,000 with a question mark; 30,000; 25,000; BANKRUPT; EXTRA BALL; 60,000; 40,000; LOSE A TURN; 35,000; TRIP; 80,000; 45,000; 30,000; BANKRUPT; JACKPOT; 75,000; 60,000; 30,000; 10,000 with a question mark; 80,000; 55,000. Three pointers stand on the rim: red at the left, yellow at the top and blue at the right, one for each contestant.

The board behind the wheel does not turn. The ROM's Single Wheel L.E.D. Test names its LEDs:

| Lamps | LEDs |
| --- | --- |
| 81 to 87, 89 to 95, 98 to 100 and 105 to 111 | the 24 red ones around the rim; border LED 1, at the top, is 98 |
| 97, 101 and 102 | red, yellow and blue at the contestants' pointers |
| 122 to 124, 113, 117 and 118, 114 to 116 | three white ones in a row behind the wedge at the red, the yellow and the blue pointer |
| 125 and 126 | two white ones at the lower edge |

The places of two more, 121 and 127, are not fitted on the board, and the other bits of the six latches have nothing on them.

PinMAME renumbered these LEDs in February 2024 (commit 4440bcc40). The retained table and the scripts of its time use the older numbers and light other LEDs with a newer PinMAME. The definition has the numbers of the pinned revision.

## The mini display

A dot display of 35 by 5 red dots, five blocks of 5 by 7 on a board of its own (520-5274-00), lies in the playfield between the slingshots. PinMAME gives it as the second display, index 1. The ROM's Auxiliary Dot Display Test moves a lit column across it.

## The contestants

Bobble-heads of Lonnie (red), Maria (yellow) and Keith (blue) stand in front of the wheel, each on the plunger of a small coil. Their targets are 36, 37 and 38. A hit makes the contestant jump with coil 12, 13 or 14 and flash with coil 19, 20 or 21. While the wheel turns in STOP THE WHEEL, a hit on a target stops it at once.

## Drop targets

Three targets stand one behind the other: 39, 40 and 41 from front to back. Behind each is a slotted opto that reads closed while the target is down. Coil 8 raises all three together. The ROM fires it as it starts a ball with targets down; it does not fire it when the third target falls. In the probe the middle target lit BIG MONEY and the rear one the Wild Card, whose lane is switch 45.

## Mini ramp lock and multiball

Nine stand-up targets spell MULTIBALL: M and U (8, 7), L, T and I (13, 61, 14), B, A, L and L (9, 10, 11, 12). All nine light the multiball. The ball then goes over the mini ramp in the middle and falls onto switch 33, where a post holds it. The post stands up by itself, and coil 22 pulls it down. In the probe the wheel turned while the ball lay on 33, and after two more left ramps the ROM dropped the post with coil 22 and served the other balls.

Coil 23 is the opposite kind of post: it lies below the playfield and the coil pushes it up, to stop a ball on the left ramp. In the probe the ROM worked it with the centre ramp's beam 53 only.

## Ramps, orbits, bumpers and the rest

- **Left ramp.** Gate 52 at the entrance, gate 6 at the exit. Flash lamp 27.
- **Right ramp.** Beam 51. Flash lamp 29.
- **Center ramp.** Beam 53 on the wire ramp behind a metal scoop. Flash lamp 28, and the wheel turns.
- **Orbits.** Left 58 and then 57, right 60 and then 59.
- **Bumpers.** Coil 9 goes with switch 30 (left), 10 with 31 (right) and 11 with 32 (bottom). The retained table has the switches of the left and the bottom bumper the wrong way round, so each of the two fires the other's coil.
- **Slingshots.** Coil 17 with 26 and coil 18 with 27. Each has two blade switches on its one address.
- **Flippers.** Coils 15 and 16 with buttons 84 and 82 and normally closed end-of-stroke contacts 83 and 81. The coil is a 23-900 on its assembly page and in the flipper circuit and a 22-900 in the coil chart; the part number 090-5020-30-ND is the same.

Coil 24 is an optional coin meter in the cabinet; the retained table plays a knocker for it.

## Lamps

Lamps 3 to 40, 45 to 59 and 63 to 80 are inserts, 1 and 2 the cabinet's buttons, 60 to 62 the bumper caps and 41 to 44 the four bulbs on the sign over the mini ramp.

One relay switches the general illumination, public G.I. 0. The record has 51 lamps: 37 sockets below the playfield, 10 on the back panel and four in reflectors above it. The coin door's lamps hang on the same relay. The four reflectors can be turned, so their places are those of the fixed mounts.

## Address notes

- Public 73 to 80 are no inputs of this board. Held in the ROM's switch test, none of them shows up.
- PinMAME publishes a synthetic game-on state as solenoid 33. It knows the address for it in the V5.0 revisions and `wof_602h` only.
- Public 51 to 66 belong to auxiliary boards that this game does not have. The ticket outputs of its real auxiliary driver are not published.
- Held in the switch test, the flipper buttons 84 and 82 show the name of the end-of-stroke contact, because PinMAME copies the button into that bit.

## Placements

`tools/wheel_of_fortune_register.py` measures the places. Three of the manual's drawings are fitted to the table's picture of the bare, drilled board:

| Page | Controls | Worst residual | Worst leave-one-out |
| --- | ---: | ---: | ---: |
| the manual's drawing of the underside with the terminal strips (PDF page 116) | 64 | 0.0042 | 0.0045 |
| the manual's drawing of the switch locations from above (PDF page 7) | 66 | 0.0046 | 0.0049 |
| the manual's drawing of the underside with the G.I. lamps (PDF page 113) | 66 | 0.0042 | 0.0044 |

Parts above the board were also located with thirteen photographs of five machines. The wheel's board stands upright: its drawing gives the places on the board, and readings of the rim's LEDs on six photographs of three machines give how it stands.

No picture shows the three roller switches of the trough, so their places are the centres of the balls that rest on them, counted in ball widths from the up-kicker. The spatial report lists this and every projection.

## Firmware

The tables with the names and numbers of switches, coils and lamps are the same in all 20 revisions of 2007, from V1.0 to V5.0 in five languages. Only V5.0 was run. `wof_602h` is a home ROM of 2009 that PinMAME calls unofficial but apparently compiled by Stern; its image is not in the library.
