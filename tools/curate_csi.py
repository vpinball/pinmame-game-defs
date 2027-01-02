#!/usr/bin/env python3
"""Build the definition, knowledge note, spatial report and service-test excerpt of Stern CSI: Crime Scene Investigation (2008).

Inputs: ``csi_devices.py`` with every name, part and note; the register seed of ``csi_register.py``; the runtime summaries of
``sam_service_evidence.py`` under ``evidence/runtime/sam/``; the excerpts under
``evidence/excerpts/stern.csi-crime-scene-investigation.2008/`` and the prose in the knowledge seed. ``--write`` writes the
artifacts and ``--check`` refuses any drift. With PINMAME_MANUALS_ROOT, PINMAME_VPX_SOURCES_ROOT and
PINMAME_REVIEW_ARTIFACTS_ROOT set, every retained input is checked against its pin.
"""

from __future__ import annotations

from typing import Any

import sam_curation as base
from csi_devices import CAMERAS, GAME, IPDB, MANUAL, PHOTOS, REGISTER, ROM, RT_COIL, RT_LAMP, RT_PLAY, RT_SKULL, RT_SPIN, RT_SWITCH, RULES, SCRIPT, STEM, TABLE
from csi_register import LAYOUT
from sam_curation import mechanism, position
from sam_devices import CATALOG, CORE, dedicated_id

DATED = "2027-01-01"
MACHINE = {
	"id": "stern.csi-crime-scene-investigation.2008", "name": "CSI: Crime Scene Investigation", "manufacturer": "Stern", "year": 2008, "kind": "physical_pinball", "ipdb_id": 5348, "opdb_id": "GRokz-ML8oW",
	"playfield": {"width": 952.0, "height": 2115.0, "units": "vpx"},
}
FOLDER = "by-machine/stern.csi-crime-scene-investigation.2008"
MANUAL_FILE, MANUAL_SHA256 = "CSIManual.pdf", "bf918873d582f4fbd152db777b8ecef66c77692a88e6ddaf3ce99409e396055e"
IPDB_MANUAL_FILE, IPDB_MANUAL_SHA256 = "Stern_2008_CSI_Partial_Manual_Pink_and_Blue_pages_and_Appendices_poor_quality_areas.pdf", "a56935098dab59e3d486ed2dcab5ab57a88a87f2b637ea4f823f5cf027f29f74"
RULES_FILE, RULES_SHA256 = "CSI_rule_sheet_2.pdf", "1d90cc14d41bdf22c12d82cc183370299ad0048e85df4f45afa7097819683f10"
TABLES = "stern/csi-crime-scene-investigation-2008"
TABLE_SHA256, TABLE_SCRIPT_SHA256 = "6ebd7f068bf6e1da4efa35bd70486cba19ca29c16fc71f5efd60845d819aa54d", "ba2a4a67287602af4d8278d9eaff6fb8977f23c4e94a02845aed7cec31f9a776"
PLACEMENT_FOLDER = "review-artifacts/csi-crime-scene-investigation-2008/placement-2027-01-01/"
UPRIGHT = ", turned upright"
# (name, locator, page, width, quality, turned) of each excerpt that has a picture of the page beside it.
PAGES = (
	("playfield-parts-above", "PDF page 6, Main Playfield Top - Miscellaneous Parts and Brackets: drawing and both lists", 6, 720, 35, ""),
	("playfield-parts-below", "PDF page 7, Main Playfield Bottom - Miscellaneous Parts and Brackets: drawing and both lists", 7, 800, 40, ""),
	("trough-assembly", "PDF page 19, 4-Ball Trough Assembly 500-6318-24-ND: parts table and cut-away drawing with SW. 18 to SW. 22", 19, 800, 45, ""),
	("up-down-posts", "PDF page 32, Up/Down Post (Ball Deflector) Assemblies 500-7081-00, lettered LEFT Q5 and RIGHT Q30", 32, 1000, 75, ""),
	("center-post", "PDF page 33, Up/Down Post Assembly 500-7153-04, lettered Q12", 33, 1000, 75, ""),
	("centrifuge", "PDF page 34, Centrifuge (Spinning Disk) Assembly 500-7144-00, lettered Motor Q6, Relay Q27", 34, 1000, 75, ""),
	("skull-base", "PDF page 38, Skull Base Assembly 511-5013-00 with the cam and the three switches", 38, 1300, 75, UPRIGHT),
	("photographer", "PDF page 46, Riveted Assy, Buty #55, 510-5088-00 with the #161 bulb", 46, 1000, 75, UPRIGHT),
	("left-spinner-billboard", "PDF page 47, Spinner Assy w/ BB - Left 500-7150-00, and the lines of page 48 that differ", 47, 1000, 75, UPRIGHT),
)


