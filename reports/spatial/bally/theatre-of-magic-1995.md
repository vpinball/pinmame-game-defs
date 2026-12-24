# Theatre of Magic (Bally, 1995) spatial review

Status: partial. Every switch, coil, and lamp address is enumerated and the trunk mechanism is fully mapped. Of the 47 placed G.I. bulbs 41 have a proven place and string. light18, the five bulbs and three domes on the back panel and three flashlamps on the playfield stay open. See the promotion decision below.

The matching source is the retained known-working `Theatre of Magic (Bally 1995) 2.4.vpx` at SHA-256 `5f8bb3e0493c408484e475516e2f2c3d84b3487dcfb63eb231bca2c40b531253`. The retained `vpxtool git:v0.33.3` extraction produced the embedded script at SHA-256 `596c926f27c1782819a0184566f083a161be362fec7a3bbc634a9138d97b47c3`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=2594.1` -- unusually tall -- and every canonical coordinate is x/952 and y/2594.1 rounded to at most six fractional places. Using the more common y/2162 divisor used by every standard-height WPC game curated so far would have compressed every y coordinate by roughly 20% and silently corrupted the whole spatial set; front devices (flippers, trough, outhole) were sanity-checked to land near y=1.0 and top-lane devices near the low end of the range before this report was accepted.

## Evidence decisions

- The embedded script is the runtime address and causality authority; the Bally operations manual is the physical inventory, quantity, polarity, and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry.
- The retained manual PDF carries an OCR text layer, but every printed table used here was independently verified against a 300 dpi render of the same page and transcribed into `external:pinmame-review-artifacts/theatre-of-magic-1995/manual-transcription.md`; the OCR text was never treated as authoritative on its own.
- The four Cube Position switches (55-58) have no fixed playfield sensor object; the retained script sets all four from one continuous TrunkAngle counter, so they are documented projections onto the rotating trunk's own table-object center (Primitive Trunk/Trunk1/Trunk2), matching the precedent established for Williams Monster Bash's Dracula-position optos and Williams Star Trek: TNG's idol-wheel optos.
- Solenoids 17/18 (trunk motor) and 33 (cube magnet, fires inside the rotating box) are likewise projected onto the trunk's own table-object center rather than invented as separate fixed coordinates.
- Lamp 85 (Lamp In Cube) rides inside the rotating trunk and is projected onto the same trunk object center for the same reason.
- The manual prints the G.I. location twice and the two pages disagree. The Solenoid/Flasher Table's G.I. rows put strings 01-02 (J120, #555) under Backbox and 03-05 (J121, #44) under Playfield; the Power Driver Board connector list (printed 3-27, PDF page 149) gives the same pins the opposite destination words. Owners' repair reports settle it for the table: a dark backbox traced to J120's Brown and Orange strings, once with both dead and the playfield still lit, and string 04 on the left side of the playfield and 05 on the right (excerpts `gi-backbox-field-reports` and `gi-playfield-field-reports`). Only the list's G.I. destination words are misprinted. The conflict that followed the list is withdrawn.
- G.I. 0 and 1 are backbox insert-board strings with controlled `cabinet_or_service` records. G.I. 2-4 are the playfield strings; G.I. 4 also feeds the coin door through J119 by its wire colours (printed 3-32).
- The retained script's `UpdateGI` does not follow the machine's strings: it dims playfield collections from the backbox strings (case 0 GITop + GIBumpers, case 1 GILeft), puts the right-hand GIRight and GIMiddle on strings 03 and 04, and has no case for string 05. That is a defect in the table's lighting script, recorded on the G.I. devices, so no bulb takes its string from the script.
- Photographs of machines with dead G.I. strings show which bulbs light together. One owner reports strings 04 and 05 dead, so a bulb lit there is on 03. A second machine shows only its right side lit, and in another photograph every region; its post names no string. A third owner's fuse for string 04 kept failing, but its state in the photograph is not known. The group lit in the second contains every socket with an agreed violet feed and none with an agreed yellow or green one, so it is read as 05. A bulb dark in both but lit when every region is is read as 04. Bulbs lit with string 03 alone, or with a feed colour that two readings of a stripped machine agree on, count as validated (excerpt `gi-lit-photographs`).
- Undersides of five more machines show the feeds and jumper pairs of the sockets that these photographs left open, and a filmed game shows light8's corner dark with string 04 (excerpt `gi-underside-photographs`). The photo register measures those sockets: the table's playfield picture is a scan of a bare board, so its bulb holes give the places, and each photograph is fitted to that board. Every measured bulb is published within 0.006 of its hole or socket. The table's light20 is not at its hole; the hole is published.
- The left lightning slot holds a lay-down socket with a bulb on string 04. It is placed where an underside photograph shows the bulb.
- The table draws the back panel's mirror as a second playfield behind y 0.1666. light006, light007 and light008 lie there and are mirror images of the three top-lane guides. light009 has no hole or socket on the machine. None of the four is placed.
- Five G.I. bulbs sit on the back panel behind the curtains, three left, inferred to be on string 04, and two right, inferred to be on string 05. The table has only wall sprites for them. Their x were measured in photographs, with the panel's and the mirror's edges as checks; their y is the table's mirror seam.
- Solenoids 25-28 were placed at glow sprites, one of them behind the back panel. They now carry the bulbs of the Solenoid/Flashlamp Locations drawing: two on 25 and three each on 26-28, including the three red domes on the back panel.
- Solenoids 19 (prototype-only 'Tiger Saw' captive-ball motor) and 23/36 (optional 'Magic Post' flasher and up/down coil, gated behind a table-author toggle that defaults off) are recorded `unused` on the production machine this definition binds, each with the disagreement fully disclosed in `physical.notes`.
- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both PinMAME core and manual provenance.

## Explicit projections

- Switch 55: Projected onto the rotating trunk (Primitive Trunk/Trunk1/Trunk2, table object center): the four Cube Position optos are printed on the trunk's own "Opto Board" (manual page 1-50 teardown diagram) and the retained script's TrunkTimer_Timer sets all four from one TrunkAngle counter (0-360 degrees) rather than from four fixed playfield objects.
- Switch 56: Projected onto the rotating trunk (Primitive Trunk/Trunk1/Trunk2, table object center); see switch 55.
- Switch 57: Projected onto the rotating trunk (Primitive Trunk/Trunk1/Trunk2, table object center); see switch 55.
- Switch 58: Projected onto the rotating trunk (Primitive Trunk/Trunk1/Trunk2, table object center); see switch 55.
- Lamp 85: Lamp In Cube rides inside the rotating trunk; projected onto the trunk's own table-object center (Primitive Trunk).
- Solenoid 17: Box Clockwise: no separate motor-drive object; projected onto the trunk's own table-object center.
- Solenoid 18: Box Counter Clockwise: same projection as 17.
- Solenoid 33: Cube Magnet: fires inside the rotating trunk; projected onto the trunk's own table-object center.

## General illumination placements

- G.I. 2, validated: 18 -- light001, light016, light019, light26, light28, light30, light31, light32, light34, light37, l1, l2, l3, light018, light020, light2, light20, light27
- G.I. 3, validated: 12 -- light002, light003, light010, light011, light10, light11, light14, light9, light8, light24, light25, left lightning slot
- G.I. 3, observed: 4 -- light18, back panel left low, back panel left upper outer, back panel left upper inner
- G.I. 4, validated: 11 -- light004, light005, light012, light013, light12, light13, light15, light16, light17, light015, light36
- G.I. 4, observed: 2 -- back panel right upper, back panel right low
- Not placed: light006, behind the back panel line: the mirror image of top-lane guide light28
- Not placed: light007, behind the back panel line: the mirror image of top-lane guide light30
- Not placed: light008, behind the back panel line: the mirror image of top-lane guide light31
- Not placed: light009, no hole and no socket at that point on a stripped machine

## Counts

- Placements: 202
- Located input addresses: 49
- Located output bindings: 93
- Outputs with no spatial record (missing evidence): 0
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 2
- Inputs with a controlled `unused` record: 13
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `unused` record: 7
- Outputs with a controlled `virtual` record: 14

## Promotion decision

Every switch, coil, and lamp address is enumerated with an honest disposition, the trunk/subway/lock/vanish-lock mechanism chain is fully documented with real causality from the retained script, and the opto-polarity sweep found zero disagreement between the manual's shading and PinMAME's inverted-switch mask. No conflict remains, and 41 playfield G.I. bulbs now have a proven place and string. Promotion to `author_ready` is still refused, because light18, eight back panel parts and three flashlamps on the playfield have no second check, so `coverage.dimensions.spatial_placement = "observed"` and `coverage.missing = ["spatial_placement"]`. A photograph of the underside's rear left corner with the harness moved aside would settle light18 and solenoid 26's rear bulb, and one from above of the two domes their places. The back panel needs a decision on how its parts are placed and a second photograph of the left curtain. Two more checks are open: how the lit bulb beside the ring magnet is mounted, and how many G.I. bulbs the machine has on each string.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/theatre-of-magic-1995/extracted-vpxtool.manifest.json`, SHA-256 `2db2ef0933b9738ff48e79e3ca6f2332e97e5457321f711d4b8430d4f0c6cc45`, 1994 files, 151153328 bytes.
- Human transcription of every printed table read from the rendered manual pages, SHA-256 `c7a4dd783f33e63413bc33b9dcdf99c7381f80e82eb84017cf0b2a1354d6b9fb`.
- Curated VPX geometry reference, SHA-256 `df048e59d6638d8d5fc91e9c2d857de6f3437fc70cf858c265439289d809fa2a`.
- Owners' G.I. repair reports (forum pages and photographs) under `external:pinmame-review-artifacts/theatre-of-magic-1995/field-reports/`, external evidence manifest SHA-256 `6635a6eb0fdbbaaa157ea486e7f5d98ba1044be84f36cbeebdadf28174686ed5`.
- Owners' photographs of lit and stripped machines under `external:pinmame-review-artifacts/theatre-of-magic-1995/gi-wiring-photos/`, external evidence manifest SHA-256 `614a2a24dae74761666eec11a23e16d001089e83712bfa8ecc1c1fe2ec12d05c`.
- Photographs of five more machines from below and frames of a filmed game under `external:pinmame-review-artifacts/theatre-of-magic-1995/underside-photographs/`, external evidence manifest SHA-256 `2deb9950793c8238f7cc69691306afb638e7fca3ffa3c110c4cd8bfbe4494d47`; the measurements are in `tools/seeds/bally/theatre-of-magic-1995-photo-register.json`.
