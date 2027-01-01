#!/usr/bin/env python3
"""Build the definition, knowledge note, spatial report and service-test excerpt of Stern Big Buck Hunter Pro (2010).

Inputs: ``big_buck_hunter_devices.py`` with every name, part and note; the register and camera seeds of
``big_buck_hunter_register.py``; the runtime summaries of ``sam_service_evidence.py`` under ``evidence/runtime/sam/``; the
excerpts under ``evidence/excerpts/stern.big-buck-hunter-pro.2010/`` and the prose in the knowledge seed. ``--write``
writes the artifacts and ``--check`` refuses any drift. With PINMAME_MANUALS_ROOT, PINMAME_VPX_SOURCES_ROOT and
PINMAME_REVIEW_ARTIFACTS_ROOT set, every retained input is checked against its pin.
"""

from __future__ import annotations

from typing import Any

import sam_curation as base
from big_buck_hunter_devices import (
	ATTRACT, CAMERAS, GAME, IPDB, MANUAL, PHOTOS, REGISTER, ROM, RT_BUCK, RT_COIL, RT_CONTACT, RT_ELK, RT_PLAY, RT_SWITCH, SCRIPT, SCRIPT_110, STEM, TABLE, TABLE_110,
)
from big_buck_hunter_register import LAYOUT
from sam_curation import mechanism, position
from sam_devices import CATALOG, CORE, dedicated_id

DATED = "2027-01-01"
MACHINE = {
	"id": "stern.big-buck-hunter-pro.2010", "name": "Big Buck Hunter Pro", "manufacturer": "Stern", "year": 2010, "kind": "physical_pinball", "ipdb_id": 5513, "opdb_id": "G4N6n-MLxER",
	"playfield": {"width": 979.0, "height": 2162.0, "units": "vpx"},
}
MANUAL_FILE = "Stern_2010_Big_Buck_Hunter_Pro_Partial_Manual_Pink_and_Blue_pages_only_poor_quality_areas.pdf"
MANUAL_PATH = f"by-machine/stern.big-buck-hunter-pro.2010/{MANUAL_FILE}"
MANUAL_SHA256 = "c35324b36939b315bc0a85e2caad1fcb46e568b7c9f33930f3a67924ab9f7dff"
TABLES = "stern/big-buck-hunter-pro-2010"
TABLE_SHA256, TABLE_SCRIPT_SHA256 = "347f5533c2a673611eec9689b8c2ab7456e01db94ea8cae1082eec2545d80626", "da706d513c20c0936013e7c76eba6394408b20a6e9c7e9526873c969211b2e5c"
TABLE_110_SHA256, TABLE_110_SCRIPT_SHA256 = "fb000405999aa4fba8423f1437fb48927648b40052008fe7f6dc28648a51014b", "9f233c21ee0719383e5cf4e1e9aa5969e1407a8a61ca997b255aa9df2fc99224"
ATTRACT_PATH, ATTRACT_SHA256 = "big-buck-hunter-pro-2010/attract-03/run.json", "49faad88b97d2a902c7d573c2692cf2f7765a4ebcb0a06d371766612f3fbe6e8"
PLACEMENT_FOLDER = "review-artifacts/big-buck-hunter-pro-2010/placement-2027-01-01/"
SWEEP_170 = "runtime.big-buck-hunter-pro.bbh-170.switch-test-sweep"
SWEEP_170_FILE = "evidence/runtime/sam/big-buck-hunter-pro-bbh_170-switch-test-sweep.json"
RENDERED = "rendered at 300 dpi with pdftoppm, reduced to {width}px wide grayscale, quality 75 WebP"
# (name, locator, page and crop box, width) of each excerpt that has a picture of the page beside it.
PAGES = (
	("trough-assembly", "PDF page 3, 4-Ball Trough Assembly 500-6318-24-ND: parts table and cut-away drawing with SW. 18 to SW. 22", "page 3, crop box 0.03,0.32,1.0,0.72", 1000),
	("cabinet-parts-switches", "PDF pages 29 and 30, Cabinet Parts & Switches, items 1 to 37; the picture shows page 29's table", "page 29, crop box 0.03,0.565,1.0,0.815", 900),
	("ram-kicker-assembly", "PDF pages 16 to 18, the Ram, its bracket and the Ram kicker assembly 500-7166-00 with coil 23-800; the picture shows page 18", "page 18, crop box 0.02,0.03,0.98,0.52", 1000),
	("spinner-opto", "PDF page 15, Motor/Brackets Assembly 511-5224-00 with the opto disk 535-0308-00 and the opto board assembly 511-5209-00", "page 15, crop box 0.0,0.0,0.62,0.80", 1000),
	("up-down-post-assembly", "PDF page 19, Up/Down Post Assembly 500-7153-04 with coil 26-1200, lettered Q12", "page 19, crop box 0.0,0.0,1.0,0.55", 1000),
	("ball-guide-optos", "PDF page 24, ball guide assemblies 511-5230-04 and -05 with opto transceivers 500-6775-01", "page 24, crop box 0.0,0.0,1.0,1.0", 1000),
	("back-panel-assembly", "PDF page 25, back panel assembly 500-7164-00 with five sockets", "page 25, crop box 0.0,0.0,1.0,1.0", 1000),
)


