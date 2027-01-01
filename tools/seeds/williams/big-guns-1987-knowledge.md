# Big Guns (Williams, 1987)

Recreation notes for `williams.big-guns.1987`, IPDB 250, Williams model 557, a System 11A game of September 1987; later machines carry a System 11B board. Sources: the
factory manual, an owner's scans of its schematics, the Revision A software notice, runs of four game ROMs, the retained table and its script, the
instruction card, the sales flyer and photographs. `tools/curate_big_guns.py` generates the definition from `tools/big_guns_data.py`, and
`reports/spatial/williams/big-guns-1987.md` lists every measurement. Every address and position is in the definition; this note explains how the parts work together.

Coverage: **partial - only the positions of a few hidden bulbs and raised parts are open. Every controller address is named, and the mechanisms and the five ROM revisions are described.**

## What is open

- The two flash bulbs of output 25 stand behind the back panel, and no picture shows its rear. The output has no placement.
- The strings of outputs 9 and 10 go on above the board, under the rear plastics, and four more bulbs are behind the back panel. The record places the ten sockets in the board and states no total.
- The flash bulbs at the two cannons (29 and 30), the second bulb of lamp 6, the trough switches 12 and 13, the drop target 20 and the Tower switch 59 have a position that no measurement confirms.

Pictures of the back panel's rear, of the right rear corner without plastics and of the undersides of the two cannons would settle these points. The galleries of 185 pictures
were searched for them.

## ROMs

The root driver is `bguns_l8`, which the retained script runs. `bguns_l7` and the prototype `bguns_p1` name every address like L-8, and the shots of a scripted game fire the same coils
in the same order. `bguns_la` is Revision A of June 1988. It does not reset the drop targets at the start of a game and leaves the Force Field post up longer; its adjustments 34, 47 and 52 set the post's time and when the kickback and
the gate are lit. Its Coil Test prints the number of bulbs in front of each flasher. `bguns_lac` is a competition modification of Revision A from 2019; no archive of it was available for a run.

## Layout

- **Front.** Two lower flippers with a pop-up post between them, two slingshots, an outlane and a return lane on each side.
- **Sides.** An upper flipper at each side, aimed at the rear. Below each are three Guards targets, with two more at each edge. At the edges behind the upper flippers are an eject hole and a cannon on each side.
- **Rear.** A bank of three drop targets left and right, each in front of a loop with a Troll target and an Advance X lane. The Force Field target and the ball popper hole lie between the loops.
- **Above the board.** Wire ramps from the cannons to the flippers, one from the popper to the left cannon, and the raised Tower rail of the plunger shot.
- **Backbox.** The King's Chamber, a small playfield with its own ball behind the backglass, two alphanumeric and two numeric displays of seven characters.

## Balls and trough

The game holds three balls. The outhole kicker (1) throws a drained ball into the trough, where the balls lie on 11 (right, next to be served), 12 and 13 (left). The
feeder (2) puts the ball on 11 into the shooter lane (54). A recreation must start with 11, 12 and 13 closed: with fewer balls in sight at power-up the ROM fires the outhole, the cannons, both eject holes
and the popper in turn to look for them.

## Cannons, eject holes and Multi-Ball

1. A ball in the left (35) or right (36) eject hole is thrown into the cup of the cannon beside it by 4 or 5, about 1 s later.
2. The cannon (37 or 38) keeps the ball, and the ROM serves the next one about 1.4 s after it has arrived.
3. With a ball in each cannon, a ball in the popper hole (57) completes the three. The ROM raises the post, shows a light sequence and fires the King's Chamber, the left cannon (6), the right
   cannon (7) and the popper (3).
4. The popper's wire ramp leads into the left cannon, which fires that ball 1.3 s later.

Each cannon is an arm with a cup at its free end. The coil strikes the arm, and the ball flies through the air into a wire ramp that leads down to the flippers. A recreation
has to throw the ball in an arc, and not along a rail.

During Multi-Ball a ball in the lit cannon makes the player **invincible** for 12 seconds (adjustment 31, bullseye lamp, output 15). The flashing lower Guards then score the Queen's
Rescue, 200,000 to 3,000,000. The post stays up, the kickback lit and the gate open for that time.

## Force Field post

The post between the lower flippers is flush with the board at rest, and switch 15 is then closed.

