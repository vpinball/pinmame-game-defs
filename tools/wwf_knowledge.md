# WWF Royal Rumble (Data East, 1994)

Coverage: **partial**. Production widebody game, model 500-5523-01, IPDB 2820,
OPDB G57y6-MLej6. All 64 matrix inputs, service controls, eight flipper-column
positions, 64 matrix lamps, 50 exposed solenoid slots, backbox display and the
mechanisms below are enumerated. What is missing is the confirmed place of 23
devices on raised parts, in the ball trough and on the back panel, and of a few
bulbs. The last section lists them.

## Identity and variants

IPDB's retained machine page identifies production from April 11 to June 17, 1994.
Pinned PinMAME 46e1a01a groups wwfr_106 (CPU 1.06 / display A1.02), wwfr_103
(CPU 1.03 / display wfdisp0.400) and wwfr_103f (CPU wwfcpuf.103 /
display wwfdspf.101). US 1.06 uses wwfcpua.106/wwfdispa.102; US 1.03 uses
wfcpuc5.512/wfdisp0.400. All share wfsndu7.512 and wfsndu17/21/36.400. Their game-data
initializer, GEN_DEDMD32, 128×32 display, DE2S sound hardware, FLIP6364 and printer
flag are shared. All three sets' members match the source's SHA-1 and sizes.
The French CPU/display archive was acquired from archived IPDB and assembled
externally with unchanged shared sound members from the authorized local set.
All three variants completed isolated switch, lamp and coil sweeps.
No physical hardware override is established for those firmware revisions.

IPDB documents early art/plastic variations, a test game with three lower-playfield
magnets, and an earlier narrowbody whitewood. Those are not folded into the
production inventory. The magnets left traces in production: the Backbox Wiring
Diagram still names the wires of CPU outputs 37–39 "DATA LINE TO PRINTER &
MAGNET", the schematic calls the flash lamps of drive 1R "(MAGNETS)", and some
playfields have the three round recesses underneath and two unused connectors in
the harness. One of the game's programmers says that the magnets were removed. The
coil list, the ROM's coil test and three photographed undersides show none, and no
catalogued ROM drives the lines. `printer-connector.md` and `owner-photographs.md`
have the details. IPDB's recollection about possible Japanese cabinet magnets is
uncertain and supplies no production device or emulator binding.

## Evidence and authority

The complete English manual is retained externally, SHA-256
28764502c13c3db27dce6ea619bc5a0dea7a39c348d0d1844fb999a6667f62db. It has 90 scanned
pages and no text layer. Every page was rendered at resolution derived from its
embedded scan and OCRed through lossless native-pixel tiles using Windows.Media.Ocr.
OCR is a search aid. The factual excerpts under
`evidence/excerpts/data-east.wwf-royal-rumble.1994/` were visually checked by the
project curator. They preserve full switch/lamp/coil/flipper regions, blank and
unused cells, connectors and transistors, shared headings and printed disagreements.

The exact authorized table from `Tables Archive` is retained and extracted with
vpxtool git:v0.33.3. Bounds are 1093×2162 VPU, x left→right and y rear→front.
Its embedded script selects wwfr_103, loads de.vbs, uses HandleMechanics=0 and
HandleKeyboard=0. The extraction manifest's game label wwfr_106 identifies the
family's representative, not a claim that this table selects 1.06. The retained
table's own script, rather than similarly named corpus files, supplies its bindings.
Related scripts are ancestry evidence, not independent corroboration. The 1.10
corpus file has duplicate SW26_Hit declarations; the retained table is checked
separately. No claim of a new interactive VPX playtest is made in this session.

The newer VPU7733 2.0.3 VR release is also retained with its original ZIP and
1,482-file extraction manifest. Its embedded script selects wwfr_106; the public
page's wwfr_103 entry is stale metadata. HauntFreaks and 32assassin explicitly
describe ancestry from the 2017 table, so matching geometry only supplements
that source. The corrected parent inventory records scripting32assassin,
HauntFreaks and manufacturerDataEast. No acquisition timestamp was captured:
the source-page mtime and download-completion mtime are disclosed as file metadata.
Reuse requires author permission; table, script and artwork remain external.

The raw LibPinMAME traces and DMD frames are external. Fresh isolated state is used
for each run; exact visually read title bands checkpoint Active Switch Test,
Lamp Test and Cycling Coils. Unknown title frames match nothing. Public host writes
are stimuli, never ROM observations. The ROM's displayed names and output changes
are retained as separate observations with pixel hashes. No trace proves a socket
location, contact construction or physical fitment merely by toggling.

## Controller contract and physical wiring