def excerpt(name: str, locator: str, **fields: Any) -> dict[str, Any]:
	return base.excerpt(MACHINE["id"], name, locator, DATED, **fields)


def manual_excerpts() -> list[dict[str, Any]]:
	pictures = [excerpt(name, locator, image=f"evidence/excerpts/{MACHINE['id']}/{name}.webp", derivation=f"{MANUAL_FILE} {crop} of the page, {RENDERED.format(width=width)}") for name, locator, crop, width in PAGES]
	return [excerpt("mechanism-parts", "PDF pages 3 to 11, 14, 20 to 22, 31 and 32: every line that names a switch, coil, motor, lamp or a part this definition uses"), *pictures]


def sources() -> list[dict[str, Any]]:
	seeds = {name: f"tools/seeds/stern/{STEM}-{name}.json" for name in ("register", "cameras")}
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "locator": "PinmameGetGames bbh_ driver records and clone graph: root bbh_170 \"Big Buck Hunter Pro (V1.7)\" and its clones bbh_140, bbh_150 and bbh_160, all Stern 2010.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"locator": (
				"Licence: src/wpc/sam.c carries no \"// license:BSD-3-Clause\" first line, so the pinned LICENSE leaves it under the old MAME licence. src/wpc/sam.c: INITGAME(bbh, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_NO_AUX) and the four ROM and driver definitions (lines 3107-3119); "
				"the output types of this game, solenoids 19 to 22, 25 to 29, 31 and 32 as #89 bulbs, which its comment takes \"from the VPX table\" (lines 1432-1436); the fast-flip address 0x0106acae of bbh_170 alone (lines 1701-1702); samswitch_r, which copies each flipper button's bit into the bit beside it (lines 426-463), and the coil latches."
			),
		},
		{
			"id": MANUAL, "kind": "manual", "uri": f"external:pinmame-manuals/{MANUAL_PATH}", "sha256": MANUAL_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.; scan hosted by the Internet Pinball Database", "source_id": "ipdb", "original_filename": MANUAL_FILE, "rights": "NOASSERTION", "acquired_at": "2026-08-27T00:00:00Z",
			"locator": (
				"Partial scan of the service manual, 41 picture pages: the blue assembly pages and the pink parts pages, without the switch, lamp and coil charts and without schematics. Assemblies: PDF pages 3 to 28. Cabinet: 29 and 30. Playfield top and bottom: 31 and 32. "
				"No complete manual was found at Stern, IPDB or on the forums; sam.c's comment says the same."
			),
			"excerpts": manual_excerpts(),
		},
		base.sam_reference_source(MACHINE["id"], MACHINE["name"], DATED),
		{
			"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLES}/source/Big%20Buck%20Hunter%20Pro%20%28Stern%202010%29.vpx", "sha256": TABLE_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script", "known_working": True,
			"locator": f"Table version 1.11 from the user's own library, extracted with vpxtool git:v0.33.3; playfield 979 by 2162 units. Its object centres are the seed tools/seeds/stern/{STEM}-spatial.json.",
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{TABLES}/extracted-vpxtool/script.vbs", "sha256": TABLE_SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script",
			"locator": "The script inside table version 1.11: coil callbacks, switch handlers, the ball stack of the trough, the lamps and the flash lamps. Its callbacks for the Buck's motor and the Ram are commented out, and it moves its Buck after the lamps of the Buck's path. Its bumpers pulse 32, 30 and 31 where the ROM names 30 left, 31 right and 32 bottom.",
		},
		{
			"id": TABLE_110, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLES}/source/Big%20Buck%20Hunter%20Pro%20%28Stern%202010%29%20v1.10.vpx", "sha256": TABLE_110_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script", "known_working": True,
			"locator": "Table version 1.10 of December 2023, a later rework of the same table with the same object places. Its flat picture of the playfield is the frame of the register.",
		},
		{
			"id": SCRIPT_110, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{TABLES}/extracted-v1.10/script.vbs", "sha256": TABLE_110_SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script",
			"locator": "The script inside table version 1.10. It binds the same coils and switches and also writes public 73, 75 and 79, which this game's ROM does not read.",
		},
		{
			"id": ROM, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/bbh_160.zip", "revision": "V1.6", "sha256": "82f0101cc2dc1a8888a7ef6e5ccb0bcdd98eb15257caa3cc864c02b7a3e6b94b", "license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
			"locator": (
				"Read-only user-authorized archive, whose image has the SHA-1 c58a2ae5c1332390f0d1191ee8ff920ceec23352 that sam.c pins. The images of V1.4, V1.5 and V1.7 hold the same tables of switch, coil, lamp and wire names. "
				"The archives of V1.4 and V1.5 match their pins too; the library's V1.7 image (29,069,268 bytes, SHA-1 5c292f8093130d2a3aef919aa57d9d8c5f8e7756) is another copy than the pinned one, 9a71959c57b9a75028e21bce9ee03871f8914138."
			),
		},
		{
			"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5513", "license": "NOASSERTION", "attribution": "Internet Pinball Database", "acquired_at": "2026-08-27T00:00:00Z",
			"locator": "IPDB 5513 \"Big Buck Hunter Pro\": Stern, project date 2009, manufactured January 2010; design by John Borg, sound by Ken Hale, software by Lonnie D. Ropp and Lyman F. Sheats Jr.",
		},
		{
			"id": ATTRACT, "kind": "runtime_scenario", "uri": f"external:pinmame-runtime-evidence/{ATTRACT_PATH}", "revision": "2026-08-28", "sha256": ATTRACT_SHA256, "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": "bbh_160 in attract mode: 78 of the 80 lamp addresses are driven, all but 1 and 2, the general illumination is on and no solenoid fires. A driven lamp address does not prove that a lamp is fitted.",
		},
		{
			"id": SWEEP_170, "kind": "runtime_scenario", "uri": f"internal:{SWEEP_170_FILE}", "revision": "8371478a76400e7c8dd9f2c1f5eb9ac0b1ccb4c1", "sha256": base.sha256_file(base.ROOT / SWEEP_170_FILE), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": "The switch test of bbh_170, matrix switches 1 to 64 held in turn: it prints the same names as V1.6.",
		},
		*base.runtime_sources(STEM, MACHINE["id"], DATED),
		{
			"id": REGISTER, "kind": "human_review", "uri": f"internal:{seeds['register']}", "sha256": base.sha256_file(base.ROOT / seeds["register"]), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": f"Register of the playfield of {DATED}: the manual's drawings of the underside and the top, the undersides of three machines and four photographs from above, each fitted to the table's flat picture. tools/big_buck_hunter_register.py refuses a place that no second source confirms. The pictures and reads are retained under {PLACEMENT_FOLDER} with a pinned manifest.",
		},
		{
			"id": CAMERAS, "kind": "human_review", "uri": f"internal:{seeds['cameras']}", "sha256": base.sha256_file(base.ROOT / seeds["cameras"]), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": f"Cameras of {DATED}: eight photographs from above of five machines, solved from parts at known heights, place the bumpers, domes, flippers, the Deer Blind and the spinner. Two readers read every picture without knowing the table's places.",
		},
		{
			"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/bbh-club-members-only", "license": "NOASSERTION", "attribution": "The owners and sellers who posted the photographs on Pinside", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": f"67 photographs of Big Buck Hunter Pro machines from Pinside's market ads and forum posts, retained under {PLACEMENT_FOLDER}pictures/; sources.json there gives the address of each.",
			"excerpts": [excerpt("photographs", "The retained photographs, the page each comes from, what the register uses and what they show about the construction", reviewed=False)],
		},
	]


