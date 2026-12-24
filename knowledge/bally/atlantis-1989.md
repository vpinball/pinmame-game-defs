# Atlantis (Bally, 1989)

Coverage is **partial**; only spatial placement is missing. Every controller address has a disposition,
and the ROM's own coil, lamp and switch tests confirm how each printed number reaches its public address.
Every playfield device has a position. Most are the retained v2.0 table's. The manual's location drawings or
photographs of two undersides confirm 95 of the 172 placements (see [Spatial evidence](#spatial-evidence)).

## Identity and drivers

Atlantis is Midway's Bally game #2006 of March 1989: IPDB 106, OPDB GrNlV-MDydr, 1,501 units, designed by
Peter Perry ([IPDB identity](../../evidence/excerpts/bally.atlantis.1989/ipdb-identity.md)). It runs on the
6803 control board A084-91786 with a System 11C style sound board.

Pinned PinMAME ([source](../../evidence/excerpts/bally.atlantis.1989/pinmame-source.md)) declares two drivers:

- `atlantis`: revision 3, the only dumped factory firmware. Its version screen reads USA 31MAR89. A
  comment in the source says revision 2 exists but is undumped.
- `atlantist`: slochar's tournament rules (v3931) in two replacement CPU ROMs. The hardware is unchanged.
  Its coil test, and its switch test for 25-48, name the same devices at the same addresses.

## Reading the addresses

Three numbering schemes meet here, and only one of them is what a table sees.

| Device | Manual | ROM test | Public address |
|---|---|---|---|
| Switch | matrix number | same number | same number |
| Coil | coil table 01-19 | 1-16 in its own order | see below |
| Lamp | lamp table 1-90 | same number as the manual | different, see below |

A coil's public address equals the ROM test's number for 1-12. After that the test shows 13 for public 14
(outhole), 14 for 15 (knocker), 15 for 18 (submarine eject) and 16 for 19 (flipper relay). The manual's coil
table is in a different order throughout, so the known-working script's remark that "no ID matches the
manual" is right.

Lamps use both half-waves of the AC supply. A lamp's public address is 1-47 on one half-wave, and its
partner on the same pin is 48 higher. The [lamp tables](../../evidence/excerpts/bally.atlantis.1989/lamp-tables.md)
number the first half 1-45 and the second 46-90. Each lamp device carries its printed number as a
`manual.self-test` alias.

The nine-segment displays draw 0 as O and 5 as S.

## Displays

The backbox has two 14-character modules side by side, seen through four windows in one row. PinMAME delivers
them as five displays, from left to right: indices 0 and 1 are the two halves of the left module, 2 is the
first seven characters of the right module, 3 its eighth character and 4 its last six. Every character has nine
segments. PinMAME's layout keeps an old ordering mistake on purpose, so take the segment starts from the
definition rather than assuming they run in order.

LibPinMAME also sends a display with index 5, a 128 x 32 dot matrix picture it draws from the segments. The
machine has no such display, so the definition leaves it out.

## Switches

The [matrix](../../evidence/excerpts/bally.atlantis.1989/switch-matrix.md) has six strobes and 47 named
positions; 41 is blank, and the middle coin chute (11) is fitted on European coin doors only. All contacts are normally open and 1 means closed.

- **Cabinet buttons.** Write 84 (left) and 82 (right). PinMAME copies them into 5 and 7 and overwrites
  anything written there directly. The cabinet contacts (5-7, 9-11, 14 and 15) use connector CJ3; the
  playfield switches use CJ4.
- **Shared addresses.** 31 is three rebound switches, 38 is both return lanes and 45 both hold bonus lanes. 20 and 21 each have a
  second contact that counts kicks.
- **37** is closed while the lock ramp is down.
- **22** is closed while the drain plug is down.
- **45** is two rollover lanes, upper left and upper right, each with its own hold bonus lamp. The location
  drawing draws both slots and numbers only the right one.
- **32** sits on the wire loop at the left, above the jackpot insert. The location drawing shows a slot in the
  rear left arc instead, but the real playfield has no hole there.

At power-up with three balls, 46, 47, 48 and 22 are closed and 37 is open.

## Mechanisms

### Trough

Three balls rest on 46, 47 and 48. Coil 12 serves the one on 48 to the shooter lane; the rest roll down. A
drained ball closes 8, and coil 14 moves it into the trough, firing again while 8 stays closed. The flipper
relay (19) comes on when the first served ball closes 16, not when the game starts.

### Drain plug

A post between the flippers that a cam latches up or down. Every pulse of coil 9 moves it to the other
position, and 22 is the only feedback. It rises for:

- every loop shot (32);
- the popper;
- a completed drop target bank;
- the multiball launch.

In the popper run the ROM pulsed 0.3 seconds after 40 closed, pulsed again 1.0 second later because 22 had not
opened, and lowered the plug 4.3 seconds after that second pulse. After the multiball launch it
sent none in the 13 seconds recorded, jackpot loop included. If 22 is open at power-up, the ROM pulses
the coil to bring the plug down and gives up after three tries. A table must therefore toggle the post on
every pulse and keep 22 in step. A post that ignores pulses, or a 22 that never changes, makes the ROM retry
during play.

### Lock ramp and submarine

The ramp rests raised. Completing a target sequence (all three 1s, 2s or 3s) fires coil 10, which releases
the ramp's lock, and 37 closes. A ball rolling up it crosses 42, on which the ROM fires coil 3 to lift the
ramp again, then 43, and drops into the submarine.

The submarine is a wooden platform that holds three balls, with 44 under the front one. The locked balls stay
there while the trough serves the next. After the third lock the ROM raises the plug and pulses coil 18 three
times, about four seconds apart in the harness run. Each pulse releases one ball and waits for the next to
roll onto 44.

### Popper and saucer

A ball in the popper closes 40. The ROM scores the lit value and fires coil 1, which lifts the ball into the
wire ramp to the right return lane. The saucer closes 39 and coil 11 kicks the ball out.

### Drop targets

The first hit starts a timer. Coil 2 resets the whole bank when the timer runs out or the bank is completed.

### Flippers and tilt

Two flippers. PinMAME publishes 46 (right) and 48 (left), with 45 and 47 as duplicates, while the relay on 19
is on. Two tilt closures warn and the third tilts: the relay drops and the buttons do nothing.

## Rules a recreation needs

Condensed from the [manual's rule pages](../../evidence/excerpts/bally.atlantis.1989/rules-and-relays.md):

- Each of the three target banks has a 1 (orange), 2 (white) and 3 (yellow). Finishing one number qualifies a
  lock. Unfinished sequences reset at the end of the turn, and every player must lock three balls of their own.
- The jackpot is lit through multiball and, once one ball is left, for a limited time. Its value climbs a
  backglass ladder from 0.5 to 4 million.
- The loop scores 50,000 and spots a sequence while its arrow is lit. The return lanes light that arrow and the
  spinner.
- Drop target completions award in order: return lanes, saucer multipliers, hold bonus, popper extra ball,
  saucer million.
- A and B raise the popper value; the flipper buttons change lanes.
- All nine targets during multiball light the outlane special.

## General illumination and flashers

Three relay boards switch the general illumination, and the ROM drives each one on both half-waves:

| Public | Lights | On when the outputs are |
|---|---|---|
| 1 and 49 | backbox panel | 0 |
| 17 and 65 | playfield, red-sleeved bulbs | 1 |
| 33 and 81 | playfield, all other bulbs | 0 |

The sense comes from the ROM's lamp test, which lights one circuit and keeps everything else dark. It shows
RED LIGHTS with 17 and 65 on, and WHITE LIGHTS with 33 and 81 off. The known-working script does the same.
Bulb positions are the known-working table's: 25 white and 21 red, usually one of each at the two ends of an
oblong cutout. All 46 stand over holes in the real playfield, but no source confirms the count.

[Owners' photographs](../../evidence/excerpts/bally.atlantis.1989/photos-undersides.md) show how the strings are
wired: red insulated wire and a red sleeve on the bulb for the red string, yellow wire and a clear bulb for the
white one, and a shared bare wire. In five cutouts along the right side the table has the two colours the wrong
way round. There the white bulb is the rear one and the red bulb the front one, and the definition follows the
photographs. At the left, by the return lanes, the red bulb is the rear one.

Every bumper cap in view stays lit in the photographs, with only the red string on and with only the white one
on. Those bulbs are apparently on neither relay. No source names their circuit, and the definition has no device
for them; a recreation should keep the bumper caps lit in both states. Each end of each slingshot has a lamp
socket beside the switch contact. The slingshot bulbs are listed with the white string as in the table, but the
photographs disagree on whether they go dark with it.

With every output at 0 the white strings and the backbox are lit and the red strings are dark. In play the ROM
flashes them, for example the red and white strings together during a completed target sequence.

Sixteen "bright" lamps run on 48 VAC through the fuse board in the backbox. Six light the backglass, three sit in
the domes on the rear back panel (lane A, popper and lane B: clear, red, clear) and seven are under the
playfield.

## Disagreements in the manual

None of these changes a device or its address, so none is recorded as a conflict:

- The lamp table prints CJ11-3 for lamps 32 and 77, which 27 and 72 already use. The ROM shows J11-07 and the
  control board drawing gives them their own BRN/YEL pin. The lamp wiring sheet marks CJ11-7 unused, which is
  wrong for this ROM.
- The lamp table's wire colours for CJ10-5 and CJ11-14 repeat a neighbour's. The definition follows the two
  drawings that agree.
- Coils 9 and 14 are A365-00067-0006 in the coil table and A365-00067-0007 in their assembly lists.
- The coil wiring sheet still draws a submarine motor on public 20. The coil table says not used and the ROM's
  test skips it.
- Public 13 pulses once per coin. The coil table reserves it for German games and the board drawing shows no
  connection.
- The control board drawing swaps the flippers' CJ6 pins against the coil table and the coil wiring sheet.

## Spatial evidence

Positions come from the objects of the retained
[v2.0 table](../../evidence/excerpts/bally.atlantis.1989/vpx-table.md) that the known-working script binds. The
manual's [switch](../../evidence/excerpts/bally.atlantis.1989/switch-locations.md),
[lamp](../../evidence/excerpts/bally.atlantis.1989/lamp-locations.md) and
[coil](../../evidence/excerpts/bally.atlantis.1989/coil-locations.md) location drawings were measured before the
table was available, and agree with it wherever they mark the same part, except at switch 32. A
[scan of the bare playfield](../../evidence/excerpts/bally.atlantis.1989/playfield-scan.md) shows the holes. A
lamp's position is its insert, not its socket; the two photographed undersides put a socket within 0.025 of 41 of
them. The drain plug devices sit at the post, whose coil is below it on the same
axis and whose switch is beside it. Each flipper coil sits at the flipper's pivot, but is mounted beside it. The
[spatial report](../../reports/spatial/bally/atlantis-1989.md) lists every comparison.

What keeps placement open:

- Most general illumination bulbs at the rear and on the left lie under the wiring harness or a bracket in every
  photograph found, or their wires cannot be followed to a socket. Two lie under the drop-target bank's plate.
  Thirteen of the 46 are confirmed. No source gives the number of bulbs in either circuit, and the playfield has a
  few holes that nothing explains.
- The circuit of the bumper bulbs and the string of the slingshot bulbs are not known.
- The coils 3, 10, 14 and 18, the switches 8 and 37 and one contact of switch 20 are known from the location
  drawings only. Coil 12 is known from photographs that shift it, because it hangs below the board. The trough
  switches and the flipper coils also hang there.
- The two flash lamps under the drop-target timer and jackpot inserts (public 12 and 60) are placed at their
  inserts, not at the bulbs. For the jackpot flasher the drawing prints its number behind the left targets instead.
- A few insert sockets were read on only one photograph, or not at all.

To finish: a photograph of an underside with the harness lifted and the drop-target bank removed, or an owner's
continuity check of each G.I. socket and the bumper bulbs against the two relay boards. A second, oblique
photograph of the front of the same underside would place the parts that hang below it.
