# World Poker Tour (Stern, 2006)

Coverage: **author-ready**. Every used switch, output, display and mechanism has its name, wiring, rest state, place and behaviour. One recorded disagreement, the part number of coil Q32, does not reach a recreation.

## Identity and source order

All 46 pinned `wpt_*` drivers are firmware or language versions of the same 2006 S.A.M. game. The factory manual is authoritative for parts, wiring and mechanisms; the pinned known-working VPX v2.3.1 script explains ball routes and controller causality; PinMAME defines the public addresses. Bulletin 165 describes a rule change: before v1.11, three targets dropped during the serve launched the ball automatically; v1.11 and later spot the targets and do not launch. That is the ROM's work, not hardware.

Stern Service Bulletin 163 (July 24 2006) replaces CPU/Sound boards whose unstable flash causes resets or endless multiball with board 520-5246-00. Bulletin 164 (August 22 2006) describes the code update through CPU/Sound DIP #8 and the USB port. Neither changes the playfield.

## Switches

The ROM's Switch Test was run with each of the 60 matrix switches in use held at public level 1. It prints every switch's name and wire colours, and all of them match the chart. Public 1 is the closed contact for each of them, so all matrix contacts rest open, the optos' outputs included; drive them with 1 when a ball or target actuates them. The four end-of-stroke contacts (D10, D12, D14, D16) are the only ones that rest closed.

**SW54 is the left ramp, SW59 the transfer trough.** The assembly page of the trough (PDF p.119) prints `SW. 54` beside its two opto boards. That is a misprint: the wiring of the opto amplifier boards (PDF p.164) takes the trough's pair to TAN-ORG, SW59, and the left ramp's pair to WHT-BLU, SW54; the parts page (PDF p.74) lists 52, 54, 56 and 59 as four pairs; the ROM names both; and the harness of a photographed machine carries the label SW.59. In the retained tables `ScoopTrigger` sets 54; it stands on the left ramp. The `sw54` handler has no object there.

SW56 is the beam in the left VUK's tube. Its cabinet footnote on PDF p.7 is left-over plumb-bob text, as the Ripley's and Batman manuals show. SW26 and SW27 have two blade switches each. The four return and out lanes use the assembly 500-6227-04, whose contact the manual does not describe. SW15 needs the optional Tournament Kit; the retained scripts pulse it with every serve, which a recreation should not copy.

## Ball transport and banked targets

Four balls rest in the trough under the apron at SW18, SW19, SW20 and SW21, from left to right. SW22 sees a ball stacked above SW21. Q1 lifts the ball at SW21 into the shooter lane, SW23, where the plunger or Q2 launches it. A ball in the shooter-lane VUK holds SW3; Q3 kicks it up the tube, past gate SW51 and over the shooter wire ramp to the upper playfield. The eject hole at the bumpers is SW49 with Q21, which has its own 50 V step-up board.

A ball in the left VUK behind the back panel holds SW55; Q4 kicks it up through the tube and the beam SW56 to the upper playfield. A ball leaves the upper playfield by the right wire ramp (gate SW53) or through the back panel into the transfer trough, a curved chute behind the panel: it enters at the top, breaks the beam SW59 and comes out at the bottom onto the lower playfield.

The right and middle four-banks have their own reset coils Q8 and Q7 and slotted optos SW4-7 and SW10-13. The left eight-bank has SW33-40 and two reset coils, Q5 for the lower four and Q6 for the upper four. A struck target stays down and holds its switch at 1 until its reset lifts it.

## Moving assemblies and routes

The Ace-in-the-Hole assembly hangs two bars in front of the hole in the middle of the back panel. Q12 raises them onto a latch, and SW63 reads 1; Q19 releases the latch, they fall closed and SW63 reads 0. A ball that strikes the closed bars pulses SW57. A ball locked behind them holds SW58 at 1, and a hit on the bars lets go of SW58 for a moment.

The left ramp passes the beam SW54, turns the ball round and returns it on the left wire ramp; Q20 raises a post there that holds the ball while it is driven. The right steel ramp starts at gate SW9 and passes the beam SW52; Q32 lowers a post from the back panel that holds the ball before the upper playfield while it is driven.

Four independent flippers use Q13-Q16 and the dedicated contacts D9-D16. The two side buttons are double-stacked: half travel closes the lower flipper's contact D9/D11, full travel also the upper one's D13/D15. The end-of-stroke contacts open about 1/16 inch into the travel. PDF p.129 specifies a 40 ms kick, then 1 ms pulses every 12 ms, and a new kick when a ball forces the flipper back. The older table turns its upper flippers from the lower callbacks; the 2018 and pinned scripts use the upper callbacks Q13/Q14.

## Lighting and display

Q22, Q23 and Q25-Q31 are nine flashers; Q26-Q30 are five domes along the back panel. Of the lamp matrix, 77 is unused, 1 and 2 are cabinet buttons, 3 is the Deal Again insert before the flippers, and 67, 68, 75 and 76 are blue bulbs on the back panel under the upper playfield's targets.

