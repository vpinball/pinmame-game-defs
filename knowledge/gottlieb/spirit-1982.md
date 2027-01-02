# Spirit (Gottlieb, 1982)

Coverage: **partial**. The three PinMAME drivers, every System 80A address, the nine segment callbacks of its six displays, the ROM's behaviour and the playfield positions of one table are recorded. Of the factory manual only the lightbox schematic is public. It, a switch chart, the System 80A option table and the ROM settle every input. Ten outputs still have no known load, and no source confirms the positions.

The transcribed sources are in [evidence/excerpts/gottlieb.spirit.1982/](../../evidence/excerpts/gottlieb.spirit.1982/). [runtime-observations.txt](../../evidence/excerpts/gottlieb.spirit.1982/runtime-observations.txt) lists every step of the 30 ROM runs behind the statements below.

## Identity and firmware

IPDB 2292 and OPDB `Grl9W-MLvOj`: Spirit, D. Gottlieb & Company, November 1982, model 673, System 80A, 1,230 units. It is a widebody with a second, raised playfield at the upper right, designed by John Trudeau with art by Terry Doerzaph.

| Driver | Game PROM | What differs |
| --- | --- | --- |
| `spirit` | 673-2 | Production version. All ROM runs use it. |
| `spirit0` | 673 | First version, described as used on sample machines. The Stargate can reopen during multiball; a ball in the top center hole then restarts multiball and pays 20,000 again. |
| `spirit3` | 673-3 | A 2023 replacement by Flipprojets. Unlit spot targets no longer add bonus, and the BA and LL targets light their left lamp first. |

The differences come from the Flipprojets article; only `spirit` was run. All three share one hardware declaration, sound ROMs and display layout in PinMAME.

## Controller contract

