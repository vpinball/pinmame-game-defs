"""Build the reviewed Stern Shrek (2008) machine definition.

Deterministic and side-effect free until ``--write`` is passed. The device tables live in
``shrek_devices.py``, the table placements in ``shrek_spatial.py`` and the measured ones in
``shrek_register.py``; the recreation note is the seed ``tools/seeds/stern/shrek-2008-knowledge.md``. Excerpts under
``evidence/excerpts/stern.shrek.2008/`` and the compact runtime summaries under
``evidence/runtime/sam/shrek-*.json`` (written by ``shrek_runtime.py``) are committed inputs: this
script digests them into the source records and refuses to run when one is missing.

Usage::

	python tools/curate_shrek.py --check    # fail if the committed artifacts drift
	python tools/curate_shrek.py --write    # regenerate the definition, knowledge note and spatial report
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
import shrek_devices as dev  # noqa: E402
import shrek_register as register  # noqa: E402
import shrek_spatial as spatial  # noqa: E402
from shrek_devices import (  # noqa: E402
	CATALOG, CORE, IPDB, MANUAL, ROM, RT_CG_CLOSED, RT_CG_CLOSED_141, RT_CG_OPEN, RT_CG_OPEN_141, RT_COIL, RT_FASTFLIP, RT_LAMP, RT_LATCH, RT_LATCH_141, RT_PLAY, RT_SWITCH, SCRIPT, TABLE, provenance,
)


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.shrek.2008"
DEFINITION_PATH = ROOT / "machines/partial/stern/shrek-2008.json"
STALE_DEFINITION_PATH = ROOT / "machines/author-ready/stern/shrek-2008.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/shrek-2008.md"
KNOWLEDGE_SEED = ROOT / "tools/seeds/stern/shrek-2008-knowledge.md"
CALLOUT_PATH = ROOT / "tools/seeds/stern/shrek-2008-callouts.json"
AUDIT_PATH = ROOT / "reports/spatial/stern/shrek-2008.json"
CALLOUTS = "review.shrek-drawing-callouts-2026-11-27"
EXCERPT_ROOT = ROOT / "evidence/excerpts/stern.shrek.2008"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
SCRIPT_CORPUS = "vpx.script.shrek-vpx-1-0-corpus"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"

MANUAL_SHA256 = "7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a"
TABLE_SHA256 = "e5646e01c6601952b1163f1681a652735e815002e10b263ff2df09ae06c57def"
ALT_TABLE_SHA256 = "0968f810a524d9ffafb49a99e031116e91db137a71ac75d0243ac63c5175ff25"
SCRIPT_SHA256 = "e9e9aecc6122fc1679621e59bf55364bea64a4311dfa4eea2d28fd01e90ece04"
CORPUS_SHA256 = "cf0164eabfed24f07fa7597a926458bf466b4ac74e88fc7cebc510f021501e66"
IPDB_SHA256 = "65a9f31dafe880b57d8bada55083ca48aafaa147961a713965256c56289c8fce"
IPDB_IMAGES = {"2": "1ff7720f7eb508948c3304d69d48df0799de3597f4023321be931aaa87edd61c", "16": "6920d92aaa987b41b9891e2eb75d54f825427824f0fbe80edb3cd954fc254ba1", "22": "3ca52f52877ffd2231b309d2e7c12c9dd427665e07eb1d048227d4e8744d3f8f"}
IPDB_IMAGE_URL = "https://www.ipdb.org/images/5301/image-{n}.jpg"
IPDB_CAPTIONS = {"2": "IPDB image 37466, Playfield, 624x1024", "16": "IPDB image 37814, Sample Game - Mini-Playfield (Serial number E 216298), 900x1200, Federico Croci",
                 "22": "IPDB image 37817, Sample Game - Playfield (Serial number E 216298), 900x1200, Federico Croci"}
IPDB_RETAINED = "shrek-2008/ipdb"
EVIDENCE_ROOT = "review-artifacts/stern/shrek-2008/placement-2026-12-25"

CATALOG_JSON = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG_JSON["drivers"] if driver.get("machine_id") == MACHINE_ID}
TRANSCRIBED = "curator, 2026-11-27"

# runtime source id -> (summary file, locator)
RUNTIME_SOURCES = {
	RT_SWITCH: ("shrek-shr_130-switch-test-sweep.json", "Fresh-NVRAM shr_130 switch test: every matrix switch 1-64, the dedicated switches 65-72 and 81-88 and -7 to -4 held in turn; the ROM prints its own name, LAST SW line and wire colours for the address it reads closed. Names are transcribed in the ROM service-test excerpt."),
	RT_COIL: ("shrek-shr_130-coil-test-sweep.json", "Fresh-NVRAM shr_130 Single Coil Test: the selector stepped through 40 positions (it wraps after 31) and SELECT was pressed at each; every position is paired with the public solenoid addresses that changed (none at the two auxiliary positions). It visits #1-#19, #21, #23, #25-#32 and the auxiliary ticket positions #33 and #35."),
	RT_LAMP: ("shrek-shr_130-lamp-test-sweep.json", "Fresh-NVRAM shr_130 Single Lamp Test: 82 selector positions; every position is paired with the public lamp addresses 1-80 that turned on."),
	RT_PLAY: ("shrek-shr_130-gameplay-probe.json", "shr_130 gameplay probe: trough balls, mini-pinball and closed castle-guard switch seated, coins and Start, a served and plunged ball, pop bumper and slingshot hits, the Pinocchio and Baby drop targets, both ejects and held flipper buttons; each step lists the public solenoids that changed and the lamps 1-80 that turned on."),
	RT_FASTFLIP: ("shrek-shr_141-gameplay-probe.json", "The same gameplay probe on shr_141, run under a memory wrapper that logs the S.A.M. fast-flip word pinned sam.c reads for shr_141 and PinmameGetSolenoid(33); the log is transcribed in the fast-flip diagnostic excerpt."),
	RT_CG_CLOSED: ("shrek-shr_130-castle-guard-probe-closed.json", "shr_130 castle-guard probe with switch 35 written closed before the boot-stabilization wait: coins, Start, a served ball, the Puss In Boots target (switch 3) hit, switch 35 written open and closed and switch 3 hit again. Q19 (public solenoid 19) never changes; the summary's event times are read from the raw trace."),
	RT_CG_OPEN: ("shrek-shr_130-castle-guard-probe-open.json", "The same shr_130 probe with switch 35 written open before the boot-stabilization wait: the ROM fires Q19 in two trains of five pulses, one beginning within 0.1 s of Start and one within 40 ms of the first Puss In Boots hit, both ending before the host closes 35; the summary's event times are read from the raw trace."),
	RT_CG_CLOSED_141: ("shrek-shr_141-castle-guard-probe-closed.json", "The castle-guard probe with switch 35 written closed before the boot-stabilization wait, on shr_141: Q19 never changes."),
	RT_CG_OPEN_141: ("shrek-shr_141-castle-guard-probe-open.json", "The castle-guard probe with switch 35 written open before the boot-stabilization wait, on shr_141: the ROM fires Q19 in two trains of five pulses, one beginning within 0.1 s of Start and one within 40 ms of the first Puss In Boots hit, both ending before the host closes 35."),
	RT_LATCH: ("shrek-shr_130-latch-gate-probe.json", "shr_130 probe of the castle guard's latch gate, 2026-12-25: a game started with switch 35 open and closed during the coil pulses that follow, then five times switch 35 opened, a control stand-up target (switch 8) hit, the Puss In Boots target (switch 3) hit and switch 35 closed. The summary lists the rises of public solenoid 19 after each stimulus."),
	RT_LATCH_141: ("shrek-shr_141-latch-gate-probe.json", "The same latch-gate probe on shr_141; the ROM pulses public solenoid 19 after the same stimuli as on shr_130."),
	"runtime.shrek.shr-141.switch-test-sweep": ("shrek-shr_141-switch-test-sweep.json", "Fresh-NVRAM shr_141 switch test with the same scenario as the shr_130 run, retained to compare the two firmware revisions."),
	"runtime.shrek.shr-141.coil-test-sweep": ("shrek-shr_141-coil-test-sweep.json", "Fresh-NVRAM shr_141 Single Coil Test with the same scenario as the shr_130 run, retained to compare the two firmware revisions."),
	"runtime.shrek.shr-141.lamp-test-sweep": ("shrek-shr_141-lamp-test-sweep.json", "Fresh-NVRAM shr_141 Single Lamp Test with the same scenario as the shr_130 run, retained to compare the two firmware revisions."),
}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(identifier: str, filename: str, locator: str, method: str = "mixed", transcribed_by: str = TRANSCRIBED) -> dict[str, Any]:
	path = EXCERPT_ROOT / filename
	if not path.is_file():
		raise FileNotFoundError(f"missing excerpt {path}")
	return {"id": identifier, "locator": locator, "method": method, "path": path.relative_to(ROOT).as_posix(), "reviewed": False, "sha256": sha256_file(path), "transcribed_by": transcribed_by}


def runtime_summary(name: str) -> dict[str, Any]:
	path = RUNTIME_ROOT / name
	if not path.is_file():
		raise FileNotFoundError(f"missing runtime summary {path}")
	return json.loads(path.read_text(encoding="utf-8"))


def runtime_source(identifier: str, filename: str, locator: str, excerpts: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	raw = runtime_summary(filename)["runtime"]["raw_runs"][0]
	source = {
		"id": identifier, "kind": "runtime_scenario", "uri": f"internal:evidence/runtime/sam/{filename}",
		"revision": PINMAME_REVISION, "sha256": raw["sha256"], "locator": locator, "license": "NOASSERTION",
		"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
	}
	if excerpts:
		source["excerpts"] = excerpts
	return source


def sources() -> list[dict[str, Any]]:
	rom_sha = runtime_summary("shrek-shr_130-gameplay-probe.json")["runtime"]["rom_archive_sha256"]
	result: list[dict[str, Any]] = [
		{"attribution": "PinMAME contributors", "id": CATALOG, "kind": "pinmame_catalog", "license": "BSD-3-Clause", "locator": "PinmameGetGames shr_ driver records and clone graph: root shr_141 \"Shrek (V1.41)\" and its clone shr_130 \"Shrek (V1.3)\", both Stern 2008.", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{"attribution": "PinMAME contributors", "id": CORE, "kind": "pinmame_core", "license": "LicenseRef-PinMAME-Old-MAME", "locator": "Licence: src/wpc/sam.c and src/wpc/core.c carry no \"// license:BSD-3-Clause\" first line, so the pinned LICENSE leaves them under the old MAME licence. src/wpc/sam.c: INITGAME(shr, GEN_SAM, sam_dmd128x32, SAM_8COL, SAM_GAME_FG) and the shr_141/shr_130 driver definitions (lines 2951-2959); the SAM_GAME_FG block that publishes the mini-playfield LED board at lamp addresses 81-128; the Shrek output typing (lines 1520-1525: lamp 61 an LED strobe, solenoids 23 and 25-32 #89 flashers, the LED board at lamp 81 and up); the shr_141 fast-flip address (lines 1699-1700) and the VBLANK handler that publishes it as solenoid 33 (lines 2258-2268, SAM_FASTFLIPSOL 33 at line 56); the public switch, lamp and GI conversions shared by every S.A.M. game.", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{
			"acquired_at": "2026-11-27T00:00:00Z", "attribution": "Stern Pinball, Inc.", "id": MANUAL, "kind": "manual", "license": "NOASSERTION", "original_filename": "Shrek_Manual.pdf", "rights": "NOASSERTION",
			"sha256": MANUAL_SHA256, "uri": "https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf",
			"locator": "Stern Pinball's own download of the Shrek Pinball Service Game Manual (February 2008, v1.0+, 209 pages), retained in the manuals root under by-machine/stern.shrek.2008/official-stern/. Switch, lamp and coil grids and the DR.5/DR.7/DR.9 location drawings: PDF pages 6-11 and 23. Test text: 39-41, 44. Set-up and instruction card: 3, 29-30. Parts and assemblies: 68-75, 90-118. Wiring and PCBs: 121-127, 130-131, 133-135, 159-168.",
			"excerpts": [
				excerpt("excerpt.shrek.switch-matrix", "manual-switch-matrix.md", "PDF pages 6 and 23: switch matrix grid 1-64 and dedicated switches D-1 to D-32; PDF pages 130-131: the dedicated-switch connector blocks of the cabinet and coin-door wiring"),
				excerpt("excerpt.shrek.lamp-matrix", "manual-lamp-matrix.md", "PDF pages 8, 9 and 23: lamp matrix grid 1-80 and the DR.7 lamp-location legend"),
				excerpt("excerpt.shrek.coil-chart", "manual-coil-chart.md", "PDF pages 10, 11 and 39-41: coils detailed chart table #1-#32, the DR.9 location legend, the coil, flash-lamp and Donkey Motor test text"),
				excerpt("excerpt.shrek.gi-and-flippers", "manual-gi-and-flippers.md", "PDF pages 92-94, 123 and 127: general illumination circuit, 3-flipper circuit and flipper assemblies"),
				excerpt("excerpt.shrek.mini-playfield-led-board", "manual-mini-playfield-led-board.md", "PDF pages 164-165: mini-playfield lamp PCB 520-5264-00 schematic and 511-5046-00 component layout"),
				excerpt("excerpt.shrek.assemblies", "manual-assemblies.md", "PDF pages 3, 29-30, 41, 44, 68-75, 90-91, 95-118, 121, 126, 133-135, 159-163 and 166-168: set-up, instruction card, Donkey Motor, Ticket Dispenser and Ball Trough tests, assembly parts, switch types, coil labels and the auxiliary (ticket/meter) driver board"),
			],
		},
		{
			"acquired_at": "2026-11-27T00:00:00Z", "attribution": "Internet Pinball Database", "id": IPDB, "kind": "human_review", "license": "NOASSERTION", "sha256": IPDB_SHA256, "uri": "https://www.ipdb.org/machine.cgi?id=5301",
			"locator": "IPDB 5301 \"Shrek\" (Stern, manufactured 2008, model I-00A5, S.A.M. board system, designed by Pat Lawlor): five flippers, three pop bumpers, a 4-bank and a solitary drop target, nine stand-up targets, two captive balls, two Newton balls, a spinning target, an up-post between the flippers, a mini-playfield and multiball. Its notes say Stern re-themed an existing earlier game design with new artwork and software. Retained page SHA-256 " + IPDB_SHA256 + "; retrieved live through an interactive browser on 2026-11-27, as were the photographs read for the mini-playfield name art: " + "; ".join(f"{IPDB_IMAGE_URL.format(n=n)} ({caption}, SHA-256 {IPDB_IMAGES[n]})" for n, caption in IPDB_CAPTIONS.items()) + ".",
		},
		{
			"attribution": "Ninuzzu and Tom Tower (credited in the script)", "id": TABLE, "kind": "vpx_table", "license": "NOASSERTION", "known_working": False,
			"locator": "Shrek (Stern 2008).vpx from the user's VPX archive (48,439,296 bytes, table version 1.0 by Ninuzzu, extracted with vpxtool git:v0.33.3). Playfield bounds left 0, top 0, right 952, bottom 2115. A second copy in the archive, Shrek (stern 2008).vpx (48,414,720 bytes, SHA-256 " + ALT_TABLE_SHA256 + "), embeds a byte-identical script; its objects were not used. A reconstruction with known defects (see the knowledge note): its pop bumper objects pulse the reverse of the factory's switch order, it models no trough, draws the Magic Mirror flash lamp only as glow sprites, and its script colours its G.I. lights but never binds them to PinMAME's G.I. output.",
			"sha256": TABLE_SHA256, "uri": "external:vpx-sources/stern/shrek-2008/source/Shrek (Stern 2008).vpx",
		},
		{
			"attribution": "Ninuzzu and Tom Tower (credited in the script)", "id": SCRIPT, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Embedded Script stream of the exact retained table, extracted with vpxtool extractvbs (1,652 lines, header \"ROM VERSION 1.41 (shr_141.bin)\", cGameName \"shr_141\", LoadVPM sam.vbs 3.43). Used only for controller-facing behaviour: which public switches it pulses (vpmTimer.PulseSw) or holds (Controller.Switch), the SolCallback list for Q1-Q6, Q12-Q13, Q15-Q21, Q23 and Q25-Q32, the lamp bindings 3-70 and the LED bindings. It is a reconstruction, not a verified-working table: several bindings contradict the factory manual and are recorded as table defects on the affected devices.",
			"sha256": SCRIPT_SHA256, "uri": "external:vpx-sources/stern/shrek-2008/source/Shrek (Stern 2008).vbs",
		},
		{
			"attribution": "Table authors credited in the script; sverrewl/vpxtable_scripts contributors", "id": SCRIPT_CORPUS, "kind": "vpx_script", "license": "NOASSERTION", "revision": CORPUS_REVISION,
			"locator": "Pinned corpus script Shrek_VPX 1.0 NZ&TT.vbs (sverrewl/vpxtable_scripts revision " + CORPUS_REVISION + ", 1,761 lines): a later revision of the same script lineage with the same SolCallback list, the same Bumper1->32, Bumper2->31, Bumper3->30 pulses and the same castle-guard routines; it adds positional sound. It shares ancestry with the retained table, so it supplements and never corroborates it. The recorded SHA-256 is that of the 51,356-byte LF blob at the pinned revision. The corresponding VPX table is not retained.",
			"sha256": CORPUS_SHA256, "uri": "https://github.com/sverrewl/vpxtable_scripts/blob/" + CORPUS_REVISION + "/Shrek_VPX%201.0%20NZ%26TT.vbs",
		},
		{
			"attribution": "Stern Pinball game code; ROM bytes remain external", "id": ROM, "kind": "rom_static_analysis", "license": "NOASSERTION", "revision": "V1.3 and V1.41 English",
			"locator": "Read-only user-authorized archives shr_130.zip (member shr_130.bin, 29,034,532 bytes, CRC 0c4efde5, SHA-1 58e156a43fef983d48f6676e8d65fb30d45f8ec3, both matching pinned sam.c) and shr_141.zip (member shr_141.bin, 29,708,944 bytes, CRC 362f3a3b, SHA-1 3de2cc7ddafaf818216a56d33314e08241d61bf0; pinned sam.c lists CRC f4f847ce and SHA-1 d28f9186bb04036e9ff56d540e70a50f0816051b for the same size, so the retained V1.41 image is a different dump). The recorded SHA-256 is shr_130.zip's; both firmware revisions were run in the harness.",
			"sha256": rom_sha, "uri": "external:vpinmame-roms/shr_130.zip",
		},
		{
			"id": CALLOUTS, "kind": "human_review", "uri": "internal:" + CALLOUT_PATH.relative_to(ROOT).as_posix(), "sha256": sha256_file(CALLOUT_PATH),
			"locator": "2026-11-27 factory location-drawing callout check of DR.5 (switches) and DR.7 (lamps), PDF pages 7 and 9: every numbered box transcribed independently on the retained 300 dpi renders, verifier corrections recorded with their reasons, per-page control fits and a callout fit of the switch page; a table switch placement whose own box lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). DR.7 is fitted but checks nothing here: the register places the lamps. Reads, overlays and generator are retained under review-artifacts with a pinned manifest.",
			"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		},
	]
	result.append({
		"id": register.REGISTER_SOURCE, "kind": "human_review", "uri": f"internal:{register.REGISTER_SEED}", "sha256": sha256_file(ROOT / register.REGISTER_SEED),
		"locator": (
			"2026-12-25 register of the playfield: the drilled holes of the table's picture of the playfield, photographs of two bare playfields (IPDB 5301 images 17 and 18), the drawings of PDF pages 7, 11, 72, 115 and 126, and the table's picture and photographs of the mini playfields of five machines. "
			f"{register.CAMERA_SEED} (SHA-256 {sha256_file(ROOT / register.CAMERA_SEED)}) adds photographs of two machines from above, which check the parts above the playfield and on the back panel. "
			"tools/shrek_register.py fits every page and refuses a position that no page of other art, table object or photograph confirms. "
			f"The pictures and the raw reads are retained under {EVIDENCE_ROOT} with a pinned manifest."
		),
		"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
	})
	result.append({
		"id": register.PHOTO_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5301", "acquired_at": "2026-12-25T00:00:00Z",
		"locator": f"Photographs of two bare playfields (IPDB 5301 images 17 and 18) and of seven machines in the Pinside market ads 61359, 96200, 126247, 138575, 140226, 149492 and 165791 (https://pinside.com/pinball/market/classifieds/ad/<number>), retained under {EVIDENCE_ROOT}/pictures/; sources.json there gives the address of each and manifest.json its SHA-256.",
		"license": "NOASSERTION", "attribution": "The photographers credited on the IPDB page and the sellers who posted the Pinside ads",
	})
	rom_excerpt = [excerpt("excerpt.shrek.rom-service-tests", "rom-service-tests.md", "ROM switch, dedicated-switch, coil and lamp test names transcribed from the retained DMD frames of both firmware revisions")]
	fast_flip = [excerpt("excerpt.shrek.fast-flip-diagnostic", "fast-flip-diagnostic.md", "Verbatim log rows of the shr_141 fast-flip memory probe and the sam.c lines it tests", method="manual")]
	for identifier, (filename, locator) in RUNTIME_SOURCES.items():
		extra = rom_excerpt if identifier == RT_SWITCH else fast_flip if identifier == RT_FASTFLIP else None
		result.append(runtime_source(identifier, filename, locator, extra))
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
	base = ("Firmware revision of the same 2008 Shrek machine; PinMAME initializes both shr_ drivers with the same game data (S.A.M. generation, 128x32 DMD, eight lamp columns, the SAM_GAME_FG mini-playfield LED board). "
	        "In the retained dumps' switch, coil and lamp tests both revisions print the same names, pair them with the same public addresses and fire the same coil at every selector position; "
	        "their test frames match pixel for pixel except the power-up version screens and one held-switch frame captured in another phase of the blinking switch-grid marker. "
	        "Over the whole gameplay probe both fire the same set of coils, but single steps differ: the first hit of pop bumper switch 32 fired Q9 and Q31 on shr_130 and nothing on shr_141 (both fired them on the second pass), "
	        "and on shr_130 only the opening of Merlin eject switch 64 also fired the post-up coil Q12 and the held upper-left flipper button fired Q12 and the post-down coil Q4.")
	if driver_id == "shr_141":
		return base + " Only shr_141 has a fast-flip address in pinned sam.c, so only it publishes the synthetic game-on solenoid 33. The retained V1.41 image is a different dump from the CRC sam.c pins (see the ROM source)."
	return base + " Pinned sam.c gives shr_130 no fast-flip address, so PinMAME publishes nothing at solenoid 33 for it."


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources_: tuple[str, ...], positions: list[dict[str, Any]] | None = None, status: str = "validated", assembly: str | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*sources_, status=status)}
	if positions is not None:
		result["positions"] = positions
	if assembly:
		result["assembly_part_number"] = assembly
	return result


def mechanisms(outputs: list[dict[str, Any]]) -> list[dict[str, Any]]:
	o, s, d = dev.output_id, dev.switch_id, dev.dedicated_id
	tickets = [x["id"] for x in outputs if x["binding"]["group"] == "physical.output.ticket"]
	common = (MANUAL, CORE, RT_SWITCH, RT_COIL)
	script = common + (SCRIPT,)
	play = script + (RT_PLAY,)
	castle = script + dev.CASTLE_GUARD_SOURCES
	return [
		mechanism("mechanism.trough", "Four-ball trough and shooter lane", "kicker", [o(1), o(2)], [s(n) for n in (18, 19, 20, 21, 22, 23)],
			"Four balls rest on trough switches 18-21 (the set-up page says the game needs all four; one mini-pinball sits separately on the mini-playfield). Q1 (26-1200) lifts the right-most ball, whose position 21 is a dual-OPTO beam at the up-kicker end, past stacking opto 22 into the shooter lane, momentarily closing shooter switch 23. The player plunges the ball by hand or Q2 (autoplunger, 24-940) fires it. The manual's Ball Trough Test describes SELECT ejecting the ball at position 21 through the up-kicker and shooter lane onto the playfield while the remaining balls shift one position right, and calls switch 22 the stacking opto that notes additional balls when more than five are used. Keep per-position occupancy and the jam beam rather than a count.", play, assembly="500-6318-14-ND"),
		mechanism("mechanism.ball-saver-post", "Ball saver (Pinocchio) up/down post", "gate", [o(12), o(4)], [s(1), s(2)],
			"An up/down post between the lower flippers (center drain). The assembly page says the energized post keeps the ball from draining between the lower flippers. Q12 (26-1200) raises it and Q4 (the 32-1800 mini-coil of the post's latch-and-frame assembly) lowers it; microswitches 1 (up) and 2 (down), each with a blade actuator, report its two positions, and lamp 69 lights the post. The instruction card says hitting the Pinocchio 1-bank drop target raises the post, and the retained gameplay probe shows the ROM firing Q12 when drop-target switch 9 closes. The retained script asserts switch 1 when it raises the post and switch 2 when it lowers it.", play, [{"id": "position.up", "label": "Post up", "sensors": [s(1)]}, {"id": "position.down", "label": "Post down", "sensors": [s(2)]}], assembly="500-7022-00"),
		mechanism("mechanism.baby-drop-targets", "Baby 4-bank drop target", "drop_target_bank", [o(3)], [s(n) for n in (44, 45, 46, 47)],
			"Four drop targets with one OPTO interrupter each (PCB 520-5252-04): switch 47 is BABY 1 (TOP), the rear target, down to 44, BABY 4 (BOT), the front one. A target interrupts its beam while down; Q3 (24-940) raises the whole bank, and the retained gameplay probe shows the ROM firing Q3 once all four are down. Lamps 35-38 mark the targets (35 BABY 1 (TOP) to 38 BABY 4 (BOT)); the instruction card says hitting the 4-bank advances to Multiball.", play, [{"id": "position.up", "label": "Bank up", "sensors": []}, {"id": "position.down", "label": "Target down", "sensors": [s(n) for n in (44, 45, 46, 47)]}], assembly="500-7029-04"),
		mechanism("mechanism.pinocchio-drop-target", "Pinocchio 1-bank drop target", "drop_target_bank", [o(6)], [s(9)],
			"One drop target with an OPTO interrupter (PCB 520-5252-01, switch 9); Q6 (24-940) resets it. Lamp 41 (Pinocchio Lies) marks it. The instruction card says hitting it raises the ball saver post and makes Pinocchio lie; the retained gameplay probe shows the ROM firing Q12 and the lower-left flash lamp Q23 when switch 9 closes.", play, [{"id": "position.up", "label": "Target up", "sensors": []}, {"id": "position.down", "label": "Target down", "sensors": [s(9)]}], assembly="500-7029-01"),
		mechanism("mechanism.swamp-scoop", "Shrek's Swamp scoop", "kicker", [o(13)], [s(13)],
			"A scoop with a vertical up-kicker: the ball closes scoop switch 13 and Q13 (23-800) ejects it. Lamps 29-31 (Swamp, Pinball, Multiball) are the scoop's features; the instruction card says to shoot the Swamp Scoop after spelling P-I-N-B-A-L-L to start Donkey Pinball, and that the right orbit's spinner lights the Swamp. The retained gameplay probe shows the ROM firing Q13 while switch 13 is closed and flashing the lower-right flash lamp Q32.", play, assembly="500-7028-00"),
		mechanism("mechanism.merlin-eject", "Merlin eject (vertical up-kicker)", "kicker", [o(5)], [s(64)],
			"An eject hole whose ball closes switch 64 (a simulated-roller microswitch) and is kicked out by the vertical up-kicker Q5 (27-1500). Lamp 62 (Merlin, mystery) is its feature. The retained gameplay probe shows the ROM firing Q5 once switch 64 has closed and reopened.", play, assembly="500-6846-01"),
		mechanism("mechanism.castle-guard-gate", "Castle guard latch gate (left ramp)", "gate", [o(19)], [s(35), s(33)],
			"A flap with the Castle Guard picture hangs across the entrance of the left plastic ramp and blocks it. The flap (535-9169-00) hangs on the lower of the housing's two hinge wires, and the latch gate bracket (535-9168-00) on the upper one. A ball that strikes the flap swings it up, and the latch holds it there, so the ramp is open. Trip coil Q19 (32-1250) under the top of the housing releases the latch, and the flap falls back. Roller microswitch 35 sits beside the upper bracket: closed means the flap is down, open means it is up. Switch 33 is the switch of the wire gate at the ramp's exit and counts a ball that has gone round. "
			+ dev.CASTLE_GUARD_OBSERVED + " That agrees with the instruction card: shooting the Puss In Boots target (upper left) lowers the Castle Guard target and advances the Castle Guard award, and all five awards start Repay Your Debt. Lamps 43-47 (200K to 500K and Repay Your Debt) are the left-ramp awards. A Puss In Boots hit also flashes the back panel (Q27) and lights the next award lamp, whether 35 is open or closed. "
			"For a recreation: start with the flap down and 35 closed; when a ball hits it, raise the flap and open 35; on a Q19 pulse drop the flap and close 35. The retained table does the same with its guard wall, except that a Puss In Boots hit, and not Q19, turns its guard back.",
			castle, [{"id": "position.down", "label": "Flap down, ramp blocked", "sensors": [s(35)]}, {"id": "position.up", "label": "Flap up and latched, ramp open", "sensors": []}], assembly="500-6590-01-ND"),
		mechanism("mechanism.donkey-figure", "Donkey rotating figure", "toy", [o(20)], [],
			"A 5 V stepper motor (NPM PF35T-48D4STD, part 511-5043-00) on the stepper motor controller PCB assembly 511-5045-00 (board 520-5261-00), driven through Q20, turns the Donkey figure on its platform to face the Donkey mini-pinball machine. The motor has no position switch: the ROM's Donkey Motor Test (\"'S'\" icon) pulses the motor enough steps to bring the platform against the raised stop of the motor mounting bracket from any position, then pulses it in the opposite direction to align the figure. The manual says to run that test whenever the platform is refitted to the motor shaft adaptor. Q20 is absent from the Single and Cycling Coil Tests; the retained gameplay probe shows the ROM pulsing public solenoid 20.", common + (RT_PLAY,), assembly="500-7030-01"),
		mechanism("mechanism.magic-mirror", "Magic Mirror (Prince Charming)", "toy", [], [s(49)],
			"The Magic Mirror [Prince Charming] assembly: the rotomolded mirror is mounted on a can that turns on a pivot shaft against a compression return spring; a ball hit swings it and closes Omron switch 49 (SS-01-FT). Lamps 48-52 (Rally the Villains, 3 Little Pigs, Un-Happy Hour, Once Upon a Time, Dragon Multiball) and flash lamp Q28 belong to it.", script, assembly="500-7025-01"),
		mechanism("mechanism.mini-playfield", "Donkey mini-playfield", "other", [o(17), o(18), o(21)], [s(n) for n in (50, 51, 52, 53, 54, 55)],
			"An upper mini-playfield with its own 5/8 in. mini-pinball, which the set-up page says to install. Q21 (27-950) is the mini-playfield shooter: the ball rests on mini-trough opto 55, is shot up the mini-shooter ramp and plays through mini right orbit 52, mini left orbit 53 and mini ramp 54 (mini OPTO transceiver pairs), past the Mini Man 50 and Mini Shrek 51 stand-ups, and between two mini-flippers Q17 and Q18 (no EOS switches) that the flipper circuit page says operate with the lower flipper buttons when programming allows. Lamp 68 is Mini Shoot Again. The LEDs spelling the character names (CHARM, MAN, FIONA, SHREK and PUSS) are on the separate mini-playfield lamp PCB (lamps 81-125); the instruction card says each mini-playfield shot adds a letter to a character's name and spelling a name lights that character's face on the playfield.", script, assembly="500-7018-00-A5"),
		mechanism("mechanism.flippers", "Lower flippers and upper left flipper", "other", [o(15), o(16), o(14)], [d(n) for n in (9, 10, 11, 12, 13)],
			"Q15 and Q16 drive the lower left and right flippers with end-of-stroke switches D-10 and D-12 (normally closed, opening as the coil is energized); Q14 drives the upper-left flipper with a yellow mini-flipper bat and no EOS switch. The cabinet buttons are double-stacked: half-way operates the lower flipper (D-9, D-11) and a full press of the left button also operates the upper-left flipper (D-13). No upper-right flipper is fitted (D-15 printed NOT USED).", common),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "other", [o(9), o(10), o(11)], [s(32), s(31), s(30)],
			"Bottom, right and top pop bumpers pair coil Q9 with switch 32, Q10 with 31 and Q11 with 30 (the ROM's coil and switch tests and the bumper page agree: BOTTOM, RIGHT, TOP); the retained gameplay probe shows the ROM firing each coil, and the pop-bumper flash lamp Q31, when its switch closes. Lamp 61 drives LED modules in the bottom and top bumper caps.", play, assembly="515-6459-04-ND"),
		mechanism("mechanism.slingshots", "Slingshots", "other", [o(7), o(8)], [s(26), s(27)],
			"Left slingshot Q7 with switch 26 and right slingshot Q8 with switch 27 (27-1500 coils); each assembly carries two stack switches, only one of which carries a diode. The retained gameplay probe shows the ROM firing each coil when its switch closes.", play, assembly="500-5849-02-ND"),
		mechanism("mechanism.orbits-and-lanes", "Orbits, lanes, spinner, captive balls and fixed targets", "other", [], [s(n) for n in (3, 4, 5, 6, 7, 8, 10, 24, 25, 28, 29, 39, 40, 41, 42, 43, 48, 57)],
			"The remaining playfield switches at their enumerated addresses: the left orbit (Puss In Boots) stand-up 3, the right 2-bank stand-ups 4 and 5, the two captive (Newton) balls' rollovers 6 and 7, which the instruction card says spell P-I-N-B-A-L-L (lamps 9-15) (the playfield parts page counts four of the eight steel balls as \"2 Movable Captive Balls and 2 Stationary Captive Balls\" and lists two Newton ball retention brackets 535-9523-00 and wire forms 535-9522-00, so each Newton assembly holds a movable and a stationary ball), the Fairy Godmother 8 and Fiona 10 stand-ups, the 3-bank stand-ups 41-43, outlanes and return lanes 24, 25, 28 and 29, the Pinocchio return 40, the right orbit 57 and its spinner 39, and the sneak ramp 48. Their contacts are momentary: use the pulse flag recorded on each switch.", script),
		mechanism("mechanism.optional-devices", "Optional coin meter, knocker or ticket dispenser", "other", [o(24), *tickets], [d(19)],
			"Coil Q24 (5 V) is optional: the manual says a coin meter, token dispenser or knocker is wired there when required, and the retained gameplay probe shows the ROM pulsing public 24 once per coin credited. The optional ticket dispenser and ticket meter hang on the backbox auxiliary driver PCB 520-5068-01, which PinMAME does not publish: the manual's Ticket Dispenser Test keeps Aux 1 (#33, Q1) energized as the dispenser's enable drive, pulses Aux 3 (#35, Q3, the dispenser's switched ground) to advance a ticket, and clicks the ticket meter on Aux 2 (#34, Q2) once per ticket; the dispenser reports the notch between tickets on dedicated switch D-19.", common + (RT_PLAY,)),
	]


def build(measured: dict[str, Any] | None = None) -> dict[str, Any]:
	outputs = dev.outputs()
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Shrek", "manufacturer": "Stern", "year": 2008, "kind": "physical_pinball", "ipdb_id": 5301, "opdb_id": "G5LW9-ML371"},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {name: "observed" if name == "spatial_placement" else "validated" for name in ("address_enumeration", "catalog_identity", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")},
		},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(), "inputs": dev.inputs(), "outputs": outputs,
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance(CORE, RT_SWITCH)}],
		"mechanisms": mechanisms(outputs), "relationships": [], "sources": sources(),
		"knowledge": {"path": "knowledge/stern/shrek-2008.md", "status": "complete"}, "conflicts": [],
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
	return (f"A factory location-drawing callout check validates {check['validated']} of the {check['checked']} switches that the table models at the contact itself: "
	        "every numbered box on DR.5 and DR.7 was transcribed independently, the page was fitted against its pop-bumper and flipper-pivot "
	        "controls and against its other boxes, and a placement validates when its own box lands within 0.07 normalized under both fits "
	        f"(`{check['seed']}`).{left}")


def audit(definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	seed = spatial.load_seed()
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if (device.get("spatial") or {}).get("placements")]
	placements = [place for device in placed for place in device["spatial"]["placements"]]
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
		"placed_device_count": len(placed), "placement_count": len(placements),
		"validated_placement_count": sum(place["provenance"]["status"] == "validated" for place in placements),
		"not_applicable_device_count": sum((device.get("spatial") or {}).get("status") == "not_applicable" for device in devices),
		"drawing_callout_check": callout_check(definition),
		"register": register.report(measured),
		"projections": {
			"trough up-kicker (coil 1, switches 21 and 22)": "The centre of the ball that rests against the upper end of the trough's slot. Both opto beams cross it, one above the other, and the up-kicker lifts it.",
			"autoplunger (coil 2)": "Shooter-lane switch 23, where the ball the autoplunger strikes rests.",
			"up/down post (coils 4 and 12, switches 1 and 2, lamp 69)": "The post between the flippers; its two coils and two switches hang below it.",
			"drop targets (3, 6), scoop and eject (5, 13), slingshots (7, 8), bumpers (9-11), flippers (14-18), latch gate (19), Donkey (20), mini shooter (21)": "The part the coil moves or clears, not the coil body.",
			"flipper end-of-stroke switches (81, 83)": "The flipper's shaft; the contacts sit on the flipper assembly below the board.",
			"scoop, eject, bumper, drop-target, mirror, spinner and latch-gate switches (9, 13, 30-32, 35, 39, 44-47, 49, 64)": "The part the ball moves or rests in; each device's note says where the switch sits on its assembly.",
			"mini playfield optos (52-54)": "The middle between the two boards of the pair.",
			"mini-trough opto (55)": "The hole between the mini flippers above the shooter ramp on which the mini-pinball rests.",
			"Magic Mirror flash lamp (28)": "The middle one of the mirror's five inserts, where the coil location drawing prints 28.",
			"insert lamps and name letters (3-58, 62-68, 81-125)": "The insert or round window that the lamp lights from below.",
		},
		"disclosures": [
			"The drawings are pages of one manual and count as one drawing, so none of them checks another.",
			"The boxes 44-47 of the switch location drawing (DR. 5) run the other way round than the ROM's switch names, the bank's assembly drawing and the ROM's lamps in the gameplay probe. The placements follow those three, and the four boxes are no checks.",
			"The mini playfield's rear target (switch 51) and the photographed ends of the lane optos (52 and 53) lie outside the controls of the photographs. Each is measured on photographs of two machines that agree within 0.004 and pass a hold-out over at least the distance that is asked for; positions.<name>.extrapolation lists the distances and errors.",
			"The inner board of the left lane opto (switch 53) shows on the drawing of the mini playfield alone; the outer board of that pair and both boards of the right pair are checked by photographs.",
			"The back panel stands upright at the rear edge, so its ten lamps and three domes differ in height rather than in y. Their x is the assembly drawing's; photographs of one machine from the left and the right put every one of them within 0.005 along the panel.",
			"The castle guard's spot light and the two of the mini playfield are compared at the middle of the reflector's rim, which the photographs show, while the placement is the neck that holds the bulb. Two photographs show each rim; both readers called the third one's doubtful, and it is not used.",
			"The spot light at the drop targets is placed by three photographs of one machine alone; two photographs of a second machine check it.",
			"The spot lights' reflectors can be turned, so register.reflectors compares them between machines at the neck. Machines A and B are those of the other photographs, with the reads of two independent readers; machine C is that of ad 138575, read twice by one reader who knew the places, and so is the screw of the left light's bracket. All the lights stand outside the printed artwork that solves the cameras. The castle guard's light is hidden on machines B and C.",
			"Sockets 10, 13, 18 and 19 are hidden on the photographs of the bare boards; the table's picture of the drilled playfield and the drawing of the underside agree on them within 0.002.",
			"The two coin-door G.I. bulbs are counted, not placed.",
		],
		"unresolved_geometry": [
			{"id": place["id"], "reason": register.spot_text("spot-left", measured).partition(": ")[2] + " Resolution path: a picture from Stern that shows how the factory turned this light."}
			for place in placements if place["provenance"]["status"] != "validated"
		],
		"promotion_decision": (
			"Not promoted: the left spot light (placement.gi-23.emitter) stands differently on another machine, so its place is observed only. A Stern picture of the factory's setting, or a rule that places a lamp that can be turned at its fixed mounting, would settle it. "
			"Every other used or optional device has a placement that a bare board, a factory drawing, a photograph or the table's own object confirms, or a disclosed projection onto a confirmed part, or a controlled not-applicable record. "
			"The latch-gate probes of both firmware revisions settle the castle guard gate, and no conflict is open."
		),
	}


MANUAL_RELATIVE = "by-machine/stern.shrek.2008/official-stern/Shrek_Manual.pdf"
VPX_RELATIVE = "stern/shrek-2008"
TABLE_RELATIVE = "source/Shrek (Stern 2008).vpx"
SCRIPT_RELATIVE = "source/Shrek (Stern 2008).vbs"


def verify_external() -> list[str]:
	"""Check every retained input whose root is configured; a configured root without its files fails.

	The register's pictures and reads; the drawing-callout renders and reads; the retained IPDB page and photographs against their pins; the
	manual PDF against its pin; the table, its extracted script and the extraction manifest against
	theirs; and the spatial seed's coordinates, recomputed from the extracted game items. Returns what
	was checked.
	"""
	manuals, reviews, vpx = (os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT"))
	register.verify_external(ROOT)
	drawing_callouts.verify_retained(json.loads(CALLOUT_PATH.read_text(encoding="utf-8")), ROOT, Path(manuals) if manuals else None, Path(reviews) if reviews else None)
	checked = []
	if reviews:
		ipdb = Path(reviews) / IPDB_RETAINED
		for name, pin in (("ipdb-5301.html", IPDB_SHA256), *((f"ipdb-5301-image-{n}.jpg", digest) for n, digest in IPDB_IMAGES.items())):
			if not (ipdb / name).is_file() or sha256_file(ipdb / name) != pin:
				raise SystemExit(f"the retained IPDB copy {ipdb / name} is missing or differs from its pin")
		checked.append("IPDB page and photographs")
	if manuals:
		pdf = Path(manuals) / MANUAL_RELATIVE
		if not pdf.is_file() or sha256_file(pdf) != MANUAL_SHA256:
			raise SystemExit(f"the retained manual {pdf} is missing or differs from its pin")
		checked.append("manual")
	if vpx:
		import build_external_evidence_manifest as manifest
		from pinmame_game_defs.spatial import extract_spatial_candidates

		root = Path(vpx) / VPX_RELATIVE
		for relative, pin in ((TABLE_RELATIVE, TABLE_SHA256), (SCRIPT_RELATIVE, SCRIPT_SHA256)):
			path = root / relative
			if not path.is_file() or sha256_file(path) != pin:
				raise SystemExit(f"the retained {path} is missing or differs from its pin")
		seed = spatial.load_seed()
		try:
			digest = manifest.check_manifest(root, "shrek-2008")
		except (OSError, ValueError) as error:
			raise SystemExit(f"the retained table extraction under {root} does not match its manifest: {error}") from error
		if digest != seed["table_manifest_sha256"]:
			raise SystemExit(f"the extraction manifest {digest} is not the one the spatial seed pins")
		candidates = extract_spatial_candidates(root / "analysis/vpxtool-extracted", root / TABLE_RELATIVE, seed["normalization"]["vpxtool"])
		if spatial.seed_from_register(candidates, digest) != seed:
			raise SystemExit("the spatial seed's coordinates do not reproduce from the retained extraction")
		checked.append("table, script, extraction and coordinates")
	return checked


def knowledge_text(definition: dict[str, Any]) -> str:
	return KNOWLEDGE_SEED.read_text(encoding="utf-8").replace("{CALLOUT_CHECK}", callout_sentence(callout_check(definition)))


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true")
	group.add_argument("--write", action="store_true")
	args = parser.parse_args()
	checked = verify_external()
	if checked:
		print("retained inputs match their pins: " + "; ".join(checked))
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
		STALE_DEFINITION_PATH.unlink(missing_ok=True)
		print("wrote " + ", ".join(str(path.relative_to(ROOT)) for path in artifacts))
		return
	problems = [str(path.relative_to(ROOT)) for path, wanted in artifacts.items() if not path.is_file() or path.read_bytes() != wanted]
	if STALE_DEFINITION_PATH.exists():
		problems.append(f"stale {STALE_DEFINITION_PATH.relative_to(ROOT)}")
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print("shrek artifacts are current")


if __name__ == "__main__":
	main()
