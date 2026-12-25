# Silverball Mania (Bally 1980; stable record bally.silverball-mania.1978)

Coverage: **author ready.** Every device on the playfield is placed, each from a picture and at least one other board's photograph. The [spatial audit](../../reports/spatial/bally/silverball-mania-1978.md) lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1157-E, four players, 10,350 units, manufactured in February 1980 ([IPDB 2156](../../evidence/excerpts/bally.silverball-mania.1978/identity.md)). June 29, 1978 is the project date, which this record formerly gave as its year. The stable ID and the file names keep `1978`.

The pinned PinMAME has four sets for this one machine:

- `slbmania` is the production program, with six-digit player displays.
- `slbmanib` is Oliver's seven-digit conversion of 2004. It needs seven-digit player displays. In every run here it moved the same coils and scored the same points.
- `slbmanic` and `slbmanid` are Idleman's rule changes of 2013 for the horseshoe lane, one that spots letters there and one that does not. Only the U1 program ROM differs from the production set. They were not run here; that they fit this machine rests on the pinned driver source, which gives them the same hardware, inputs and displays. The rules below are those of the production program.

## Rules that a recreation needs

The game is about the fifteen letters SILVERBALL MANIA in the middle of the playfield. The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls):

- Ten letters of the word SILVERBALL and the N of MANIA are standup targets: S, I, L, V under the four top bumpers, E, R, B at the left, A, L, L at the right, and N in front of the hoop. The other four letters of MANIA are the rollover lanes: M left out lane, A left return lane, I right return lane, A right out lane. Hitting an unlit letter lights it in the middle, puts out the lamp at the target or lane and scores 1,000. A letter already lit scores 500.
- The first completion lights the 15,000 Wizard Bonus (41), the second exchanges it for the 30,000 Super Wizard Bonus and the Silverball Mania Special arrow (both 57). The third is the special, and the kicker special (58) lights after it. With S6 and S7 both off, a setting the manual does not print, the special gave nothing.
- The drain scores 1,000 for each lit letter, times the multiplier, plus the wizard bonus.
- The **hoop** (two star buttons, both on 2) raises the multiplier to 2X, 3X, 4X and 5X, spots the next letter (two with S24 on), raises the kicker and scores 5,000. The pass after 5X lights the extra ball arrow (44); with S32 on it lights together with 5X. The ball crosses both buttons. The ROM counted one pass when the second button closed up to 0.7 s after the first, and two passes from 1 s on.
- The N target with the arrow lit awards the extra ball. With S6 and S7 off it scored 25,000 instead.
- The **top lanes** score 500 at the sides (3, 5) and 5,000 in the center (4), which also raises the kicker. A lane whose lamp is lit also spots the next letter. The center lamp (9) and the two side lamps (52) are lit in turn. The 50-point contacts, both slingshots, the center thumper bumper and both spinners exchange them; the outer thumper bumpers do not.
- **Spinners** score 100 per turn, or 1,000 with their lamp lit. The first completion of the letters lights the left one (60). From then on the 50-point contacts, both slingshots and the center thumper bumper exchange it with the right one (56). In one of the runs of `slbmanib` a single closure of 34 exchanged the lane lamps and not the spinner lamps; no other closure did that, and the cause is not known.
- Slingshots score 20, thumper bumpers 100, the passive bumpers and rebounds 50.
- **Silverball carryover:** the ten SILVERBALL letters on the back glass stay lit from game to game, and completing them is a special (3 credits with S8 on, else 1). S15 selects which special steps them, S23 turns the feature on. The service switch 35, on the underside at the front edge, steps them by hand. In the run eight presses showed nothing, the ninth lit all ten and the tenth cleared them.

The manual's rule text and tables are in [rules](../../evidence/excerpts/bally.silverball-mania.1978/rules.md) and [options](../../evidence/excerpts/bally.silverball-mania.1978/options.md). S14 has no printed function.

## The disappearing kicker

This is the machine's special mechanism (assembly AS-3007). It stands in the center lane below the flippers, where the ball would drain.

1. At rest the post is down. A ball rolls over it into the outhole and closes 1 on the way: 500 points, no coil.
2. A ball through the top center lane or the hoop makes the ROM pulse 13, the **up kicker** (NO-26-1900). The post rises and stays up by itself. Lamp 25, one insert on each side of the lane, flashes as long as it is up.
3. With the post up, a ball in the lane closes 1. The ROM pulses 14, **kick and down** (AN-26-1200): the post kicks the ball back up between the flippers and then drops. This scores 5,000, and lamp 25 goes out. With the kicker special lit it is the special instead.
4. If the ball drains past the raised post, the ROM pulses 14 first to lower it, then 7 to serve the ball. It also pulses 14 at power-on, at a game start and at a tilt.

