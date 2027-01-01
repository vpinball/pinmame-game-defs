#!/usr/bin/env python3
"""Build the definition, knowledge note, spatial report and service-test excerpt of Stern Wheel of Fortune (2007).

Inputs: ``wheel_of_fortune_devices.py`` with every name, part and note; the register, camera and wheel seeds of
``wheel_of_fortune_register.py``; the runtime summaries of ``sam_service_evidence.py`` under ``evidence/runtime/sam/``; the
excerpts under ``evidence/excerpts/stern.wheel-of-fortune.2007/`` and the prose in the knowledge seed. ``--write`` writes the
artifacts and ``--check`` refuses any drift. With PINMAME_MANUALS_ROOT, PINMAME_VPX_SOURCES_ROOT and
PINMAME_REVIEW_ARTIFACTS_ROOT set, every retained input is checked against its pin.
"""

from __future__ import annotations

from typing import Any

import sam_curation as base
from sam_curation import mechanism, position
from sam_devices import CATALOG, CORE, dedicated_id
from shrek_devices import provenance
from wheel_of_fortune_devices import (
	CAMERAS, GAME, IPDB, MANUAL, PHOTOS, REGISTER, ROM, RT_BANK, RT_COIL, RT_DOT, RT_LED, RT_MOTOR, RT_PLAY, RT_SWITCH, SCRIPT, STEM, TABLE, WHEEL_BOARD,
)
from wheel_of_fortune_register import LAYOUT

DATED = "2027-01-01"
MACHINE = {
	"id": "stern.wheel-of-fortune.2007", "name": "Wheel of Fortune", "manufacturer": "Stern", "year": 2007, "kind": "physical_pinball", "ipdb_id": 5254, "opdb_id": "G417d-MJkXV",
	"playfield": {"width": 952.0, "height": 2115.0, "units": "vpx"},
}
MANUAL_FILE = "Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf"
MANUAL_PATH = f"by-machine/stern.wheel-of-fortune.2007/{MANUAL_FILE}"
MANUAL_SHA256 = "539b9b2bef7110cf6df4ca99f5466cda27bb4570eec794158ccf55e84528ce56"
TABLES = "stern/wheel-of-fortune-2007"
TABLE_SHA256, TABLE_SCRIPT_SHA256 = "9cd311e02fcc21ea3c92c21c225337fccc0a73b04fc11872182f717663f13a1e", "1af473da9c1f886f75c34459a93cbd67220051d59efe57744baf3e4aa7a4675c"
PLACEMENT_FOLDER = "review-artifacts/wheel-of-fortune-2007/placement-2027-01-01/"
DRAWN = f"{MANUAL_FILE} page {{}}, born-digital page rendered for legibility ({{}}"
# (name, locator, checked a second time against the page, how its picture was made) of every transcript of the manual.
PAGES = (
	("manual-switch-matrix", "PDF pages 6 and 7 (DR. 4 and DR. 5): the switch matrix grid with the dedicated switches, and the labels of the switch location drawing", True, ""),
	("manual-lamp-matrix", "PDF pages 8 and 9 (DR. 6 and DR. 7): the lamp matrix grid, and the labels of the lamp location drawing", True, ""),
	("manual-coil-chart", "PDF pages 10 and 11 (DR. 8 and DR. 9): the coils detailed chart table, and the labels of the coil and flash lamp location drawing", True, ""),
	("manual-gi-and-flippers", "PDF pages 113 and 117 (printed 93 and 97): the general illumination circuits and the flipper circuits; the picture shows page 113's drawings", True, DRAWN.format("113, crop box 0.1,0.1,0.46,0.95", "smallest type in region 1.2pt, targeting 11px glyphs), rendered at 176 dpi, capped to 540px wide, colour, 540x1651 WebP quality 45")),
	("manual-assemblies", "PDF pages 84 to 93 and 96 to 107 (printed 64 to 73 and 76 to 87): the parts tables and callouts of every playfield assembly this definition uses", False, ""),
	("manual-wheel-and-display-boards", "PDF pages 151 to 157 (printed 131 to 137): the opto amplifier, the wheel's LED and opto board and the mini dot display; the picture shows page 155's drawing of the wheel's board", False, DRAWN.format("155, crop box 0.05,0.03,0.97,0.8", "smallest type in region 8.0pt, targeting 11px glyphs), rendered at 99 dpi, grayscale, 775x840 WebP quality 50")),
)


def excerpt(name: str, locator: str, **fields: Any) -> dict[str, Any]:
	return base.excerpt(MACHINE["id"], name, locator, DATED, **fields)