def excerpt(name: str, locator: str, **fields: Any) -> dict[str, Any]:
	return base.excerpt(MACHINE["id"], name, locator, DATED, **fields)


def manual_excerpts() -> list[dict[str, Any]]:
	pictures = [excerpt(name, locator, image=f"evidence/excerpts/{MACHINE['id']}/{name}.webp", derivation=f"{MANUAL_FILE} page {page}, rendered at 300 dpi with PyMuPDF 1.26.3{turned}, reduced to {width}px wide grayscale, quality {quality} WebP") for name, locator, page, width, quality, turned in PAGES]
	return [
		excerpt("mechanism-parts", "PDF pages 18 to 29, 35 to 45 and 49: every line that names a switch, coil, motor, lamp or a part this definition uses"),
		excerpt("cabinet-parts-switches", "PDF pages 4 and 5, Cabinet - Parts & Switches: every line that names a switch, a lamp or a part this definition uses"), *pictures,
	]


def sources() -> list[dict[str, Any]]:
	seeds = {name: f"tools/seeds/stern/{STEM}-{name}.json" for name in ("register", "cameras")}
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "locator": "PinmameGetGames csi_ driver records and clone graph: root csi_240 \"CSI: Crime Scene Investigation (V2.4)\", Stern 2009, and its clones csi_102, csi_103, csi_104 and csi_200 of 2008 and csi_210 and csi_230 of 2009.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": base.PINMAME_REVISION, "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"locator": (
				"Licence: src/wpc/sam.c carries no \"// license:BSD-3-Clause\" first line, so the pinned LICENSE leaves it under the old MAME licence. src/wpc/sam.c: INITGAME(csi, GEN_SAM, sam_dmd128x32, SAM_3COL, SAM_GAME_3LEDS_CSTB | SAM_GAME_CSI) and the seven ROM and driver definitions (lines 3048-3066); "
				"the auxiliary board 520-5290-00, whose three LEDs are public lamps 86 to 88 (lines 75 and 1128); the output types of this game, solenoids 19 to 23, 25, 26, 28 and 31 as #89 bulbs, with the comment that one of the three bulbs of 22 is a #161 above the playfield (lines 1450-1456); "
				"the fast-flip address 0x0106475e of csi_240 alone (lines 1713-1714); samswitch_r, which copies each flipper button's bit into the bit beside it (lines 426-463), and the coil latches."
			),
		},
		{
			"id": MANUAL, "kind": "manual", "uri": "https://www.sternpinball.com/wp-content/uploads/2018/11/CSIManual.pdf", "sha256": MANUAL_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.", "source_id": "stern", "original_filename": MANUAL_FILE, "rights": "NOASSERTION", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": (
				f"The manual that Stern publishes, 74 picture pages, retained as {FOLDER}/{MANUAL_FILE}: the cabinet on PDF pages 4 and 5, the playfield from above and from below on 6 and 7, the assemblies on 18 to 54. Its list of switches, its lamp, coil and G.I. charts and its schematics are missing, and its own pages refer to them. "
				f"IPDB's \"Partial Manual\" ({IPDB_MANUAL_FILE}, SHA-256 {IPDB_MANUAL_SHA256}) and the copy on archive.org have the same pages."
			),
			"excerpts": manual_excerpts(),
		},
		base.sam_reference_source(MACHINE["id"], MACHINE["name"], DATED),
		{
			"id": RULES, "kind": "human_review", "uri": f"external:pinmame-manuals/{FOLDER}/{RULES_FILE}", "sha256": RULES_SHA256, "license": "NOASSERTION", "attribution": "Eddie Mole; hosted by the Internet Pinball Database", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": "Rule sheet of 1 March 2011 by a player. It names the shots and says what starts each multiball; no address comes from it.",
		},
		{
			"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLES}/source/CSI%20%28Stern%202008%29_VPX_1.00.vpx", "sha256": TABLE_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script", "known_working": True,
			"locator": f"Table version 1.00 from the user's own library, extracted with vpxtool git:v0.33.3; playfield 952 by 2115 units. Its object centres are the seed tools/seeds/stern/{STEM}-spatial.json.",
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{TABLES}/extracted-1.00/script.vbs", "sha256": TABLE_SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script",
			"locator": "The script inside the table: coil callbacks, switch handlers, the ball stack of the trough, the lamps and the flash lamps. The callbacks of coils 27 and 30 are commented out, coils 14 and 25 are not bound, and the upper flipper moves with coil 15.",
		},
		{
			"id": ROM, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/csi_240.zip", "revision": "V2.4", "sha256": "21b7b31e186f7569e0fa0680700334b7a7ac7b92e9f463ae1af8239cff3bc4a1", "license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
			"locator": "Read-only user-authorized archive, whose image has the SHA-1 5aa231bde81f7787cc06567c8b3d28c750588071 that sam.c pins. The library's images of V1.02, V1.03, V1.04, V2.0, V2.1 and V2.3 match their pins too. The tables of switch, dedicated switch, coil and lamp names in all seven images are the same, number by number.",
		},
		{
			"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5348", "license": "NOASSERTION", "attribution": "Internet Pinball Database", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": "IPDB 5348 \"CSI: Crime Scene Investigation\": Stern, manufactured November 2008, model number I-00A2; design by Pat Lawlor.",
		},
		*base.runtime_sources(STEM, MACHINE["id"], DATED),
		{
			"id": REGISTER, "kind": "human_review", "uri": f"internal:{seeds['register']}", "sha256": base.sha256_file(base.ROOT / seeds["register"]), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": f"Register of the playfield of {DATED}: the manual's drawings of the underside and the top and two photographs each of the undersides of two machines, each fitted to the objects of the retained table. tools/csi_register.py refuses a place that no second source confirms. The pictures and reads are retained under {PLACEMENT_FOLDER} with a pinned manifest.",
		},
		{
			"id": CAMERAS, "kind": "human_review", "uri": f"internal:{seeds['cameras']}", "sha256": base.sha256_file(base.ROOT / seeds["cameras"]), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": "Empty: no photograph from above is solved as a camera for this machine, so no place rests on one.",
		},
		{
			"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/csi/market", "license": "NOASSERTION", "attribution": "The owners and sellers who posted the photographs on Pinside and the contributors of IPDB", "acquired_at": "2027-01-01T00:00:00Z",
			"locator": f"207 photographs of CSI machines from Pinside's market advertisements and from IPDB, retained under {PLACEMENT_FOLDER}pictures/; sources.json there gives the address of each.",
			"excerpts": [excerpt("photographs", "The retained photographs by page, the ones the register uses and what they show about the construction", reviewed=False)],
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
		mechanism("mech.auto-launch", "Auto launch", "kicker", o(2), s(23), "A ball in the shooter lane holds microswitch 23 closed. The player plunges it by hand with the ball shooter 500-6146-00-04, or coil 2 fires it, as in every multiball.", common, assembly="500-6092-02-ND"),
		mechanism("mech.skull", "Skull", "motorized", o(29, 32, 21), s(8, 9, 10, 11, 12, 37),
			"The skull stands in the left rear corner at the end of the center ramp. A motor below the playfield turns a cam that lifts it along a guide rod and lets it down again. "
			"Coil 29 runs the motor and the relay of coil 32 selects the direction: off for up, on for down. The cam works three microswitches for the positions down (12), middle (11) and up (10). Each bit is 0 at its own position and 1 elsewhere, and the ROM runs the motor until the bit of the wanted position reads 0. "
			"With the skull down, a ball that makes the center ramp (opto 37) runs on over a wire ramp to the right flipper. With a lock lit the skull stands higher, and the ball drops into an eye and rests on switch 8 (left) or 9 (right); the retained table does this in the middle position. All the way up, the skull lets its balls out, and they roll below it through a gate into the bumpers, which starts Skull Multiball. "
			"A recreation has to start with the skull down (12 at 0, 11 and 10 at 1) and change the three bits in the order of the travel. If none of the three reads 0, the ROM keeps the motor running.",
			(MANUAL, RULES, SCRIPT, RT_SKULL, RT_COIL, RT_PLAY), [position("skull.down", "Down, eyes open to the ramp", *s(12)), position("skull.middle", "Middle", *s(11)), position("skull.up", "Up", *s(10))], "511-5013-00"),
		mechanism("mech.centrifuge", "Centrifuge", "motorized", o(6, 27, 12, 20), s(33, 34),
			"A round pen in the middle of the playfield whose floor is a rubber-covered disk on a motor's shaft. A ball that enters through the opto 33 makes the ROM switch on the motor (6) and its relay (27). The disk throws the ball round the wall, and it passes switch 34 once a turn. The ROM counts the turns down, 70 for the first lock at the factory settings of V2.4. In the centrifuge probe it switched the motor on for 8.4 seconds, with short gaps that followed the turns, and then off while the count went on. When the ball slows down it falls out of the entrance. "
			"At zero the lock is ready. The ROM holds the next ball without the motor: at the second pulse of 34 it raises the center post (12) in the entrance, and the display says BALL LOCKED. In the probe the post stayed up for 7.8 seconds and went down as the next ball was served. After that the rule sheet has the player spin the locked ball with the flipper buttons for up to 20 seconds or free it by a hit on the post, and then the multiball starts. No run shows that part.",
			(MANUAL, RULES, SCRIPT, RT_COIL, RT_PLAY, RT_SPIN), [position("centrifuge.entrance", "Ball in the entrance", *s(33)), position("centrifuge.ring", "Ball going round", *s(34))], "500-7144-00"),
		mechanism("mech.microscope", "Microscope and its magnet", "other", o(3, 28), s(5, 6, 40),
			"A plastic microscope stands over a loop at the right whose two entrances have the lane switches 5 (left) and 6 (right). A ball in the loop interrupts the opto 40 below the lens, and the ROM switches on the magnet (3), which holds the ball while the lens and the flash lamp of coil 28 light it. Then it lets the ball go. Three LEDs in the lens, public lamps 86 (blue), 87 (green) and 88 (red), show the colour of the evidence to collect. All five pieces of one colour light Microscope Multiball.",
			(MANUAL, RULES, SCRIPT, CORE, RT_LAMP, RT_COIL, RT_PLAY), assembly="500-7147-00"),
		mechanism("mech.orbit-posts", "Orbit posts", "gate", o(5, 30), s(14, 39),
			"Two posts in the loop behind the playfield's rear that their coils raise and springs draw back. They stop a ball on its way round the loop and turn it into the bumpers or into the hole of switch 36. In the gameplay probe the ROM raised post 5 for a ball on the right orbit (39), and both posts for the left spinner. No switch reports a post.", common,
			[position("post.down", "Post down"), position("post.up", "Post up")], "500-7081-00"),
		mechanism("mech.av-lab", "A/V Lab hole", "kicker", o(13), s(36), "A hole at the right rear that the loop feeds. Its ball closes 36, and after the award the up-kicker 13 lifts it through a one-way gate onto the right wire ramp, which leads to the left return lanes. The skill shot ends here too.", (*common, RULES)),
		mechanism("mech.bullet-saucer", "Bullet saucer", "kicker", o(4, 25), s(35), "A saucer below the plastic bullet at the left. It holds the ball on switch 35 while the ROM gives the award that is lit (Lab, Ballistics, CSI bonus), flashes coil 25 and then kicks the ball out with coil 4.", (*common, RULES), assembly="500-6846-01"),
		mechanism("mech.dna-targets", "D-N-A drop targets", "drop_target_bank", o(7), s(4, 3, 2), "Three drop targets at the left edge, D (4), N (3) and A (2). Each holds its switch at 1 while it is down. When all three are down the ROM lifts the bank with coil 7. Completing the word lights an award at the bullet saucer.", (*common, RULES), assembly="500-7029-03-00"),
		mechanism("mech.spinners", "Two spinners with billboards", "rotary", o(26, 31), s(7, 38), "The left spinner (7) hangs in the left orbit and the right one (38) in the lane right of the center ramp. Each closes its switch once a turn. Above each stands a billboard with a small lamp (20 left, 21 right) and a flash lamp below an amber light hat (26 left, 31 right). The left one builds up a suspect's face for Suspect Shakedown and the right one counts for Fingerprint Frenzy.", (*common, RULES)),
		mechanism("mech.flippers", "Flippers", "other", o(14, 15, 16), d(9, 10, 11, 12, 13, 14), "Coil 15 drives the left flipper, coil 16 the right one and coil 14 a small flipper at the left above them, which shoots at the targets and the loop at the right. The ROM fires them while the cabinet buttons on public 84, 82 and 88 are held. The left button has two contacts, so a consumer writes 84 and 88 together. Each flipper has a normally closed end-of-stroke contact, whose public bits 83, 81 and 87 PinMAME makes from the buttons.", (*common, CORE)),
		mechanism("mech.pop-bumpers", "Three pop bumpers", "other", o(9, 10, 11, 22), s(30, 31, 32), "Coil 9 with switch 30 at the top, coil 10 with 31 on the right and coil 11 with 32 on the left. The ROM fires each coil when its switch closes and flashes coil 22 with every hit: two lamps below the playfield and the camera of the photographer's figure. The LED modules of lamps 60 to 62 sit in the caps.", common),
		mechanism("mech.slingshots", "Slingshots", "other", o(17, 18, 19), s(26, 27), "Coil 17 with switch 26 on the left and coil 18 with 27 on the right. Each slingshot has two blade switches, one on each side of the kicker arm, on one address. The two yellow domes of coil 19 sit on the slingshots' plastics.", common, assembly="500-5849-00-ND"),
		mechanism("mech.routes", "Lanes", "other", [], s(24, 51, 25, 28, 29), "On the left the outlane 24 and two return lanes, C (51) outside and S (25) inside; on the right the return lane I (28) and the outlane 29. A ball holds a lane's switch closed for as long as it lies on it. C-S-I lights the bonus multiplier at the saucer.", (SCRIPT, RULES, RT_SWITCH, RT_PLAY)),
		mechanism("mech.bullet-targets", "Five bullet targets", "other", [], s(1, 49, 44, 45, 41), "Stand-up targets spread over the playfield, one for each bullet insert: 1 beside the saucer, 49 left of the centrifuge's entrance, 44 and 45 at the right and 41 in the microscope's loop. All five light Ballistics at the saucer. They are momentary contacts and nothing resets them.", (SCRIPT, RULES, RT_SWITCH, RT_PLAY)),
		mechanism("mech.shaker", "Optional shaker motor", "motorized", o(8), [], "Coil 8 runs the optional shaker motor in the cabinet. The ROM drives the output whether a kit is fitted or not. A machine without it is complete.", (MANUAL, RT_COIL), assembly="502-5027-00"),
	]


