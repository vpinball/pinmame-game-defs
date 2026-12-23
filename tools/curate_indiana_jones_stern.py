"""Build the reviewed Stern Indiana Jones (2008) machine definition.

Deterministic and side-effect free until ``--write`` is passed. The device tables live in
``indiana_jones_stern_devices.py``; the recreation note is the seed
``tools/seeds/stern/indiana-jones-2008-knowledge.md``. Excerpts under
``evidence/excerpts/stern.indiana-jones.2008/`` and the compact runtime summaries under
``evidence/runtime/sam/indiana-jones-stern-*.json`` are committed inputs: this script digests them
into the source records and refuses to run when one is missing.

Usage::

	python tools/curate_indiana_jones_stern.py --check    # fail if the committed artifacts drift
	python tools/curate_indiana_jones_stern.py --write    # regenerate the definition, knowledge note and audit
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import drawing_callouts  # noqa: E402
import indiana_jones_stern_devices as dev  # noqa: E402
import indiana_jones_stern_spatial as spatial  # noqa: E402
from indiana_jones_stern_devices import CATALOG, CORE, IPDB, MANUAL, ROM, RT_BOOT, RT_COIL, RT_DEDICATED, RT_LAMP, RT_SWITCH, SCRIPT, TABLE, provenance  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.indiana-jones.2008"
DEFINITION_PATH = ROOT / "machines/partial/stern/indiana-jones-2008.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/indiana-jones-2008.md"
KNOWLEDGE_SEED = ROOT / "tools/seeds/stern/indiana-jones-2008-knowledge.md"
AUDIT_PATH = ROOT / "reports/spatial/stern/indiana-jones-2008.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/stern/indiana-jones-2008.json"
EXCERPT_ROOT = ROOT / "evidence/excerpts/stern.indiana-jones.2008"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
SCRIPT_CORPUS = "vpx.script.indiana-jones-stern-hanibal-2.6-corpus"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"

MANUAL_SHA256 = "47608a85e89140fd19fe183dab16d13591e879379296265840f8e1a0f926051e"
TABLE_SHA256 = "8dbacf1ae651f93deaa06c26075003341402fa9d91da9171213d8ccc537672bb"
SCRIPT_SHA256 = "85974b6382fa430ea36fb338f049350c1e138c50a2dc9f2a3b17c6c749ce0615"
CORPUS_SCRIPT_SHA256 = "e1250852097204134e816ff803abf14fd8666633d082bc8682ca75c0545fd129"
MANUAL_RELATIVE = "by-machine/stern.indiana-jones.2008/archive-Stern_Pinball_Indiana_Jones_Manual/Stern_Indiana_Jones_Manual.pdf"
VPX_RELATIVE = "stern/indiana-jones-2008"
TABLE_RELATIVE = "source/Indiana Jones (Stern 2008)-Hanibal-2.6.vpx"
SCRIPT_RELATIVE = "source/Indiana Jones (Stern 2008)-Hanibal-2.6.vbs"
IPDB_SHA256 = "b97cf8a674ae7b1bde4b2b8c1ef270bb2d9d5997a60033adb2901a88281bfdb5"

CATALOG_JSON = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG_JSON["drivers"] if driver["id"].startswith("ij4_")}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(identifier: str, filename: str, locator: str, method: str = "mixed", reviewed: bool = False, transcribed_by: str = "curator, 2026-10-30") -> dict[str, Any]:
	path = EXCERPT_ROOT / filename
	if not path.is_file():
		raise FileNotFoundError(f"missing excerpt {path}")
	return {"id": identifier, "locator": locator, "method": method, "path": path.relative_to(ROOT).as_posix(), "reviewed": reviewed, "sha256": sha256_file(path), "transcribed_by": transcribed_by}


def runtime_summary(name: str) -> dict[str, Any]:
	path = RUNTIME_ROOT / name
	if not path.is_file():
		raise FileNotFoundError(f"missing runtime summary {path}")
	return json.loads(path.read_text(encoding="utf-8"))


def runtime_source(identifier: str, filename: str, locator: str, excerpts: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	summary = runtime_summary(filename)
	raw = summary["runtime"]["raw_runs"][0]
	source = {
		"id": identifier, "kind": "runtime_scenario", "uri": f"internal:evidence/runtime/sam/{filename}",
		"revision": PINMAME_REVISION, "sha256": raw["sha256"], "locator": locator, "license": "NOASSERTION",
		"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
	}
	if excerpts:
		source["excerpts"] = excerpts
	return source


def sources() -> list[dict[str, Any]]:
	boot = runtime_summary("indiana-jones-stern-ij4_210-boot-start.json")
	rom_sha = boot["runtime"]["rom_archive_sha256"]
	result: list[dict[str, Any]] = [
		{"attribution": "PinMAME contributors", "id": CATALOG, "kind": "pinmame_catalog", "license": "BSD-3-Clause", "locator": "PinmameGetGames ij4_ driver records and clone graph (root ij4_210).", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{"attribution": "PinMAME contributors", "id": CORE, "kind": "pinmame_core", "license": "LicenseRef-PinMAME-Old-MAME", "locator": "src/wpc/sam.c: INITGAME(ij4, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_GAME_IJ4) and the ij4_ driver family (root ij4_210); the SAM_GAME_IJ4 branch of the AUX_DRV write (0x02400026) that publishes data bits 3-5 on public solenoids 54-56; the ij4_ output typing (lamp 27 LED strobe, solenoids 19-23, 25, 28-29 and 31-32 as #89 bulbs, 54-57 as LED); the ij4_210 fast-flip address 0x01072dea behind synthetic solenoid 33; the IJ4/CSI flipper and timer hacks; the public switch, lamp and GI conversions shared by every S.A.M. game.", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{
			"acquired_at": "2026-10-30T13:52:02Z", "attribution": "Stern Pinball, Inc.", "id": MANUAL, "kind": "manual", "license": "NOASSERTION", "original_filename": "Stern_Indiana_Jones_Manual.pdf", "rights": "NOASSERTION",
			"sha256": MANUAL_SHA256, "source_id": "Stern_Pinball_Indiana_Jones_Manual", "uri": "https://archive.org/download/Stern_Pinball_Indiana_Jones_Manual/Stern_Indiana_Jones_Manual.pdf",
			"locator": "Internet Archive item Stern_Pinball_Indiana_Jones_Manual (uploader wouterdevlieger@gmail.com, published 2017-08-06, no rights metadata; details https://archive.org/details/Stern_Pinball_Indiana_Jones_Manual), 203-page Stern Pinball service game manual (footer 820-6384-00 Rev. C, 2008). The PDF's text layer uses a shifted font encoding and prints phantom marks, so every cell was read from 150-300 dpi renders. Set-up: PDF page 3. Switch/lamp/coil grids and DR.5/DR.7/DR.9 location drawings: pages 6-11. Tests and adjustments: 34-37, 53. Parts and assemblies: 66-107 (bulbs and sockets 80-82). Wiring and PCBs: 111-157.",
			"excerpts": [
				excerpt("excerpt.indiana-jones-stern.switch-matrix", "manual-switch-matrix.md", "PDF page 6: switch matrix grid 1-64, dedicated switches D-1 to D-24, DIP switch D-25 to D-32"),
				excerpt("excerpt.indiana-jones-stern.lamp-matrix", "manual-lamp-matrix.md", "PDF page 8: lamp matrix grid 1-80"),
				excerpt("excerpt.indiana-jones-stern.coil-chart", "manual-coil-chart.md", "PDF page 10: coils detailed chart table Q1-Q32 and the Aux. Out LED flash rows #36-#38"),
				excerpt("excerpt.indiana-jones-stern.assemblies-and-circuits", "manual-assemblies-and-circuits.md", "PDF pages 3, 7, 9, 11, 34-37, 53, 66-107, 111-113, 116-118, 120, 123, 149-157: set-up text, tests, adjustments, bulbs, assemblies, relay/motor wiring, G.I., terminal strips, flipper circuit, shaker motor PCB, opto boards, insert lamp PCB, ticket outputs and LED flash boards", method="model", transcribed_by="curator, 2026-10-30; candidate transcription, not yet checked cell by cell against the renders"),
			],
		},
		{"acquired_at": "2026-10-30T14:20:54Z", "attribution": "Internet Pinball Database", "id": IPDB, "kind": "human_review", "license": "NOASSERTION", "locator": "IPDB 5306 \"Indiana Jones\" (Stern Pinball, April 2008, model I-00A4, Stern S.A.M. board system, 4 players): flippers (2), pop bumpers (4), slingshots (4), standup targets (19), captive balls (3), Newton balls (2), spinning targets (2), kick-out hole (1), scoop (1), stop magnet (1), plunger skill shot, 8-ball multiball; the upper playfield has a captive ball area with two slingshots; wiring for an optional factory shaker motor; toys: an Ark that holds 4 balls in play and opens to spit them out, crystal skull, Holy Grail, Cairo Swordsman, Sankara stone. Design John Borg, art Kevin O'Connor. Fetched through the Wayback id_ form; page SHA-256 " + IPDB_SHA256 + ".", "sha256": IPDB_SHA256, "uri": "https://www.ipdb.org/machine.cgi?id=5306"},
		{
			"attribution": "Hanibal, freneticamnesic, Highlnder00, GLXB and other listed table authors", "id": TABLE, "kind": "vpx_table", "license": "NOASSERTION", "known_working": True,
			"locator": "Indiana Jones (Stern 2008)-Hanibal-2.6.vpx from the user's VPX archive (149,934,080 bytes; info.json table name \"Indiana Jones Hanibal's 4k\", version 2.4, saved 2024-03-09), extracted with vpxtool. Playfield bounds left 0, top 0, right 972, bottom 2115. Its embedded script is the pinned known-working corpus script for this table.",
			"sha256": TABLE_SHA256, "uri": "external:vpx-sources/stern/indiana-jones-2008/source/Indiana Jones (Stern 2008)-Hanibal-2.6.vpx",
		},
		{
			"attribution": "Table authors credited in the script", "id": SCRIPT, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Embedded Script stream of the exact retained table (2,473 lines, cGameName \"ij4_210\", LoadVPM sam.vbs 3.43, HandleMechanics 1). Used for controller-facing behaviour: which public switches it pulses (vpmTimer.PulseSw) or holds (Controller.Switch), its ball stacks (bsTrough 21, 20, 19, 18, 17; bsVUK 11; bsMapVUK 45), the SolCallback list (1-7, 15-16, 19-23, 25-32 and 36-38) and the lamp bindings 7-80.",
			"sha256": SCRIPT_SHA256, "uri": "external:vpx-sources/stern/indiana-jones-2008/source/Indiana Jones (Stern 2008)-Hanibal-2.6.vbs",
		},
		{
			"attribution": "Table authors credited in the script; jsm174/vpx-standalone-scripts contributors", "id": SCRIPT_CORPUS, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Pinned known-working corpus script Indiana Jones (Stern 2008)-Hanibal-2.6.vbs.original (jsm174/vpx-standalone-scripts revision 15d112648a1b94b9f59eb8b3c335d57283653c50). It is the retained table's embedded script apart from line endings, so it identifies the table and does not corroborate it independently. The recorded SHA-256 is that of the blob at the pinned revision.",
			"sha256": CORPUS_SCRIPT_SHA256, "uri": "https://github.com/jsm174/vpx-standalone-scripts/blob/15d112648a1b94b9f59eb8b3c335d57283653c50/Indiana%20Jones%20%28Stern%202008%29-Hanibal-2.6/Indiana%20Jones%20%28Stern%202008%29-Hanibal-2.6.vbs.original", "revision": "15d112648a1b94b9f59eb8b3c335d57283653c50",
		},
		{
			"attribution": "Stern Pinball game code; ROM bytes remain external", "id": ROM, "kind": "rom_static_analysis", "license": "NOASSERTION", "revision": "V2.10",
			"locator": "Read-only user-authorized archive ij4_210.zip (members IND_V2-1_A.BIN CRC b96e6fd2, 29,809,124 bytes, matching pinned sam.c; INDYreadme.txt).",
			"sha256": rom_sha, "uri": "external:vpinmame-roms/ij4_210.zip",
		},
	]
	result.append({
		"id": spatial.CALLOUTS, "kind": "human_review", "uri": "internal:" + spatial.CALLOUT_PATH.relative_to(ROOT).as_posix(), "sha256": sha256_file(spatial.CALLOUT_PATH), "license": "NOASSERTION",
		"attribution": "Curator's reading of the retained Stern service manual",
		"locator": "2026-12-23 location-drawing check of DR.5 (switches), DR.7 (lamps), DR.9 (coils and flash lamps) and the G.I. wiring page, PDF pages 7, 9, 11 and 113. Every callout was decoded from the PDF's own text objects; each page has its own fit on mechanism features read from the line art. Table placements whose own callout lands within 0.07 normalized are validated, except projections and two lights the table does not switch as G.I.; parts the table does not model are measured through the page's control fit and stay observed.",
	})
	result.append(runtime_source(RT_SWITCH, "indiana-jones-stern-ij4_210-switch-test-sweep.json", "Fresh-NVRAM ij4_210 switch test: every matrix switch 1-64 held for 1.2 s; the ROM prints its own name and wire colours for the switch it reads closed.", [excerpt("excerpt.indiana-jones-stern.rom-service-tests", "rom-service-tests.md", "ROM switch, dedicated-switch, coil and lamp test names transcribed from the retained DMD frames", method="manual")]))
	result.append(runtime_source(RT_DEDICATED, "indiana-jones-stern-ij4_210-dedicated-switch-sweep.json", "Fresh-NVRAM ij4_210 switch test: public 65-72, 81-88 and -7 to -4 held for 1.2 s each."))
	result.append(runtime_source(RT_COIL, "indiana-jones-stern-ij4_210-coil-test-sweep.json", "Fresh-NVRAM ij4_210 Single Coil Test: 40 selector positions each fired once with the motor limit switches answered; every fired position is paired with the public solenoid addresses that changed."))
	result.append(runtime_source(RT_LAMP, "indiana-jones-stern-ij4_210-lamp-test-sweep.json", "Fresh-NVRAM ij4_210 Single Lamp Test: all 80 selector positions; every position is paired with the public lamp addresses that changed."))
	result.append(runtime_source(RT_BOOT, "indiana-jones-stern-ij4_210-boot-start.json", "ij4_210 power-up, six coins and Start with trough switches 18-21 and the motor home switches 51, 53 and 63 closed: observes the 128x32 DMD, GI 0, a power-up output sequence (solenoids 1, 7, 6, 27, 2) that fits an attempted Ark load, with no ball travel simulated, and six pulses on solenoid 24 (the optional coin-meter output). No game starts, so synthetic solenoid 33 is not observed."))
	return result


def driver_records() -> list[dict[str, Any]]:
	selected: list[dict[str, Any]] = []
	for driver_id, source in sorted(DRIVERS.items()):
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = variant_note(driver_id)
		selected.append(record)
	return selected


def variant_note(driver_id: str) -> str:
	language = {"f": "French", "g": "German", "i": "Italian", "l": "Spanish"}.get(driver_id[-1], "English")
	base = f"Firmware revision ({language}) of the same 2008 Indiana Jones machine; PinMAME initializes every ij4_ driver with the same game data (S.A.M. generation, 128x32 DMD, two auxiliary lamp columns, SAM_GAME_IJ4 LED flash outputs 54-56)."
	if driver_id == "ij4_210":
		return base + " Its switch, coil and lamp tests and power-up were exercised in the retained harness runs. Pinned sam.c gives only the ij4_210 drivers a fast-flip address, so only they publish the synthetic game-on solenoid 33."
	if driver_id == "ij4_210f":
		return base + " It was not run itself; pinned sam.c gives it the same fast-flip address as ij4_210."
	return base + " It was not run itself; its contract rests on the shared initialization and on the firmware that was run. Pinned sam.c gives it no fast-flip address, so public solenoid 33 stays 0."


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources_: tuple[str, ...], positions: list[dict[str, Any]] | None = None, status: str = "validated", assembly: str | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*sources_, status=status)}
	if positions is not None:
		result["positions"] = positions
	if assembly:
		result["assembly_part_number"] = assembly
	return result


def mechanisms() -> list[dict[str, Any]]:
	o, s, d, f = dev.output_id, dev.switch_id, dev.dedicated_id, lambda n: f"flasher.{n}-{dev.slug(dev.AUX_LEDS[n][0])}"
	tickets = [f"output.ticket.{number}-{dev.slug(spec[0])}" for number, spec in dev.TICKET_OUTPUTS.items()]
	common = (MANUAL, CORE, RT_SWITCH, RT_COIL)
	script = common + (SCRIPT,)
	return [
		mechanism("mechanism.trough", "Ball trough, Ark auto load and shooter lane", "kicker", [o(1), o(2)], [s(n) for n in (17, 18, 19, 20, 21, 22, 23)],
			"The trough is a five-ball assembly (500-6318-25-ND) with four roller microswitches and two opto beams. Eight pinballs are installed in it; four of them feed automatically into the Ark (PDF pages 3 and 85), which leaves four at rest, on switches 18-21 (the manual calls these the 4-ball trough). 21 is the up-kicker opto at the right end and 22 the jam opto above it. Switch 17 (Ark Auto Load) is the fifth position, at the end away from the up-kicker, and tells the ROM that more than four balls are in the trough. Q1 lifts the ball at position 21 into the shooter lane, closing shooter switch 23; the player plunges it or Q2 (autoplunger) fires it. The manual's Ball Trough Test ejects one ball per SELECT this way. With fresh NVRAM the retained boot run shows the ROM firing Q1 with the Ark diverter Q7 energized at power-up, then the autoplunger Q2 with Q7 energized again, while the Ark motor Q27 and the temple motor relay Q6 run, which fits an Ark load. The run moves no balls and its Start press begins no game, so it does not show what the ROM waits for.", script + (RT_BOOT,), assembly="500-6318-25-ND"),
		mechanism("mechanism.ark", "Ark: diverter, entry and hit optos, magnet and lid motor", "motorized", [o(7), o(3), o(27), f(54)], [s(39), s(40), s(50), s(51)],
			"A ramp diverter (Q7, 23-1500) sends the ball into the Ark, where the Ark-enter opto 39 sees it arrive; the Ark holds four balls in play. The hit-Ark opto 40 (a mini OPTO pair with its own amplifier PCB, shared with 39) registers shots at the Ark front, and a magnet (Q3, 22-650) in front of the Ark catches the ball there. A 24 VDC 12 RPM motor (Q27) in the Ark bottom assembly opens and closes the Ark lid, emptying the four balls into play; switches 50 (up) and 51 (down) report the ends of travel. The ROM's coil test runs Q27 until switch 50 closes. Two LED flash boards (public 54) and the Ark front flash lamp Q29 light it. The adjustment DISABLE ARK MOTOR names Q27 with switches 39, 50 and 51, and DISABLE ARK DIVERTER names Q7 with the same switches. The retained script models the Ark as a rising platform with four kickers and a hinged lid primitive and holds switch 40 closed from Table_Init.", script + (RT_BOOT,), [{"id": "position.up", "label": "Ark up (lid open)", "sensors": [s(50)]}, {"id": "position.down", "label": "Ark down (lid closed)", "sensors": [s(51)]}]),
		mechanism("mechanism.temple", "Temple captive-ball target (up/down)", "motorized", [o(6)], [s(52), s(53), s(59)],
			"Q6 energizes relay 500-6700-00, which switches 24 VAC to a one-direction 12 RPM synchronous motor (511-5063-00); a driver disc and linkage raise and lower the Temple Newton captive-ball target (assembly 500-7119-NP), which holds two balls. Switches 52 (up) and 53 (down) sit beside the driver disc. The captive balls strike the temple stand-up 59. Captive-ball switches 61 and 62 belong to the separate three-ball assembly higher up the playfield. The ROM's coil test stopped Q6 when the scenario opened switch 53, and at power-up the ROM runs Q6 for about eight seconds. The adjustment DISABLE TEMPLE OF DOOM MOTOR names Q6 with switches 52, 53 and 59. The retained script runs a timer that reverses its temple model at the ends and closes 52 at the top and 53 at the bottom.", script + (RT_BOOT,), [{"id": "position.up", "label": "Temple up", "sensors": [s(52)]}, {"id": "position.down", "label": "Temple down", "sensors": [s(53)]}], assembly="500-7119-NP"),
		mechanism("mechanism.upper-captive-balls", "Upper captive balls", "other", [], [s(61), s(62)],
			"Three captive balls sit in the upper playfield above the top pop bumper, between a plate (535-0197-00) and a wire form (Newton Ball Retention, 535-0196-00) (PDF page 66). Two microswitches with wire actuators on one bracket (500-5112-00, PDF page 107) under them report the top (61) and bottom (62) ball positions. The assembly has no motor and is separate from the Temple. The script holds each switch while a ball touches its trigger.", common[:1] + (CORE, RT_SWITCH, SCRIPT)),
		mechanism("mechanism.swordsman", "Cairo Swordsman gate", "motorized", [o(30), f(55)], [s(63), s(64)],
			"Q30 energizes a second relay 500-6700-00, which switches 24 VAC to a one-direction 12 RPM synchronous motor (041-5103-02, mounted upside-down) under the playfield; its drive shaft turns the Swordsman gate weldment above the playfield (the man in the brick wall, above the Map Room). Switch 63 reports the back position and the opto interrupter PCB 520-5251-00 (switch 64) the forward position. The ROM's coil test stopped Q30 when the scenario closed switch 64. The Swordsman LED flash board is public 55.", script, [{"id": "position.back", "label": "Swordsman back", "sensors": [s(63)]}, {"id": "position.forward", "label": "Swordsman forward", "sensors": [s(64)]}]),
		mechanism("mechanism.grail-scoop", "Grail scoop and Temple of Doom transfer", "kicker", [o(4)], [s(12), s(11)],
			"A ball entering the Temple of Doom drops through the transfer trough (switch 12) to the scoop under the Holy Grail, where it rests on switch 11; Q4 (24-940) ejects it. The script pulses 12 from its TOD kicker and holds 11 while the ball is in its grail ball stack.", script),
		mechanism("mechanism.map-eject", "Map eject hole", "kicker", [o(26)], [s(45)],
			"An eject hole (Eject 30° assembly) whose ball closes switch 45 and is kicked out by Q26 (26-1200). The script holds 45 while a ball is in it and kicks its sw45kick kicker on Q26.", script),
		mechanism("mechanism.ramp-ball-stop", "Ramp ball stop", "gate", [o(5)], [],
			"Q5 (32-1800) operates a ball stop on the ramp; the script raises a wall there while the coil is energized. No switch reports its position.", script),
		mechanism("mechanism.flippers", "Two flippers", "other", [o(15), o(16)], [d(n) for n in (9, 10, 11, 12)],
			"Q15 and Q16 (22-1080) drive the left and right flippers, each with an end-of-stroke switch (D-10, D-12, drawn normally closed). The cabinet buttons D-9 and D-11 are normally open. No upper flippers are fitted (D-13 to D-16 greyed out). Holding public 84 or 82 in the switch test also energizes Q15 or Q16.", common + (RT_DEDICATED,)),
		mechanism("mechanism.pop-bumpers", "Four pop bumpers", "other", [o(9), o(10), o(11), o(12)], [s(30), s(31), s(32), s(33)],
			"Left, top, bottom and right pop bumpers pair coil Q9 with switch 30, Q10 with 31, Q11 with 32 and Q12 with 33 (the factory names agree). Each has a white LED (lamps 60-63), and three flash lamps on Q31 light the bumper area.", script),
		mechanism("mechanism.slingshots", "Lower and upper slingshots", "other", [o(17), o(18), o(13), o(14)], [s(26), s(27), s(46), s(47)],
			"Lower left Q17 with switch 26, lower right Q18 with 27, upper left Q13 with 46 and upper right Q14 with 47 (the upper pair sits in the captive-ball area of the upper playfield). Each assembly carries two stack switches on its one address (500-5849-00-ND lower, 500-5849-00R-ND upper left, 500-5849-ND-A4 upper right).", script),
		mechanism("mechanism.orbits-and-lanes", "Orbits, lanes, spinners and targets", "other", [], [s(n) for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 24, 25, 28, 29, 35, 36, 37, 38, 41, 42, 43, 44, 48, 49, 54, 55, 56, 57, 58, 60)],
			"The remaining playfield switches at their enumerated addresses: the JONES (1-5), INDY (7-10), MAP (35-37) and German (41-44, 55-57) stand-up targets, the left and right orbit rollovers (13, 58, 38, 54) and spinners (14, 6), outlanes and return lanes (24, 25, 28, 29), the right ramp entrance and exit (48, 60) and the skill-shot switch 49. Their contacts are momentary: use the pulse flag recorded on each switch.", script),
		mechanism("mechanism.optional-devices", "Optional shaker motor, coin meter and ticket dispenser", "other", [o(8), o(24), *tickets], [d(5), d(19)],
			"Q8 drives the optional shaker motor kit 502-5027-00 (adjustment SHAKER MOTOR, default MODERATE USE when fitted). Q24 is an optional 5 V output for a coin meter; the retained boot run shows the ROM pulsing public 24 six times across the six coin inputs and Start. The optional ticket dispenser and ticket meter hang on the backbox auxiliary driver PCB 520-5068-01, which PinMAME does not publish: Aux 1 (#33) enables the dispenser, Aux 2 (#34) drives the ticket meter and Aux 3 (#35) is the dispenser's switched ground; the dispenser reports the notch between tickets on dedicated switch D-19. D-5 (fifth coin slot) is an optional input.", common + (RT_BOOT,), status="observed"),
	]


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Indiana Jones", "manufacturer": "Stern", "year": 2008, "kind": "physical_pinball", "ipdb_id": 5306, "opdb_id": "G4e1d-MJ5Bj"},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {"address_enumeration": "validated", "catalog_identity": "validated", "mechanisms": "validated", "physical_wiring": "validated", "recreation_knowledge": "validated", "semantic_naming": "validated", "spatial_placement": "observed", "variant_coverage": "validated"},
		},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(), "inputs": dev.inputs(), "outputs": dev.outputs(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance(CORE, RT_BOOT)}],
		"mechanisms": mechanisms(), "relationships": [], "sources": sources(),
		"knowledge": {"path": "knowledge/stern/indiana-jones-2008.md", "status": "complete"}, "conflicts": [],
	}
	spatial.attach(definition, spatial.load_seed())
	drawing_callouts.apply_to_definition(definition, spatial.load_callouts(), spatial.CALLOUTS)
	return definition


def audit(definition: dict[str, Any]) -> dict[str, Any]:
	seed = spatial.load_seed()
	groups = ("inputs", "outputs", "displays")
	missing = [x["id"] for group in groups for x in definition[group] if x.get("availability", "used") in {"used", "optional"} and "spatial" not in x]
	placements = [pl for group in groups for x in definition[group] for pl in (x.get("spatial") or {}).get("placements", [])]
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "promotion": "partial",
		"table_sha256": seed["table_sha256"], "extraction_manifest_sha256": seed["table_manifest_sha256"],
		"coordinates": "x=raw_x/972, y=raw_y/2115; six-decimal repository helper values; player view, y rear to apron",
		"source_seed_sha256": sha256_file(spatial.SEED_PATH), "manual_sha256": MANUAL_SHA256, "embedded_script_sha256": SCRIPT_SHA256,
		"located_observations": len(placements),
		"validated_placements": sum(pl["provenance"]["status"] == "validated" for pl in placements),
		"missing_spatial_ids": missing,
		"unlocated_individual_contacts": {dev.switch_id(n): "two blade switches in parallel on this address; the one placement is the slingshot, not either contact" for n in (26, 27, 46, 47)},
		"unresolved_conflict_ids": [x["id"] for x in definition["conflicts"]],
		"projection_classes": {
			"exact_named_vpx_object_center": "observed, and validated where drawing_callout_check agrees: the table's rollover triggers and stand-up target walls",
			"table_bulb_light": "observed, and validated where drawing_callout_check agrees: the G.I. lights that draw their bulb, matched to the nearest socket mark on the wiring page; GLLampe19 and GLLampe16 are not in the script's G.I. collection and stay observed; the ramp flash lights Flasher25a/b and the Ark LED lights Flasher36a/b draw theirs too and stay observed",
			"manual_drawing_measurement": "observed: trough switches 17-20, wire-gate switches 48, 49 and 60, flash lamps 19, 20, 23, 29, 31 and 32, the G.I. sockets the table draws no bulb at and the four G.I. reflectors, each read on a location drawing through that page's own control fit (tools/seeds/stern/indiana-jones-2008-callouts.json, measurements)",
			"switch_mechanism_projection": "observed projection onto the mechanism the ball meets: spinners, slingshots (one point each for switches 26, 27, 46 and 47, whose assemblies carry two blade switches), pop bumpers, holes, captive-ball positions and the Ark opto beams",
			"assembly_projection": "observed projection: trough switches 21 and 22 on the BallRelease kicker, the transfer-trough, Ark and temple motor switches on their table assemblies, the Swordsman switches and relay on the Swordsman's Flasher37 light",
			"insert_light_projection": "observed projection onto the insert light the script binds; the table draws no bulb below the playfield. Lamps 73 and 80 are not inserts: they sit on the Holy Grail's plate and in its cup, and are projected onto the table's l73 and l80 lights",
			"bumper_led": "observed projection of lamps 60-63 onto their pop bumper centres, which the table does not bind to those lamps",
			"flasher_light_projection": "observed projection of flash lamps 21, 22 and 28, LED boards 55 and 56 and the ten back-panel G.I. bulbs onto table lights that draw no bulb",
			"coil_mechanism_anchor": "observed effect anchor on the mechanism object the coil drives, not the coil body; for the Ark diverter Q7 the pivot of the table's diverter flipper",
			"cabinet_or_service": "not applicable", "virtual_or_unused": "not applicable"},
		"extrapolated_measurements": sorted(identifier for identifier in spatial.load_callouts()["measurements"] if spatial.extrapolated(spatial.load_callouts(), identifier)),
		"drawing_callout_check": callout_check(definition),
		"reason": "Every used playfield device has a position. The stand-up targets, rollovers and most G.I. sockets agree with the manual's drawings. The rest stay observed: insert lamps, coil anchors and mechanism switches are projections that no drawing can validate, and the parts measured on a drawing have no second source. Exact sockets and contacts from a second source are needed before author readiness.",
	}


def callout_check(definition: dict[str, Any]) -> dict[str, Any]:
	"""The drawing callout check's report record, recomputed from the committed seed."""
	seed = spatial.load_callouts()
	return drawing_callouts.summary(seed, drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition)), spatial.CALLOUT_PATH.relative_to(ROOT).as_posix(), sha256_file(spatial.CALLOUT_PATH))