def manual_excerpts() -> list[dict[str, Any]]:
	return [excerpt(name, locator, reviewed=reviewed, **({"image": f"evidence/excerpts/{MACHINE['id']}/{name}.webp", "derivation": derivation} if derivation else {})) for name, locator, reviewed, derivation in PAGES]


def seed_source(name: str, identifier: str, locator: str) -> dict[str, Any]:
	path = f"tools/seeds/stern/{STEM}-{name}.json"
	return {"id": identifier, "kind": "human_review", "uri": f"internal:{path}", "sha256": base.sha256_file(base.ROOT / path), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "locator": locator}


def sources() -> list[dict[str, Any]]:
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "locator": "PinmameGetGames wof_ driver records and clone graph: root wof_500 \"Wheel of Fortune (V5.0)\" of 2007 and its 20 clones, 19 of them of 2007 and wof_602h of 2009, all Stern.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"locator": (
				"Licence: src/wpc/sam.c carries no \"// license:BSD-3-Clause\" first line, so the pinned LICENSE leaves it under the old MAME licence. src/wpc/sam.c: wofGameData, the simulated wheel mechwofWheel and the ROM and driver definitions (lines 2838-2919); "
				"the latches of the wheel's LEDs, public lamps 81 to 128 (lines 1044-1066), which commit 4440bcc40 of 2024-02-09 renumbered; the mini display of 35 by 5 dots as the second display (lines 1078-1125); the fast-flip addresses of wof_602h and wof_500 (lines 1655-1658); "
				"samswitch_r, which copies each flipper button's bit into the bit beside it (lines 426-463), and the coil latches."
			),
		},
		{
			"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/5254/Stern_2007_Wheel_Of_Fortune_Service_Game_Manual.pdf", "sha256": MANUAL_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database", "source_id": "ipdb", "original_filename": MANUAL_FILE, "rights": "NOASSERTION", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				"Complete service manual, 204 vector pages. Charts and location drawings: PDF pages 6 to 11. The game's own tests: 37. Assemblies: 84 to 107. General illumination: 113. Terminal strips below the playfield: 116. Flipper circuits: 117. Opto amplifier: 151. The wheel's board: 152 to 155. Mini dot display: 156 and 157."
			),
			"excerpts": manual_excerpts(),
		},
		base.sam_reference_source(MACHINE["id"], MACHINE["name"], DATED),
		{
			"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLES}/source/Wheel%20of%20Fortune%20%28Stern%202007%29%20v1.1.vpx", "sha256": TABLE_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script", "known_working": True,
			"locator": f"Table version 1.1 from the user's own library, extracted with vpxtool git:v0.33.3; playfield 952 by 2115 units. Its object centres are the seed tools/seeds/stern/{STEM}-spatial.json, and its picture of the bare, drilled board is a page of the register.",
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{TABLES}/extracted-v1.1/script.vbs", "sha256": TABLE_SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script",
			"locator": "The script inside the table, for wof_500 with HandleMechanics on: coil callbacks, switch handlers, the ball stack of the trough, the lamps and the flash lamps. It turns its wheel after PinMAME's simulated one (GetMech 0). It pulses 30 from the bottom bumper and 32 from the left one where the ROM and the manual have 32 and 30, plays a knocker for coil 24 and numbers the wheel's LEDs as PinMAME did before February 2024.",
		},
		{
			"id": ROM, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/wof_500.zip", "revision": "V5.0", "sha256": "514f631f2bc91c24654fef1a62cebc6dac7133b054ff2e4eb82b3262f6ea1626", "license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
			"locator": (
				"Read-only user-authorized archive, whose image has the SHA-1 b6e6dcfa782720e7d0ce36f8ea33a0d05763d6bd that sam.c pins. The images of the 19 other revisions of 2007 in the library match their pins too, and the tables with the names and numbers of the switches, coils and lamps are the same in all 20. "
				"wof_602h is not in the library."
			),
		},
		{
			"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5254", "license": "NOASSERTION", "attribution": "Internet Pinball Database", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": "IPDB 5254 \"Wheel of Fortune\": Stern, manufactured October 2007, model I-0098, 4 players; design by Dennis Nordman.",
		},
		*base.runtime_sources(STEM, MACHINE["id"], DATED),
		seed_source("register", REGISTER, f"Register of the playfield of {DATED}: three of the manual's vector drawings fitted to the table's picture of the bare, drilled board. tools/wheel_of_fortune_register.py refuses a place that no second source confirms. The pictures are retained under {PLACEMENT_FOLDER} with a pinned manifest."),
		seed_source("cameras", CAMERAS, f"Cameras of {DATED}: thirteen photographs of five machines from above, solved from parts at known heights, place the parts that stand above the board. Two readers read every picture without knowing the table's places."),
		seed_source("wheel", WHEEL_BOARD, f"The wheel's board of {DATED}: the places of its parts in points of PDF page 155, and the lamps around its rim as two readers read them on six photographs of three machines."),
		{
			"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/wheel-of-fortune", "license": "NOASSERTION", "attribution": "The owners and sellers who posted the photographs on Pinside and sent them to the Internet Pinball Database", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": f"Photographs of Wheel of Fortune machines from Pinside's market advertisements and from IPDB, retained under {PLACEMENT_FOLDER}pictures/; sources.json there gives the address of each.",
			"excerpts": [excerpt("photographs", "The retained photographs, the page each comes from and what the measurements use, and the wedges of the printed wheel")],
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
			[position("trough.ball-4", "Ball at the left end", *s(18)), position("trough.ball-3", "Third ball", *s(19)), position("trough.ball-2", "Second ball", *s(20)), position("trough.ball-1", "Ball at the up-kicker", *s(21)), position("trough.exit", "Ball in the upper beam", *s(22))], "500-6318-14-ND"),
		mechanism("mech.auto-launch", "Auto launch", "kicker", o(2), s(23), "A ball in the shooter lane holds microswitch 23 closed. The player plunges it by hand with the ball shooter 500-6146-00-04, or coil 2 fires it, as in every multiball.", common),
		mechanism("mech.wheel", "Wheel of Fortune", "motorized", o(4, 5, 6, 7), s(47),
			"An upright wheel with 24 printed wedges stands at the rear of the playfield and turns on the shaft of a stepper motor. The ROM steps the motor's four windings with coils 4 to 7, two at a time, in the order 4, 6, 5, 7 for one direction and 4, 7, 5, 6 for the other, and turns the wheel both ways. "
			"A flag bracket on the hub passes through the slotted opto 47 on the board behind the wheel once a turn. The ROM counts its steps from there: with 47 closed its Wheel Motor Test says STOPPED AT \"500,000\" and moves on to another wedge. The manual says the same alignment runs at power-up and when the wheel is used. "
			"The board behind the wheel stands still. Its 38 LEDs are the public lamps 81 to 128: 24 red ones around the rim, a red, a yellow and a blue one at the contestants' pointers, three white ones in a row behind the wedge at each pointer and two at the lower edge. The four flash LEDs of coil 25 light the wheel from behind. "
			"With mechanics mask 1 pinned PinMAME simulates this wheel from the outputs 4 and 6 and works public 47 itself: 398 steps a turn, position 0 to 359 from its first mechanism, 47 closed at 358 and above. Without the mask a recreation has to close 47 once in each turn, or the ROM's wheel never finds its home.",
			(MANUAL, PHOTOS, CORE, SCRIPT, RT_MOTOR, RT_LED, RT_PLAY), [position("wheel.home", "Home: the flag in the opto", *s(47)), position("wheel.turning", "Any other position")], "500-7083-00"),
		mechanism("mech.drop-targets", "Three in-line drop targets", "drop_target_bank", o(8), s(39, 40, 41),
			"Three drop targets stand one behind the other in a lane: 39 in front, 40 in the middle and 41 at the back. Each falls on a hit and its flag enters a slotted opto, which reads closed while the target is down. Coil 8 raises all three at once. "
			"When a game starts with the targets down, the ROM fires coil 8 as it starts the ball. It does not fire when the third target falls. In the gameplay probe the middle target lights BIG MONEY and the rear one the Wild Card.",
			(*common, RT_BANK), [position("drops.up", "All three targets up"), position("drops.front-down", "Front target down", *s(39)), position("drops.middle-down", "Middle target down", *s(40)), position("drops.rear-down", "Rear target down", *s(41))], "500-6982-03"),
		mechanism("mech.mini-ramp-lock", "Mini ramp lock", "gate", o(22), s(33),
			"A ball that goes over the small metal ramp in the middle of the playfield falls behind it, onto the rollover 33, where a post stands in its way. The post stands up without power. Coil 22 pulls it down and lets the ball go. "
			"Spelling M-U-L-T-I-B-A-L-L on the nine targets lights the lock. In the gameplay probe a ball on 33 then starts the wheel and the ROM asks the player to stop it with a contestant target; two left ramps later the ROM fires coil 22 and serves the other balls with coils 1 and 2.",
			common, [position("lock.held", "Post up, ball held", *s(33)), position("lock.open", "Post down")], "500-5867-12-ND"),
		mechanism("mech.left-ramp-post", "Left ramp post", "gate", o(23), s(53), "A post below the playfield that coil 23 pushes up to stop a ball on the left plastic ramp; without power it lies out of the way. In the gameplay probe the ROM works it with the centre ramp's beam 53 and with nothing else. No switch reports the post.", common, [position("post.down", "Post down"), position("post.up", "Post up")], "500-7094-00"),
		mechanism("mech.contestants", "Three contestants", "toy", o(12, 13, 14, 19, 20, 21), s(36, 37, 38),
			"Bobble-heads of Lonnie in red, Maria in yellow and Keith in blue stand in front of the wheel, each on the plunger of a small coil and each with a target in front: 36, 37 and 38. A hit makes the contestant jump (coils 12, 13 and 14) and flash (coils 19, 20 and 21), and the next contestant takes the turn. "
			"While the display says STOP THE WHEEL, hitting a contestant's target stops the turning wheel.", common, [position("contestant.down", "At rest"), position("contestant.up", "Jumped up")], "500-7103-00"),
		mechanism("mech.flippers", "Lower flippers", "other", o(15, 16), d(9, 10, 11, 12), "Coil 15 drives the left flipper and coil 16 the right one; the ROM fires them while the cabinet buttons on public 84 and 82 are held. One winding kicks and holds: the manual gives a pulse of 40 ms and then 1 ms in every 12 ms. Each flipper has a normally closed end-of-stroke contact, whose public bits 83 and 81 PinMAME makes from the buttons.", (*common, CORE)),
		mechanism("mech.pop-bumpers", "Three pop bumpers", "other", o(9, 10, 11, 30), s(30, 31, 32), "Coil 9 with switch 30 on the left, coil 10 with 31 on the right and coil 11 with 32 at the bottom. The ROM fires each coil when its switch closes and flashes coil 30 between them. The LED modules of lamps 60 to 62 sit in the caps.", common),
		mechanism("mech.slingshots", "Slingshots", "other", o(17, 18), s(26, 27), "Coil 17 with switch 26 on the left and coil 18 with 27 on the right. Each slingshot has two blade switches, one on each side of the kicker arm, on one address.", common, assembly="500-5849-00-ND"),
		mechanism("mech.left-ramp", "Left ramp", "other", o(27), s(52, 6), "A plastic ramp with a wire gate at its entrance (52) and one at its exit (6). The ROM counts a ramp at the exit gate, flashes coil 27 and lights the extra ball at ten ramps.", common, assembly="500-7084-00"),
		mechanism("mech.right-ramp", "Right ramp and skill shot", "other", o(29), s(50, 51), "A plastic ramp at the right. A ball that goes up it interrupts the beam 51, and the ROM flashes coil 29. The skill shot from the plunger runs over the same plastic and leaves through the wire gate 50; the ROM then starts a TOSS UP on the wheel.", common),
		mechanism("mech.center-ramp", "Center ramp", "other", o(28), s(53), "A metal scoop bends the ball back onto a wire ramp, where it interrupts the beam 53. The ROM flashes coil 28, turns the wheel and works the left ramp's post.", common, assembly="515-7657-00"),
		mechanism("mech.routes", "Orbits, lanes and the double center drain", "other", [], s(1, 2, 24, 25, 28, 29, 42, 43, 45, 57, 58, 59, 60), "The left orbit passes 58 and then 57, the right orbit 60 and then 59. Each side has an outlane with two switches, 24 above 42 at the left and 29 above 43 at the right, and a return lane, 25 and 28. The flippers stand wide apart with two lanes between them, 1 at the left and 2 at the right. 45 is the Wild Card lane. A ball holds a lane's switch closed for as long as it lies on it.", common),
		mechanism("mech.fixed-targets", "M-U-L-T-I-B-A-L-L targets", "other", [], s(8, 7, 13, 61, 14, 9, 10, 11, 12), "Nine stand-up targets in three groups: M and U (8, 7), L, T and I (13, 61, 14) and B, A, L and L (9, 10, 11, 12). All nine light the multiball lock. They are momentary contacts and nothing resets them.", common),
	]