def o(*numbers: int) -> list[str]:
	return [f"solenoid.{number}" for number in numbers]


def s(*numbers: int) -> list[str]:
	return [f"switch.matrix-{number}" for number in numbers]


def d(*numbers: int) -> list[str]:
	return [dedicated_id(number) for number in numbers]


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL, SCRIPT, RT_SWITCH, RT_COIL, RT_PLAY)
	return [
		mechanism("mech.ball-trough", "Four-ball trough", "kicker", o(1), s(18, 19, 20, 21, 22),
			"Four 1-1/16 in. balls rest in the trough. Three roller microswitches (18, 19, 20) and the lower beam of the up-kicker's dual opto (21) report one ball each, from the left end to the up-kicker. Coil 1 lifts the ball at 21 past the upper beam (22) into the shooter lane, and the others roll up. Switch 22 stays interrupted only when a ball is stuck on the one at the up-kicker; the ROM calls it TROUGH JAM.", common,
			[position("trough.ball-4", "Ball at the left end", *s(18)), position("trough.ball-3", "Third ball", *s(19)), position("trough.ball-2", "Second ball", *s(20)), position("trough.ball-1", "Ball at the up-kicker", *s(21)), position("trough.exit", "Ball in the upper beam", *s(22))], "500-6318-24-ND"),
		mechanism("mech.auto-launch", "Auto launch", "kicker", o(2), s(23), "A ball in the shooter lane holds microswitch 23 closed. The player plunges it by hand with the ball shooter 500-6146-00-04, or coil 2 fires it, as in every multiball.", common),
		mechanism("mech.kickback-ram", "Ram", "toy", o(12, 27), s(34),
			"The Ram stands in a slot of the playfield at the end of its own lane, and an opto beam crosses the lane in front of it. When a ball interrupts the beam, the ROM fires coil 12, the Ram butts forward through the slot and throws the ball back, and a conical spring returns the Ram. The flash lamp of coil 27 in front of the Ram lights with it. The first hits light double scoring.", common,
			[position("ram.back", "Ram at rest"), position("ram.forward", "Ram thrown forward")], "500-7166-00"),
		mechanism("mech.buck-target", "Running Buck", "motorized", o(3, 4, 5), [*s(1, 37, 45), *d(7, 8)],
			"The Buck rides on a carriage along a track across the playfield, from its home at the right, beneath the Deer Blind, to the far end at the left. A motor at the right end turns a 3/8-8 lead screw below the playfield. Coil 5 is the relay that selects the direction: with it on, coil 4 drives the Buck out to the left until the away switch 72 closes; with it off, coil 3 drives it back to the right until the home switch 71 closes. The ROM turns the motor off when the end switch closes. "
			"In the Buck Motor Test a move that does not reach its switch makes four attempts and ends with MOVE TO SWITCH D-8: FAILED. "
			"A slotted disk on the screw passes the two wheel optos 37 and 45, so the ROM can count how far the Buck has gone. "
			"The Buck's figure hangs loose on the carriage. A hit swings its pivot plate against the carriage and closes switch 1. Five inserts in the shape of shotgun shells, lamps 16 to 20, lie along the track from left to right. A hit collects a shell, and the display asks for all five for a multiball. "
			"At power-up with every switch open the ROM runs coil 3 to look for the home switch, and while 71 stays closed in a game it switches coil 4 on again and again. A recreation has to move the Buck as the outputs say and work 71 and 72, and 37 and 45 in between. Both retained tables leave these coils out and move their Buck after the lamps.",
			(MANUAL, PHOTOS, SCRIPT, CORE, RT_SWITCH, RT_BUCK, RT_PLAY, RT_ELK), [position("buck.home", "At home, right end", *d(7)), position("buck.travelling", "On the way", *s(37, 45)), position("buck.away", "Far end, left", *d(8))], "516-0048-00"),
		mechanism("mech.elk-diverter", "Elk", "toy", o(14), d(16),
			"The Elk stands on a platform that a flipper mechanism below the playfield turns into the way of a ball coming round the left orbit. Without power a spring holds it out of the way. Spelling E-L-K (25, 28, 33) starts the Elk hurry-up, and a left orbit then starts Elk Multiball. Now the ROM sends coil 14 a train of short pulses that holds the Elk out. "
			"The contact 85 on the mechanism is closed while the Elk is in, opens when it is all the way out and closes again when a ball knocks it back. The ROM scores the jackpot at that closure, ends the pulses and asks for the left orbit.",
			(MANUAL, PHOTOS, SCRIPT, RT_SWITCH, RT_COIL, RT_ELK, RT_CONTACT), [position("elk.in", "Out of the ball's way", *d(16)), position("elk.out", "In the ball's way")], "511-5232-00"),
		mechanism("mech.up-down-posts", "Up/down posts", "gate", o(7, 23), s(35, 43),
			"Two posts that their coils raise through the playfield and springs draw back. Coil 23 works the one at the top of the orbit: the ROM fires it as a ball leaves the shooter lane, and the ball stops there and falls into the top lanes. Coil 7 works the one in front of the Bird target: in the probe the ROM fires it with the first two hits of target 35 and not with the third. Opto 43 across the Bird shot did nothing by itself in the gameplay probe. No switch reports a post.", common,
			[position("post.down", "Post down"), position("post.up", "Post up")]),
		mechanism("mech.spinner", "Spinner", "rotary", o(29), s(44), "A target that the ball spins at the entrance of the right loop. It closes switch 44 once a turn and has no motor; the ROM flashes coil 29 with it. The assembly with an opto disk on PDF page 15 belongs to the Buck.", common),
		mechanism("mech.flippers", "Lower flippers", "other", o(15, 16), d(9, 10, 11, 12), "Coil 15 drives the left flipper and coil 16 the right one; the ROM fires them while the cabinet buttons on public 84 and 82 are held. Each flipper has a normally closed end-of-stroke contact, whose public bits 83 and 81 PinMAME makes from the buttons.", (*common, CORE)),
		mechanism("mech.pop-bumpers", "Three pop bumpers", "other", o(9, 10, 11, 19), s(30, 31, 32), "Coil 9 with switch 30 on the left, coil 10 with 31 on the right and coil 11 with 32 at the bottom. The ROM fires each coil when its switch closes and flashes the two lamps of coil 19 with every hit. The LED modules of lamps 60 to 62 sit in the caps.", common),
		mechanism("mech.slingshots", "Slingshots", "other", o(17, 18, 31, 32), s(26, 27), "Coil 17 with switch 26 on the left and coil 18 with 27 on the right. Each slingshot has two blade switches, one on each side of the kicker arm, on one address. The domes of coils 31 and 32 sit on the slingshots' plastics.", common, assembly="500-5849-00-ND"),
		mechanism("mech.left-ramp", "Left ramp and Moose", "other", o(20, 22), s(5, 14), "A plastic ramp from the left across the rear of the playfield. A gate at its entrance closes switch 5. At its exit at the right the ball pushes through a gate that carries the Moose, switch 14. The domes of coils 20 and 22 stand at the two ends.", common, assembly="500-7167-00"),
		mechanism("mech.routes", "Orbits and lanes", "other", [], s(6, 7, 8, 9, 13, 24, 25, 28, 29, 33), "The orbit has microswitch 6 at the left and 13 at the right. The top lanes are 7, 8 and 9. Outlanes 24 and 29, the return lanes 25 (E) and 28 (L) and the lane 33 (K) above the right one lie beside the slingshots. A ball holds a lane's switch closed for as long as it lies on it.", common),
		mechanism("mech.fixed-targets", "Stand-up targets", "other", [], s(10, 36, 38, 39, 35, 40, 41, 42), "B-U-C-K is 38, 36, 10 and 39, spread over the playfield. The three jugs 40, 41 and 42 stand in a row at the left edge, and target 35 is the Bird. They are momentary contacts and nothing resets them.", common),
		mechanism("mech.shaker", "Optional shaker motor", "motorized", o(8), [], "Coil 8 runs the optional shaker motor in the cabinet. The ROM drives the output whether a kit is fitted or not. A machine without it is complete.", (RT_COIL, RT_PLAY)),
	]


