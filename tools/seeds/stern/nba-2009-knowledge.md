# NBA (Stern, 2009)

Coverage: **partial - the complete public I/O inventory, its names and wire colours, the firmware family and the parts book's construction facts are recorded; the coil chart, the pop-bumper sides, the timing of every mechanism and four fifths of the placements are settled. Two small mechanism facts and the places listed under "What remains" are still open.**

## Identity and evidence precedence

This is the 2009 Stern S.A.M. machine (IPDB 5442, OPDB `G5K19-MBRlz`, designed by John Borg) with a 128x32 dot-matrix display, two flippers, three pop bumpers, two slingshots, a 3-bank (M-V-P) drop target, a captive ball, a motorized spinning disk and the Magna-hoop basket. All five pinned `nba_` drivers (root `nba_802`, clones `nba_801`, `nba_700`, `nba_600`, `nba_500`) are U.S.A. English firmware revisions of this one machine: pinned PinMAME initializes them identically (`INITGAME(nba, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_NO_AUX)`), and their switch, coil and lamp tests draw the same frames pixel for pixel and fire the same public outputs.

Stern's only public NBA document is a partial manual: the Blue Pages (major assemblies and ramps) and the Pink Pages (parts identification) of the parts book, 33 scanned pages without a text layer. It has no switch, lamp or coil table, no location drawings and no schematics. The ROM's own service tests, run in the pinned LibPinMAME harness, are therefore the naming source for every address and the source of the wire colours, and the parts book supplies part numbers, quantities and assembly topology where it prints them. One page of the full manual that came with the machine is known from an owner's photograph: page 8, the coil chart with its wiring and the coil location drawing beside it. Pinned PinMAME `sam.c` is the emulator contract. The retained VPX table (Bambi Plattfuss, v1.2, 2020) gives the coordinate frame, one of the checks on each place, and controller-facing pulse/hold behaviour; the project has not verified it as known-working.

## What the ROM tests settle

On a fresh NVRAM the S.A.M. service menu is reached with the Back key and Select presses; the switch, coil and lamp tests then name every address:

- **Switches.** Holding public 1-64 in turn, the switch test prints the ROM's name and the drive/return wire colours (drive by run of sixteen: GRN-BLU, GRN-VIO, GRN-GRY, GRN-WHT; return by position) and the generic `SWITCH #n` for the addresses the game does not use (17, 38-46, 48-64). The public number is the ROM's number, and a held public input is the ROM's active reading, so the public matrix is active-high: pinned `samswitch_r` complements the word on its way to the CPU. `physical.normally_closed` is false for every matrix switch, including the optos (11-13, 21, 22, 33, 34), which read closed while blocked.
- **Dedicated switches.** The test names public 65-69 (five coin slots), -7 (tilt pendulum), -6 (slam tilt), -5 (ticket notch) and the left and right flipper EOS bits D-10 and D-12. Holding a flipper button (84 or 82) shows its EOS, because `samswitch_r` copies the button bit into the EOS bit. No upper flipper is fitted, so D-13 to D-16 carry only generic names. The parts book prints D-10 and D-12 beside the flipper's power (EOS) switch 180-5149-00, a normally closed contact.
- **Coils.** The Single Coil Test steps Q1-Q32 and skips Q24; for each it prints the name and the power/control wire colours, and Select fires the public solenoid whose number is the transistor number. Q6 (spinning disk motor) fires public 6 and 22 together; Q22 alone fires 22. Q24 (OPTIONAL COIL) fires nothing in the test but is pulsed for about 130 ms once per inserted coin, as a coin meter needs; the coil chart prints OPTIONAL (e.g. COIN METER).
- **Lamps.** Stepping the Single Lamp Test lights public lamp *n* at selector position *n* for all 80 positions, with `NOT USED` for 8, 11, 29, 34, 38, 53, 55, 56 and 65-80. Wire colours follow the matrix: the first by position within each row of eight, the second by row.
- **Power-up and start.** GI 0 comes on at power-up, each coin pulses public 24, and Start pulses the trough up-kicker Q1.

