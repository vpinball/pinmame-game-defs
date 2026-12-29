"""Build the reviewed Stern Family Guy (2007) machine definition.

Deterministic and side-effect free until ``--write`` is passed. The device tables live in
``family_guy_devices.py``; the recreation note is the seed
``tools/seeds/stern/family-guy-2007-knowledge.md``. Excerpts under
``evidence/excerpts/stern.family-guy.2007/`` and the compact runtime summaries under
``evidence/runtime/sam/family-guy-*.json`` are committed inputs: this script digests them into
the source records and refuses to run when one is missing or changed.

Usage::

	python tools/curate_family_guy.py --check    # fail if the committed artifacts drift
	python tools/curate_family_guy.py --write    # regenerate the definition and knowledge note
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
import family_guy_devices as dev  # noqa: E402
import family_guy_register as register  # noqa: E402
import family_guy_spatial as spatial  # noqa: E402
from family_guy_devices import CATALOG, CORE, IPDB, MANUAL, ROM, RT_BOOT, RT_COIL, RT_DEDICATED, RT_EM_CLOSED, RT_EM_OPEN, RT_LAMP, RT_LATCH, RT_SWITCH, SCRIPT, TABLE, provenance  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.family-guy.2007"
DEFINITION_PATH = ROOT / "machines/partial/stern/family-guy-2007.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/family-guy-2007.md"
KNOWLEDGE_SEED = ROOT / "tools/seeds/stern/family-guy-2007-knowledge.md"
CALLOUT_PATH = ROOT / "tools/seeds/stern/family-guy-2007-callouts.json"
AUDIT_PATH = ROOT / "reports/spatial/stern/family-guy-2007.json"
CALLOUTS = "review.family-guy-drawing-callouts-2026-10-02"
EXCERPT_ROOT = ROOT / "evidence/excerpts/stern.family-guy.2007"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
BULLETIN = "bulletin.stern-family-guy-170"
SCRIPT_CORPUS = "vpx.script.family-guy-1.0-corpus"
PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
EVIDENCE_ROOT = "external:pinmame-review-artifacts/stern/family-guy-2007/placement-2026-12-24"

MANUAL_SHA256 = "2bbcfa34ad70ab90c0fadabaf825850cecae58c8028af9aaabf8be1ad01979cd"
BULLETIN_SHA256 = "b26b97f9117513b44b78dbfc1c6e32aa7cb762313a7e6b836a512fbbf629ece0"
TABLE_SHA256 = "159558a39efd5a784bf0e587e9f07563e4fcd92765eeda02c9abc8bad015e2ff"
SCRIPT_SHA256 = "c7b201acb74a329913b159db88315c422b8dcead0ba4bb30b61785ed1785f8db"
IPDB_SHA256 = "092f65a5dcfa97c5eaf36341479b9f546a8353c95c07b81aa7bcc676a497c446"
ROM_ARCHIVE_SHA256 = ""  # filled from the committed runtime summary at build time

CATALOG_JSON = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG_JSON["drivers"] if driver["id"].startswith("fg_")}
SWEEP_DRIVERS = ("fg_300ai", "fg_400a", "fg_800al", "fg_1100al")


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(identifier: str, filename: str, locator: str, method: str = "mixed", reviewed: bool = False, transcribed_by: str = "curator, 2026-10-02") -> dict[str, Any]:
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
		"revision": summary["runtime"]["emulator"]["built_from_revision"], "sha256": raw["sha256"], "locator": locator, "license": "NOASSERTION",
		"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
	}
	if excerpts:
		source["excerpts"] = excerpts
	return source


def sources() -> list[dict[str, Any]]:
	boot = runtime_summary("family-guy-fg_1200ag-boot-start.json")
	rom_sha = boot["runtime"]["rom_archive_sha256"]
	result: list[dict[str, Any]] = [
		{"attribution": "PinMAME contributors", "id": CATALOG, "kind": "pinmame_catalog", "license": "BSD-3-Clause", "locator": "PinmameGetGames fg_ driver records and clone graph (root fg_1200ag).", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{"attribution": "PinMAME contributors", "id": CORE, "kind": "pinmame_core", "license": "BSD-3-Clause", "locator": "src/wpc/sam.c: INITGAME(fg, GEN_SAM, sam_dmd128x32, SAM_8COL, SAM_GAME_FG) and the fg_* driver family (root fg_1200ag); the SAM_GAME_FG block that publishes the mini-playfield LED board 520-5264-00 at lamp addresses 81-128; the Family Guy output typing (solenoids 18-21 and 25-32, mini-playfield LEDs); the fastflip address of the fg_1200 family; the public switch, lamp and GI conversions shared by every S.A.M. game.", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{
			"acquired_at": "2026-10-02T00:00:00Z", "attribution": "Stern Pinball, Inc.", "id": MANUAL, "kind": "manual", "license": "NOASSERTION", "original_filename": "FG_FIND_IT_IN_FRONT.pdf", "rights": "NOASSERTION",
			"sha256": MANUAL_SHA256, "source_id": "Stern_Pinball_Family_Guy_Manual", "uri": "https://archive.org/download/Stern_Pinball_Family_Guy_Manual/FG_FIND_IT_IN_FRONT.pdf",
			"locator": "Internet Archive item Stern_Pinball_Family_Guy_Manual (uploader wouterdevlieger@gmail.com; details https://archive.org/details/Stern_Pinball_Family_Guy_Manual), 170-page Stern Pinball Service Game Manual, January 2008, v12.0+ (IPDB 5219 lists the same manual). The PDF's text layer is unusable; every cell was read from renders. Switch/lamp/dedicated grids and the DR.5/DR.7/DR.9 location drawings: PDF pages 7, 9, 10, 11, 23. Test text: 39-41. Parts and assemblies: 68-69, 72-73, 90-118. Wiring and PCBs: 120-131, 133-135, 159-169.",
			"excerpts": [
				excerpt("excerpt.family-guy.switch-matrix", "manual-switch-matrix.md", "PDF pages 7 and 23: switch matrix grid 1-64, dedicated switches D-1 to D-24, DIP switch D-25 to D-32"),
				excerpt("excerpt.family-guy.lamp-matrix", "manual-lamp-matrix.md", "PDF pages 9 and 23: lamp matrix grid 1-80 and lamp-location legend"),
				excerpt("excerpt.family-guy.coil-chart", "manual-coil-chart.md", "PDF pages 10, 11, 39 and 41: coils detailed chart table Q1-Q32, location legend, coil and Stewie motor test text"),
				excerpt("excerpt.family-guy.gi-and-flippers", "manual-gi-and-flippers.md", "PDF pages 92-94, 123 and 127: general illumination circuits, flipper circuit and flipper assemblies"),
				excerpt("excerpt.family-guy.mini-playfield-led-board", "manual-mini-playfield-led-board.md", "PDF pages 166-167 (and PinMAME sam.c): mini-playfield LED board 520-5264-00 nets and lamp addresses"),
				excerpt("excerpt.family-guy.assemblies", "manual-assemblies.md", "PDF pages 3, 17, 29-30, 68-69, 72-73, 90-118, 169-170: assembly parts, switch types, instruction card and the auxiliary (ticket/meter) driver board"),
			],
		},
		{
			"acquired_at": "2026-10-02T00:00:00Z", "attribution": "Stern Pinball Inc.", "id": BULLETIN, "kind": "service_bulletin", "license": "NOASSERTION", "original_filename": "sb170.pdf", "rights": "NOASSERTION",
			"sha256": BULLETIN_SHA256, "source_id": "Stern_Pinball_Service_Bulletin_170", "uri": "https://archive.org/download/Stern_Pinball_Service_Bulletin_170/sb170.pdf",
			"locator": "Stern Service Bulletin 170 (February 21, 2007, Internet Archive item Stern_Pinball_Service_Bulletin_170): starting with Family Guy, factory firmware limits North American games to 60 Hz line voltage and export games to 50 or 60 Hz; a firmware measure, not a hardware change.",
		},
		{"acquired_at": "2026-10-02T00:00:00Z", "attribution": "Internet Pinball Database", "id": IPDB, "kind": "human_review", "license": "NOASSERTION", "locator": "IPDB 5219 \"Family Guy\" (Stern, manufactured 2007, model I-0093, S.A.M. board system): five flippers, three pop bumpers, a 4-bank and a solitary drop target, nine stand-up targets, two captive balls, two Newton balls, a spinning target, an up-post between the flippers, the Stewie mini-playfield; the Stewie figure rotates to face his mini-pinball machine and Meg bobs up and down. Fetched through the Wayback id_ form; page SHA-256 " + IPDB_SHA256 + ".", "sha256": IPDB_SHA256, "uri": "https://www.ipdb.org/machine.cgi?id=5219"},
		{
			"attribution": "Table authors credited in the script; Ninuzzu", "id": TABLE, "kind": "vpx_table", "license": "NOASSERTION", "known_working": False,
			"locator": "Family Guy (Stern 2007).vpx from the user's VPX archive (40,579,072 bytes, extracted with vpxtool git:v0.33.3). Its info.json header names \"Shrek (Stern 2008)\" by Ninuzzu, but the playfield art, objects and script are Family Guy (cGameName fg_1200af); the header is a stale carry-over from the Shrek table it was built from. Playfield bounds left 0, top 0, right 952, bottom 2115. A reconstruction with known defects (see the knowledge note): bumper objects are bound to the reverse of the manual's switch order, and it has no objects for several playfield switches.",
			"sha256": TABLE_SHA256, "uri": "external:vpx-sources/stern/family-guy-2007/source/Family Guy (Stern 2007).vpx",
		},
		{
			"attribution": "Table authors credited in the script", "id": SCRIPT, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Embedded Script stream of the exact retained table, extracted with vpxtool extractvbs (1,449 lines, cGameName \"fg_1200af\", LoadVPM sam.vbs 3.43). Used only for controller-facing behaviour: which public switches it pulses (vpmTimer.PulseSw) or holds (Controller.Switch), the SolCallback list for Q1-Q6, Q12-Q13, Q15-Q32, the commented-out bumper and sling callbacks, and the NFadeL lamp bindings 3-70 and LED bindings. It is a reconstruction, not a verified-working table: several bindings contradict the factory manual and are recorded as table defects on the affected devices.",
			"sha256": SCRIPT_SHA256, "uri": "external:vpx-sources/stern/family-guy-2007/source/Family Guy (Stern 2007).vbs",
		},
		{
			"attribution": "Table authors credited in the script; jsm174/vpx-standalone-scripts contributors", "id": SCRIPT_CORPUS, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Pinned corpus script Family Guy 1.0 (jsm174/vpx-standalone-scripts revision 15d112648a1b94b9f59eb8b3c335d57283653c50, also the sverrewl/vpxtable_scripts Family Guy 1.0 script): a later, VPW-style revision of the same lineage with the same SolCallback list, the same Bumper1->32, Bumper2->31, Bumper3->30 pulses and the same Controller.Switch(35) assertion in its CastleGuard routines. It shares ancestry with the retained table, so it supplements and never corroborates it. The recorded SHA-256 is that of the 176,332-byte LF blob at the pinned revision. The corresponding VPX table is not retained.",
			"sha256": "d2657cbbbccbb211a5fc815d9eb2ceedb19a4d87b00be26d586824f886647042", "uri": "https://github.com/jsm174/vpx-standalone-scripts/blob/15d112648a1b94b9f59eb8b3c335d57283653c50/Family%20Guy%201.0/Family%20Guy%201.0.vbs", "revision": "15d112648a1b94b9f59eb8b3c335d57283653c50",
		},
		{
			"attribution": "Stern Pinball game code; ROM bytes remain external", "id": ROM, "kind": "rom_static_analysis", "license": "NOASSERTION", "revision": "V12.0 English/German",
			"locator": "Read-only user-authorized archive fg_1200ag.zip (members FG120ag.bin CRC d9734f94, fg120ai.bin, fg120al.bin, fg120af.bin; FGreadme.txt). Member CRCs of the retained zips for fg_1000*, fg_1100*, fg_1200ag/ai/al, fg_300ai, fg_400a, fg_400ag, fg_700af/al and fg_800al match pinned sam.c; the retained fg_1200af.zip holds a different dump (CRC 83cdeafa) and fg_200a has no retained ROM.",
			"sha256": rom_sha, "uri": "external:vpinmame-roms/fg_1200ag.zip",
		},
	]
	result.append({
		"id": CALLOUTS, "kind": "human_review", "uri": "internal:" + CALLOUT_PATH.relative_to(ROOT).as_posix(), "sha256": sha256_file(CALLOUT_PATH),
		"locator": "2026-10-02 factory location-drawing callout check of DR.5 (switches) and DR.7 (lamps), PDF pages 7 and 9: every numbered box transcribed independently on the retained 200 dpi renders, verifier corrections recorded with their reasons, per-page control and callout fits; a table placement whose own box lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). The coil page (DR.9) was transcribed too; the register below fits it, because it is the drawing of DR.5 shifted and cut off. Reads, overlays and generator are retained under review-artifacts with a pinned manifest.",
		"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
	})
	result.append(runtime_source(RT_SWITCH, "family-guy-fg_1200ag-switch-test-sweep.json", "Fresh-NVRAM fg_1200ag switch test: every matrix switch 1-64 held for 1.2 s; the ROM prints its own name and wire colours for the switch it reads closed. Names are transcribed in the ROM service-test excerpt.", [excerpt("excerpt.family-guy.rom-service-tests", "rom-service-tests.md", "ROM switch, dedicated-switch, coil and lamp test names transcribed from the retained DMD frames", transcribed_by="curator, 2026-10-02; frames read visually and re-read by the runtime builder's OCR cross-check")]))
	result.append(runtime_source(RT_DEDICATED, "family-guy-fg_1200ag-dedicated-switch-sweep.json", "Fresh-NVRAM fg_1200ag switch test: public 65-72, 81-88 and -7 to -4 held for 1.2 s each."))
	result.append(runtime_source(RT_COIL, "family-guy-fg_1200ag-coil-test-sweep.json", "Fresh-NVRAM fg_1200ag Single Coil Test: 35 selector positions each fired once; every fired position is paired with the public solenoid addresses that changed."))
	result.append(runtime_source(RT_LAMP, "family-guy-fg_1200ag-lamp-test-sweep.json", "Fresh-NVRAM fg_1200ag Single Lamp Test: all 80 selector positions; every position is paired with the public lamp addresses that changed."))
	result.append(runtime_source(RT_BOOT, "family-guy-fg_1200ag-boot-start.json", "fg_1200ag boot, six coins and Start with trough switches 18-21 and mini-trough 55 closed: observes the 128x32 DMD, GI 0, the Stewie homing pulses on solenoid 20, the synthetic game-on solenoid 33 and the LED-board lamp channels 81-125."))
	result.append(runtime_source(RT_EM_CLOSED, "family-guy-fg_1200ag-evil-monkey-probe-closed.json", "fg_1200ag probe with Evil Monkey switch 35 closed by the scenario after the ROM has booted (the booted snapshot still reads 0) and before the coins and Start: six coins, Start, a modelled ball in and out of the shooter lane, the Chris target (switch 3) hit, switch 35 opened and closed. Q19 (public solenoid 19) never changes."))
	result.append(runtime_source(RT_EM_OPEN, "family-guy-fg_1200ag-evil-monkey-probe-open.json", "The same probe with Evil Monkey switch 35 left open from the scenario's start through the coins and Start: Q19 changes repeatedly from Start until switch 35 is closed, and not afterwards."))
	result.append(runtime_source(RT_LATCH, "family-guy-fg_1200ag-latch-gate-probe.json", "fg_1200ag probe of the Evil Monkey latch gate, 2026-12-24: a game started with switch 35 closed, two rounds of the F-A-R-T targets, then five times switch 35 opened, a control target hit, the Chris target hit and switch 35 closed. The observations are the public solenoids and lamps 35-38 that changed in each step."))
	result.append({
		"id": register.REGISTER_SOURCE, "kind": "human_review", "uri": f"internal:{register.REGISTER_SEED}", "sha256": sha256_file(ROOT / register.REGISTER_SEED),
		"locator": (
			"2026-12-24 register of the playfield: the drilled holes of the table's picture of the playfield, photographs of two bare playfields (IPDB 5219 images 56 and 57), the drawings of PDF 7, 11, 70 and 126, and the table's picture and a photograph of the mini playfield. "
			+ " and ".join(f"{path} (SHA-256 {sha256_file(ROOT / path)})" for path in register.CAMERA_SEEDS) + " add photographs from above that check the parts above the playfield. "
			"tools/family_guy_register.py fits every page and refuses a position that no page of other art, table object or photograph confirms. "
			f"The pictures and the raw reads are retained under {EVIDENCE_ROOT} with a pinned manifest."
		),
		"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
	})
	result.append({
		"id": register.PHOTO_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5219", "acquired_at": "2026-12-24T19:35:00Z",
		"locator": f"Photographs of IPDB 5219 (images 9, 25, 40, 49, 50, 54, 56 and 57) and of the Pinside topic https://pinside.com/pinball/forum/topic/family-guy-victory-shall-be-mine (posts 2987341 and 8993968), retained under {EVIDENCE_ROOT}/pictures/; sources.json there gives the address of each and manifest.json its SHA-256.",
		"license": "NOASSERTION", "attribution": "The photographers credited on the IPDB page and the owners who posted in the Pinside topic",
	})
	spots = json.loads((ROOT / register.SPOT_SEED).read_text(encoding="utf-8"))
	result.append({
		"id": register.SPOT_SOURCE, "kind": "human_review", "uri": f"internal:{register.SPOT_SEED}", "sha256": sha256_file(ROOT / register.SPOT_SEED),
		"locator": (
			"2026-12-29 comparison of the spot lights at Meg, Brian and Lois on photographs of seven machines: the pictures of the register and four more of the Pinside topic https://pinside.com/pinball/forum/topic/family-guy-victory-shall-be-mine "
			f"(posts 3562092, 5736810, 5757082 and 5843769), retained with the enlargements and the reads under external:pinmame-review-artifacts/{spots['retained_artifacts']['directory']} (manifest SHA-256 {spots['retained_artifacts']['manifest_sha256']})."
		),
		"license": "NOASSERTION", "attribution": "The owners who posted in the Pinside topic; PinMAME game definitions contributors",
		"excerpts": [excerpt("excerpt.family-guy.spot-lights", "spot-light-photographs.md", "The reflectors on photographs of seven machines: which there are, their wire colours and their necks", transcribed_by="curator, 2026-12-29; wire colours and necks named by readers who saw only enlargements")],
	})
	for driver in SWEEP_DRIVERS:
		for kind, filename in (("switch", f"family-guy-{driver}-switch-test-sweep.json"), ("coil", f"family-guy-{driver}-coil-test-sweep.json"), ("lamp", f"family-guy-{driver}-lamp-test-sweep.json")):
			if (RUNTIME_ROOT / filename).is_file():
				result.append(runtime_source(f"runtime.family-guy.{driver}.{kind}-test-sweep", filename, f"Fresh-NVRAM {driver} {kind} test sweep with the same scenario as the fg_1200ag run, retained to compare the ROM's names and public addresses across firmware."))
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
	base = "Firmware revision and/or language of the same 2007 Family Guy machine; PinMAME initializes every fg_ driver with the same game data (S.A.M. generation, 128x32 DMD, eight lamp columns, SAM_GAME_FG mini-playfield LED board)."
	if driver_id in {"fg_300ai", "fg_400a", "fg_800al", "fg_1100al", "fg_1200ag"}:
		return base + " Its switch, coil and lamp test names and public addresses were exercised in the retained harness sweeps and match the V12.0 firmware, apart from the optional ticket-dispenser auxiliary coils listed by older firmware (see the knowledge note)."
	if driver_id == "fg_200a":
		return base + " No ROM for this driver is retained, so it was not run; its I/O contract rests on the shared PinMAME initialization and on the older firmware that was run."
	if driver_id == "fg_1200af":
		return base + " The retained zip for this driver holds a different dump from the pinned CRC, so it was not run; its contract rests on the shared initialization and on the sibling languages that were."
	return base + " It was not run itself; its contract rests on the shared initialization and on the firmware revisions that were."


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources_: tuple[str, ...], positions: list[dict[str, Any]] | None = None, status: str = "validated", assembly: str | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*sources_, status=status)}
	if positions is not None:
		result["positions"] = positions
	if assembly:
		result["assembly_part_number"] = assembly
	return result


def mechanisms() -> list[dict[str, Any]]:
	o, s, d = dev.output_id, dev.switch_id, dev.dedicated_id
	common = (MANUAL, CORE, RT_SWITCH, RT_COIL)
	script = common + (SCRIPT,)
	return [
		mechanism("mechanism.trough", "Four-ball trough and shooter lane", "kicker", [o(1), o(2)], [s(n) for n in (18, 19, 20, 21, 22, 23)],
			"Four balls rest on trough switches 18-21 (the machine will not play without all four; an extra mini-pinball sits on the mini-playfield). Q1 lifts the right-most ball, whose position 21 is a blocked dual-OPTO beam, through jam opto 22 into the shooter lane, momentarily closing shooter switch 23. The player plunges the ball by hand with the ball shooter (plunger) assembly, or Q2 (autoplunger) fires it; the manual's Ball Trough Test describes SELECT ejecting the ball at position 21 to the up-kicker, the shooter lane and the playfield, and says switch 22 is the stacking opto that notes additional balls when more than five are used. Keep per-position occupancy and the jam beam rather than a count.", script, assembly="500-6318-14-ND"),
		mechanism("mechanism.ball-saver-post", "Ball saver (Death) up/down post", "gate", [o(12), o(4)], [s(1), s(2)],
			"An up/down post between the lower flippers. The manual states that when energized the post prevents the ball draining between the lower flippers. Q12 raises it and Q4 (the 32-1800 mini-coil of the post's latch assembly) lowers it; blade switches 1 (up) and 2 (down) report its two positions, and lamp 69 shows the post. The instruction card says hitting the Death 1-bank drop target raises the post. The retained script asserts switch 1 when it raises the post and switch 2 when it lowers it but runs a three-second timer of its own that the manual does not describe.", script, [{"id": "position.up", "label": "Post up", "sensors": [s(1)]}, {"id": "position.down", "label": "Post down", "sensors": [s(2)]}], assembly="500-7022-00"),
		mechanism("mechanism.fart-drop-targets", "F-A-R-T 4-bank drop target", "drop_target_bank", [o(3)], [s(n) for n in (44, 45, 46, 47)],
			"Four drop targets F, A, R, T with one OPTO interrupter each (PCB 520-5252-04, switches 44-47). A target interrupts its beam while down; Q3 raises the whole bank (24-940 coil). The letters read F, A, R, T from the front of the machine to the rear. The inserts beside them, lamps 38, 37, 36 and 35, light with the targets in the same order, and when all four are down the ROM turns the lamps off and pulses Q3. In the retained run a second round of the four, a few seconds later, neither lit a letter nor pulsed Q3; the instruction card says hitting the F-A-R-T targets advances Fart Multiball.", script, [{"id": "position.up", "label": "Bank up", "sensors": []}, {"id": "position.down", "label": "Target down", "sensors": [s(n) for n in (44, 45, 46, 47)]}], assembly="500-7029-04"),
		mechanism("mechanism.death-drop-target", "Death 1-bank drop target", "drop_target_bank", [o(6)], [s(9)],
			"One drop target with an OPTO interrupter (PCB 520-5252-01, switch 9); Q6 resets it. Lamp 41 marks it. The instruction card says hitting it raises the ball saver post.", script, [{"id": "position.up", "label": "Target up", "sensors": []}, {"id": "position.down", "label": "Target down", "sensors": [s(9)]}], assembly="500-7029-01"),
		mechanism("mechanism.tv-eject", "TV eject scoop", "kicker", [o(13)], [s(13)],
			"A scoop with a vertical up-kicker: the ball closes scoop switch 13 and Q13 (23-800) ejects it. Lamps 29-31 (TV, Pinball, Multiball) are the scoop's features, and the instruction card says to shoot the TV scoop after spelling P-I-N-B-A-L-L to start Stewie Pinball on the mini-playfield.", script, assembly="500-7028-00"),
		mechanism("mechanism.clam-eject", "Clam eject (vertical up-kicker)", "kicker", [o(5)], [s(64)],
			"An eject hole whose ball closes switch 64 and is kicked out by the vertical up-kicker Q5 (27-1500). Lamp 62 (Drunken Clam / mystery) is its feature.", script, assembly="500-6846-01"),
		mechanism("mechanism.evil-monkey-gate", "Evil Monkey latch gate (left ramp)", "gate", [o(19)], [s(35), s(33)],
			"A flap with the Evil Monkey picture hangs across the entrance of the left plastic ramp and blocks it. A ball that strikes the flap swings it up on its hinge wire, and a bracket under the housing (535-9168-00) latches it there, so the ramp is open. Trip coil Q19 (32-1250) under the top of the housing pulls that bracket, and the flap falls back. Roller microswitch 35 sits beside the bracket: closed means the flap is down, open means it is up. Switch 33 is the switch of the wire gate at the ramp's exit and counts a ball that has gone round. "
			"In the retained runs of fg_1200ag the ROM pulses Q19 at game start until 35 reads closed, and never when 35 starts closed. With 35 open during play it stops pulsing Q19 as soon as 35 closes. After the first three times 35 opened, hitting another target left Q19 alone and hitting the Chris target (switch 3) pulsed it, which is what the instruction card says: shooting Chris lowers the Evil Monkey. After the fourth and fifth time the ROM pulsed Q19 at once, without the Chris target. A Chris hit while 35 is closed only flashes the back panel (Q27). The card says that collecting all five Evil Monkey awards starts Crazy Chris. "
			"For a recreation: start with the flap down and 35 closed; on a hit raise the flap and open 35; on a Q19 pulse drop the flap and close 35.",
			script + (RT_EM_CLOSED, RT_EM_OPEN, RT_LATCH), [{"id": "position.down", "label": "Flap down, ramp blocked", "sensors": [s(35)]}, {"id": "position.up", "label": "Flap up and latched, ramp open", "sensors": []}], assembly="500-6590-01-ND"),
		mechanism("mechanism.stewie-figure", "Stewie rotating figure", "toy", [o(20)], [],
			"A stepper motor (511-5043-00) on controller PCB 511-5045-00, driven by Q20 through the ROM, turns the Stewie figure to face the Stewie mini-pinball machine (IPDB). The motor has no position switch: the ROM's Stewie Motor Test (F.G. icon) homes it against the raised stop of the motor mounting bracket by pulsing enough steps in one direction and then the opposite direction, and the retained boot-start run shows the ROM pulsing Q20 during power-up.", common + (RT_BOOT,), assembly="500-7030-00"),
		mechanism("mechanism.meg-popper", "Meg shake", "toy", [o(22)], [],
			"A mini-coil (Q22, 27-950) moves the Meg figurine so that it bobs up and down (IPDB). No switch reports it.", common, assembly="500-7031-00"),
		mechanism("mechanism.beer-can", "Brian beer can", "toy", [], [s(49)],
			"A spring-returned beer can with the Brian figurine; a ball hit closes switch 49. Lamps 48-52 (Collect Beers, Giggity Giggity, Happy Hour, Remember When, Lard Multiball) and flasher Q28 belong to it.", script, assembly="500-7025-00"),
		mechanism("mechanism.mini-playfield", "Stewie mini-playfield", "other", [o(17), o(18), o(21)], [s(n) for n in (50, 51, 52, 53, 54, 55)],
			"An upper mini-playfield with its own 5/8 in. mini-pinball. Q21 (27-950) is the mini-playfield shooter: the ball rests on mini-trough opto 55, is shot up the mini-shooter ramp and plays through mini right orbit 52, mini left orbit 53 and mini ramp 54 (all mini OPTO transceiver pairs), past the mini Meg 50 and mini Peter 51 stand-ups, and between two mini-flippers Q17 and Q18 that operate with the lower flipper buttons. Lamp 68 is Mini Shoot Again. The mini-pinball must be installed for the game to start (manual page 3). The 22 LEDs spelling BRIAN, CHRIS, LOIS, MEG and PETER are on the separate LED board (lamps 81-125).", script, assembly="500-7018-00"),
		mechanism("mechanism.flippers", "Lower flippers and upper left flipper", "other", [o(15), o(16), o(14)], [d(n) for n in (9, 10, 11, 12, 13)],
			"Q15 and Q16 drive the lower left and right flippers with end-of-stroke switches D-10 and D-12 (normally closed, opening about 1/16 in. as the coil is energized); Q14 drives the upper-left mini flipper bat, which has no EOS switch. The left and right cabinet buttons are double-stacked: half-way operates the lower flipper (D-9, D-11) and a full press also operates the upper flipper (D-13 for the left). No upper-right flipper is fitted (D-15 printed NOT USED). The manual specifies a 40 ms kick at +50 VDC and then 1 ms pulses every 12 ms while the button is held, with a new 40 ms pulse if the EOS contact closes again.", common + (RT_DEDICATED,)),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "other", [o(9), o(10), o(11)], [s(32), s(31), s(30)],
			"Bottom, right and top pop bumpers pair coil Q9 with switch 32, Q10 with 31 and Q11 with 30 (the factory names agree: BOTTOM, RIGHT, TOP). Lamp 61 is the white LED module on the bottom bumper.", common + (SCRIPT,), assembly="515-6459-04-ND"),
		mechanism("mechanism.slingshots", "Slingshots", "other", [o(7), o(8)], [s(26), s(27)],
			"Left slingshot Q7 with switch 26 and right slingshot Q8 with switch 27; each assembly carries two stack switches.", common + (SCRIPT,), assembly="500-5849-02-ND"),
		mechanism("mechanism.orbits-and-lanes", "Orbits, lanes, spinner and fixed targets", "other", [], [s(n) for n in (3, 4, 5, 6, 7, 8, 10, 15, 16, 24, 25, 28, 29, 39, 40, 41, 42, 43, 48, 57)],
			"The remaining playfield switches at their enumerated addresses: the Newton ball rollovers 6 and 7, the left orbit stand-up 3, right 2-bank stand-ups 4 and 5, the Pirate and Meg stand-ups, the 3-bank stand-ups 41-43, outlanes and return lanes 24, 25, 28 and 29, the death return 40, the right orbit 57 and its spinner 39, and the sneak ramp 48. Their contacts are momentary: use the pulse flag recorded on each switch.", common + (SCRIPT,)),
		mechanism("mechanism.optional-devices", "Optional coin meter, token dispenser or knocker", "other", [o(24)], [d(5), d(19)],
			"Coil Q24 (5 V) is optional: the manual says a coin meter, token dispenser or knocker is wired there when required, and the optional ticket dispenser reports a notch on dedicated switch D-19. The retained boot-start run observes public solenoid 24 pulsing as coins are credited, so a meter or knocker wired there works once for each credit.", common + (RT_BOOT, RT_DEDICATED)),
	]


def build(measured: dict[str, Any] | None = None) -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Family Guy", "manufacturer": "Stern", "year": 2007, "kind": "physical_pinball", "ipdb_id": 5219, "opdb_id": "G5LW9-MQ6N5"},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {"address_enumeration": "validated", "catalog_identity": "validated", "mechanisms": "validated", "physical_wiring": "validated", "recreation_knowledge": "validated", "semantic_naming": "validated", "spatial_placement": "observed", "variant_coverage": "validated"},
		},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(), "inputs": dev.inputs(), "outputs": dev.outputs(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance(CORE, RT_BOOT)}],
		"mechanisms": mechanisms(), "relationships": [], "sources": sources(),
		"knowledge": {"path": "knowledge/stern/family-guy-2007.md", "status": "complete"}, "conflicts": [],
	}
	spatial.attach(definition, spatial.load_seed())
	drawing_callouts.apply_to_definition(definition, json.loads(CALLOUT_PATH.read_text(encoding="utf-8")), CALLOUTS)
	register.apply(definition, measured or register.measure())
	return definition


CALLOUT_PAGE_KINDS = {"pdf-7": "switch", "pdf-9": "lamp"}


def callout_check(definition: dict[str, Any]) -> dict[str, Any]:
	"""The drawing callout check's report record, recomputed from the committed seed."""
	seed = json.loads(CALLOUT_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition))
	return drawing_callouts.summary(seed, decisions, CALLOUT_PATH.relative_to(ROOT).as_posix(), sha256_file(CALLOUT_PATH))


