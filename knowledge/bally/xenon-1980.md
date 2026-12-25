# Xenon (Bally 1980)

Coverage: **partial.** One lamp's place is open: the seventh of the tube's light strip, counted from the right.

## Identity and public controller contract

Bally model 1196, November 1980, IPDB 2821, OPDB `G42Pk-MZe2e`. xenon, xenonf, xenona, xenonfa share init_xenon, GEN_BY35, dispBy7, lampCol = 8 and Sounds Plus/Vocalizer -56/-57 hardware. French speech and Oliver free-play firmware change no physical I/O; later firmware dates do not change the machine's 1980 release year. PinMAME source controls these emulator facts.

The five-column matrix is 1-40 with literal blank descriptions 12-15; 41-48 are unfitted. Diagnostics -7/-6/-5 are separate inputs, outside that matrix: SWITCH_UPDATE drives PIA0 CA1 from the complement of Self Test -7, CPU 0 NMI from CPU Diagnostic -6, and sndbrd_0_diag from Sound Diagnostic -5 (pinned by35.c:475-484). Bally.vbs sets each on key down and clears it on key up. S1-S32 are four 8-position packages. Cabinet flipper buttons 84 left/82 right live outside the ROM-scanned matrix. Synthetic right 45/46 and left 47/48 are whole-flipper paired state gated by K1 relay 19; no independent EOS or winding timing is published. Consume public levels directly: the physical schematic draws normally-open contacts. The retained 2.5.2 sw29_UnHit erroneously clears 20 instead of 29; release 29 correctly in a recreation.

Momentary 1-15, continuous 17-20 and synthetic 45-48 all have a disposition. There is no public 16 because selector 15 is idle. Printed 18-entry self-test numbering is not public addressing; the fresh ROM test decoded every selector over repeated cycles. Public 17 is a fitted top-saucer coil, not a sixth-column strobe. Public 20's short power-up rise is reset initialization; its A3J2-15 load is N/U. Wiring-sheet misprints for the #1 trip/reset/outhole connectors are retained literally: A3's own schematic and plug chart agree on J1-2/3/5. K1 is an internal Q15/PB6 relay, not A3J2-6 NOTE 1.

## Mechanisms and ball paths

### Two-ball outhole / release stack

Two physical balls: outhole coil 7 transfers a drained ball into the two-position release stack; coil 8 ejects its leading ball to the manual shooter lane. Switch 2 is the leading position, 28 the second position; 8 is the separate outhole. Start with 2/28 active when both balls are home. Open 2 during an eject, open 28 as the trailing ball advances, then close 2 for the remaining ball. Never open/close 8 merely because coil 7 fired; the ball movement causes the switch changes. A jammed occupied position can cause retry pulses. VPX uses cvpmBallStack InitSw 8, 2, 28 and IsTrough=True; tuning and transfer delays are table-owned.

### Four individually tripped drop targets

One common reset coil 1 lifts all four targets and opens their held-down contacts 21-24. Trip coils 2/3/4/5 pull target #1/#2/#3/#4 down, closing 24/23/22/21. Top button #1/#2/#3/#4 at 20/19/18/17 requests the matching target only when its lamp is lit. A ball hit also drops a target. Hold each contact while its target stays down; bank completion awards the lit feature and resets. Startup/reset restores standing targets; never erase contacts before the physical reset. Individual trip or reset failure leaves the affected contact held and changes subsequent awards.

### Tube and Exit Chamber side saucer

Ball enters from the upper right under switch 27, which sits on top of the ramp below a small cover, traverses the raised clear tube to the left, trips end-of-tube-lane 1 and falls into the Exit Chamber saucer 33. Coil 9 ejects toward the right slingshot. The ROM can retain one ball there for multiball after three top-saucer X awards; represent 33 held while locked, and release it only after a real eject. The tube lamps are ten separate miniature bulbs in five pairs, never a motor or ten independent flashers; the program lights 14, 30, 46 and 62 in the ball's direction. A switch stuck closed or an eject/ball-path jam changes lock/serve behavior; no fabricated fixed flight time is asserted.

### Top saucer

Top saucer 34 retains a ball until continuous driver 17 ejects it toward the right side of the middle bumper, as the factory vector drawing states. Each entry scores/advances according to S15/S16 and advances the three X awards. First complete X sequence qualifies the tube lock; second releases the captive ball for two-ball play. Third sequence during multiball qualifies outlane specials; further completion awards the configured special. Do not treat 17 as an unfitted sixth-column strobe: the game has five switch columns and a fitted saucer coil on 17.

### Right Slingshot

Two leaf contacts wired in parallel, one behind each end of the rubber, on both sides of the kicker. A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Left Slingshot