## Public solenoid 33

Pinned `sam.c` gives only `nba_802` a fast-flip RAM address (`0x010609be`). Its VBLANK handler publishes public solenoid 33 while that word is 1. A diagnostic re-run of the gameplay probe that polled both the word and `PinmameGetSolenoid(33)` shows them turning on about 40 ms after Start and staying on through play. The pinned LibPinMAME build never reports it through `OnSolenoidUpdated`, though, so the retained harness traces carry no event for it (the same build also drops it for Family Guy, whose older-build trace has it). A consumer must poll public 33 to see it. The other four drivers have no fast-flip address, so 33 stays 0 on them. The retained table uses the core `InitVpmFFlipsSAM` fast flips, which hang off `SolCallback(33)`.

## Ball transport

Four balls rest in the trough assembly 500-6318-24-ND on micro switches 18, 19 and 20 and on the opto beam 21 at the up-kicker end; 22 is the jam beam above it on the same dual opto boards. Q1 lifts the right-most ball into the shooter lane (switch 23). The player plunges it with the ball shooter, or the autoplunger Q2 fires it. The ROM does not fire the autoplunger while the first ball sits in the shooter lane; in multiball it does, for about 0.13 s, and raises the orbit post Q21 with it. Treat each trough position as sustained occupancy and the up-kick as the only way a ball leaves the stack.

## Playfield mechanisms

The times below come from two probes of `nba_802` whose switches follow the order a ball reaches them (`evidence/runtime/sam/nba-nba_802-mechanism-probe.json` and `nba-nba_802-diverter-probe.json`).