General illumination has four circuits on J15 but one public address, 0, which switches them together: six bulbs on the upper playfield (emitters 1-6), twelve along the left edge and at the lower right flipper (7-18), six at the lower right (19-24) and seven on the back panel (25-31). The back panel's circuit also feeds the coin door's bulbs. The manual says that the quantities may change during production.

The backbox has a 128x32 dot-matrix display. The 14-block LED board 520-5250-14 shows fourteen 5x7 poker cards through the playfield, two rows of seven. PinMAME publishes them as displays 1-7 (upper row, left to right) and 8-14 (lower row). Do not flatten their pixels into matrix lamps.

## Where the places come from

The factory location drawings confirm 129 of the 129 table placements they can check: every numbered box on DR.5/DR.7/DR.9 was transcribed independently, each page was fitted against its jet-bumper and flipper-pivot controls and against its other boxes, and a placement validates when its own box lands within 0.07 normalized under both fits (`tools/seeds/stern/world-poker-tour-2006-callouts.json`). 6 placements are left out of that check because their box stands away from the part; the register below confirms them. Switch and lamp places are the table's own objects: the spinners `sw8s`/`sw43s` (the trigger `sw43` has no handler), bumpers `Bumper1b`-`Bumper3b`, the sling walls and the kicker `LaneKicker`. A coil's place is the part that it moves: flipper pivots, `BallRelease`, `LaneKicker`, eject hole `sw49`, `LeftPost`, bumpers and slings; Q2 shares SW23's point, and Q5-Q8 use the mean of their bank's targets. Flashers Q22/Q23/Q25/Q31 use the bulb-size lights `f22b`/`f23b`/`F25a`/`f31b`.

The register (`tools/seeds/stern/world-poker-tour-2006-register.json`, `tools/world_poker_tour_register.py`) measures the rest and checks each result on a second, independent page:

- The 24 G.I. sockets of the playfield, the Deal Again insert, and the openings of SW14 and SW41 are holes in the archived table's picture of the drilled board. The drawing of the underside (PDF p.125) and a photograph of a stripped board show them within 0.006.
- The fourteen card displays and the bumper, spinner and flippers that the callout check leaves out are the table's objects; the stripped board or a drawing that shows the part itself confirms each.
- The trough levers SW18-SW20 are read on the stripped board, 120 table units below the surface, the depth that puts SW20 on the drawing of the underside. The other two then lie within 0.005 of the drawing. SW18 lies just outside that drawing's controls, but inside the photograph's. SW21 and SW22 share Q1's place.
- Everything on the back panel stands at y 0.057, the panel's face on the plan (PDF p.11). Its x comes from four photographs of one machine, and the factory drawings of the panel put each part within 0.007 of it. With every read and the lens at their worst, the two stay within 0.016 (`panel-gi-7`). The photographs show one machine from above; they were taken with one phone and share one lens. The transfer trough stands behind the panel; its place marks the right-hand opto board. The drawn post of Q32 stands in front of it, at y 0.094.
- SW54 is the middle between its two boards on the ramp's hood, from the same photographs. With every read and the lens at their worst it moves 0.010. The gate SW44 is the table's object; the photographs put it 0.006 away and the plan 0.010.

No position rests on one drawing alone. The report lists every figure, and names the parts that would pass their limit if the lens were 5 % off, more than the photographs' controls allow.

## What is not settled

Two pages give Q32 coil 26-1200, its assembly sheet 25-1240. Either moves the same post, so nothing waits for the answer; the sleeve of an installed coil would give it.

## Evidence

- Factory PDF SHA-256 `4cf31702805e75d37aef1c0c1624426000fec6cabf71a47e27691f5d5f8b6d01`; hashed excerpts are in `evidence/excerpts/stern/`.
- Pinned known-working script SHA-256 `d44738c5fa4693a8b096f226399f3ea2f81c985a1e780c33d012acf7d2bc390a`; retained 2018 VPX SHA-256 `baa4e6e2ec618ed667afc397dea2ee6cdc5c444f811395b42dd537cfec98c443`.
- Pinned native DLL SHA-256 `ddee814f9dd321d03f7e6978f93096fe830e029e61d0399846e7e44428b7ce4e`; wpt_140a traces: switch sweep SHA-256 `ca1c44f2f70bbb30c5970b2bdb34f5900ff066c76ad41c1eda197548e28b6eab`, first Switch Test `b556e88286de5212d1cde8ae326f1436717251486103215fbbff4b82bd57f28f`, Single Coil Test `1b31464a14146bdb93f0afa7999cd42e61a3ee725f8a72d260e1ca458489800a`. ROM archive SHA-256 `b4f98abae8cecb80a603285357c39688182b90ef376c46c80de5facb4e302463`.
- Photographs, crops and readings: `review-artifacts/stern.world-poker-tour.2006/session-20261225`.
- Stern service bulletins 163, 164 and 165 SHA-256 `da0f791a94e0c02cac1ad7288d41dcbc4da916232be42c8e756e3e70b350ae49`, `b7d0f5274dd0477f727a8f4fa0d7388821f826f112b2267a3d7b2bfc3c5ecb28` and `40cf83f3109c7adcdfffebebaa16022f18597da12ebcbcfcee3b7f601fbe042c`.