def callout_sentence(definition: dict[str, Any]) -> str:
	check, seed = callout_check(definition), spatial.load_callouts()
	switches = sum(".switch-" in identifier for identifier in seed["checks"])
	return (f"The drawing check validates {check['validated']} of the {check['checked']} table placements it covers: {switches} stand-up targets and rollovers against DR.5, and {check['checked'] - switches} G.I. sockets against the G.I. wiring page. "
	        f"Another {len(seed['measurements'])} placements were measured on the drawings, because the table lacks the part or puts it elsewhere; they stay `observed`.")


def knowledge_text(definition: dict[str, Any]) -> str:
	text = KNOWLEDGE_SEED.read_text(encoding="utf-8")
	if text.count("{CALLOUT_CHECK}") != 1:
		raise SystemExit(f"{KNOWLEDGE_SEED.name} must carry the callout placeholder once")
	return text.replace("{CALLOUT_CHECK}", callout_sentence(definition))


def verify_external() -> list[str]:
	"""Check every retained input whose root is configured; a configured root without its files fails."""
	manuals, reviews, vpx = (os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT"))
	drawing_callouts.verify_retained(spatial.load_callouts(), ROOT, Path(manuals) if manuals else None, Path(reviews) if reviews else None)
	pins = []
	if manuals:
		pins.append((Path(manuals) / MANUAL_RELATIVE, MANUAL_SHA256))
	if vpx:
		table = Path(vpx) / VPX_RELATIVE
		pins += [(table / TABLE_RELATIVE, TABLE_SHA256), (table / SCRIPT_RELATIVE, SCRIPT_SHA256)]
	for path, pin in pins:
		if not path.is_file() or sha256_file(path) != pin:
			raise SystemExit(f"the retained input {path} is missing or differs from its pin")
	if vpx:
		import build_external_evidence_manifest as manifest

		digest = manifest.check_manifest(table, "indiana-jones-2008")
		if spatial.build_seed(table / "analysis/spatial-candidates.json", digest) != spatial.load_seed():
			raise SystemExit("the spatial seed differs from the retained table extraction")
	return [name for name, root in (("manual", manuals), ("callout renders", reviews), ("table", vpx)) if root]


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true")
	group.add_argument("--write", action="store_true")
	args = parser.parse_args()
	checked = verify_external()
	if checked:
		print("retained inputs match their pins: " + ", ".join(checked))
	definition = build()
	artifacts = {
		DEFINITION_PATH: canonical_bytes(definition),
		KNOWLEDGE_PATH: knowledge_text(definition).encode("utf-8"),
		AUDIT_PATH: canonical_bytes(audit(definition)),
	}
	if args.write:
		if AUTHOR_READY_PATH.is_file() and definition["coverage"]["status"] != "author_ready":
			raise SystemExit(f"refusing to write a partial while an author-ready artifact exists (preserved): {AUTHOR_READY_PATH.relative_to(ROOT)}")
		for path, wanted in artifacts.items():
			write_bytes(path, wanted)
		print("wrote " + ", ".join(str(path.relative_to(ROOT)) for path in artifacts))
		return
	problems = [str(path.relative_to(ROOT)) for path, wanted in artifacts.items() if not path.is_file() or path.read_bytes() != wanted]
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print("indiana jones (stern) artifacts are current")


if __name__ == "__main__":
	main()