- **Three shots at the hoop.** A ball can fly at the backboard from the left ramp, from the left eject and off the lift flap of the right ramp. For each the ROM switches the basket magnet Q3 on for 0.6 to 0.8 s: about 0.1 s after the left ramp opto 33, about 0.1 s after Q4 has thrown the ball, and about 0.1 s after the right ramp's entrance 8. The magnet holds the ball at the backboard and drops it through the hoop past opto 34 when it lets go. The time does not depend on opto 34: a basket during the magnet's hold, after it, or no basket at all leaves it unchanged.
- **Left eject (switch 35, Q4).** About 1.3 s after a ball has closed switch 35 the ROM fires Q4 for about 0.12 s and the kicker throws the ball through the air at the hoop, the free throw of the designer's note. It is the parts book's 40-degree long-throw kicker 500-7157-01. The parts book has two ejects; its 30-degree one carries the 24-940 coil that the chart gives to the right eject. The chart prints a 26-1200 coil here, the parts book 27-1400.
- **Right eject (switch 9, Q20).** The 30-degree eject 500-6511-01-ND with the micro switch 500-6520-01. The ROM shows its award first and fires Q20 for about 0.2 s, 0.8 to 5.7 s after the ball arrived.
- **Magna-hoop.** Assembly 500-7162-00 carries the magnet assembly 511-5221-00 behind the backboard plastic (IPDB photo: "Electromagnet Behind Hoop Backboard").
- **Lift flap of the right ramp (Q12).** The ROM calls Q12 BASKET DIVERTER. It is the up post 500-7161-00 ("UP POST ASSEMBLY - LIFT RAMP - NBA") under a flap in the plastic ramp, in front of the hoop. The ROM fires it for about 0.75 s about 0.04 s after every ball at the ramp entrance 8, on all 40 retained shots. The raised flap throws a fast ball at the hoop; a ball that does not fly runs on along the ramp and past the exit switch 37 on the left.
- **Ramp diverter (Q5).** The lever 515-6596-00-A9 at the end of the plastic ramp, behind switch 37. It chooses between the left return lane (25) and a wire ramp that crosses the playfield to the right return lane (28). The retained table sends the ball left while Q5 is off and across while it is on; no second source confirms which way the lever rests. The ROM never fired Q5 on the 40 retained ramp shots, only once for 1.56 s in a ball search, so a recreation sees the rest position nearly always. Which mode uses it is not known.
- **Orbit up/down post (Q21).** A post at the rear edge of the orbit that stands up while Q21 is on. The ROM raises it for about 6.2 s when the ball leaves the shooter lane, so the plunged ball stops there and drops into the pop bumpers, and for about 3.2 s with every autoplunger shot. It also rose for 3.3 s on the first left-orbit shot of the retained probe, not on the later orbit shots in either direction.
- **M-V-P drop targets (switches 13, 12, 11; Q7).** Three targets on the slotted opto PCB 520-5252-03 of assembly 500-7029-03-00; a target's switch reads closed while it is down, and Q7 raises the bank. The ROM fires Q7 for about 0.13 s about 0.05 s after the third target went down, runs the shaker Q8, and repeats the pulse about every 0.25 s for as long as the switches still read down. Lamps 57-59 spell the letters.
- **Spinning disk (Q6 motor, Q22 relay).** Assembly 500-7144-01 with motor 511-5190-00 and disk/hub weldment 515-7714-00 under an art pad in the centre of the playfield. The motor has a relay, 190-5004-00 (assembly 511-5211-00). The ROM switches Q6 and Q22 together, within 0.02 s, in every retained run, so the disk only starts and stops. It starts with the first pop-bumper hit and ran for about 8.2 s. The retained table turns it clockwise as the player sees it; no second source gives the direction or the speed.
- **Captive ball (switch 10).** One ball in its own lane on the upper left, beside the steel ramp, in front of the stand-up target of switch 10; flash Q30 and lamp 22 belong to it.
- **Pop bumpers (switches 30-32, Q9-Q11, lamps 60-62).** 26-1200 coils, stack switches 180-5015-04 and white LED modules 112-5024-08. Each switch fires its own coil and lamp, and every hit also runs the shaker Q8 and flashes Q31 (three lamps). The ROM names 31, Q10 and lamp 61 LEFT and 32, Q11 and lamp 62 RIGHT, and the coil location drawing of the machine's own manual draws 10 on the left bumper and 11 on the right one. The parts book's bumper page prints left and right the other way round (`LAMPS 60 (TOP) 61 (RIGHT) 62 (LEFT)`), which is a misprint. The retained table's bumper objects follow the parts book: its `sw31` is the right bumper.
- **Slingshots (switches 26, 27; Q17, Q18).** Assembly 500-5849-00-ND, 23-800 coils, two stack switches 180-5054-00 per side; each hit also flashes Q32.
- **Flippers (Q15, Q16).** Left assembly 500-6543-15-ND (23-1500), right 500-6543-05-ND. The chart of the machine's own manual prints a 23-1500 coil for both; Stern's later parts book prints 23-900 for the right one. Each has an EOS switch on D-10 / D-12; single-stack cabinet switches on D-9 / D-11.
- **Optional devices.** Q8 SHAKER MOTOR (OPTIONAL), which the parts book does not list, and Q24 OPTIONAL COIL (see above).

## Lighting

Lamps 3-64 are the playfield inserts the lamp test names; 1 and 2 are the start and tournament buttons; 60-62 are the bumper LEDs. The flash lamps are solenoid outputs that pinned PinMAME types as #89 bulbs: Q13 backboard (two lamps; the chart's X3 does not fit the parts book's five sockets), Q14 left ramp (two), Q19 basketball (three), Q23 left side, Q25-Q28 ramp and eject arrows, Q29 right side, Q30 captive ball, Q31 pop bumpers (three) and Q32 slingshots (two). The back panel 500-7160-00 carries the basketball, five #89 socket and bulb assemblies 519-5101-00-HF and seven clear sockets 519-5000-00-HF. Q25-Q28 and Q30 shine into the inserts of lamps 23, 26, 27, 30 and 33. Lamp 36, the wide NBA FINALS insert, has two sockets. PinMAME publishes one aggregate G.I. channel: 34 lamp holes in the playfield, the seven clear lamps of the back panel and two spotlights above the slingshots. No source shows which bulbs share a string.

