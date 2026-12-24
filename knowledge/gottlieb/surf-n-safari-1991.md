# Surf 'n Safari (Gottlieb 1991)

Coverage: **partial**; `coverage.missing` is `["input_semantics", "output_semantics", "mechanism_behavior",
"spatial_placement"]`. Every controller address is enumerated, those the ROM names carry its names, and the mechanisms and
rules a table needs are described below. [Open questions](#open-questions) says what each open requirement waits for.
`tools/curate_surf_n_safari.py` generates the definition and the spatial report and copies this note from
`tools/seeds/gottlieb/surf-n-safari-1991-knowledge.md`.

## Identity

- Premier Technology (trade name Gottlieb), November 1991, model 731, System 3, 2,006 units (IPDB 2461). OPDB `G5W0z-MLW6N`.
  Four players, three balls. IPDB notes that one unit was built as a dot-matrix test platform and later converted back.
- `surfnsaf` is the production ROM. Its power-up screen reads `SURF 'N SAFARI / 731 (3 BALLS) 69AC`.
- `surfnsat` is a 2022 tournament modification of the game ROM with the same sound ROMs and hardware parameters, for the same
  machine. The ROM is not in the authorized library, so its rule changes are not described.
- An alpha generation 2 game (`mGTS3BS`): the test button is on VIA U4 PB3, tilt on PB4 and slam on CA1. `hw.lampCol = 4`, so
  there is no auxiliary lamp board and lamps 120-127 do not exist here.

## Evidence

- **No service manual is retained.** IPDB lists none. A printed one exists: an owner's photograph shows its section on the
  self-tests.
- **The ROM's service tests** stand in for it. The test button (-8) steps through the self-tests; the right flipper button
  (141) steps the item and the start button (4) fires the displayed driver. Test 4 is the Lamp Matrix, 5 Relay+Solenoid, 6
  Switch Matrix, 9 the coin counters.
- **Known-working script**: Kiwi's v1.3.4. The retained table is the same author's v1.0.0.
- **Photographs of a stripped playfield**, both sides, confirm the table's inserts, holes and parts on the board. The
  underside also carries the printed fuse list F15-F23.
- **Rules**: Martin Keates's 1993 rule sheet and the factory's French instruction card.

## Controller addressing

- Switches and lamps use Gottlieb's decimal numbers: tens digit strobe, units digit row (0-7). The tests print 100-117 as
  A0-B7.
- Solenoids are public 1-32, the coil test's number plus one.
- Public 1 is a closed switch. Every fitted switch rests open, the three optos included.
- The Q relay (32) powers the flippers, pop bumpers and kicking rubbers. It is on throughout the self-tests, so firing it in
  the coil test drops it and raises it again.
- The cabinet port fills 0-3 (four coin inputs; which of them a coin door wires is not known) and 4 (start). There are no
  separate advance buttons.
- Drive the flipper buttons at 141 (right) and 143 (left). PinMAME copies them into 7 and 6 and overwrites a write there.
- 80-117 read `NOT USED` in the switch test. 40-47, 53-57 and 60-77 read only `SWITCH <n>`: the ROM names no part there, and
  a pulse on each with a ball in play neither scored nor fired a coil. A table can leave them at 0; whether the machine wires
  any is unknown.
- The flashers 11-25 carry 67 in the ROM's names, the #67 bulb. PinMAME models them as #89.
- PinMAME types lamp 67 as the 'Monster Nostrils' LED. The ROM names 66 `RODNEY'S NOSE` and 67 `ELEPHANT`, so that type is
  one address off.
- The table's nudge pulses switch 151, which System 3 does not publish. Pulse -7 for a tilt; the factory settings tilt on the
  third.

## Playfield, by shot

From left to right, with the rule sheet's names:

| Shot | Switches | Coils and flashers | Lamps |
| --- | --- | --- | --- |
| Souvenirs target, above the left outlane | 15 | kicks with 6 | 10-12 |
| Pipeline hole | 35 | up-kicker 7 | 20-22 |
| Rapids ramp | 50, then 51 | 21 and 22 on 50; 16, 24 and 25 on 51 | 7, 23, 24, sign 42-47 |
| Three Million target | 32 | | 25 |
| Boomerang spinner lane | 20 | 16 on every spin; 23 is named for its 250K | 32, 40, 41, 67 |
| Splash drop targets, in front of Rodney | 16, 26, 36 | reset 8 | 26, 27 |
| Whirlpool ramp and bowl | 52 | domes 17-20 | 30, 31, 37, sign 50-55 |
| Pop bumpers, under the bowl | 10-12 | 1-3, flasher 15 | |
| Plunge hole, under the bowl at the rear | 21 | up-kicker 10 | 56, 57 |
| Snack Attack drop targets | 17, 27, 37 | reset 9 | 34-36 |
| Arcade target, above the right outlane | 22 | no coil; flasher 24 | 13-17 |
| Outlanes (exit awards) | 23, 24 | | 5, 6 |
| Inlanes (advance random slide) | 33, 34 | | 33, 4 |

Rodney the crocodile stands behind the Splash targets and does not move.

## Ball paths

- **Drain and serve.** The outhole coil (29) fires for every ball on 5 and kicks it into the trough. 25 closed means three
  balls home; the ROM starts the next ball only then. 28 feeds the shooter lane (30).
- **Skill shot.** A soft plunge drops the ball into the plunge hole (21). A weak one rolls back to the plunger, and a hard
  one runs on to the pop bumpers. The hole gives a random award, then 10 lifts the ball through a wire guide onto the right
  arm of the Rapids ramp and so to the right inlane.
- **Pipeline.** 7 lifts the ball into a wire guide that ends in the left inlane.
- **Rapids.** The ramp starts at the left, runs around the back and down the right side to the right inlane.
- **Whirlpool.** The ball circles in the bowl, then falls through its bottom hole onto the pop bumpers. Each closure of 52
  scores a swirl; see [Open questions](#open-questions) for how many a lap gives.
- **Boomerang.** Under the spinner at the left, around the back, and out to the right of the Splash targets.
- **Tilt.** The third tilt pulse raised the T relay (31), dropped the Q relay (32) and with it the flippers, and showed TILT.
  The pop bumpers and kicking rubbers, which Q powers, then stayed dead, the outhole coil still worked, and the next ball
  waited for 25.

## Rules a recreation meets

The ROM runs all of these; the table only has to report the switches. They come from the rule sheet unless a run is named.

- **Skill shot.** The first plunge of a ball pays a random award if it lands in the plunge hole: points, an extra ball, a
  special, the Souvenirs light, a slide advance, D-O-U-B-L-E letters, the whole grid, whirlpool swirls, instant multiball, or
  nothing. A plunge too weak to get there rolls back and may be repeated, but the award is then nothing. A plunge too hard,
  onto the bumpers, flashes the exit lamps for about ten seconds, during which an outlane pays an extra ball. The hole pays
  again later in the ball whenever it is lit, which is always outside multiball and the timed rounds.
- **Bonus grid**, five columns (Pipeline, Rapids, Boomerang, Splash, Whirlpool; lamps 70-74, 80-84, 90-94, 100-104, 110-114)
  by five rows. A shot raises its column by one, from the row nearest the player. Splash needs all three targets down. When
  only the top row is open (the top two in the Double round) the inlanes no longer help. No column advances in multiball or a
  timed round, except the Double round.
- **Rows**, from the player's end: exit awards, Arcade target, multiball lock, Souvenirs target, super score.
- **Columns** start timed rounds: Pipeline the Three Million target (9 s), Rapids a hurry-up from 5 million that lights the
  multiball lock and takes it away again when it runs out, Splash the safari (bird, elephant, monkey, lion; 19 s), Boomerang
  the spinner (9 s), Whirlpool two flashing slides for an extra ball (12 s). The rule sheet warns that the times differ
  between machines. The two AWARD lamps above a column share one insert.
- **Finished grid.** Each adds 5 million to the end-of-ball bonus. The next grid then starts with Special (2) lit, and after
  an odd-numbered grid with Extra Special (3) too; finishing that grid collects them. Extra Special goes out if the ball is
  lost first.
- **Multiball by the lock.** The lock lamp (22) is lit by the bottom three rows, until collected or the ball ends, or by the
  Rapids column, only until its hurry-up runs out. A ball in 35 then stays there and the ROM serves another. If that ball
  makes the plunge hole, the ROM serves a third and, once it is launched, releases both holes: three balls. If it misses, the
  ROM releases 35 alone: two balls (runs multiball-plunge-made and -missed).
- **Instant multiball** is one of the plunge awards, with two balls and no lock. No run drew it.
- **Jackpots.** Five shots count: Pipeline, Rapids, Boomerang, Whirlpool and the Arcade target, not Splash or Souvenirs. In
  multiball two of them, at random, are lit; making both lights the Rapids for a jackpot (5 million, sometimes 9). All five
  then light, and making them lights the Rapids for a super jackpot (30 million), after which the five light again for the
  next one. A Rapids shot soon after multiball lights the Whirlpool for a million a swirl.
- **Whirlpool** pays 50,000 a swirl, 50,000 more for each later shot up to 350,000, and starts over with each ball.
- **Souvenirs** takes three hits while lit, 1, 2 and Extra Ball (10-12); each light lasts only a short time before it must be
  lit again. **Arcade** has two states. Lit by the second row it pays 100,000, plus 100,000 for each Whirlpool shot made
  while ADVANCE ARCADE (31) is lit, up to 600,000, for as long as that row is lit. Lit by the top row as Super Score (16) it
  pays 1 million, and 1 million more for each further hit up to a limit the rule sheet does not give, and stays lit until the
  ball ends.
- **Inlanes** (4, 33) advance a random column when lit, and go out until another target is hit. On the first grid both are
  lit, except while the ball returns from the Pipeline, the Rapids or the Plunge. On later grids one is lit, and the
  slingshots or a hit on it change sides. **Outlanes** (5, 6) pay a random exit award when lit.
- **End of ball.** 10,000 for each lit grid lamp and 5 million for each finished grid. The display counts it as GRID BONUS.
- **D-O-U-B-L-E** is spelled on the backglass (60-65, 77, 87, 97, 107, 117; two addresses for each letter but E) by the
  plunge hole and by the Pipeline while ADVANCE DOUBLE (21) is lit. Completing it doubles scores, extra balls, specials and
  grid advances until the ball is lost, but a Whirlpool shot still advances the Arcade value only once.
- **Relays.** 26 (lightbox) and 31 (playfield) turn their illumination off while energized, both together for the outlane's
  exit award.

## Open questions

- **Coin switches** (`input_semantics`). The ROM counts four coin inputs, 0-3. The photographs show doors with one and two
  slots, and no source says which inputs they use.
- **Unnamed switches** (`input_semantics`). No source says whether any of 40-47, 53-57 and 60-77 is wired. The manual's
  switch matrix chart would.
- **Illumination** (`output_semantics`). The ROM names relay 31 T RELAY GI LAMPS, but which lamps it feeds, and how many, is
  the table's grouping. The two bulbs of flasher 16 are the table's as well.
- **Whirlpool sensors** (`mechanism_behavior`). One switch address, 52. The rule sheet speaks of two optical sensors in the
  bowl and the table closes 52 on both sides of it, so a lap scores twice there. Whether the machine has two beams or one is
  not known.
- **Positions** (`spatial_placement`): the optos 50, 51 and 52 sit at the table's triggers. One owner's photograph shows an
  opto window at the ramp's left bend, but the ramp was loose, so it could not be measured. The trough switch 25 and the sign
  lamps 44-47 and 52-55 are not placed, because the retained table has no part for them. The seven domes, the plunge lamps,
  the nose lights and the 14-lamp rear light board rest on the table alone, as does the order of domes 17-20.
- The manual's switch, lamp and coil location drawings would settle most of these.