TABLE_ONLY = "Only the retained table places it."
GATE = ("It hangs above the playfield, and only the retained table places it.", "Photographs from above of two machines with this part in view, solved with every lens their own controls allow.")
LANE = (TABLE_ONLY + " The drawings show its slot, but it lies beyond the controls that the table's picture shares with them.", "An underside or a bare playfield of two machines with controls on all sides of the slot.")
TROUGH = ("It lies in the trough, beyond the controls of every page; the drawing of the top alone shows the balls' places.", "Undersides of two machines whose controls enclose the trough.")
SLING = ("The manual's drawing of the underside alone shows it, and the pictures of undersides do not resolve the blade switches.", "Clear reads of the slingshot's switches on the undersides of two machines.")
MOTOR = ("The manual's drawing of the underside alone shows the motor, beyond that page's controls, and a cover hides it on the undersides.", "An underside of a machine without the cover, or two photographs of the Buck's assembly in place, with controls on all sides.")
RELAY = ("The manual's drawing of the underside alone shows the two relays, and nothing says which of them this output drives.", "The undersides of two machines with the relays in view and the yellow-black wire traced to one of them.")
REAR = ("The manual's drawing of the underside alone shows the socket, beyond that page's controls.", "Undersides of two machines with controls on all sides of the socket.")
REFLECTOR = ("The manual's drawing of the top alone shows the reflector.", "Photographs from above of two machines with the reflectors in view.")
PANEL = ("The drawing of the back panel alone gives its x.", "A photograph of the back panel from the front with controls on both sides of the lamp.")
OPEN_POINTS = {
	("switch", 1): ("The contact travels with the Buck, and only the retained table places the figure.", "Two photographs from above of machines with the Buck at home."),
	**{("switch", n): GATE for n in (5, 14)}, **{("switch", n): LANE for n in (6, 13, 23)}, **{("switch", n): TROUGH for n in (18, 19, 20, 21, 22)}, **{("switch", n): SLING for n in (26, 27)},
	("switch", 34): ("The manual's drawing of the underside alone shows the Ram's slot.", "Reads of the slot on the undersides or from above of two machines."),
	**{("switch", n): (TABLE_ONLY, "Photographs from above of two machines with the target or its bracket in view, or their undersides.") for n in (35, 40, 42, 43)},
	**{("switch", n): MOTOR for n in (37, 45)},
	("solenoid", 1): TROUGH, ("solenoid", 2): ("Only the retained table's plunger stands for the launcher.", "Undersides of two machines with the launcher in view and controls beyond it."),
	("solenoid", 3): MOTOR, ("solenoid", 4): MOTOR, ("solenoid", 5): RELAY, ("solenoid", 12): ("The manual's drawing of the underside alone shows the Ram's slot.", "Reads of the slot on the undersides or from above of two machines."),
	**{("solenoid", n): SLING for n in (17, 18)}, ("solenoid", 20): ("The manual's drawing of the top alone shows the dome, beyond that page's controls.", "Photographs from above of two machines with the left rear corner in view."),
	("solenoid", 23): REAR, ("solenoid", 26): ("Photographs place the hut, but none shows the lamp inside it.", "A photograph of an open Deer Blind, or two from above that show the lamp."),
	**{("lamp", n): ("Only the retained table places the four bird figures, and it stands them all at one point.", "Photographs from above of two machines that show the figures one by one.") for n in (27, 28, 29, 30)},
	**{("gi", n): REAR for n in (1, 2, 3, 4, 5, 6, 8, 11, 12, 14, 15, 16, 18, 20, 24)}, ("gi", 17): ("The manual's drawing of the underside alone shows the socket.", "A read of the socket on one underside whose controls enclose it."),
	**{("gi", n): REFLECTOR for n in (32, 33)}, **{("gi", n): PANEL for n in range(34, 39)},
}
CURATION = base.Curation(
	stem=STEM, machine=MACHINE, game=GAME, layout=LAYOUT, dated=DATED, sources=sources, mechanisms=mechanisms,
	variant_note="Firmware revision of the same machine; the tables of switch, coil, lamp and wire names in the four images are the same.",
	revision_notes={
		"bbh_140": "sam.c dates it 02/10.", "bbh_150": "sam.c dates it 02/10.", "bbh_160": "sam.c dates it 05/10. The service tests and the probes of this record ran on it.",
		"bbh_170": "sam.c dates it 11/10. It is the only revision with a fast-flip address in the pinned sam.c, so only here can the synthetic game-on solenoid 33 be on.",
	},
	open_points=OPEN_POINTS,
	source_hashes={"manual_sha256": MANUAL_SHA256, "table_sha256": TABLE_SHA256, "script_sha256": TABLE_SCRIPT_SHA256, "table_1_10_sha256": TABLE_110_SHA256, "script_1_10_sha256": TABLE_110_SCRIPT_SHA256},
	projections={
		"bumpers (coils 9-11, switches 30-32, lamps 60-62)": "The bumper's centre.",
		"flippers (coils 15 and 16) and end-of-stroke contacts (81 and 83)": "The flipper's shaft; coils and contacts sit on the flipper assembly below the playfield.",
		"Elk (coil 14 and contact 85)": "The shaft that turns the Elk's platform; coil and contact sit on the mechanism below the playfield.",
		"slingshots (coils 17 and 18)": "The middle between the slingshot's two switches, where the kicker arm strikes.",
		"insert lamps": "The insert the lamp lights from below.",
		"auto launch (coil 2)": "The retained table's plunger.",
		"Buck's motor (coils 3 and 4) and wheel optos 37 and 45": "The motor's unit at the right end of the lead screw.",
		"Buck's hit contact 1": "The Buck near the home end of its track; the contact travels with it.",
		"Deer Blind flash (coil 26)": "The middle of the hut's roof.",
		"bird figures (lamps 27-30)": "One place for all four figures, which stand one above the other.",
	},
	disclosures=[
		"The manual's drawings are pages of one manual and count as one source, so none of them checks another.",
		"The two retained tables share their object places and count as one source.",
		"The pages machine-3 and above-2 show one machine, as do the cameras of one ad.",
		"The flash lamps of coils 25 and 27 had four places each, the table's render lights. The manual's drawing and two undersides show one socket, which keeps the placement ID .emitter.1; the others are gone.",
		"The retained table has its spinner .039 away from the place the photographs give, and the spinner's place is the drawing's.",
		"The two reflector lamps come from the drawing of the top. The parts list has four, and the other two have no place here.",
		"The back panel stands upright at the rear edge, so y is 0 for its lamps; only the panel's drawing gives their x.",
		"Nothing says which of the two relays coil 5 drives, so both have a place.",
	],
	decision=(
		"partial: the placements in unresolved_geometry rest on one weak source each. They are the trough, the gates of the ramp, the lane switches near the corners, the Bird shot and two jugs, the Buck's motor and relays, the slingshots' switches, the left rear dome, the lamp in the Deer Blind, the bird figures, the lamps of the back panel and the general illumination along the edges. "
		"Every other used or optional playfield device has a place that two independent sources confirm, or a disclosed projection onto such a place."
	),
	retained=(
		("PINMAME_MANUALS_ROOT", MANUAL_PATH, MANUAL_SHA256),
		("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/source/Big Buck Hunter Pro (Stern 2010).vpx", TABLE_SHA256), ("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/extracted-vpxtool/script.vbs", TABLE_SCRIPT_SHA256),
		("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/source/Big Buck Hunter Pro (Stern 2010) v1.10.vpx", TABLE_110_SHA256), ("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/extracted-v1.10/script.vbs", TABLE_110_SCRIPT_SHA256),
		("PINMAME_RUNTIME_EVIDENCE_ROOT", ATTRACT_PATH, ATTRACT_SHA256),
	),
)

if __name__ == "__main__":
	base.main(CURATION, __doc__)