Two leaf contacts wired in parallel, one behind each end of the rubber, on both sides of the kicker. A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Lower Thumper Bumper

A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Middle Thumper Bumper

A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Right Thumper Bumper

A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Left Thumper Bumper

A closed leaf contact requests its own ROM-driven impulse coil. The retained isolated-input gameplay run confirms this switch-to-output pairing. Ball rebound and animation timing remain table-owned; the coil does not keep the contact closed.

### Left flipper

Cabinet button mechanically powers the two-winding flipper through K1 relay 19. Physical EOS transfers power to hold; PinMAME exposes whole-flipper synthetic state and a duplicate, not an independently timed EOS/power/hold model. The button is outside the ROM-scanned matrix. Relay-off disables the winding. Return spring restores the bat on release; wear/EOS failure and coil heating are physical failure modes, not extra public outputs.

### Right flipper

Cabinet button mechanically powers the two-winding flipper through K1 relay 19. Physical EOS transfers power to hold; PinMAME exposes whole-flipper synthetic state and a duplicate, not an independently timed EOS/power/hold model. The button is outside the ROM-scanned matrix. Relay-off disables the winding. Return spring restores the bat on release; wear/EOS failure and coil heating are physical failure modes, not extra public outputs.

### Manual spring plunger

Passive manual plunger launches from the right shooter lane. Switch 25 senses the passing ball; it is not a launch-button command and has no launch coil.

## Rules and operator choices

Factory feature description PDF 7-8 (printed 4/4A): a tube traversal ends in the Exit Chamber side saucer, awards/advances its lit Exit Value, and ejects toward the right sling. S21 selects special repetition, S22 exit-value memory, S23 one/two advances, S24 the 50K/90K limit. Top-saucer S15/S16 choose 5K/no advance, 10K/one or 10K/two. Completing three center Xs qualifies capture; the next sequence releases two balls. Further sequences in multiball qualify outlane specials then an award. S30 controls X-light memory. A drain during multiball returns to tube qualification.

Lit top buttons request matching individual target trips. Completing four drops scores 10K and the current 2X/4X/25K/extra-ball/special award; S6/S7/S8 control initial 2X, tube advance and repeated special. XENON bonus begins 2K, advances to 58K and retains 20K/40K super-bonus milestones; tilt forfeits it. Spinner scores 10 normally and 1000 lit in multiball; each bumper scores 100. S14 chooses both/alternating lane arrows; S29 controls game-over voice. Self-test 16/17 select replay/extra-ball/novelty, 18 sound/background, 19 high-score-to-date awards. These adjustments are distinct from physical DIPs. Host-clock traces are not factory timing specifications.

## Lamps, bulbs and source disagreements

The lamp driver A5 publishes 60 addresses; only 1 has no lamp. Six lamps are in the back box alone: 11 SHOOT AGAIN, 13 BALL IN PLAY, 27 MATCH, 29 HIGH SCORE TO DATE, 45 GAME OVER and 61 TILT. The drop target awards 15 (2X), 31 (4X), 47 (25K) and 63 (extra ball) each light one bulb in the back box and one insert on the playfield. The credit lamp 59 stands in the board under the apron. Lamps 5, 21, 37 and 53 each light a top insert and the bulb behind the matching drop target. Lamp 26 lights the insert at the tube entrance and a bulb below the tube's exit; 52 lights the inserts XENON and 40000.

**Three pairs of addresses are easily crossed.** The lines to the connector A5J2 run side by side over most of the lamp driver sheet. Followed one by one, 46 is the tube's third pair and 62 its fourth, 47 is the 25K award and 63 the extra ball, and 11 is the back box SHOOT AGAIN while 43 is the insert on the playfield. The program agrees: the tube lights 14, 30, 46, 62 in the ball's direction, completing the drop targets pays 25,000 while 47 is lit and gives the extra ball while 63 is lit, and 11 and 43 always come on together. The retained table has the tube and the awards in this order; it lights the playfield insert from 11, which looks the same.

**Tube.** The light strip AS-2518-60 has ten miniature lamps, DS1 to DS10, in five pairs: 14, 30, 46, 62 and 10 from right to left. They are ordinary lamps, not flashers. Their places are the table's, compared with two photographs of Bally's own strip on two machines (IPDB pictures 43255 and 9697). A third photograph shows an aftermarket strip of LEDs, which says nothing about where Bally's lamps stand, so it is not used. A white ring round the tube hides the seventh lamp, the left one of address 62, on one of the two, so that lamp's place is only observed; a photograph of an original strip without a ring at that lamp would settle it. The first lamp, the right one of address 14, stays within the limit on the realistic figure but not on the strict one: moving all reads the worst way at once could put it 0.023 from its place, against a limit of 0.02.