def callout_sentence(check: dict[str, Any]) -> str:
	rest: dict[str, list[int]] = {}
	for item in check["not_validated"].values():
		rest.setdefault(CALLOUT_PAGE_KINDS[item["page"]], []).append(int(item["label"]))
	parts = [f"{kind}{'es' if kind == 'switch' else 's'} {', '.join(str(n) for n in sorted(numbers))}" for kind, numbers in sorted(rest.items())]
	left = f" The checked placements that stay observed, each with a note on its device: {'; '.join(parts)}." if parts else ""
	return (f"A factory location-drawing callout check validates {check['validated']} of the {check['checked']} table placements it covers: "
	        "every numbered box on DR.5 and DR.7 was transcribed independently, each page was fitted against its jet-bumper and flipper-pivot "
	        "controls and against its other boxes, and a placement validates when its own box lands within 0.07 normalized under both fits "
	        f"(`{check['seed']}`).{left}")


def audit(definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	seed = spatial.load_seed()
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if (device.get("spatial") or {}).get("placements")]
	spots = measured["figures"]["spot_lights"]
	moves = {name: item for found in measured["figures"]["photograph_spreads"] for name, item in found["parts"].items()}
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": seed["bounds"],
			"x": "x/952; 0=left, 1=right", "y": "y/2115; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": seed["table_sha256"], "embedded_script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256, "extraction_manifest_sha256": seed["table_manifest_sha256"],
			"spatial_seed_sha256": sha256_file(spatial.SEED_PATH), "callout_seed_sha256": sha256_file(CALLOUT_PATH),
		},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed),
		"not_applicable_device_count": len(devices) - len(placed),
		"drawing_callout_check": callout_check(definition),
		"register": register.report(measured),
		"projections": {
			"trough up-kicker (coil 1, switches 21 and 22)": "The centre of the ball that rests against the upper end of the trough's slot. Both opto beams cross it, one above the other, and the up-kicker lifts it.",
			"auto launch (coil 2)": "Shooter-lane switch 23, where the ball the autoplunger strikes rests.",
			"up/down post (coils 4 and 12, switches 1 and 2, lamp 69)": "The post between the flippers; its two coils and two switches hang below it.",
			"drop targets (3, 6), scoop and eject (5, 13), slingshots (7, 8), bumpers (9-11), flippers (14-18), latch gate (19), Stewie (20), mini shooter (21), Meg (22)": "The part the coil moves or clears, not the coil body.",
			"flipper end-of-stroke switches (81, 83)": "The flipper's shaft; the contacts sit on the flipper assembly below the board.",
			"mini playfield optos (52-54)": "The middle between the two boards of the pair.",
			"beer can flasher (28)": "The insert at the middle of the beer-can feature, where the coil location drawing ends the callout.",
		},
		"disclosures": [
			"The drop targets stand F, A, R, T from the front to the rear, 44 to 47. The boxes 44-47 of the switch location drawing (DR. 5) run the other way, and the retained table follows them. A photograph of the machine shows the letters on the targets, and the ROM lights the insert of the same letter for each switch, so the drawing's numbering is wrong and its four boxes are no checks.",
			"The bare boards' photographs do not show the apron end enclosed by controls. The trough's slot, the hole of the post between the flippers and the front holes lie beyond the controls of both; both photographs pass the hold-out for that distance and agree within 0.012.",
			"The up-kicker's box lies 0.010 beyond the controls of the drawing of the underside, which passes the hold-out for that distance.",
			"The back panel stands upright at the rear edge, so its ten lamps and three domes differ in height rather than in y.",
			f"The three domes are placed on the assembly drawing, whose controls enclose them, and the retained table's own domes stand within 0.02 of it. The photographs do not settle them: another lens that the controls allow can put the domes up to {max(moves[f'dome-{number}']['worst'] for number in (25, 26, 27)):.3f} away. The same holds for the Meg spot light ({moves['spot-meg']['worst']:.3f}). Stewie's post keeps the table's place; the photographs put it {measured['figures']['photographs']['stewie-post']['offset']:.3f} away with their best lenses, but two readers saw its blurred foot up to {moves['stewie-post']['read_error_pixels']:.0f} pixels apart, and all lenses and reads together can put it {moves['stewie-post']['worst']:.3f} away.",
			"Lamps 5 and 6 of the back panel are hidden behind a dome on the assembly drawing. Their x is interpolated between lamps 4 and 7, and the photograph of the panel, which shows all ten, puts them within 0.006 of the panel's width.",
			"The drawings are pages of one manual and count as one drawing, so none of them checks another.",
			"The spot light at the rear of the mini playfield is placed by three photographs alone, which do not hold it within the limit; no drawing draws it, and the retained table's light stands 0.03 away.",
			"On one picture of post 2987341 the reader marked the lamp beside the drop targets as doubtful, and the picture's read of the Meg spot light differs from four others by 23 pixels. Neither read is used.",
			"The reflector beside the Lois figure is lamp 70, STEWIE SPOT LIGHT. The assembly page counts six reflectors and the general illumination page names five, none of them beside Lois; photographs show one reflector there, and its wires as far as they can be read. Its former general illumination placement, number 25, counted it twice.",
			"A spot light turns on its bracket, and no page prints how the factory aimed it. On photographs of seven machines the ones at Meg, Brian and Lois stand up to " + ", ".join(f"{spots[name]['apart']:.3f}" for name in ("spot-meg", "spot-brian", "spot-lois")) + f" apart. The one at Brian takes the middle of the machines, because the assembly drawing puts it {spots['spot-brian']['middle_offset']:.3f} from there. The one at Peter was not compared, and rests on the drawing and the table.",
			"The two coin-door G.I. bulbs are counted, not placed.",
		],
		"unresolved_geometry": [
			{"id": f"placement.gi-{number}.emitter", "reason": f"{measured['positions'][name]['text']}; the sight lines of {measured['figures']['panel_sight'][name]['photos']} photographs meet {measured['figures']['panel_sight'][name]['offset']:.3f} away, outside the limit, so it stays observed"}
			for number, name in register.GI.items() if name in measured["figures"]["panel_sight"]
		] + [
			{"id": f"placement.gi-{number}.emitter", "reason": f"{measured['positions'][name]['text']}. Resolution path: a photograph straight down on the mini playfield, or one more photograph with controls all around the mini playfield, that shows the spot light at its rear"}
			for number, name in register.GI.items() if name == "spot-mini-rear" and measured["positions"][name].get("status") == "observed"
		] + [
			{"id": identifier, "reason": f"{measured['positions'][name]['text']}. Resolution path: a factory page or an unaltered machine that shows how the factory aimed the reflector; until then a recreation can aim it freely"}
			for identifier, name in (("placement.gi-22.emitter", "spot-meg"), ("placement.gi-24.emitter", "spot-brian"), ("placement.lamp-70.emitter", "spot-lois")) if measured["positions"][name].get("status") == "observed"
		],
		"promotion_decision": (
			"partial: the ten general illumination lamps on top of the back panel, the spot light at the rear of the mini playfield and the spot lights at Meg, Brian and Lois are only observed. The assembly drawing (PDF 70) places the ten, and a photograph shows them in the same order and spacing along the panel. "
			"How far the panel stands from the rear edge, and where its sides are on the playfield, rests on that drawing alone. Photographs of two machines show every lamp, but their cameras are fitted to inserts far in front of the panel and below it, and miss the drawn places by up to 0.087. "
			"Resolution path: a photograph straight down on the rear of an opened machine that shows the lamps beside the playfield's rear corners, or one from above of a playfield lifted out with its back panel. An owner of the machine can take either. "
			"The spot light at the rear of the mini playfield rests on three photographs whose lenses are too loose to hold it. "
			"The other three are aimed by hand and stand differently from machine to machine. "
			"Every other used or optional device has a placement that a bare board, a factory drawing or a photograph confirms, or a disclosed projection onto a confirmed part, or a controlled not-applicable record."
		),
	}


