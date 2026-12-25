# Judge Dredd (Bally, 1993)

Coverage: **partial**. One light is open: the socket of string 2's sixth bulb can be turned, and no source shows which way production turned it. `tools/curate_judge_dredd.py` writes and checks the definition; `reports/spatial/bally/judge-dredd-1993.md` holds the evidence for each position.

## What this machine is

A WPC-DCS wide-body with four flippers, six balls and no pop bumpers (IPDB 1322, model 20020, 6,990 units, September 1993). The playfield is 1093 by 2162 table units; do not use the 952
of a standard-width game.

This record is the production machine and its programs L-4 to L-7, with their LED ghost fix versions. The prototype and sample games had another Deadworld ring and the L-1 program. They are the
record `bally.judge-dredd-prototype.1993`, which also holds the two aftermarket L-1 modifications.

**The retained table plays the prototype's rules.** It binds `jd_l1` and models the ring that holds balls. For a production machine bind `jd_l7`, and change three things: pulse 67 instead of 32 when a ball
enters the left ramp, do not assert 28 while the magnet holds a ball, and send only the third locked ball to the ring.

## Deadworld: ring, crane and locks

- A lit shot up the left ramp locks a ball. On a production machine the first two locks are virtual: the diverter (coil 11) stays at rest and the ball leaves through Left Ramp Exit (64).
- For the third lock the diverter sends the ball past 63 to the ring. The globe motor (6) turns the ring, and the crane arm (motor 4) carries the magnet (1) over it. The ball goes from the
  loading ramp almost directly to the crane, which lifts it at once and drops it into play past the Crane Exit opto (62).
- The three ball holes of the production ring are cut open. If the crane fails, the ball falls off as the ring turns, so nothing stays trapped.
- 71 is made while the arm is over the ring and 77 while a ball position is under the crane. 61 is the other globe switch; the table never drives it.
- No switch reports that the magnet holds a ball. 28, which the first programs name BALL ON MAGNET, is not used.

IPDB quotes designer John Trudeau on the change (`evidence/excerpts/bally.judge-dredd.1993/ipdb-page.md`), and Williams' change list gives it to L-2: "Balls are no longer locked on planet ring."

## Switches that changed with the program

Names that each ROM prints in its own T.1 SWITCH EDGES test (`evidence/runtime/wpc-dcs/judge-dredd-jd-l*-switch-edges-fitment.json`):

| ROM | 28 | 32 | 65 | 67 |
| --- | --- | --- | --- | --- |
| L-1 | BALL ON MAGNET | LEFT RMP ENTER | NOT USED | NOT USED |
| L-4, L-5 | BALL ON MAGNET | LEFT RMP ENTER | NOT USED | LEFT RMP ENTER |
| L-6 | NOT USED | LEFT RMP ENTER | NOT USED | LEFT RMP ENTER |
| L-7 | NOT USED | NOT USED | NOT USED | LEFT RMP ENTER |

The manual prints 28, 32 and 65 as not used but still draws their callouts. Owners of production machines find no switch 32, and the ramp's opto, 67, near the crane. PinMAME inverts 32 for every program,
so leave public 32 at 0.

## Other ball paths

- **Trough.** Six balls below the playfield, on the line from the drain opening to the shooter lane. 86 is the eject end, 81 the drain end, and 87 stands above 86. The ROM counts the other way: it names 86
  TROUGH 1. Coil 13 lifts the ball into the shooter lane. The table keeps its balls in a row in front of the playfield, so its kickers do not show the place.
- **JUDGE bank and subway.** Coil 5 raises all five targets, and coil 10 pulls the D target down, which opens the subway behind it. The ball passes 37 and 38 to the left popper (73, coil 2).
- **Air Raid.** The ramp feeds the left shooter lane (15), from which coil 9 fires the ball with the left fire button (11).
- **Sniper Tower.** The right popper (74, coil 3) sends the ball over a wire ramp to the right inlane area; see the mechanism records.
- **Captive balls.** 26, 53 and 68 lie one behind another; a harder shot reaches more of them.

## Lights that the retained table lacks or misplaces

- **General illumination.** The ROM's T.6 test shows that public strings 0 to 4 are the manual's strings 1 to 5: white-brown, white-orange, white-yellow, white-green and white-violet. The colours in the comments
  of the table's script are in the reverse order and wrong; its bindings are right.
