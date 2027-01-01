# Space Invaders (Bally 1980)

Coverage: **author ready.** Every device on the playfield but the panel tilt is placed, each from a picture and at least one other board's photograph. Ten places lie outside the controls of their photographs; their figures are in the device notes and in the [spatial audit](../../reports/spatial/bally/space-invaders-1980.md), which also lists the retained artifacts, fits and projections. The panel tilt, which no ball touches, is described in words.

## Identity and variants

Bally model 1178-E for four players, a widebody, 11,400 units, manufactured in April 1980 ([IPDB 2252](../../evidence/excerpts/bally.space-invaders.1980/identity.md)). The 1979 in the name of the retained table is the year of Bally's project date.

The pinned PinMAME has two sets for this one machine:

- `spaceinv` is the production program, with six-digit player displays.
- `spaceinb` is Oliver's seven-digit conversion of 2004. It needs seven-digit player displays. Run through the same eleven scenarios, it answered every switch, coil, lamp and score like the production program, with one difference: the production program fires the knocker when a score passes 1,000,000, where its six digits start again at 0, and at the end of a game for the high score to date. The conversion counts on and fired none. The retained table runs this set.

## Rules that a recreation needs

The ROM runs gave these values, with PinMAME's default option switches (only S20 and S21 on, so 3 balls):

- **Red invaders:** five targets, four at the rear (21, 20, 19, 18 from the left) and one in the middle of the hoop (17), 1,000 points each. The lamps of those still to hit blink together, faster with every completion. All five light the 20,000 bonus (5), then the 40,000 (21), then the 60,000 with the special (37 and 53). The drain adds the lit amount to the bonus. It is kept for the next ball.
- **Blue invaders:** the three top lanes (24, 23, 22) and the two small flipper feed lanes (28, 27), 500 points each. A ball puts the lane's lamp out. All three top lanes light the round CLONE CHAMBER VALUE insert (58); the top center lane then scores the clone chamber's value. All five light an extra ball lane and the arrow of target 5 (42) and come on again. With the arrow lit, target 5 scores 5,000 and three bonus steps.
- **Clone chamber:** the target at the rear end of the left lane (15) scores 10,000, 20,000, 30,000, 40,000 and then 50,000 each time, and steps the bonus by three. Each player has an own value, which the next ball keeps.
- **Hoop:** every passage over the buttons (32) scores 5,000. The first four raise the bonus multiplier to 2X, 3X, 4X and 5X, then 25,000 and the special come by turns. Lamps 20, 36 and 52 each light two inserts: the next multiplier in the hoop's row and the one reached in the column. The next ball starts again with 2X as the hoop's value. With 5 balls per game the manual starts one passage later.
- **Drop targets:** 500 points each. The third one adds 10,000, 15,000, 20,000, 25,000 and then the special (14, 30, 46, 62, 15), and the ROM raises the bank.
- **Mystery ship:** the single drop target (34) scores 500. With it down, the rollover behind it (31) pays the whole bonus and the ROM raises the target again; with the target up, 31 pays nothing. At random one of two arrows comes on for some seconds: 26 while the target is up, 24 while it is down. A hit on the target with 26 lit, or a ball over 31 with 24 lit, is worth 50,000 more.
- **Bonus:** starts at 1,000. The drop targets, the single drop target, target 5, the hoop and the feed lanes step it once, the clone chamber target three times. It ends at 39,000. The 20,000 lamp (35) is lit again for the next ball once it was reached. The drain pays the bonus times the multiplier.
- **Lanes:** outlanes 5,000, extra ball lanes 500. The extra ball lane is lit on one side, which changes with every ball.
- **Kept for the next ball:** the clone chamber's value, the red invaders' bonus, the blue invaders already out, 58 and 42, the drop targets' value and the 20,000 lamp. The hoop, the spinner's 1,000 and, with S23 off, the red invaders' lamps start afresh.
- Thumper bumpers score 100, the spinner 100 a turn, or 1,000 as its insert prints once the top center lane has lit it (60), slingshots and the contacts on address 5 50.

With S6 and S7 both off the lit extra ball lane scored 25,000 more and the specials gave nothing; the manual does not list that setting. The manual's rule text is in [rules](../../evidence/excerpts/bally.space-invaders.1980/rules.md), its tables for the 32 option switches in [options](../../evidence/excerpts/bally.space-invaders.1980/options.md).

## Ball path and mechanisms

One ball in play, and a second one that stays in the clone chamber lane. The first rests in the outhole on 8. Coins and the credit button start the game: the ROM pulses 8 and 9, raises the flipper relay 19 and pulses 7, which kicks the ball into the shooter lane. The player launches it with the plunger. It passes a one-way gate on the arch at the right rear, follows the arch to a second one at the left, and comes down through the top lanes.

