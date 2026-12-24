# Medusa (Bally, 1981) recreation knowledge

Coverage: **author ready**. Addresses, mechanisms, lamps, general illumination
and positions are settled. Two things to know before using the retained table:
its lamps 14 and 46 are exchanged, and three of its bumper handlers and its
seven-target callbacks are rotated or reversed.

## Identity and physical edition

Bally game 1245, FO713, IPDB 1565, September 1981 manufacture. February 4 was the
project date, not the manufacture date. IPDB's live record was verified against
its title, manufacturer and model; its resources and physical photographs are
retained outside Git. The reviewed OPDB identity is G4xXQ-MDWW1. Sources:
[IPDB](https://www.ipdb.org/machine.cgi?id=1565), the own-game manual cover and
the [1981 Bally parts catalog](https://www.pinwiki.com/wiki/images/d/d6/Bally-Parts-Catalog-1981.pdf),
Medusa printed pages 46–49. Factual transcriptions and immutable artifact hashes are
under `evidence/excerpts/bally.medusa.1981/`.

The public catalog has production `medusa` and Oliver's 2004 free-play
`medusaa`. The latter aliases the production initializer, inputs and display
layout and retains its sound ROMs. It is compatible firmware on the same
physical machine, not a 2004 edition. Debug-only `medusaf` is not a public
catalog member. No new driver or physical-family grouping is invented.

## Controller contract

Pinned PinMAME 46e1a01a declares GEN_BY35, Squawk & Talk BY61B, eight auxiliary
lamp columns, FLIP_SW(FLIP_L), and hw.display 0x10. Read INITGAME2's own macro:
the final 0x10 is a display bit, not BY35GD_ALPHA or another game's flag.
Public switches 1–48 are sequential matrix positions; 5 and 7 are explicitly
unused. Direct diagnostics are -7, -6 and -5. The matrix's own normally open contact
symbols and the unmasked read path establish construction and public closure
separately. Consume public PinMAME state as delivered; do not reinvert it.

The physical flipper buttons are cabinet-wired. Bally.vbs writes 82 (right)
and 84 (left), and the enabled core synthesizes 45/46 and 47/48 respectively.
Both members of a pair are meaningful state; neither measures winding timing.
The ROM reads no flipper column, and other81-88 positions add no controls.
Switch 41, printed MOVABLE FLIPPER END OF STROKE, reports the zipper. The
schematic says it closes when the movable flippers are open. It is a leaf stack
below the zipper: on both of one machine's boards the wires of its strobe and
return (72 and 54) and its diode lead there. It is not a winding's end-of-stroke
contact.

Momentary outputs1-15 are decoded driver selectors plus1. Printed self-test
01-15 agrees on Medusa, established by the ROM display rather than assumed
from another Bally. Continuous18 is coin lockout and19 is K1 flipper enable.
20 mirrors the sixth switch strobe.17 mirrors PB4, the extra playfield-display
data strobe: W-1255-1 wires feature-display6A1J1-15 to A4J4-5, and pia1b_w
loads the sixth BCD latch on the selected0x10 edge. N/U Q17 load wiring does
not make that display state dead. The complete trace is in `pinmame.md`.

## Solenoid expander and memory bank

AS-2518-66 routes seven driver lines through relay-selected alternatives.
Lamp34/Q38/A5J3-25 drives its relay/optocoupler and internal indicator.
At lamp34=0, public1 is knocker,2 right-bank reset,3 top-bank reset,4/5/6
drop top targets2/4/6,8 outhole. At lamp34=1, the same addresses select
zipper open,zipper close,top targets1/3/5/7,and saucer. The retained script
adds24 before its local callback dispatch. Local callbacks25-30/32 are never
public controller addresses. The emitted definition represents the shared
loads at their real public binding and explicitly records the relay relation.
Shared actuator ownership is recorded once under `mechanism.expander`; each
physical mechanism describes its selected load.

Seven Olympus targets run left-to-right switches48..42. They mechanically
stay down until reset. The ROM can re-drop remembered targets individually;
a recreation with only a bank-reset coil loses that behavior. The right bank
has four targets A(top) through D(bottom), switches4..1 and a shared reset.
The parts catalog's generic memory drawing illustrates four targets with a
blank suffix; use Medusa's own ASE-3038-4 panel row for the seven-target build.
Its pictured coil count is not transplanted. A held target in the exploratory
run provoked repeated resets; model physical release after a successful reset,
and treat persistent closure as a failure condition rather than a second hit.

The retained table orders its top target bank sw48, sw47, …, sw42 but reverses
the knockdown callbacks against the factory A3 wiring and printed identities.
For example public 3 with lamp 34 on selects target 1, while local callback 27
calls SolHit 7. Canonical effects follow the factory drawing and ROM self-test
mapping; the callback reversal is a table defect.

## Zipper, Shield post, ball path and displays

The upper flippers rotate for the normal left/right buttons and translate as
one linked assembly. Separate reset and latch coils open and close the zipper;
the exploded ASE-2397-4 assembly shows the springs, latch, sliding links and
two flipper bases. A top target closes the zipper. It opens when the timer
expires or the ball leaves the upper area. DIP8 selects accumulating ten-second
awards versus resetting the interval. The script uses alternate open/closed
flipper objects and writes41 itself; these are a model of four total physical
flippers, not six fitted flippers. The travel speed is for the table to choose.

Shield of the Gods is one rubbered post between the lower flippers, assembly
ASE-2593-7, requested by cabinet button17 and pulsed by public7. Each game
starts with five post credits; lane shots add credits and unused credits score
10000 each at bonus. The script's plunger plus two alternate walls model one
post impulse and return. Do not turn these three helper objects into three
physical posts or wire the cabinet button directly to a permanently raised post.

The one-ball outhole sends the drain to the manual shooter. Saucer19 at the
upper left holds its ball until the gated public8 pulse ejects it. The table's
ball-stack eject and collection points are routing aids, with angle/speed
constants chosen by its author. No extra ball trough or factory timing is
inferred from them. A ball remaining on the outhole or saucer contact can
provoke another ROM kick; a recreation should clear its contact as the ball
physically leaves and retain failed-eject/jam behavior.

Four seven-digit player score regions and two two-digit credit/ball regions
are in the backbox. The playfield six-digit feature module has three two-digit
windows: Extended Play Time Units, Like Numbers and Shield of the Gods Bonus.
medusaDisp publishes those at indices6/7/8, segment starts42/44/46. The trace's
extra rendered DMD callback is a display convenience, not a physical DMD.
Three left targets in sequence stop the left like-number digit; four right
targets stop the right. Equal stopped numbers award an extra ball. Last-ball
extended play delays final bonus until its time units run out. The own manual
awards10 units for left1-2-3,5 for the right bank,1 for saucer and lit A/B.

## Physical wiring and table defects

The own-game Figure V and isolated ROM responses pair bumper37->coil12
(upper right),38->11(upper left),39->10(lower right),40->9(lower left).
The retained table places37 on its upper-left object,38 lower-left,40
upper-right. That is a table handler defect; the definition follows the
physical drawing and independently observed response. Its slings map
34->15,35->14,36->13. The front slingshots have two leaf switches each, the
upper right one has one. Cabinet17->7 and tilt15 disabling19 were also observed.
Tilt 15 has three contacts: the plumb bob and the roll cage in the cabinet and a
weighted leaf below the front right corner of the playfield.
Host switch readback is stimulus, never a claimed ROM observation.

The operations table calls12 a KICKER, but the matrix, target object and
Medusa's own parts row identify a left-side top standup. No extra kicker coil
is added. A5J2's broad TO BACK BOX bracket includes circuits the playfield
wiring actually fits on the playfield. Follow the per-pin own-game harness,
not that blanket bracket, for location. All60 main channels and28 physical
auxiliary circuits are transcribed with connector and SCR details.

## Lamps

All legal main and auxiliary public addresses are enumerated. Main lamp 34 is
the solenoid expander's gate and lamp 50 has only an N/U pin.

The auxiliary board A9 latches three selector bits and has 28 SCRs, but PinMAME
publishes 60 addresses for it. Selector 7 of each decoder has no SCR (72, 88,
104, 120). Selectors 8 to 14 (73-79, 89-95, 105-111, 121-127) would repeat 0 to
6 on the board. The only loop of either ROM set that writes lamp data to this
board counts from 0 to 7. The display interrupt latches 15, which selects
nothing, and the stores of the power-up test and set-up latch 0. So none of these 28 addresses is ever strobed. They
are unused; do not fit bulbs to them.

The right bank's bonus runs through the Colossus lamps: 14 (30K), 30 (60K), 46
(90K), 62 (120K), 15 (150K) and 31 (special). **The retained table has 14 and 46
exchanged**: its light `l14` stands on the insert printed 90 and `l46` on the one
printed 30. In two runs the ROM pays 30,000 for the bank completed with lamp 14
lit and 90,000 with lamp 46 lit, as both wiring sheets say. A table made from
that script's lamp numbers must exchange the two.

The rear light bar on the back panel carries the 21 Olympus lamps, #1 at the
player's left, and a bracket with three more sockets behind the three upper back
targets. Only the middle one of these is a lamp of the ROM, 47 (TOP MIDDLE BACK
TARGET). The outer two are general illumination. The table flashes all three
from 47. The A9 sheet prints #4 at J2-18, which the panel sheet calls #14 (lamp
84). Both sheets print #3 at A9J3-11 (lamp 100), but on the machine its orange
wire 70 goes to the 15th socket: it is #15.

Four circuits light a star button in the shooter lane together with a Gorgon
insert (70, 86, 102, 118), and 71 does the same for the fifth. Of the two front
Gorgon inserts the player's right one belongs to 86, which its green wire shows.
The arrow at the player's right at the top is lamp 10 "B", the left one 26 "A".
The credit indicator (59) has a socket of its own at the front left of the
playfield, not on the apron where the table draws it.

## General illumination

One string of 5.9 V ac lights the playfield whenever the machine is on. No
driver and no PinMAME output switches it. Photographs of both sides of one
machine's two boards show 33 sockets: five in the slingshots, three behind the
left side targets, four in the bumpers, two below the outlane star buttons, one
beside the Shield post, two on the light bar's bracket, two beside the right
bank, two in the lane guides, eight along the rear and the upper sides, and four
below the lower flippers.

Those last four shine through windows in the board into the translucent lower
flippers, two for each. A normally closed contact on the upper flipper of the
same side feeds each pair, so a pair is dark while its flipper button is held
and the flipper up. The table switches its GI from game-on and ball count and
dims flipper light helpers in the lower flippers' callbacks instead; neither is
how the machine is wired. The back box and the coin door have strings of their
own.

## Positions

Coordinates use the retained 952×1974 table, x = 0 left, x = 1 right, y = 0
rear, y = 1 front. Every table object used was compared with the same insert,
slot or hole on a picture of the bare board. Parts for which the table has no
true object were measured on photographs of the original board and of a
reproduction board, both from the same machine: the general illumination and
credit sockets, the slingshot contacts, the outhole, the gates, the panel tilt
and the leaf switch below the zipper. The bulbs of the light bar stand behind
the edge of the board and are given at y = 0. The spatial report lists the
fits, the offsets and the projections. The manual's location drawing puts the
outhole behind the Shield post; the photographs show it at the front edge.