The manual's N.O.–COM diode circuit and uninverted PIA switch-row read establish
the ordinary matrix contact convention. Public 1 is a closure; the zero per-game
inversion mask must not be reapplied by a consumer. No opto is fitted in the
documented trough: it has six subminiature contacts and a seventh release contact.
TAG is switch 62, separate from the Extra Ball button 8 and the shooter contact 16.
The VR corpus script reverses only one of its TAG key paths; that is not hardware
polarity evidence.

Drive the flipper buttons at public 84 (left) and 82 (right). PinMAME copies them
into 63/64 on every update, so writing the matrix copies directly is ineffective.
It synthesizes pairs 45/46 right and 47/48 left from button state while 23 enables
the flippers. Those pairs are simultaneous virtual states, not measured winding
timing or four independent flipper drives. The hardware has four flippers on two
SSFB boards, with distinct lower and upper coils, 50V DC power and 8V AC hold.
The retained table moves both same-side flippers together. Its upper-column writes
cannot supply independent upper-flipper state to this ROM.

The A/B relay is solenoid 10. Drivers 1–8 switch between left coils and right
flash circuits 25–32; they are not independent physical transistors. The game's
own Cycling Coils observations pair 17–22 with left/bottom/right turbo, left/right
sling and upper-right diverter, respectively. This is specific to WWF: the
Data East special-line permutation is not sequential and no invented SP1–SP6
aliases are introduced. 23 is game-on/auxiliary enable, 24 and 33–36 are gaps,
37–44 expose the printer byte, 45–48 are synthetic and 49/50 are simulator/reserved
slots on a game with no simulator. WWF declares no custom outputs at 51 and up.

General illumination is the relay-controlled circuit at 11, not a GI callback.
The relay is off in play and darkens the lamps when it is energized. It is on the
power supply. The playfield has two of the strings, YEL/WHT-YEL and VIO/WHT-VIO.
Photographs show the feed wire at only some of the sockets, so the 33
sockets in the board are placed without naming their string.
The complete physical chart identifies 14 and 15 as unfitted even though a coil
test may sweep their drivers. A pulse is not fitment evidence.

Each flasher circuit includes backbox insert-panel bulbs as well as playfield bulbs.
All eight circuits fit four bulbs each, 32 No.89 bulbs in total. The 8R chart
misprints one playfield and two insert bulbs, while its own schematic draws four
and labels two playfield/two insert, the socket parts table lists 32 bulbs, and the
ROM prints “2-INS 2-R/UPPER”. The definition follows those agreeing regions and
preserves the literal chart misprint. The manual chart calls Q30 PPB while its
schematic draws CPU; VUK assembly pages specify 24-940 where the coil chart says
23-800, and the right-VUK contact part also differs. These are part/wiring notes,
not unresolved semantic conflicts.
ROM service descriptions are functional labels, not a physical socket survey:
for example output 27 says 3-INS/1-MACHOMAD while the manual schematic and chart
specify two playfield/two insert. The total agrees; the manual controls fitment.

PinMAME's DIP bank 0 is one jumper, W7 in its source and J8 on this CPU board. The
manual lists it as installed, so the line is grounded and reads 0. All three CPU
members have identical reviewed reset, PIA setup, IRQ and fatal-blink regions. The
normal setup writes DDRA=$FF, so the 6821 direction mask removes the jumper's line
from every read. Leave the bit at 0.

Public 37–44 are the CPU board's printer port, PIA2 port B, on connector CN3. Only
an external printer hangs on it. Each of the three CPU images holds two stores to
the port: the start-up write to its direction register, and the printer helper's
write, which waits until the printer has raised CA2. Stock s11 supplies no CA2
input, so the helper times out and the lines stay 0. `pia2-static.md` and
`tools/wwf_static_evidence.json` keep the compact facts; the original 23-file
analysis stays external and immutable.

## Ball paths, mechanisms and physical behavior

Six free balls start in the trough; a separate captive ball is permanently on the
playfield. The table initializes trough switches in 14→9 order, feeds a release
station on 15 with output 1 and ejects it with output 2. Physical lock-ball cam,
trough release and shooter auto-launch are separate assemblies and actuators.
The shooter contact is 16 and output 3 launches the ball. The script's plunger key
operates TAG, so do not invent a manual-plunger switch from that key name.

Output 4 ejects the upper-ring saucer at 28. Output 5 is the right VUK detected
at 20 and sends the ball into the wire ramp. Left/middle scoop balls pass under
trough switch 39 before reaching contact 40 and output 6's VUK. The script's
destroy/create transfer and 200 ms pulse of 39 approximate the subway. They are
not a measured ball travel time. Preserve contact occupancy and ball motion;
do not wire a reset/eject coil directly to a ball contact.

