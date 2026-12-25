# Stars (Stern 1978)

Coverage is **author-ready**. The addresses, wiring, displays and mechanisms
come from the factory manual and runs of the original ROM. Photographs of the
bare and the wired playfield, and the manual's location drawing, give the
positions. The spatial report is `reports/spatial/stern/stars-1978.md`.

## Identity and variants

Stars is Stern Electronics model 103, March 1978, IPDB 2366, OPDB
`GrXEW-MDEwr`. The retained [IPDB record](https://www.ipdb.org/machine.cgi?id=2366)
and factory CAT. NO. 12G-5-103 agree. Its physical controller is MPU-100,
not MPU-200: pinned `stgames.c` declares `GEN_STMPU100`, `dispst6`,
`FLIP_SW(FLIP_L)`, no auxiliary lamps, and `SNDBRD_NONE` for every set.
It has four mechanical chime channels, not an electronic sound board.

The pinned family contains `stars`, `starsfp`, `starsb` (MOD rev.103), and
`starsb7` (rev.103 seven-digit conversion). The factory and Free Play sets
use six-digit player displays, starting in controller memory at 2,10,18,26.
Credits and ball/match use two digits each, at 35 and 38. The seven-digit
driver instead starts at 1,9,17,25, with seven characters of CORE_SEG87F;
its overrides do not silently turn factory six-digit displays into seven.
The extra 128x32 display callback in the retained harness is PinMAME's
synthetic segment-to-DMD rendering, not another physical display.

The original and Free Play ROM archive members were checked against the
pinned SHA-1s. The two community sets are absent from the authorized library.
Their game data in PinMAME is that of the factory set, `starsb7` apart from
the displays, so the inventory of this record holds for them; their rule
changes are not described here. Factory Bulletin 7 requires paired P3/P4 or
paired P3A/P4A ROMs, replacing both together. Its file/discovery label says
July 7; the rendered bulletin actually prints JUNE 7, 1978. The A pair and
tournament modification mentioned in source are not separate supported
drivers at this pin.

A retained vendor-hosted readme for related STARS#103 seven-digit alpha
firmware describes DIP25 becoming Free Play, four replacement score
displays and MPU A4 J1-7 distribution to display pin12 (pin11 for Stern),
leaving credits unchanged. It reports PinMAME-only testing and a v72
stack-top fix. Its STARS103_7X filenames differ from pinned STARS_72.U2/U6;
similar version names do not verify byte identity. These are attributed
leads, not silently applied clone behavior or a proven physical conversion.

S25 selects two/four player operation; IPDB describes a two-player
backglass and says the third/fourth displays likely were omitted. That
qualification is not proof of the display fitment of any particular unit.
Bulletin 8 requires S27 ON for multiplayer, superseding the manual's N/U.
These are option-bank ordinals, independent of playfield switch 25 or 27.

## Controller and physical input contract

Use public state as PinMAME delivers it. The MPU-100 matrix is unmasked,
uncomplemented and normally open: public 1 is closure. Its cabinet map is
coins 9-11, Start 6, Tilt 7, Slam 16. The two normally-open tilt contacts
(pendulum and roll cage) share 7; generic Bally ball-roll-tilt address 2 is
unfitted. Keyboard handling can overwrite these cabinet inputs. The
retained traces use direct writes, with keyboard/mechanics disabled.

All 1-40 appear by their own number in the ROM switch diagnostic, including
factory N/U positions. The sweep of 41-48 and 81-88 shows no numbered
response. Lower generic flipper buttons 82/84 still publish synthetic
right 45/46 and left 47/48 while public 19 is enabled. They do not reach
the ROM matrix. Both outputs of a pair rise together for the full closure;
they measure neither winding current nor physical EOS time. Only one
physical flipper exists per side; the duplicate callback adds no coil.
The real normally-closed EOS contacts are separate physical direct inputs.

Self-test -7 drives PIA CA1; CPU diagnostic -6 drives NMI. The factory
Figure3 MPU S33 button is represented by the -6 record, with an explicit
S33 alias and quantity one. The pinned hardware-backed CPU-diagnostic
branch explicitly reads lisy35_get_SW_S33 on that same NMI route. The
adjustment instructions use S33 to clear selected bookkeeping/high-game
values; that does not promise an unconditional bookkeeping-clear API.
Sound diagnostic -5 has no selected sound board on this chime game.

Several contacts share an address:

- Switch 25 has seven 10-point leaf contacts behind the rubbers.
- Switch 15 has the two star rollover buttons.
- Switches 36 and 37, the slingshots, each have a contact behind either end
  of the rubber, with the kicker arm between them.
- Switch 16 has three slam contacts: coin door, tilt board, and a weighted
  leaf switch on the underside of the playfield, left of the left flipper.

The spinners work long leaf switches below the board. The leaf reaches the
spinner's wire through a hole beside it, and this hole is the position of
switches 1 and 17.

## Outputs and recreation behavior

Printed coil-test order differs from the public selector. The retained ROM
test displays each factory number as it fires; the complete pairing is
preserved in the compact runtime evidence. Public coils 1-4 are chimes,
6 knocker, 7 outhole, 9 left bank reset, 10 upper/right bank reset,
13 bumper, 14 right sling and 15 left sling. Continuous 18 is coin lockout
and 19 the flipper-enable relay. Momentary 5,8,11,12 are unfitted; their
printed test numbers remain blank, while the decoder and collector paths
establish their public-to-transistor/connector assignments. Continuous
17/20 are also N/U. The service sweep pulses the unused momentary drives;
17/20 briefly rise in the power-up continuous-port initialization.

The native PDF25/26 U2 decoder, traced collector wires, numbered fitted
loads and ROM coil test agree. The complete routes and literal blank cells
are retained in the solenoid excerpt and coil-decoder seed. Engineering
Bulletin9's full CA3081 chart corroborates every momentary stage, including
base16/collector1 for Q1/U1 and Q8/U3. Outhole is Q4 to A3J1-5, not J5.
Additional N/U connector branches on Q2, Q1, Q3 and Q16 have no fitted
loads. Q18 reaches three N/U pins, A3J5-3/A3J2-15/A3J3-9. Q15's collector
drives the on-board relay's terminal8; A3J3-5 supplies terminal7 with +43V.
Source-pixel collector overlays and hashes are retained externally in
review-artifacts/stern.stars.1978/retrace-r2; the evidence seed pins them.

The one ball rests on outhole switch 8. Start with credits fires coil 7;
the host moves the ball into the shooter lane and releases 8. Drain returns
the ball to 8, pays bonus, then serves the next player/ball. The plunger is
manual, with no launch coil or shooter switch in the factory matrix. The
retained script's BallRelease is the shooter proxy, not the physical outhole.
Never describe this single-ball stack as a multiball trough.

Each bank has three individually latched targets and one common reset.
Left order is targets 1,2,3 at switches 32,28,31; upper/right order is
targets 4,5,6 at 30,27,29. A down target holds its contact closed; reset
raises the bank and opens all three. Startup resets both banks. In the
retained gameplay sequence, completing either fires **both** reset coils.
Factory part D-393-3 names the three-bank assembly. Repeated completion
advances double/triple-bonus features, with S24 selecting whether the second
stage needs either bank or both. The third stage can award WOW/extra ball
(S26), the fourth and later special; either bank's center target alone
standing with both side targets down scores 7000. These are ROM rules,
not a direct electrical connection between the two physical reset coils.
No unverified speed, pulse duration, special jam sensor or home switch is
invented; a stuck-down contact can be seen in the ROM's stuck-switch test.

The isolated original-ROM probes pair switch 38 with coil 13, 37 with 15,
and 36 with 14; tilt 7 drops relay 19 and lights lamp 61. Both older local
tables swap the slingshot switch writes. This is a table defect, recorded
on those devices, not an unresolved disagreement about the physical game.
Coil 7 is assigned twice in their script; the last SolOut assignment wins.
The newly supplied bord 1.0.2 table corrects right 36 / left 37 and assigns
coil 7 once. Its optional VR backglass callback instead labels 45 as Match
and 60 as Game Over, conflicting with the traced factory Match 27 and Game
Over 45 circuits. The physical identities follow the factory wiring.

The lamp board has sixty discrete SCR outputs. Public address is
`16*(decoder-1)+selector+1`, selectors 0-14; addresses 16,32,48,64 are holes.
The complete decoder/resistor/SCR/connector transcription must not be
replaced by a sibling game's SCR ordering. 13 of the 60 outputs drive nothing, and 8 others have a second connector pin that carries nothing. These are the 21 pins without a name.
The harness sheet prints seven of them N.U.; the other fourteen are empty on
the photographed connectors, and no insert is left for them.

### Lamp names

The manual's lamp sheet and harness sheets give ten star lamps the wrong
colour. The manual contains a correction sheet for it, `READS` / `SHOULD
READ`, which itself exchanges the names of two lamps: the machine has the
white star on 22 (J1-10, black-white wire) and the special with the white
star on 49 (J3-1, green-red). Runs of the ROM and the coloured inserts settle
all ten:

| Star target | Switch | Star lamp | Special lamp | Colour |
| ---: | ---: | ---: | ---: | --- |
| 1 | 24 | 6 | 1 | purple |
| 2 | 23 | 38 | 17 | green |
| 3 | 22 | 7 | 33 | yellow |
| 4 | 21 | 22 | 49 | white |
| 5 | 20 | 54 | 2 | amber |

The device IDs of these lamps still carry the old colours; use the labels.
bord 1.0.2 binds the five special lamps to lights at the wrong targets, each
one off: its lamp 1 lights the insert of lamp 17, 17 that of 33, 33 that of
49, 49 that of 2 and 2 that of 1.

Eight outputs light two bulbs each: every star lamp lights the star beside
its target and the star of the same colour in the row at the right spinner,
24 and 25 light both outlanes and both return lanes, and 8 lights one bulb
in each rollover button.

### Moving special

A star target lights its star. With all five lit, the special comes on at
target 1 and moves to the next target with every 500-point score: 1, 2, 3, 4,
5 and back to 1. A hit on the target whose special is lit pays it.

### General illumination

Four strings hang on the transformer without any switching, so they are lit
whenever the game has power: 19 bulbs on the playfield (18 in drilled holes,
one in the bumper cap), two strings of eleven on the light panel of the back
box and two bulbs in the coin door. The light panel also carries 15 bulbs for
the 13 back-box lamps: GAME OVER and BALL IN PLAY have two each.
The power-transformer drawing in the manual is still labelled Stingray; only
board-internal facts may be reused from it.

Apply the manual's corrections: starting bonus is 1,000 (not 10,000), star
targets also advance bonus, bumper value depends on three/five-ball option,
S16 controls the hinge-side coin chute, and S15 disables high-game-to-date.
Full identification tables, option summary, corrections, ROM-pair table and
coil-array table are retained as excerpts with the exact source hashes.

## Spatial evidence

The geometry source is bord 1.0.2 (with a virtual-reality room by
Uncle_Paulie), 952.941 by 1976.471 units. The photographs of an unused
playfield, a stripped one and two wired ones agree with its objects within
0.01. Where the table has one object for several contacts, or none, the
position was measured on the picture of the board. Its metadata title says
1977; the machine is of 1978. Its light objects show no bulbs.

Two older 32assassin tables, 0.9.0.4 and 0.9.0.2, are retained for their
scripts. They share one geometry, which the photographs do not check, and
two of their illumination bulbs stand where no board has a hole. None of the
three tables was launched.

The six drop targets rest on the table and the manual's switch drawing; the
photographs show the slot of each bank, which holds the three targets. The
drawings are schematic: they do not confirm the rear rollover button, the
right spinner, the outhole and several coils, which the photographs place.

Original PDFs, native renders, photographs, VPX tables, extractions and raw
traces stay under the external working root and are not redistributed.