No switch reports the post's position. A recreation has to keep the state itself: set it on 13, clear it on 14, and kick only if it was set. The retained table does that (`NewlySet`).

Unusual ball path: ball guides below the return lanes let a ball that leaves through an out lane roll toward the center lane, so a raised kicker can save it too.

The playfield sheet draws a second, unnamed coil to the up kicker's pin (A3J5-13), on the other fuse. The coil list, the plug sheet and the photographed undersides have no such coil, so it is not fitted.

## Ball path and other mechanisms

One ball. It rests in the outhole on 8. Coins and the credit button start the game: the ROM pulses 14, raises the flipper relay 19 and pulses 7, which kicks the ball into the shooter lane. The player launches it with the plunger. It leaves the lane through a one-way gate at the right and follows the arch over the top lanes to a rebound rubber at the left end; a second one-way gate stands at the right end of the arch. It then falls through one of the three lanes between the four passive bumpers. Below are the left, right and center thumper bumpers. The center one sits on top of the hoop.

The four passive top bumpers have a ring switch and no coil. They share 34 with four rebound contacts: two behind the rubbers beside the center thumper bumper, one at the left and one at the right side.

Each slingshot has two leaf contacts, one toward each end of its rubber, and the kicking arm between them. The switch matrix draws one symbol each.

The flippers are wired through the buttons and relay K1 (19). No CPU output drives them. PinMAME raises 45 and 46 together for the right one, 47 and 48 for the left one; bind the flippers to 46 and 48 or to the buttons, 82 and 84.

Two pairs of mini-posts protect the N target and the out-lane entries. The out-lane posts can be moved between three holes (conservative, medium, liberal). Bally's notice F.O. 659 offered five-ball operators a kit, No. 570, that replaces the two mini-posts beside the N target with larger posts.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight, and 12 to 15 have no contact. 41 to 48 have no strobe. −7 to −5 are the service buttons, 82 and 84 the flipper buttons.
- 7 is three contacts: the panel tilt under the playfield at the front left, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- Coils: 6 to 14, 18 and 19 have loads. The [coil sheet](../../evidence/excerpts/bally.silverball-mania.1978/coils.md) has no load for 1 to 5, 15, 17 and 20. At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 14 and raises 18. A slam (16) restarts the program and repeats this.
- Two 1 A slow-blow fuses under the playfield feed the coils: one the outhole, bumpers and slingshots, the other the two kicker coils. The flippers are not behind them.
- Lamps: 60 outputs, 1 to 63 without 16, 32 and 48. The public number is 16 × decoder + output + 1, not the transistor's number.
- 11 feeds two lamps, the 5X insert and SHOOT AGAIN on the back glass. 43 is the separate same-player insert beside the right flipper.
- All three drawings call 41 "30K BONUS". The insert it lights is the 15,000 one: the ROM lights 41 on the first completion.
- 59, the credit indicator, shines through the apron at the left.

## General illumination

The playfield string has 27 bulbs, always lit: ten behind the letter targets of the top and the sides, two at each slingshot, one at each end of the hoop, two behind the rear arch, one in each rear corner, and one in each of the seven bumpers. The drawings print no count; it is taken from photographs ([general illumination](../../evidence/excerpts/bally.silverball-mania.1978/general-illumination.md)). The back box string and the three coin-door lamps are recorded without a playfield place. The count of the back box is not printed and not recorded.

## Defects of the retained table

These concern the table, not the machine:

- It flashes effect lights on 8, 9 and 10, the bumper coils.
- It leaves the back-glass lamps unbound.
- Its splash text names another game.
- `Drain`, `Light59` and `GI_13` stand away from the real outhole, credit lamp and right rear bulb.
- Its spinner objects hang over the lanes; the contacts are worked through holes beside them.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.silverball-mania.1978/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.silverball-mania.1978/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.silverball-mania.1978/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.silverball-mania.1978/cabinet-wiring.md) are transcribed from the manual. The [photo register](../../evidence/excerpts/bally.silverball-mania.1978/photo-register.md) describes the pictures. Sixteen harness runs, eight on each of the two sets, are summarized in `evidence/runtime/by35/silverball-mania-1978-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