LANGUAGES = {"": "English", "f": "French", "g": "German", "i": "Italian", "l": "Spanish"}
REVISIONS = ("100", "200", "200f", "200g", "200i", "300", "300f", "300g", "300i", "300l", "400", "400f", "400g", "400i", "401l", "500", "500f", "500g", "500i", "500l")


def revision_notes() -> dict[str, str]:
	notes = {}
	for revision in REVISIONS:
		text = f"{LANGUAGES[revision[3:]]}. "
		text += "The service tests and the probes of this record ran on it." if revision == "500" else "The tables with the names and numbers of its switches, coils and lamps are the same as in wof_500."
		if not revision.startswith("500"):
			text += " sam.c knows no fast-flip address for it, so public solenoid 33 stays 0."
		notes[f"wof_{revision}"] = text
	return {**notes, "wof_602h": "The home ROM of 2009, which sam.c calls unofficial but apparently compiled by Stern. Its image is not in the library, so nothing here was checked against it."}


MINI_DISPLAY = {
	"id": "display.mini", "label": "Mini dot display in the playfield", "kind": "dmd", "controller_index": 1, "width": 35, "height": 5,
	"provenance": provenance(CORE, MANUAL, RT_DOT),
}
CURATION = base.Curation(
	stem=STEM, machine=MACHINE, game=GAME, layout=LAYOUT, dated=DATED, sources=sources, mechanisms=mechanisms, status="author_ready", displays=(MINI_DISPLAY,),
	variant_note="Firmware revision of the same machine.",
	revision_notes=revision_notes(),
	open_points={},
	source_hashes={"manual_sha256": MANUAL_SHA256, "table_sha256": TABLE_SHA256, "script_sha256": TABLE_SCRIPT_SHA256},
	projections={
		"bumpers (coils 9-11, switches 30-32, lamps 60-62)": "The bumper's centre.",
		"flippers (coils 15 and 16) and end-of-stroke contacts (81 and 83)": "The flipper's shaft; coils and contacts sit on the flipper assembly below the playfield.",
		"slingshots (coils 17 and 18)": "The middle between the slingshot's two switches, where the kicker arm strikes.",
		"insert lamps": "The insert the lamp lights from below.",
		"auto launch (coil 2)": "The shooter lane's switch, where the launcher meets the ball.",
		"up-kicker (coil 1) and the trough's optos 21 and 22": "The up-kicker's hole.",
		"trough rollers (18-20)": "The centre of the ball that rests on the switch: balls of 1-1/16 in. lie one behind the other from the up-kicker along the trough.",
		"wheel stepper motor (coils 4-7)": "The motor's shaft.",
		"drop target reset (coil 8)": "The middle one of the three targets that the coil raises.",
		"contestants (coils 12-14)": "The round opening through which the bobble-head's plunger works.",
		"ramp beams 51 and 53": "The middle between the two opto boards.",
		"reflector lamps (G.I. 38-41)": "The fixed foot of the lamp's mount; the bulb can be turned and stands 0.035 to 0.071 away; register.game.reflector_bulbs gives the distance on each photograph.",
		"back panel (coils 26 and 32, G.I. 42-51)": "The place along the panel, at the rear edge.",
		"parts of the upright wheel board": "The place above the playfield, seen from straight above.",
	},
	disclosures=[
		"The manual's drawings are pages of one manual and count as one source, so none of them checks another.",
		"No drawing or photograph shows the trough's three roller switches. Their places are the centres of the balls that rest on them, counted in ball widths from the up-kicker; the manual's labels only confirm the order.",
		"The cameras of one advertisement show one machine.",
		"The back panel stands upright at the rear edge, so y is 0 for its lamps. The photographs of one machine and the manual's drawing of the panel each give the place along it, and the two differ by 0.013 at most.",
		"The wheel's board stands upright and leans a little, so its LEDs lie nearly on one line in this space; their height is not recorded here.",
		"The retained table numbers the wheel's LEDs as PinMAME did before February 2024. The ROM's own LED test settles the numbers of the pinned revision.",
	],
	decision="author_ready: every used or optional playfield device has a place that two independent sources confirm, a place that rests on one factory drawing inside its controls, or a disclosed projection onto such a place.",
	retained=(
		("PINMAME_MANUALS_ROOT", MANUAL_PATH, MANUAL_SHA256),
		("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/source/Wheel of Fortune (Stern 2007) v1.1.vpx", TABLE_SHA256), ("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/extracted-v1.1/script.vbs", TABLE_SCRIPT_SHA256),
	),
)

if __name__ == "__main__":
	base.main(CURATION, __doc__)