**Auxiliary lamp driver AS-2518-52.** 26 circuits: sixteen pairs in the back box door frame, seven pairs in its ring and three pairs on the playfield. SIDE SAUCER 69 is the pair at the rear and the front of the Exit Chamber saucer; END OF TUBE 85 is the pair in the lane below the tube's exit; BALL SHOOTER 101 is the pair on a bracket under the cover of the shooter lane. Five lamp sockets stand around the Exit Chamber; the fifth is the second bulb of lamp 26. The retained table drives one bulb of each of the first two pairs from 69 and has nothing for 85 and 101, so a recreation must add them. One owner photographed here rewired the five sockets to the general illumination; the factory wiring switches them.

**Addresses to ignore.** 72, 88, 104 and 120 read as lit almost all the time and have no lamp. They are output 7 of the four decoders, which the board does not use. The lamp loop latches selector 7 last, and the switch scan that follows writes its strobes to the same port, which PinMAME takes as lamp data. The selectors above 7 are never written. 71 and 117 have an SCR but no lamp.

**General illumination.** It is plain 5.9 V AC from the transformer and always on. The playfield has 18 sockets: four along the rear edge, two behind the left thumper bumper, two beside the ramp, two beside the drop targets, two in the slingshots, two at the lane guides and one in each thumper bumper. No sheet prints a count; they were counted on the undersides of two boards. The back box has one string with no printed count, the coin door three bulbs.

## Switch positions worth knowing

- 26 is two leaf switches in parallel behind the rebound rubbers at the rear.
- 35 and 36 are two leaf switches each, one behind each end of the slingshot rubber.
- 7 is three contacts in parallel: the plumb bob and the roll cage in the cabinet, and a weighted leaf below the playfield at the front right.
- 27 is on top of the ramp at the tube entrance, under a cover. The ball lifts its arm.
- 1 is a rollover in the lane below the tube's exit, not in the tube.

## Provenance and promotion

