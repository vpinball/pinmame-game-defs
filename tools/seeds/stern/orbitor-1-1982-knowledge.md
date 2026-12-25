# Orbitor 1 (Stern, 1982)

Coverage is **partial**. Everything but six positions is settled: the
addresses, wiring, displays and mechanisms come from the factory manual and
runs of the original ROM, and photographs, owners' films and the manual's
drawings give the positions. The open positions are listed below. The spatial
report is `reports/spatial/stern/orbitor-1-1982.md`.

## Identity and variants

Stern model 165, February 1982, 889 units, [IPDB 1725](https://www.ipdb.org/machine.cgi?id=1725).
It was the last pinball machine Stern Electronics produced. Concept by Dixie
Rinehart and Art Myers, design and mechanics by Joe Joos Jr.

PinMAME has five programs. All run on the same MPU-200 hardware with the same
displays and speech ROMs. `orbitor1` is the production program, `orbitofp` adds
free play, `orbitora` changes the rules, `orbitorb` is that change with free
play, and `orbitorc` is that change without the minimum playing time. The runs
use `orbitor1`. IPDB says that early machines had no speech and could be
retrofitted; PinMAME has no program for them.

## The playfield

The ball runs on a clear, moulded plastic sheet. Its surface sinks towards two
hollows, and in each a rotor stands: a wheel with a rubber ring that a motor
keeps turning for the whole game. The surface also falls away behind the
flippers, so a ball can be flipped rearwards and rolls back.

The painted moon surface lies below the clear sheet. A fluorescent tube below
it lights it from the machine's base board and has no driver or relay: it is on
whenever the machine is on. The inserts are printed discs on the moon surface,
with their sockets below.

The machine has no pop bumpers, slingshot kickers or magnets. What the manual
calls bumpers are four plates with a rubber and leaf contacts, without a coil.
IPDB counts two slingshots, but no coil answers these contacts.

## Balls

Two balls lie in a channel below the front edge, on switches 33 (next to the
kicker) and 34. Coil 4 kicks one up into the shooter lane, and the other rolls
down to 33. The plunger is manual. Switch 18 is in the lane, ahead of the ball
that waits at the plunger. The yellow window BALL IN SHOOTER LANE (lamp 29)
flashes from the serve until the ball closes switch 18. The retained table puts
the contact where the ball waits, so there the window goes dark at once.

A ball that falls into the hole at the upper left closes 35 and stays. The ROM
then serves the second ball. When the seven ORBITOR drop targets are down, coil
5 frees the first one and both are in play. IPDB says that a hard hit on the
caught ball also frees it. The ball in play ends when both balls are home. With
a ball in the hole at power-up, the ROM frees it and refuses to start a game
until both balls are home.

A timer on the back box counts the time on one ball. It stops when nothing
scores. A ball that drains before the minimum playing time is used up is served
again, also after the last ball.

## Targets and rules

- Seven drop targets spell ORBITOR from left to right, switches 32 to 26. Each
  has its own trip coil. A ball through either side gate (switch 8) makes the
  ROM drop the leftmost standing target. All seven down: the bonus multiplier
  advances, coil 1 lifts the bank, and the caught ball is freed.
- Seven stand-up targets with the same letters stand behind them, switches 16
  to 10, each with a lamp. O, B, T and the first R, or R, I, O and the last R,
  advance the multiplier. All seven light SPECIAL at the right bank (lamp 5),
  which its middle target collects.
- The left bank (19, 20, 21) and the right bank (22, 23, 24) have a lamp per
  target. A completed bank advances the multiplier and is lifted. The right bank
  also raises the spinner's value; so does the upper left target (4).
- The multiplier runs 1X, 2X, 3X, 4X, 5X and 7X, shown as 5X and 2X together.
- Spinner: 1,000 points a turn, and 3,000, 6,000 or 9,000 with one, two or
  three spinner lamps.
- At 5X the EXTRA BALL insert (lamp 15) lights. A ball that has just come
  through the spinner collects it at the T. At 7X SPECIAL (lamp 54) lights,
  collected the same way at the last R. While one of them is lit, bulbs under
  the moon surface light in turn from the spinner to the rear: 20 and 36 for
  EXTRA BALL; 37, 53, 6 and 22 for SPECIAL.
- Rotors: 1,000 points a hit.

The awards depend on the option switches. With the switches of the default run
lamps 5, 15 and 54 stay dark.

## Outputs

The self test's numbers are the transistors of the driver board, not PinMAME's
numbers; each output carries both. The motor relay is number 18 of the self
test and public 20. The retained table turns the rotors with public 18, which
has no load. PinMAME's 45 to 48 are its own flipper states.

The lamp table has no row for the six bulbs of the light path. They were found
by comparing the ROM's light shows with films of three machines: from the
spinner to the rear they are public 37, 53, 20, 6, 36 and 22.

The lamp table also gives some lamps another name than the machine:

| Lamp | Printed name | On the machine |
| ---: | --- | --- |
| 11 | SHOOT AGAIN (playfield), EXTRA BALL (back box) | EXTRA BALL insert at the front, and the back-box shoot-again legend |
| 15 | EXTRA BALL SPECIAL, connector of the back box | EXTRA BALL insert at the rear |
| 29 | SHOOT AGAIN (BACK BOX) | BALL IN SHOOTER LANE |

Twenty-one lamp outputs drive no bulb. The ROM still changes them: it keeps the
drop targets' states and a counter there, and it uses the rest in light shows.
Each output's note says what is known.

## Open positions

Six placements stay `observed`:

- the shooter-lane contact 18,
- the lane window's bulb, lamp 29,
- the ball channel's contacts 33 and 34 and its kicker, coil 4,
- the fluorescent tube.

They are estimates from photographs of the base board or from the manual's
drawing, without parts of known position around them. A square picture of the
opened machine that shows them with six or more parts of the playfield would
settle them; for the parts at the edge, pictures of two machines are needed.

The tube is a line and not a point: it is 24 inches long and runs front to
rear, just right of the rotor motors.

## How the other positions were found

- No flat picture of the board exists. Seven photographs and film frames were
  fitted to the table's lights. The inserts and the bulbs of the path were
  measured on them, and pictures of different machines agree within 0.021.
  Eleven of these lie outside the parts the pictures were fitted by; for them
  two machines agree.
- The targets, target banks, rotors, flippers, gates and the spinner stand
  where the table has them, confirmed by the manual's drawings alone.
- The lamps of the seven stand-up targets are placed at their targets. The
  sockets are a little behind them.
- The leaf contacts of the four rubbers were read on a photograph from below.

The source table is 32assassin's version 1.0. It exchanges the lights of 2X and
3X and binds lights to 38 and 52, which have no bulb. Its three magnets stand in
for the slope of the surface.

The manual, table, photographs, film frames and raw runs stay in the external
evidence folders and are not redistributed.