def verify_external() -> None:
	manuals, reviews = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	register.verify_external(ROOT)
	drawing_callouts.verify_retained(json.loads(CALLOUT_PATH.read_text(encoding="utf-8")), ROOT, Path(manuals) if manuals else None, Path(reviews) if reviews else None)


def knowledge_text(definition: dict[str, Any]) -> str:
	return KNOWLEDGE_SEED.read_text(encoding="utf-8").replace("{CALLOUT_CHECK}", callout_sentence(callout_check(definition)))


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true")
	group.add_argument("--write", action="store_true")
	args = parser.parse_args()
	verify_external()
	measured = register.measure()
	definition = build(measured)
	artifacts = {
		DEFINITION_PATH: canonical_bytes(definition),
		KNOWLEDGE_PATH: knowledge_text(definition).encode("utf-8"),
		AUDIT_PATH: canonical_bytes(audit(definition, measured)),
	}
	if args.write:
		for path, wanted in artifacts.items():
			write_bytes(path, wanted)
		print("wrote " + ", ".join(str(path.relative_to(ROOT)) for path in artifacts))
		return
	problems = [str(path.relative_to(ROOT)) for path, wanted in artifacts.items() if not path.is_file() or path.read_bytes() != wanted]
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print("family guy artifacts are current")


if __name__ == "__main__":
	main()