## Spatial placement

`tools/nba_register.py` fits eight flat pages into the retained table's frame: the table's picture of the drilled playfield, the coil location drawing, three undersides and three playfields photographed from the front. Further photographs of three machines place the parts above the playfield by their sight lines. A place counts as validated only when another page, whose controls enclose it, or the table's own object confirms it within 0.025. The report `reports/spatial/stern/nba-2009.json` gives every figure.

- The switches of the slingshots lie up to 0.05 beyond the controls. They count because photographs of two machines agree within 0.006 and controls held out over a wider gap stay within the limit.
- The targets of each bank stand at equal steps along the bank's slot. The slot of the drop targets is confirmed by the coil location drawing, the two stand-up banks by photographs.
- The opto 33, the entrance gate 8, target 47 and the four domes of Q23, Q29 and Q32 come from sight lines and the table's objects.
- Coils are placed at the part they move.

## Retained table modelling (not machine facts)

The table's lights F14a and F14b stand on two G.I. holes; the coil location drawing shows the two sockets of Q14 under the steel ramp. The table pulses the trough jam opto 22 as a ball is served, where a physical beam stays blocked while a ball sits in it. It comments out or leaves empty its callbacks for Q8-Q11, Q17, Q18 and Q22, so its bumpers and slingshots kick from the table's own hit events rather than from the ROM's coil outputs, and it has no shaker or disk-relay binding.

## Variants

`nba_802` (V8.02), `nba_801` (V8.01), `nba_700` (V7.0), `nba_600` (V6.0) and `nba_500` (V5.0) are firmware revisions of one physical machine. Only `nba_802` publishes the synthetic game-on solenoid 33.

## What remains

- The places of two of the three pop-bumper flash lamps Q31. Two undersides show one socket at the amber insert behind the top bumper; the coil location drawing prints 31 once, between the left and the right bumper. Tracing the BLK-VIO wire on a machine would settle them.
- A second source for the places of the back-panel lamps (Q13, Q19 and seven G.I. lamps), the trough switches and optos, the trough coil, the shooter-lane switch, the basket magnet and opto, the spotlights, the posts of Q12 and Q21, the diverter lever of Q5, the rear lamp of Q14, the lamp of Q30 and five G.I. lamps (emitters 11, 12, 13, 17 and 25).
- Which way the ramp diverter rests, and which way and how fast the disk turns. An owner can see both in a minute: the diverter with the machine off, the disk in the coil test (#6).
- The G.I. strings, the lamp connectors, and the contact types of the lane switches and the left eject switch.

## Sources

- Stern Pinball, NBA partial manual (Blue and Pink pages), `NBA-Manual.pdf`, SHA-256 `f74e8c1c8ad5c724d51b8f472b9163ee2f5de685558f99686863e35e4d268243`; transcribed in `evidence/excerpts/stern.nba.2009/manual-blue-pages.md` and `manual-pink-pages.md`.
- Page 8 of the machine's own manual, photographed by an owner (Pinside), transcribed in `evidence/excerpts/stern.nba.2009/coil-chart.md`.
- Photographs of five offered machines (Pinside market), retained under `review-artifacts/stern/nba-2009/placement-20261226/`.
- The ROM's switch, coil and lamp tests on all five drivers, transcribed in `evidence/excerpts/stern.nba.2009/rom-service-tests.md`, with runtime summaries under `evidence/runtime/sam/nba-*.json`.
- The fast-flip diagnostic, `evidence/excerpts/stern.nba.2009/fast-flip-diagnostic.md`.
- Pinned PinMAME `src/wpc/sam.c` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`.
- IPDB 5442, retained as the Wayback Machine's 2024 capture.
- `NBA (Stern 2009).vpx` v1.2, SHA-256 `ae322910ad7f74f984e0216c5bf05cd0984ab727bff455f13992d5afb708eb58`, and its embedded script.