ABOVE = "Photographs from above of two machines with the part in view, solved with controls on all sides."
BELOW = "Undersides of two machines with controls on all sides of the part."
TABLE_ONLY = "Only the retained table places it."
EDGE = ("The retained table places it, and the other views of it lie beyond the controls of their pages.", BELOW)
TROUGH = ("It lies in the trough, beyond the controls of every page; the drawing of the top alone shows the balls' places.", "Undersides of two machines whose controls enclose the trough.")
SKULL = ("Only the retained table places the skull and its eyes.", ABOVE)
SLING = ("One source places the slingshot's parts, the drawing of the underside on the left and the retained table on the right, and the pictures of undersides do not resolve the blade switches.", "Clear reads of the slingshots' switches on the undersides of two machines.")
POST = ("The manual's drawings alone show the post, and its place lies beyond the controls of at least one of them.", BELOW)
RELAY = ("The manual's drawing of the underside alone shows the relay, and only the letters 2c and 2s suggest which output drives it.", "Undersides of two machines with the relay's wires in view, or the missing wiring pages of the manual.")
FLASH = ("The socket lies beyond the controls of the pages that show it, or only one page shows it.", BELOW)
DOMES = ("The manual's drawing of the top alone shows the dome.", ABOVE)
HAT = ("The manual's drawing of the top alone shows the light hat.", ABOVE)
SIGN = ("Only the retained table places the lamp on the billboard.", ABOVE)
TOY = ("No source shows the socket; the place is the retained table's light.", "A photograph of the lamp when it is lit, or the missing lamp chart of the manual.")
NO_READ = ("Only the retained table places it; no picture shows its socket clearly.", BELOW)
LEDS = ("The manual's drawing of the top alone shows the microscope's lens.", ABOVE)
BULLET = ("The manual's drawing of the top alone shows the bullet.", ABOVE)
BELOW_ONLY = ("The manual's drawing of the underside alone gives the socket within its controls.", BELOW)
REAR_ONLY = ("The manual's drawing of the underside alone shows the socket, beyond that page's controls.", BELOW)
REFLECTOR = ("The manual's drawing of the top alone shows the reflector.", ABOVE)
PANEL = ("The drawing of the top alone gives its x along the back panel.", "A photograph of the back panel from the front with controls on both sides of the lamp.")
OPEN_POINTS = {
	**{("switch", n): (TABLE_ONLY + " The manual's drawings show the bank, and no photograph shows its targets clearly.", ABOVE) for n in (2, 3, 4)}, ("solenoid", 7): (TABLE_ONLY + " The manual's drawings show the bank, and no photograph shows its targets clearly.", ABOVE),
	**{("switch", n): EDGE for n in (14, 24, 29, 39, 30, 81, 83)}, ("switch", 23): (TABLE_ONLY, BELOW), **{("switch", n): (TABLE_ONLY, ABOVE) for n in (7, 38, 37)},
	**{("switch", n): SKULL for n in (8, 9, 10, 11, 12)}, ("solenoid", 29): SKULL, **{("switch", n): TROUGH for n in (18, 19, 20, 21, 22)}, ("solenoid", 1): TROUGH, **{("switch", n): SLING for n in (26, 27)}, **{("solenoid", n): SLING for n in (17, 18)},
	("switch", 34): ("Only the retained table places it, and no source shows the part itself.", "A photograph of the centrifuge without its cover, or the missing switch pages of the manual."),
	("solenoid", 2): ("Only the retained table's plunger stands for the launcher.", BELOW), **{("solenoid", n): POST for n in (5, 30, 12)}, ("solenoid", 6): ("The manual's drawing of the underside alone shows the motor, beyond that page's controls.", BELOW), **{("solenoid", n): RELAY for n in (27, 32)},
	**{("solenoid", n): EDGE for n in (9, 15, 16)}, ("solenoid", 19): DOMES, **{("solenoid", n): FLASH for n in (20, 28)},
	("solenoid", 21): ("The two sockets lie beyond the controls of the pages that show them, and the drawing of the top alone shows the red dome, which no source ties to this output.", "Undersides of two machines with controls on all sides, and a photograph of the three lamps when they flash, or the missing coil chart of the manual."),
	("solenoid", 22): ("The two sockets lie beyond the controls of the photographs that show them, and no source shows where the photographer's figure stands.", "Undersides of two machines with controls on all sides, and photographs from above with the figure in view."),
	("solenoid", 23): PANEL, ("solenoid", 25): ("No source shows the socket; the place is the bullet, which the drawing of the top alone shows.", "A photograph of the lamp when it flashes, or the missing coil chart of the manual."), **{("solenoid", n): HAT for n in (26, 31)},
	**{("lamp", n): NO_READ for n in (9, 18, 30, 34, 35, 75)}, **{("lamp", n): EDGE for n in (41, 43, 47, 64)}, ("lamp", 65): ("The reads on the undersides of both machines lie up to .029 away from the table's insert and the drawings.", BELOW),
	**{("lamp", n): SIGN for n in (20, 21)}, **{("lamp", n): TOY for n in (31, 32, 33)}, ("lamp", 46): BULLET, ("lamp", 60): EDGE, **{("lamp", n): LEDS for n in (86, 87, 88)},
	**{("gi", n): BELOW_ONLY for n in (5, 6, 8, 9, 10, 13, 23)}, **{("gi", n): REAR_ONLY for n in (7, 11, 12, *range(15, 23))}, **{("gi", n): REFLECTOR for n in range(24, 29)}, **{("gi", n): PANEL for n in range(29, 39)},
}
CURATION = base.Curation(
	stem=STEM, machine=MACHINE, game=GAME, layout=LAYOUT, dated=DATED, sources=sources, mechanisms=mechanisms,
	variant_note="Firmware revision of the same machine; the tables of switch, coil and lamp names in the seven images are the same.",
	revision_notes={
		**{driver: "sam.c dates it 2008." for driver in ("csi_102", "csi_103", "csi_104", "csi_200")}, **{driver: "sam.c dates it 2009." for driver in ("csi_210", "csi_230")},
		"csi_240": "sam.c dates it 2009. The service tests and the probes of this record ran on it. It is the only revision with a fast-flip address in the pinned sam.c, so only here can the synthetic game-on solenoid 33 be on.",
	},
	open_points=OPEN_POINTS,
	source_hashes={"manual_sha256": MANUAL_SHA256, "ipdb_manual_sha256": IPDB_MANUAL_SHA256, "rules_sha256": RULES_SHA256, "table_sha256": TABLE_SHA256, "script_sha256": TABLE_SCRIPT_SHA256},
	projections={
		"bumpers (coils 9-11, switches 30-32, lamps 60-62)": "The bumper's centre.",
		"flippers (coils 14-16) and end-of-stroke contacts (81, 83 and 87)": "The flipper's shaft; coils and contacts sit on the flipper assembly below the playfield.",
		"skull (coil 29 and switches 10-12)": "The skull; the motor and its switches sit below the playfield.",
		"microscope opto 40": "The magnet's core in the loop below the lens.",
		"slingshot coils (17 and 18)": "The place where the kicker arm strikes.",
		"insert lamps": "The insert the lamp lights from below.",
		"auto launch (coil 2)": "The retained table's plunger.",
		"centrifuge and microscope flash (coils 20 and 28)": "The opening below which the socket sits.",
		"bullet flash (coil 25)": "The bullet.",
		"photographer's figure (third place of coil 22) and illumination lamps 31-33": "The light that the retained table draws for the output.",
		"microscope LEDs (lamps 86-88)": "The LED board in the lens, one place for all three.",
	},
	disclosures=[
		"The manual's drawings are pages of one manual and count as one source, so none of them checks another.",
		"The pages front-1 and rear-1 show one machine, and front-2 and rear-2 another.",
		"The general illumination's list of sockets is made from the drawings: no chart counts them. Two openings that the drawing of the underside shows, a large round one and a long one near switch 14, are not identified and are left out.",
		"The socket gL2 of the drawing could not be found at its place on the photograph front-2, and gL4 was read .024 away from it, so both are observed only.",
		"Nothing identifies the third lamp of coil 21; the red dome at the upper left corner is the only lamp without another name.",
		"The back panel stands upright at the rear edge, so y is 0 for its lamps; only the drawing of the top gives their x.",
		"The retained table has one trigger for the magnet and switch 40, and its right slingshot is one wall, which stands for both blade switches.",
	],
	decision=(
		"partial: the placements in unresolved_geometry rest on one weak source each. They are the trough, the lane switches along the edges, both spinners, the skull with its eyes, the lower flippers, the top bumper, the slingshots, the posts, the motor and the relays, the flash lamps, the signs and toy lamps, a few inserts and the general illumination that no second source shows. "
		"Every other used or optional playfield device has a place that two independent sources confirm, or a disclosed projection onto such a place."
	),
	retained=(
		("PINMAME_MANUALS_ROOT", f"{FOLDER}/{MANUAL_FILE}", MANUAL_SHA256), ("PINMAME_MANUALS_ROOT", f"{FOLDER}/{IPDB_MANUAL_FILE}", IPDB_MANUAL_SHA256), ("PINMAME_MANUALS_ROOT", f"{FOLDER}/{RULES_FILE}", RULES_SHA256),
		("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/source/CSI (Stern 2008)_VPX_1.00.vpx", TABLE_SHA256), ("PINMAME_VPX_SOURCES_ROOT", f"{TABLES}/extracted-1.00/script.vbs", TABLE_SCRIPT_SHA256),
	),
)

if __name__ == "__main__":
	base.main(CURATION, __doc__)