- **String 5 and flasher 24** share the light board A-16891 below the playfield beside the Deadworld ring: twelve bulbs of string 5 and two of flasher 24. The table has no light for the string.
- **String 2** has a sixth bulb above the playfield, behind the JUDGE targets and left of the Subway Entrance hood. Its socket can be turned, and the bulb points to another side on each machine photographed. The recorded place is the eyelet that fixes the socket.
- **Pursuit flashers 21 and 22.** Two bulbs stand back to back in each light bar, some 110 to 120 units above the playfield. The table's lights F21 to F22a are pools on the artwork in front of the bars.
- **Drain Shield, lamp 83,** has two bulbs, left and right of the drain. The table has one light between them.

## Controller interactions

### Switch polarity settled by the ROM (2026-09-25)

The ROM's own T.1 SWITCH EDGES test names a switch on its top display line while it reads that switch as made. A hash-pinned jd_l7 run (`evidence/runtime/wpc-dcs/judge-dredd-switch-edges.json`, scenario `tools/harness-scenarios/wpc-dcs/jd-switch-edges-54-58-61-71-77.json`, mechanics disabled so `jd_handleMech` cannot overwrite the driven levels) set each public level for two seconds:

| Public switch | Role in the test | Name at public 1 | At public 0 |
| --- | --- | --- | --- |
| 43 | control: ordinary rollover, not masked | OUTSIDE R. RET. | SWITCH EDGES |
| 72 | control: opto the inverted-switch mask normalizes | TOP RGHT OPTO | SWITCH EDGES |
| 61 | opto-shaded cell, not masked | GLOBE POS. 1 | SWITCH EDGES |
| 71 | opto-shaded cell with LED/phototransistor pair, not masked | ARM FAR RIGHT | SWITCH EDGES |
| 77 | opto-shaded cell, not masked | GLOBE POS. 2 | SWITCH EDGES |
| 54-58 | JUDGE drop targets, masked, no printed opto | <J>UDGE, J<U>DGE, JU<D>GE, JUD<G>E, JUDG<E> | SWITCH EDGES |

Every switch behaves like both controls: the ROM reads public 1 as made. A recreation therefore drives the seven the table drives exactly as it does (71 while the crane is at the globe, 77 while a loaded slot is under the crane, 54-58 while a target is down), drives 61 at 1 while it is made (the table never asserts 61), and never inverts any of them.

`normally_closed` records the matrix contact's state when the switch is not actuated, that is when the ROM reads it inactive; where a mechanism happens to park does not enter into it:

- **61, 71 and 77 are `false`.** They are unmasked, so WPC_SWROWREAD returns the public level unchanged and public 0, the level the ROM reads as not made, is an open contact. The printed "Opto, Typically Closed" halftone (and 71's LED/phototransistor pair) is evidence of opto construction only; the same page leaves the trough optos 81-87 unshaded.
- **54-58 are `true`.** They are masked, so public 0, the not-made level that `jd_handleMech` and the table's `DTRaise` hold once the bank is reset, is a closed matrix contact.

The same frames print each switch's row and column wire colours, which agree with the printed switch-matrix wiring.

On a fresh NVRAM, jd_l7 with mechanics disabled was still showing TESTING about 20 seconds after service Escape in an exploratory run, so the scenario waits 45 seconds; its test report then holds one entry, SOUND BOARD INTERFACE ERROR. The menu path from attract mode is Enter (TEST REPORT), Enter (the report entry), Enter (game information), Up (system revision), Up (PRESS ENTER FOR MAIN MENU), Enter (B. BOOKKEEPING), Up (P. PRINTOUTS), Up (T. TESTS), Enter (T.1 SWITCH EDGES), Enter (start).

## Sources

- Operations manual, IPDB 1322; excerpts in `evidence/excerpts/bally.judge-dredd.1993/`.
- V-Pin Workshop v1.1 table and its script, the authority for bindings and most positions.
- Harness runs of L-1, L-4, L-5, L-6 and L-7; IPDB notes; Williams' ROM change list; an owners' topic on the left ramp's opto; photographs of undersides and from above.