- **Clone chamber:** a long lane at the left side, open at its front end above the drop targets. A ball in play strikes the captive ball, which hits the white target (15) at the rear end and rolls back. No coil takes part.
- **Drop targets:** three in a slanted row at the left edge; 3 is the rear one, 1 the front one. Each contact stays closed while its target is down. Coil 8 raises all three.
- **Single drop target:** closes the way to the collect bonus lane at the right edge. Its contact (34) stays closed while it is down. Coil 9 raises it.
- **Hoop:** a horseshoe lane in front of the bottom thumper bumper. The ball rolls over both star buttons, which share an address. The ROM counts each closure, so make one closure of a passage.
- **Passive bumpers:** four without coils in a row at the rear, on address 5 together with five leaf contacts behind rubbers.
- **Thumper bumpers:** three: left 40, right 39, bottom 38. Their caps are always lit.
- **Slingshots:** two, each with a leaf contact toward either end of its rubber and the kicking arm between them. The rear post of each can be set in three positions.
- **Flippers:** four. The two in front are the large ones. The two behind them are shorter, because longer ones got in the way of shots from the lower flippers. Wired through the buttons and relay K1 (19); the upper one of a side gets its current when the lower one is up. No CPU output drives them. PinMAME raises 45 and 46 together for the right button, 47 and 48 for the left one; bind both flippers of a side to 46 or 48, or to the buttons, 82 and 84. The contacts 33 and 35 close while an upper flipper is up; the ROM did nothing with them in play.

## Address inventory

- Switches: 1 to 40 are the matrix, in five strobes of eight; 12 to 14 have no contact. 41 to 48 have no strobe. −7 to −5 are the service buttons, 82 and 84 the flipper buttons.
- 5 is nine contacts: the four passive bumpers, the left and the right wall, both sides of the hoop and the rebound behind the drop targets. 7 is three: the panel tilt under the playfield at the right front, and the plumb bob and the ball tilt in the cabinet. 16 is two slam contacts.
- Coils: 6 to 9, 11 to 15, 18 and 19 have loads ([coil sheets](../../evidence/excerpts/bally.space-invaders.1980/coils.md)). One sheet draws a coil without a name on output 10; two other sheets print its pin unused, the coil list has none for it, and the ROM never fires it. At power-on the ROM raises 17 to 20 together once while it sets up the port, then pulses 8 and 9 and raises 18. A slam (16) restarts the program.
- One 1 A slow-blow fuse under the playfield feeds all playfield coils except the flippers.
- Lamps: 1 to 63 without 16, 32 and 48 are the lamp driver A5; only output 31 has no lamp. The public number is 16 × decoder + output + 1, not the transistor's number.
- 24 and 26 are the two arrows at the single drop target, 28 and 44 the right and left special of the hoop. 43 is the insert on the playfield, 11 the text on the back glass. 59, the credit indicator, shines through the apron at the left.

## Back glass

A second lamp driver, A9, works 23 pairs of bulbs behind the glass, public lamps 65 to 118 ([auxiliary lamps](../../evidence/excerpts/bally.space-invaders.1980/auxiliary-lamps.md)). Sixteen outputs light the 32 bulbs of a frame around the glass, eight on each side, which a specially mirrored glass turns into a tunnel. The ROM runs the light around in groups of four outputs: 97 to 100, 81 to 84, 65 to 68, 113 to 116. Seven outputs light the creature in the middle (69, 70, 86, 101, 102, 117, 118); the ROM switches them together, in step with the blinking red invaders. The other addresses up to 127 have no lamp. PinMAME reports 72, 88, 104 and 120 as lit nearly all the time; they are decoder outputs without a driver.

## General illumination

The playfield string has 34 bulbs, always lit: 27 sockets in the panel and one bulb in each of the seven bumpers. The drawings print no count; it is taken from photographs of bare and wired boards ([general illumination](../../evidence/excerpts/bally.space-invaders.1980/general-illumination.md)). The back box string and the three coin-door lamps are recorded without a playfield place. The count of the back box is not printed and not recorded.

## Defects of the retained table

These concern the table, not the machine:

- It exchanges lamps 24 and 26, the two arrows at the single drop target, and lamps 28 and 44, the two specials of the hoop.
- It puts the hoop's row and the multiplier column together wrongly: 4 lights both 2X inserts, 20 both 3X and 36 both 4X. On the machine 4 is 2X in the row alone, 20 is 3X in the row with 2X in the column, 36 is 4X with 3X, 52 is 5X with 4X, and 51 is 5X in the column.
- It never opens rollover 24 again after the first ball: the handler that should do so is named for 25, and the real handler of 25 further down replaces it.
- Two of its lighting bulbs stand on the slingshots' contact holes, and `Light75` stands beside the real hole.

## Evidence

The [lamp driver](../../evidence/excerpts/bally.space-invaders.1980/lamp-driver.md), [switch matrix](../../evidence/excerpts/bally.space-invaders.1980/switch-matrix.md), [identification tables](../../evidence/excerpts/bally.space-invaders.1980/identification.md) and [cabinet wiring](../../evidence/excerpts/bally.space-invaders.1980/cabinet-wiring.md) are transcribed from the manual. The [photo register](../../evidence/excerpts/bally.space-invaders.1980/photo-register.md) describes the pictures. Twenty-two harness runs are summarized in `evidence/runtime/by35/space-invaders-1980-harness.json`. They began from empty memory with a host closing the switches; no ball was simulated.