The lower four-target D-A-E-D bank has contacts 21–24 and common reset 7; the upper
WWF bank has 30–32 and reset 9. Target-down contacts stay closed until their common
lift restores them. The two three-standup TAG banks use 33–38, and the captive-ball
contact is 47. The manual's generic two-target-bank parts are shaded as not fitted.

There are three diverters: rear panel 12, upper left 13, upper right 22. Each has
a coil, plunger/linkage, paddle and spring, and no enumerated position sensor.
The table follows the output's level at the rear and the left one.

The right paddle closes the gap between the ring and the outer lane at rest: it
continues the ring's rear guide to the right. Photographs of two machines show it
so, one of them without power. The coil swings it into the ring and opens the gap,
so that a ball coming up the EXIT lane leaves the ring for the outer lane. The ROM
holds output 22 on: from the completion of the upper drop bank until just after
ramp switch 42, and again after switch 28. The retained tables ignore the output's
end and flip the paddle on every new pulse instead. Follow the output. The angle of
45 degrees and the speed are the table's.

The shaker is a cabinet motor at 16 with no position sensor; the script comments
out its callback, while the manual and coil test establish it. The cabinet knocker
is 8. The three turbo bumpers and two slings use local contact physics plus
ROM-controlled auxiliary coil outputs; PinMAME does not synthesize them through
ssSw. Starts and resets initialize raised targets and the six-ball stack in the
retained recreation. Contacts remaining occupied after an eject/reset indicate a
jam or failed transfer; no unsourced universal timeout or mechanical speed is imposed.

## Spatial audit and remaining work

The positions come from photographs of bare boards, of assembled playfields and of
undersides, fitted to the table's picture of a real bare board. A position counts
as confirmed when a second picture agrees. `spatial-method.md` describes the
method, and the report under `reports/spatial/data-east/` lists every position,
its check and the open ones.

The bumpers: the front one is switch 50, coil 18 and lamp 62, the rear right one
switch 51, coil 19 and lamp 63. The coil and lamp drawings, the ROM's tests and its
reaction in play agree, and an underside shows the wire of switch 50 at the front
bumper. The manual's switch drawing on printed page 29 and both tables have the two
exchanged.

Lamp 17 is the triangle under the coffin, and the round IN THE RING window belongs
to flash drive 2R. Both tables have those two exchanged. Lamp 14 is the middle
START MODE window and lamp 46 the left one, as the ROM's lamp test says; the names
in the manual's lamp matrix are the wrong way round.

`tools/wwf_lighting_audit.json` and `tools/wwf_places.json` keep the first audit of
the two tables' light objects. Neither the tables' illumination collections nor
their flash lights stand for sockets, and only places that the photographs do not
settle still come from them.

IPDB identity/manual and Pinside's full 29-image archive were checked. No whole
manual, photograph or community table is committed. Their copyright remains with
the original owners.

Concrete blockers remain:

- Trough switches 9–15 and coils 1 and 2 hang below the board, so photographs of
  the underside show them shifted. A photograph from straight below with the
  board's front edge, or the removed trough beside a ruler, would settle them.
- Ramp gates 41, 42, 43, 44 and 58 and the captive ball's switch 47 are placed by
  the table alone. Two sharp photographs from different sides, of two machines,
  would settle them.
- Coil 12's paddle stands on the back panel, and coil 13's shaft in the ring's
  board. Photographs of the back panel from straight ahead, and of the ring from
  below with the diverter fitted, would settle them.
- Raised lamps 13, 45, 48, 52, 53 and 54 stand on signs, on brackets and at the
  ring. Their places rest on the table, on one photograph or on one machine.
- The third bulb of flash drive 6R was not found, the three bulbs of drive 7R share
  one window, and the illumination bulbs on plastics, on the ring and in the
  spotlights are not placed.

Normal-play probes must wait for the start presentation before transferring the
exit-most trough contact 14 to release contact 15 and shooter contact 16. Earlier
successors changed occupancy during that presentation and are diagnostic only.
Successful successors on all three variants establish switch 49/50/51 → coil 17/18/19 and
19/27 → 20/21, plus cabinet 82 → simultaneous synthetic 45/46 and 84 → 47/48.
Host ball transfers remain stimuli, not observations of a simulated mechanism.
The French default pricing needed ten coin6 pulses before Start; the earlier
two-coin French probe remained in attract and proves no normal-play response.

The deterministic curator reproduces the definition, identical seed, this note and
spatial report. Tests pin excerpts, source roots, retained bytes/manifests, topology,
addresses, title checkpoint behavior, coordinates and fail-closed partial status.