- Each pulse of 14 moves a flat cam one step: up, then down. **The pulse alone does not tell which way.** A recreation toggles the post on every pulse and sets 15 to match.
- A return lane (23 or 24) lights the target 58 for about 7 seconds (lamp 62). A hit raises the post; about 7.4 s later the ROM lowers it. Lamp 6 blinks while it is up.
- When 15 does not answer, the ROM repeats the pulse a few times and then gives up. A recreation that starts with 15 open loses the feature.

## Right outlane gate

The gate turns on a shaft between the right outlane and the right return lane.

- **Output 19 off is the lit state (lamp 16):** the gate stands across the outlane and leads the ball back to the right flipper. This is its rest position.
- **Output 19 on closes the feature:** the gate stands upright and the ball drains.
- The ROM turns 19 on about 1.6 s after a ball has passed the outlane switch (61), once lamp 16 has blinked out. It turns it off again when a Troll is hit behind its fallen drop targets; the
  display then says GATE OPEN.

## Left outlane kickback

While lamp 15 is lit, the ROM fires the plunger (18) 0.02 s after the outlane switch (60) closes. The ball goes back up the outlane, and the lamp blinks out. All ten Guards light it again.

## Drop targets, Trolls and Advance X

- Each bank of three (17 to 19, 20 to 22) stands in front of a loop. With the bank down, the lamp of the Troll behind it (lamp 63 or 64, switch 39 or 40) stays lit until the Troll is hit,
  and that of the Advance X lane (lamp and switch 55 or 56) blinks for about 15 seconds (adjustment 37).
- A hit on either makes the ROM raise the bank (20 left, 13 right) 0.1 to 0.5 s later and once more about 1.3 s after that. The third target alone does not raise it, and neither does
  time: in a run the bank stayed down for 15.7 s of play. The ball search raises a fallen bank.
- Advance X raises the bonus multiplier by one step, 2X at the front to 9X at the rear (lamps 41 to 48). The blinking figure, 5X at the factory setting, awards the Special or Extra Ball.
- Three Trolls light Extra Ball at the return lanes (adjustment 43).

The retained table binds the multiplier lamps in the reverse order: its light L41 stands at the figure 9X.

## Guards

Ten standup targets (25 to 34), each with its own lamp. All ten light the kickback and advance the Guards value through 50K, 100K, 150K, 200K and Special (lamps 10 to 14).

## King's Chamber

The popper shot outside of Multi-Ball fires the small ball of the backbox (17) about 2.2 s after the ball has reached 57, then pops the ball on the playfield 1.5 s later. Each of the five lanes (41 to 45) lights its
lamp (1 to 5). All five light the Extra Ball lamp on the backglass (9). The flipper buttons move the lit lanes. After the last ball one more shot at the flashing lane gives an Extra Ball (adjustment 32).
When no lane answers, the ROM fires the kicker again. The retained table builds the chamber into its playfield.

## Tower

The plunged ball climbs a raised ramp that ends in several lanes. The middle one (59) scores the Tower bonus, 100,000 points at first and more each time.

## Displays

Displays 0 and 1 are the upper, alphanumeric ones, 2 and 3 the lower, numeric ones, with seven characters each. The ROM writes one message across 0 and 1.

## Illumination and flashers

- Output 9 turns the left half of the playfield's general illumination **off** while it is on, output 10 the right half and output 11 the backbox. PinMAME types them as reversed bulb
  outputs, so the modulated level is already the brightness. The retained script lets its lights blink while the relay is off.
- Outputs 26, 27 and 29 to 32 each flash one bulb on the playfield and one on the backglass: the two flame inserts at the barrels of the printed guns with the Queen and the Man, the cannons, and the Trolls' heads with the words
  BIG and GUNS. Output 25 has both bulbs behind the back panel; 16 and 28 have both in the backbox.
- The Solenoid Table prints two playfield bulbs for each of these outputs and puts the Invincible lamp in the backbox. The Revision A notice and the photographs correct it.

## Flippers and slingshots

The cabinet buttons fire the four flippers through the flipper circuit, not the ROM: each button moves the lower and the upper flipper of its side. A consumer writes the buttons at public 82 (right) and 84 (left);
PinMAME copies them to the lane-change switches 53 and 52 and publishes its own flipper outputs 45 to 48 while the game-on enable (23) is set. The left slingshot is switch 63 and the right one 64.