- `manual.xenon`: https://web.archive.org/web/20251203114903id_/https://www.ipdb.org/files/2821/Bally_1980_Xenon_Manual_And_Schematics.pdf; SHA256 `1eca010c9761e73339e04f7316d04c189d3d5ad8a7f051d9cad820c39810df9c`. IPDB2821 Xenon model1196/1980 verified on https://www.ipdb.org/machine.cgi?id=2821; original https://www.ipdb.org/files/2821/Bally_1980_Xenon_Manual_And_Schematics.pdf; retained manuals/by-machine/bally.xenon.1980/Bally_1980_Xenon_Manual_And_Schematics.pdf; all54 pages Windows.Media.Ocr and native renders; decisive pages checked visually; exact excerpt locators below
- `pinmame.games.xenon`: https://github.com/vpinball/pinmame/blob/46e1a01a0f73dc5ce163d98db1ae435883ecc450/src/wpc/by35games.c; SHA256 `1c00fca170c7549a399a89fb0f76d4318fce08a6620becd4558fe8cb803bf00d`. dispBy7 lines23-27, INITGAME2 macro, Xenon lines949-1009
- `pinmame.core.xenon`: https://github.com/vpinball/pinmame/blob/46e1a01a0f73dc5ce163d98db1ae435883ecc450/src/wpc/by35.c; SHA256 `91df5b0c8a8ba19c017fec5ea45b7a4e2b911f2a56b9a793de7ad1caddd6f6e2`. by35_lampStrobe,pia0b_r,pia1b_w,vblank,SWITCH_UPDATE
- `pinmame.core-common.xenon`: https://github.com/vpinball/pinmame/blob/46e1a01a0f73dc5ce163d98db1ae435883ecc450/src/wpc/core.c; SHA256 `38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00`. core_updateSw/core_getSol synthetic flipper column and paired outputs
- `vpx-script.xenon-2-5-2`: external:pinmame-vpx-sources/bally/xenon-1980/extracted-v2.5.2/script.vbs; SHA256 `3a8e128c1c43ffbccb5f93ba6d8a4f8445e6ff360e1ddcccf6cd2576345ebc1c`. Embedded VPU6313 v2.5.2; retained release page credits physical measurements/photos by wrd1972 and tube-entrance fix. Exact script ranges below.
- `vpx-table.xenon-2-5-2`: external:pinmame-vpx-sources/bally/xenon-1980/Xenon (Bally 1980) v2.5.2.vpx; SHA256 `f2a9b5f78d9fc736b6c0054bcf22412d356785743a3d5eb02a38d030b2fcba1b`. https://vpuniverse.com/files/file/6313-xenon-bally-1980/ v2.5.2; bounds0,0,952,1974; source-owned original retained
- `vpx-extraction.xenon-2-5-2`: external:pinmame-vpx-sources/bally/xenon-1980/extracted-v2.5.2; SHA256 `23c6e20722da373a95a7e0a6599dd94577f711610dd659cff262d3289aa66b31`. vpxtool git:v0.33.3;1532 files,106093787 bytes. Manifest: every relative POSIX path,size,SHA256 in case-sensitive path order; sort_keys canonical compact JSON UTF8 plus LF, excluding root manifest.json/manifest.sha256. Raw objects and world-mesh locators in spatial report.
- `vpm-library.bally`: external:pinmame-vpx-sources/shared/vpinmame-20261106/Bally.vbs; SHA256 `d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c`. Machine-neutral Bally.vbs v3.61 copied from installed authorized scripts, with core.vbs and VPMKeys.vbs retained beside it.
- `runtime.xenon`: evidence/runtime/by35/xenon-1980.json; SHA256 `59dd3c83be5677c5a069ceae0921a0e069a08bc94d0843d26170a83ec47d1c67`. Fresh-state service test and isolated gameplay, complete external traces/scenarios hash-pinned; authorized ROM member SHA1s matched pinned Xenon source.
- `photos.xenon`: external:pinmame-review-artifacts/bally.xenon.1980/photos/provenance.json; SHA256 `501c09ffda4195d36a6ab09b13f9a15df0b4de973bc1dc3a7df0293ca4a83fea`. IPDB2821 model1196/year1980 verified; image/page/resource/acquisition/credits/hashes in physical-photo-observations. Pinside sources supplement topology, not wiring authority.
- `repair.xenon-auxiliary`: https://www.flipperfrance.com/threads/eclairage-auxiliaire-sur-xenon.21618/; SHA256 `a3db6ad2b52ac44e16cc6478e1e57f57de5a28e0d57699b4aebebbcab4db6723`. Attributable first-person repair: post3 J2-9 SIDE SAUCER pair restored by MCR106-1 replacement; post5 tube-exit and shooter pairs observed. Complements, rather than replaces, factory wiring; no socket coordinates.
- `vpx-script.xenon-6-0-0`: external:pinmame-vpx-sources/bally/xenon-1980/extracted-v600/script.vbs; SHA256 `1f67d3023ff7c36cbe732bd38750aa0da8f81557b46b86ac40e8415c9de477c9`. https://www.vpforums.org/index.php?app=downloads&showfile=12098 JPsalas6.0.0, same bounds952x1974; related factory-layout table supplements the primary, not an independent measurement.
- `controller-profile.pinmame-by35`: internal:controllers/pinmame/by35.json. Controller profile pinmame.by35 as last changed at the revision given: the public ranges, and the profile-local identities 1-4 for general illumination, which no controller output drives
- `rom-static.xenon.auxiliary-lamp-loop`: internal:tools/seeds/bally/xenon-1980-auxiliary-lamp-scan.json; SHA256 `ff71da0f552c432e177bd35358b9e04dc713b74c3c5c87b2278ef615e8a4605a`. tools/by35_auxiliary_lamp_scan.py over the program ROMs of all four sets: the only loop that writes lamp data to the auxiliary board counts its selectors from 0 to 7. acquired_at is when the result was generated
- `runtime.xenon.drop-target-awards`: internal:evidence/runtime/by35/xenon-1980-drop-target-awards.json; SHA256 `6785903509f363b8606f2be6a2cfa0ff29bd251884dee1bd554f9f21e020970b`. Two runs from empty NVRAM: the order of the tube lamps, and the award lamp lit before each completion of the drop targets with what the completion pays. acquired_at is when the second run ended
- `drawing-callouts.xenon-1980`: tools/seeds/bally/xenon-1980-callouts.json. The numbered playfield drawing of the manual.
- `photo.xenon.*`: thirteen photographs from two Pinside topics, one from the Pinside gallery and four from IPDB, listed in the definition's sources.

All 54 pages of the manual with schematics and the 41 pages of the operating instructions were read by OCR; the pages that decide a mapping were checked by eye. The manual and its sheets settle the wiring, pinned PinMAME the addresses, the retained tables the runtime bindings.

Every playfield position but that of the strip's seventh lamp was checked. Where the table models a part, its object was compared with the insert, slot or hole on the playfield picture and on photographs of two boards; where it does not, the opening itself gives the position. Parts above and below the board were located from two or more photographs. The spatial report `reports/spatial/bally/xenon-1980.md` lists every fit, offset and rejected read.