Use the [System 80 profile](../../controllers/pinmame/gts80.json) at PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`. System 80A uses the same core generation in PinMAME.

- Matrix switches are `00`-`77`, all normally open; public 1 is closed. The slam contact `-1` is normally closed and PinMAME publishes 1 when it opens, so hold it at 0. The [switch chart](../../evidence/excerpts/gottlieb.spirit.1982/switch-chart.md) names all 64 positions; 23 are not used.
- Before a game starts, close `44`: the ROM serves nothing until all three balls are in the trough.
- The CPU drives no flipper. `112` (right) and `114` (left) only produce PinMAME's synthetic solenoids 45-48 while solenoid 10 is on. The ROM reads the lane change on switch `64`, so a table must close that switch itself. The contact sits on the right flipper.
- Four playfield loads sit on lamp drivers, not solenoids: `12` ball release, `13` Stargate ramp, `14` upper left captive hole and `15` right captive hole. Lamp driver `2` behaves like the usual coin lockout.
- Lamps `10` (High Game to Date) and `11` (Game Over) are in the lightbox, and lamp `3` lights a second Shoot Again bulb there. The Tilt, Match and Ball in Play lights hang on contacts of relays T and Q (lamp drivers 1 and 0), without addresses of their own.
- Lamp `9` is a sound-command bit. Lamps `48`-`51` are the inverse of `44`-`47`; Spirit uses 49 and 50 as real inserts.
- At power-up solenoids 4, 8, 9 and 11 blip once. This is a reset effect, not a game event.

The service menu advances with switch `07`; `47` jumps from bookkeeping to Step 16. Step 16 lights lamps 0-11 and 16-51. Step 17 pulses solenoids 1-9, then lamp drivers 12-15, and numbers them 1-13. Step 18 shows the number of a closed switch, except that `07` and `57` leave the step and `47` blanks the display.

## Rules the table needs

Scores are for single-ball play with production PROM 673-2 and PinMAME's default DIP settings.

- **Top left lanes** (`00`, `10`, `20`): 5,000 each. Completing them advances the bonus multiplier from 2X to 6X. The centre lane starts the pop bumper light; the bumper then pays 10,000 instead of 1,000.
- **Spot targets 1-2-3-4** (`03`, `13`, `23`, `33`): 5,000 and 1,000 bonus when lit. The manual text quoted by Flipprojets gives 1,000 and no bonus when unlit, but that article reports that 673-2 adds the bonus anyway. Completing them lights the green X at the roundabout.
- **Roundabout** (`62`): 2,000 unlit. With the green X lit it pays 10,000 and opens the Stargate.
- **Ball-save targets** (`60`, `61`): 2,000 unlit, 4,000 lit. The lit one opens the Stargate.
- **Slingshots** (`43`): 10 points. Each hit swaps the lamps between the two outlanes and between the two ball-save targets, and moves the capture light to the next empty hole. With two holes full it stays on the third.
- **Outlanes** (`40`, `41`): the lit one lights the blue X. The blue X lane (`63`) then pays 50,000 and advances the multiplier.
- **Drop banks**: a completed bank lights the next letter of S-P-I-R-I-T. The full word lights Special at both banks. The next completed bank awards it, raises both banks and clears the word. The rule card gives one Special for each ball on the playfield.
- **BA and LL targets** (`32`, `06`): three hits each. Finishing both gives the extra-ball award.
- **Multiball**: playfield scores count double with two balls and triple with three (rule card). Neither the green X nor a lit ball-save target opens the Stargate during multiball; both still pay.
- **Return lanes** (`50`, `51`): 1,000 unlit, 20,000 lit.

With the novelty switch (28) on, which is PinMAME's default, Special and the extra ball each pay 100,000 and three knocks. The table's DIP form says 50,000. Turn it off for replays and extra balls.

## Option switches

Switches 1-5, 9-13 and 17-21 set the prices of the left, right and center coin chute. Switch 30 adds nine credits to the price of the center chute. Switches 6-8 are spares, and 31 and 32 do nothing in this game. On the sound board only SB1-3 and SB1-4 (35 and 36, attract sound interval) and SB1-5 (37, background sound) have an effect: Spirit's sound ROM holds no speech. The [option switch excerpt](../../evidence/excerpts/gottlieb.spirit.1982/option-switches-and-rom.md) has the table and the ROM addresses.

## Mechanisms

**Trough.** A drained ball closes `34`; solenoid 9 lifts it into the trough. `44` closes when the third ball arrives. The ROM then resets both drop banks and lamp driver 12 serves a ball. If a game starts while balls sit in the captive holes, the ROM ejects those holes until `44` closes.

**Captive holes** (`30`, `02`, `31`). A lit hole keeps the ball and the ROM serves another. The third capture starts three-ball multiball and releases `30` first (solenoid 2), then `31` (lamp driver 15), then `02` (lamp driver 14), about four seconds apart. Solenoid 6 pulses about a second later even when the top center hole is empty. An unlit hole pays 5,000 and ejects at once; it pays and ejects again for as long as its switch stays closed, so open the switch as soon as the ball leaves.

**Stargate.** A ramp with two positions in front of the top center hole. Lamp driver 13 stays on while it is open. In single-ball play a ball in the hole (`12`) pays 20,000 and shuts it. If another ball is held, that ball is released first and solenoid 6 follows, which starts multiball. If none is held, the hole keeps its ball, another is served, and solenoid 6 fires once that one drains. The third capture also shuts an open Stargate. During multiball the ramp stays shut, and the hole ejects at once and pays nothing. Shut means down: the ramp then carries the ball up to the upper playfield.

**Drop banks.** The main bank (`01`, `11`, `21`) resets on solenoid 1 and the upper bank (`05`, `15`, `25`) on solenoid 5. Targets keep their switches closed while down.

**Flippers.** There are six: two main, one at the left middle, one on the upper playfield, and a small one in each outlane that saves draining balls. Each cabinet side has two buttons. The main button works the main flipper and, in the table, the other large flipper of its side; the second button works the small outlane flipper, as a review of December 1982 describes. The second buttons have no public address, so a table reads them itself: set the retained table's `Flip_Link` to 0 for the real arrangement.

**Backbox.** A motor turns a black disc behind a round opening, with many small bulbs around it and a separate lamp board behind. Motor and bulbs run by themselves whenever the machine is on: the motor hangs on 28 V AC, and the auxiliary lamp driver gets only its supply. No output takes part. The schematic calls the motor optional.

**Pop bumper and slingshots.** The game has one bumper (`42`) and six slingshots: five on `43` and the one opposite the upper flipper on `26`. Their own contacts fire the coils; the ROM only scores. A table must fire them itself, and only while relay Q is on and relay T is off.

## Displays

Four seven-digit score displays and one credit and ball display are in the backbox. A six-digit blue display in the middle of the main playfield counts the bonus; the table centres it on x 0.461, y 0.585.

## Positions

All positions come from the retained table (1116 x 2186 units) and remain `observed`. A stripped-playfield photograph agrees with 50 of its main-playfield objects to within 0.022 of the playfield size, and most to within 0.006. The upper playfield is not in that photograph. Lamp positions are insert centres, and coil positions are those of the parts they move. The [spatial report](../../reports/spatial/gottlieb/spirit-1982.md) lists the limits.

## What stays open

- The loads of solenoids 3, 4 and 7. Step 17 pulses them. The table calls them coin counters, but no coin pulsed them.
- Lamp drivers 6, 7, 8, 47, 48 and 51. None of them has a lamp in the lightbox. Lamp driver 2 behaves like the coin lockout, but no Spirit sheet names it.
- All positions: the location drawings are in the part of the manual that is not public. Switches 44 and 64, the bonus display and the general illumination sockets have none.
- The remaining wiring, connectors and part numbers.
- Whether the first and third PROM versions behave as the article says; neither ROM is in the authorized library.

The playfield schematic, the lamp and switch location pages of the manual, or photographs of a stripped playfield from below would settle the first three.
