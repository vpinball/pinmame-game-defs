"""Build the reviewed Stern 24 (2009) machine definition.

Deterministic and side-effect free until ``--write`` is passed. The device tables live in ``twenty_four_devices.py`` and the
placements in ``twenty_four_register.py``; the recreation note is the seed ``tools/seeds/stern/twenty-four-2009-knowledge.md``.
Excerpts under ``evidence/excerpts/stern.twenty-four.2009/`` and the compact runtime summaries under
``evidence/runtime/sam/twenty-four-*.json`` (written by ``twenty_four_runtime.py``) are committed inputs: this script digests them
into the source records and refuses to run when one is missing.

Usage::

	python tools/curate_twenty_four.py --check    # fail if the committed artifacts drift
	python tools/curate_twenty_four.py --write    # regenerate the definition, knowledge note and spatial report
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

import twenty_four_devices as dev  # noqa: E402
import twenty_four_register as register  # noqa: E402
from twenty_four_devices import (  # noqa: E402
	CATALOG, COIL_CHART, CORE, EMBEDDED_SCRIPT, IPDB, MANUAL, ROM, RT_COIL, RT_LAMP, RT_LATCH, RT_PLAY, RT_SUITCASE, RT_SWITCH, SAM_REFERENCE, SCRIPT, STERN, TABLE, provenance,
)

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.twenty-four.2009"
DEFINITION_PATH = ROOT / "machines/partial/stern/twenty-four-2009.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/twenty-four-2009.md"
KNOWLEDGE_SEED = ROOT / "tools/seeds/stern/twenty-four-2009-knowledge.md"
AUDIT_PATH = ROOT / "reports/spatial/stern/twenty-four-2009.json"
EXCERPT_ROOT = ROOT / "evidence/excerpts/stern.twenty-four.2009"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"

MANUAL_SHA256 = "c547202e54b3ffbe53ba955db9eed8d52a6fef4b4807416de2f31ccf18aaf71f"
COIL_CHART_SHA256 = "63a42b593dd7347d0646812403f26064c89b00edab79564fc2166d39b7a25597"
SAM_REFERENCE_SHA256 = "20f04adaba96926b74aa91dba7f88024a70012eb601242d18dfb15ed3da1f990"
SCRIPT_SHA256 = "7bf550806bd87c17417a974ed75b1700885da883e0dce5ce31d7dc7ba6cc094f"
EMBEDDED_SCRIPT_SHA256 = "be3a0e0e96df6d232fa1fa99110e63781abdca5484a1b97de75de0fd1760135a"
TABLE_SHA256 = "7e8bf294f3b3dd4bfe53e2727957d000568bc9d079caeed60038ceeb8d1b89f5"
ROM_SHA256 = "f6ea60175911fe259f45d7d10bc792c2f3e6f2b06583b5311d62cccb76f5a1b4"
EVIDENCE_ROOT = "review-artifacts/stern/twenty-four-2009/placement-2026-12-25"
CHART_PICTURE = "stern/twenty-four-2009/placement-2026-12-25/pictures/forum_4874347_cc13390080a5.jpg"

CATALOG_JSON = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG_JSON["drivers"] if driver.get("machine_id") == MACHINE_ID}
TRANSCRIBED = "curator, 2026-12-25"

# runtime source id -> (summary file, locator)
RUNTIME_SOURCES = {
	RT_SWITCH: ("twenty-four-switch-test-sweep.json", "Fresh-NVRAM twenty4_150 switch test: every matrix switch 1-64, the dedicated switches 65-72 and 81-88 and -7 to -4 held in turn; the ROM prints its own name, LAST SW line and wire colours for the address it reads closed."),
	RT_COIL: ("twenty-four-coil-test-sweep.json", "Fresh-NVRAM twenty4_150 Single Coil Test: the selector stepped through 40 positions (it wraps after 28) and SELECT was pressed at each; every position is paired with the public solenoid addresses that changed. It leaves out #21, #23, #25 and #30."),
	RT_LAMP: ("twenty-four-lamp-test-sweep.json", "Fresh-NVRAM twenty4_150 Single Lamp Test; every position is paired with the public lamp addresses 1-80 that turned on."),
	RT_SUITCASE: ("twenty-four-suitcase-motor-test.json", "Fresh-NVRAM twenty4_150 run into the ROM's Suitcase Motor Test: the menu path to it, two closing and two opening movements, and switch 48 opened and closed where the motor's cam would work it."),
	RT_LATCH: ("twenty-four-suitcase-motor-latches.json", "The same scenario with a library built from the pinned source plus a patch that writes every change of the two low-current output latches to a file. The summary counts the motor's steps and gives the order of the windings; the excerpt holds the patch and the first rows of a movement."),
	RT_PLAY: ("twenty-four-gameplay-probe.json", "twenty4_150 gameplay probe: trough balls seated and the suitcase's home switch held closed, coins and Start, a served and plunged ball, every group of switches in turn and both flipper buttons; each step lists the public solenoids that changed and the lamps that turned on."),
}

# (id, locator, text file, picture, how the picture was made)
MANUAL_PAGES: tuple[tuple[str, str, str, str, str], ...] = (
	("excerpt.twenty-four.safe-house-vuk-assembly", "24Manual.pdf page 39, printed drawing B23, 24-SAFE HOUSE VUK ASSEMBLY", "safe-house-vuk-assembly.md", "evidence/excerpts/stern.twenty-four.2009/safe-house-vuk-assembly.webp", "24Manual.pdf page 39, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 114, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.suitcase-bottom-assembly", "24Manual.pdf page 40, printed drawing B24, 24 SUITCASE BOTTOM ASSEMBLY", "suitcase-bottom-assembly.md", "evidence/excerpts/stern.twenty-four.2009/suitcase-bottom-assembly.webp", "24Manual.pdf page 40, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 117, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.suitcase-assembly", "24Manual.pdf page 41, printed drawing B25, SUITCASE ASSEMBLY", "suitcase-assembly.md", "evidence/excerpts/stern.twenty-four.2009/suitcase-assembly.webp", "24Manual.pdf page 41, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 120, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.linkage-assembly", "24Manual.pdf page 42, printed drawing B26, LINKAGE ASSEMBLY", "linkage-assembly.md", "evidence/excerpts/stern.twenty-four.2009/linkage-assembly.webp", "24Manual.pdf page 42, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 123, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.suitcase-stepper-motor-assembly", "24Manual.pdf page 43, printed drawing B27, SUITCASE STEPPER MOTOR ASSEMBLY", "suitcase-stepper-motor-assembly.md", "evidence/excerpts/stern.twenty-four.2009/suitcase-stepper-motor-assembly.webp", "24Manual.pdf page 43, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 126, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.sniper-assembly", "24Manual.pdf page 44, printed drawing B28, SNIPER ASSEMBLY", "sniper-assembly.md", "evidence/excerpts/stern.twenty-four.2009/sniper-assembly.webp", "24Manual.pdf page 44, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 129, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.sniper-bracket-assembly", "24Manual.pdf page 45, printed drawing B29, SNIPER BRACKET ASSEMBLY", "sniper-bracket-assembly.md", "evidence/excerpts/stern.twenty-four.2009/sniper-bracket-assembly.webp", "24Manual.pdf page 45, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 132, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.sniper-door-assembly", "24Manual.pdf page 46, printed drawing B30, SNIPER DOOR ASSEMBLY", "sniper-door-assembly.md", "evidence/excerpts/stern.twenty-four.2009/sniper-door-assembly.webp", "24Manual.pdf page 46, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 135, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
	("excerpt.twenty-four.sniper-door-rivet-assembly", "24Manual.pdf page 47, printed drawing B31, SNIPER DOOR RIVET ASSEMBLY and BUTY ASSEMBLY #23 - SNIPER COVER", "sniper-door-rivet-assembly.md", "evidence/excerpts/stern.twenty-four.2009/sniper-door-rivet-assembly.webp", "24Manual.pdf page 47, crop box 0.03,0.03,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 138, 1229px across 8.53in), rendered at 112 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1161x901 WebP quality 50"),
)
# (id, locator, text file, picture, how the picture was made)
SAM_REFERENCE_PAGES: tuple[tuple[str, str, str, str, str], ...] = (
	("excerpt.twenty-four.sam-reference.switch-matrix-left", "IronMan_Vault_web.pdf page 16, dedicated SAM inputs D-1 through D-24 and DIP positions D-25 through D-30; shared board convention only", "sam-reference-switch-matrix-left.md", "evidence/excerpts/stern.iron-man-vault-edition.2014/switch-matrix-left.webp", "IronMan_Vault_web.pdf page 16, crop box 0.04,0.1,0.52,0.84, born-digital page rendered for legibility (smallest type in region 1.8pt, targeting 11px glyphs), rendered at 147 dpi, capped to 600px wide, grayscale, rotated 90 degrees counter-clockwise, 1198x600 WebP quality 25"),
	("excerpt.twenty-four.sam-reference.switch-matrix-right", "IronMan_Vault_web.pdf page 16, standard SAM switch-matrix rows, columns, wire colors, and CPU/Sound-board connections; shared topology only", "sam-reference-switch-matrix-right.md", "evidence/excerpts/stern.iron-man-vault-edition.2014/switch-matrix-right.webp", "IronMan_Vault_web.pdf page 16, crop box 0.48,0.1,0.97,0.84, born-digital page rendered for legibility (smallest type in region 5.5pt, targeting 11px glyphs), rendered at 143 dpi, grayscale, rotated 90 degrees counter-clockwise, 1168x598 WebP quality 25"),
	("excerpt.twenty-four.sam-reference.coil-table", "IronMan_Vault_web.pdf page 20, SAM I/O Power Driver Q1 through Q32 driver and control-connector table; shared board convention only", "sam-reference-coil-table.md", "evidence/excerpts/stern.iron-man-vault-edition.2014/coil-table.webp", "IronMan_Vault_web.pdf page 20, crop box 0.08,0.05,0.94,0.84, born-digital page rendered for legibility (smallest type in region 5.5pt, targeting 11px glyphs), rendered at 106 dpi, capped to 1000px wide, grayscale, rotated 90 degrees counter-clockwise, 711x1001 WebP quality 50"),
)


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(identifier: str, filename: str, locator: str, method: str = "manual", reviewed: bool = True) -> dict[str, Any]:
	path = EXCERPT_ROOT / filename
	if not path.is_file():
		raise FileNotFoundError(f"missing excerpt {path}")
	return {"id": identifier, "locator": locator, "method": method, "path": path.relative_to(ROOT).as_posix(), "reviewed": reviewed, "sha256": sha256_file(path), "transcribed_by": TRANSCRIBED}


def page_excerpts(pages: tuple[tuple[str, str, str, str, str], ...]) -> list[dict[str, Any]]:
	return [{
		**excerpt(identifier, filename, locator), "transcribed_by": "curator, read from the rendered page",
		"image": image, "image_sha256": sha256_file(ROOT / image), "image_derivation": derivation,
	} for identifier, locator, filename, image, derivation in pages]


def runtime_source(identifier: str, filename: str, locator: str, excerpts: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	path = RUNTIME_ROOT / filename
	if not path.is_file():
		raise FileNotFoundError(f"missing runtime summary {path}")
	raw = json.loads(path.read_text(encoding="utf-8"))["runtime"]["raw_runs"][0]
	source = {
		"id": identifier, "kind": "runtime_scenario", "uri": f"internal:evidence/runtime/sam/{filename}",
		"revision": PINMAME_REVISION, "sha256": raw["sha256"], "locator": locator, "license": "NOASSERTION",
		"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
	}
	if excerpts:
		source["excerpts"] = excerpts
	return source


def sources() -> list[dict[str, Any]]:
	result: list[dict[str, Any]] = [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames twenty4_ driver records and clone graph: root twenty4_150 \"24 (V1.5)\" (2010) and its clones twenty4_130, twenty4_140 and twenty4_144 (2009), all Stern.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"locator": (
				"Licence: src/wpc/sam.c carries no \"// license:BSD-3-Clause\" first line, so the pinned LICENSE leaves it under the old MAME licence. src/wpc/sam.c: INITGAME(twenty4, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_NO_AUX) and the four driver definitions (lines 3071-3083); "
				"the output types of this game, solenoids 19, 20, 26-29, 31 and 32 as #89 bulbs (lines 1569-1573); the fast-flip address 0x0106ec1e of twenty4_150 alone (line 1717); samswitch_r and the coil latches."
			),
		},
		{
			"id": MANUAL, "kind": "manual", "uri": "https://sternpinball.com/wp-content/uploads/2018/11/24Manual.pdf", "sha256": MANUAL_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.", "source_id": "stern", "original_filename": "24Manual.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-03T04:08:34.2127718Z",
			"locator": (
				"Stern's own download, 72 pages: the pink and blue parts pages of the service game manual without its yellow pages, so it has no switch, lamp or coil chart. Cabinet: PDF pages 1-5. Playfield top, bottom and rubbers: 6, 7 and 13. Bulbs and sockets: 14-16. "
				"Assemblies: 18-52, with the Safe House on 36-39, the suitcase on 40-43, the Sniper House on 44-47, the ramps on 48-51 and the back panel on 52. Pages 1-52 are scans; the later ones are general appendices."
			),
			"excerpts": [
				excerpt("excerpt.twenty-four.assembly-parts", "assembly-parts.md", "PDF pages 4-6, 14-16, 18-30, 35, 36, 40-43, 48, 50 and 52: every line that names a switch, coil, motor, lamp or a part this definition uses, and the lamp holes of the back panel's drawing"),
				*page_excerpts(MANUAL_PAGES),
			],
		},
		{
			"id": COIL_CHART, "kind": "manual", "uri": "https://pinside.com/pinball/forum/post/4874347", "sha256": COIL_CHART_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.; photographed by the owner who posted it", "acquired_at": "2026-12-25T00:00:00Z",
			"locator": f"Photograph of page 8 of the complete service game manual, the coils detailed chart table, retained as {CHART_PICTURE} under the review-artifacts root. No complete copy of that manual was found.",
			"excerpts": [excerpt("excerpt.twenty-four.coil-chart", "coil-chart.md", "Service manual page 8, coils detailed chart table #1-#32 and its two notes, transcribed whole")],
		},
		{
			"id": SAM_REFERENCE, "kind": "manual", "uri": "https://wp.sternpinball.com/wp-content/uploads/2022/06/IronMan_Vault_web.pdf", "sha256": SAM_REFERENCE_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.", "source_id": "stern", "original_filename": "IronMan_Vault_web.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-03T03:02:35.240041Z",
			"locator": "Service manual of a later machine with the same S.A.M. CPU/Sound and I/O Power Driver boards. Used only for what the boards share: the connector pins of the switch and lamp matrices, the dedicated inputs and the coil drivers. It shows nothing about 24's own devices.",
			"excerpts": page_excerpts(SAM_REFERENCE_PAGES),
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/24%20%28Stern%202009%29%20v.2.3.1.vbs", "revision": CORPUS_REVISION, "sha256": SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script; vpxtable_scripts contributors",
			"locator": "Script of table version 2.3.1 for twenty4_150: every switch handler, the coil callbacks (lines 613-662), the four-ball trough, the Safe House, Sniper House and suitcase routines, the flash lamps, the lamps and the general illumination. Line 626 binds the suitcase's motion to public 21 alone and names 23, 25 and 30 beside it.",
		},
		{
			"id": EMBEDDED_SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/stern/twenty-four-2009/extracted/script.vbs", "sha256": EMBEDDED_SCRIPT_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script",
			"locator": "The older script, version 2.0.1, inside the retained table, extracted with vpxtool git:v0.33.3. Used to see which table object each callback works on. Its handlers of the suitcase's lock switches are superseded by version 2.3.1.",
		},
		{
			"id": TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/stern/twenty-four-2009/source/24 (Stern 2009).vpx", "sha256": TABLE_SHA256, "license": "NOASSERTION", "attribution": "Table authors credited in the script", "known_working": True,
			"locator": "24 (Stern 2009).vpx from the user's own library (61,915,136 bytes), extracted with vpxtool git:v0.33.3; playfield 979 by 2300 units. Its picture of the playfield is a photograph of a drilled bare board, and its object centres are the seed tools/seeds/stern/twenty-four-2009-spatial.json.",
		},
		{
			"id": ROM, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/twenty4_150.zip", "revision": "V1.5", "sha256": ROM_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
			"locator": "Read-only user-authorized archive with 24_V1-5_E.BIN (30,051,920 bytes, CRC 9d7d87cc, SHA-1 df6b2f60b87226fdda33bdbbe03ea87d690fc563, as pinned in sam.c) and 24readme.txt, Stern's list of the changes of every revision. The image's coil records name the four windings of the suitcase's motor; the archives of V1.3, V1.4 and V1.44 hold the same coil, wire and lamp names and one other switch name.",
		},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5419", "locator": "IPDB 5419 \"24\" (Stern, February 2009): two flippers, three pop bumpers, two slingshots, twelve stand-up targets, four drop targets, a spinning target, a kick-out hole, and the behaviour of the suitcase, the Safe House and the Sniper House.", "license": "NOASSERTION", "attribution": "Internet Pinball Database", "acquired_at": "2026-08-03T04:00:00Z"},
		{"id": STERN, "kind": "human_review", "uri": "https://www.sternpinball.com/game/24-2/", "locator": "Stern's feature list: the three-ball suitcase lock, the opening Sniper House, the exploding Safe House, the single drop targets and the multiballs.", "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.", "acquired_at": "2026-08-03T04:25:47Z"},
		{
			"id": register.REGISTER_SOURCE, "kind": "human_review", "uri": f"internal:{register.REGISTER_SEED}", "sha256": sha256_file(ROOT / register.REGISTER_SEED), "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
			"locator": f"2026-12-25 register of the playfield: the table's picture of the drilled bare board, the manual's drawings of the underside, the top and the rubbers (PDF pages 7, 6 and 13) and the underside of one machine. tools/twenty_four_register.py fits every page and refuses a position that no other page or table object confirms. The pictures and reads are retained under {EVIDENCE_ROOT} with a pinned manifest.",
		},
		{
			"id": register.PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/stern-24", "license": "NOASSERTION", "attribution": "The owners and sellers who posted the photographs on Pinside", "acquired_at": "2026-12-25T00:00:00Z",
			"locator": f"Photographs of eight machines from the Pinside market ads 21563, 73327, 88120, 170428, 179871, 205583 and 225518 and the forum posts 1863513 and 8916200, retained under {EVIDENCE_ROOT}/pictures/; sources.json there gives the address of each.",
			"excerpts": [excerpt("excerpt.twenty-four.photographs", "photographs.md", "The retained photographs, the machine each shows, and what the undersides show", reviewed=False)],
		},
	]
	rom_excerpt = [excerpt("excerpt.twenty-four.rom-service-tests", "rom-service-tests.md", "Every name the ROM's switch, coil and lamp tests print, and the motor's coil records in the image", method="mixed")]
	motor_excerpt = [excerpt("excerpt.twenty-four.suitcase-motor-test", "suitcase-motor-test.md", "The menu path and displays of the Suitcase Motor Test, rows of the latch log, the four movements in it and the patch that wrote it", method="mixed")]
	for identifier, (filename, locator) in RUNTIME_SOURCES.items():
		result.append(runtime_source(identifier, filename, locator, rom_excerpt if identifier == RT_SWITCH else motor_excerpt if identifier == RT_LATCH else None))
	return result


# What Stern's own list of changes (24readme.txt) says each revision brought to the hardware's handling.
REVISION_NOTES = {
	"twenty4_130": "Its readme entry says that the suitcase's stepper now goes to the correct position at power-up and in the test. Its switch test names switch 56 MIDDLE TOP LANE.",
	"twenty4_140": "Its switch test names switch 56 MIDDLE TOP LANE.",
	"twenty4_144": "The first revision with code for the optional shaker motor.",
	"twenty4_150": "PinMAME dates it 2010; that is the date of the software, not of another machine. It is the only revision with a fast-flip address in the pinned sam.c, so only here can the synthetic game-on solenoid 33 be on.",
}


def driver_records() -> list[dict[str, Any]]:
	selected: list[dict[str, Any]] = []
	for driver_id, source in sorted(DRIVERS.items()):
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = "Firmware revision of the one 24 machine of February 2009. The images of all four revisions hold the same names and wire colours for every coil, the same lamp names and, but for switch 56, the same switch names. " + REVISION_NOTES[driver_id]
		selected.append(record)
	return selected


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources_: tuple[str, ...], positions: list[dict[str, Any]] | None = None, assembly: str | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{mechanism_id}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*sources_)}
	if positions is not None:
		result["positions"] = positions
	if assembly:
		result["assembly_part_number"] = assembly
	return result


def position(name: str, label: str, *sensors: str) -> dict[str, Any]:
	return {"id": f"position.{name}", "label": label, "sensors": list(sensors)}


def mechanisms() -> list[dict[str, Any]]:
	o, s, d = dev.output_id, dev.switch_id, dev.dedicated_id
	common = (MANUAL, COIL_CHART, SCRIPT, RT_SWITCH, RT_COIL, RT_PLAY)
	return [
		mechanism("trough", "Four-ball trough", "kicker", [o(1)], [s(n) for n in (18, 19, 20, 21, 22)],
			"Four 1-1/16 in. balls rest in the trough. Three roller microswitches (18, 19, 20) and the lower beam of the up-kicker's dual opto (21) report one ball each, from the left end to the up-kicker. Q1 lifts the ball at 21 past the upper beam (22) into the shooter lane, and the others roll up. Switch 22 stays interrupted only when a second ball lies on the one at the up-kicker. "
			"The retained table pulses the Tournament Start button's address 15 when Q1 fires; that is a shortcut of its script, and no trough switch belongs there.", common, assembly="500-6318-24-ND"),
		mechanism("auto-launch", "Manual shooter with auto launch", "kicker", [o(2)], [s(23)],
			"A ball in the shooter lane holds microswitch 23 closed. The player plunges it by hand with the ball shooter, or Q2 fires the autoplunger's kicker at the same ball.", common, assembly="500-6092-02-ND"),
		mechanism("safe-house", "Exploding Safe House and its eject hole", "toy", [o(3), o(12), o(19)], [s(3)],
			"A house on the left with an eject hole below it. A ball in the hole closes switch 3, and Q3 kicks it out. Q12 pulls the house open through the plunger and link of assembly 511-5099-00, so that its front falls and shows the inside; it closes when Q12 is off. The retained table moves the house the same way. In the gameplay probe the ROM holds Q12 on while a ball sits in the hole and switches it off when the ball leaves, "
			"and also throws the house open for a moment when a stand-up or drop target in front of it is hit. The three lamps of Q19 flash with it.", common + (IPDB,), [position("closed", "House closed"), position("open", "House open")], "500-7113-00"),
		mechanism("house-drop-bank", "House two-bank drop targets", "drop_target_bank", [o(13)], [s(11), s(13)],
			"Two drop targets on a three-target frame in front of the Safe House. A target that is down interrupts its own slotted opto, 11 left and 13 right. Q13 raises both. The gameplay probe wrote both switches down, and the ROM answered with Q12 and did not fire Q13 in the seconds that followed, so when it raises the bank is not on record.", common, [position("up", "Both targets up"), position("down", "Both targets down", s(11), s(13))], "500-7029-03"),
		mechanism("suitcase", "Motorized suitcase and three-ball lock", "motorized", [o(21), o(23), o(25), o(30), o(28)], [s(43), s(44), s(45), s(48)],
			"A plastic suitcase that a stepper motor opens and closes over a guide in which up to three balls wait one behind the other. The balls press the microswitches 43 (bottom, the first ball), 44 and 45 (top). Q28 pulls the lock post back and lets them out; the retained table drops its post while Q28 is on and raises it again afterwards. "
			"The motor has four windings on Q21, Q23, Q25 and Q30. The ROM always has two of them on and steps every 10 ms in the order Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25 and round again. It runs the motor in this one direction for opening and for closing: the motor turns a crank, and the linkage (PDF page 42) turns that into the swing of the suitcase. "
			"A cam on the motor's shaft closes microswitch 48 while the suitcase is closed. A closing movement runs until 48 closes; the opening movement in the retained test took 91 steps, just under a second. "
			"PinMAME smooths the four outputs, so a consumer sees all four on while the motor runs and none while it rests. The retained table therefore moves its suitcase as long as public 21 is on and reverses at each end.",
			(MANUAL, COIL_CHART, ROM, CORE, SCRIPT, IPDB, STERN, RT_SWITCH, RT_SUITCASE, RT_LATCH, RT_PLAY), [position("home", "Suitcase closed", s(48)), position("open", "Suitcase open")], "511-5092-00"),
		mechanism("sniper-house", "Sniper House with target and up-post", "toy", [o(14), o(29), o(20)], [s(62)],
			"Q14 opens the Sniper House's door (coil, plunger, link and crank bar on PDF pages 44 to 46) and shows the sniper; without power it closes. Stand-up target 62 stands behind the door. Q29 raises an up-post in front of the house and a spring returns it. In the gameplay probe the first hit of 62 switched Q14 on, the second switched Q14 off and started Sniper Multiball, and both fired the post. "
			"The two lamps of Q20 flash behind the house and in the back panel. IPDB says that the figure moves as it fires; the parts book gives it no actuator of its own.", common + (IPDB, STERN), [position("closed", "Door closed"), position("open", "Door open")]),
		mechanism("single-drop-targets", "Left and right single drop targets", "drop_target_bank", [o(4), o(5)], [s(60), s(61)],
			"Two separate one-target assemblies. A target that is down interrupts its slotted opto, 60 left and 61 right; Q4 raises the left one and Q5 the right one, each on its own. The coils chart calls them the terrorist drops.", common, [position("up", "Targets up"), position("down", "Targets down", s(60), s(61))], "500-7029-01"),
		mechanism("control-gates", "Left and right control gates", "gate", [o(6), o(7)], [],
			"Two electric gates on the back panel, one over each end of the orbit. A gate at rest stops a ball that comes round the orbit towards it, so that it falls into the top lanes; Q6 opens the left one and Q7 the right one. In the gameplay probe the ROM opens the far gate as a ball enters: Q7 on the left orbit switch 46 and Q6 on the right orbit switch 54. No switch reports a gate.", common),
		mechanism("left-ramp-post", "Left-ramp up-post", "gate", [o(22)], [],
			"Q22 raises a post in front of the left ramp and holds it there; a spring returns it. No switch reports it. The retained table lets its post stop the ball while Q22 is on. In the gameplay probe no hit fired Q22; only the ROM's coil search at its end did.", common, [position("down", "Post down"), position("up", "Post up")], "500-7094-02"),
		mechanism("flippers", "Lower flippers", "other", [o(15), o(16)], [d(9), d(10), d(11), d(12)],
			"Q15 drives the left flipper and Q16 the right one; the ROM fires them while the cabinet buttons on public 84 and 82 are held. Each flipper has a normally closed end-of-stroke contact, whose public bits 83 and 81 PinMAME makes from the buttons.", common + (CORE,)),
		mechanism("pop-bumpers", "Three pop bumpers", "other", [o(9), o(10), o(11), o(26)], [s(30), s(31), s(32)],
			"Q9 with switch 30 on the left, Q10 with 31 on the right and Q11 with 32 at the bottom. The ROM fires each coil when its switch closes and flashes the three lamps of Q26 with every hit. The LED modules of lamps 60 to 62 sit in the caps.", common),
		mechanism("slingshots", "Slingshots", "other", [o(17), o(18), o(31)], [s(26), s(27)],
			"Q17 with switch 26 on the left and Q18 with 27 on the right. Each slingshot has two blade switches, one on each side of the kicker arm, on one address. The two lamps of Q31 sit on the slingshots' plastics.", common, assembly="500-5849-00-ND"),
		mechanism("shaker", "Optional shaker motor", "motorized", [o(8)], [],
			"Q8 runs the optional shaker motor kit 502-5027-00 in the cabinet. Firmware V1.44 added the code for it, and the ROM drives the output whether a kit is fitted or not. A machine without it is complete.", (COIL_CHART, ROM, RT_COIL, RT_PLAY)),
		mechanism("routes", "Ramps, orbits, spinner and lanes", "other", [], [s(n) for n in (10, 14, 24, 25, 28, 29, 46, 54, 55, 56, 57, 58)],
			"The left loop has the spinner 10, the orbits the switches 46 (left) and 54 (right, a wire gate). Wire gate 58 hangs at the right ramp's entrance and wire gate 14 on the left ramp. The top lanes are 55, 56 and 57; the outlanes 24 and 29 and the return lanes 25 and 28 lie beside the slingshots. A ball holds a lane's switch closed for as long as it lies on it.", common),
		mechanism("fixed-targets", "Stand-up targets", "other", [], [s(n) for n in (1, 2, 4, 5, 6, 7, 8, 9, 33, 34, 39, 40, 41)],
			"The House pair 1 and 2, the Cell Phone target 4, the C-H-L-O-E row 5 to 9, the MOLE pair 33 and 34 behind the right ramp's entrance and the three-bank 39 to 41 on the right. They are momentary contacts and nothing resets them.", common),
	]


def build(measured: dict[str, Any] | None = None) -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "24", "manufacturer": "Stern", "year": 2009, "kind": "physical_pinball", "ipdb_id": 5419, "opdb_id": "GrEkZ-ML13O"},
		"coverage": {
			"status": "partial", "missing": ["spatial_placement"],
			"dimensions": {**{name: "validated" for name in ("address_enumeration", "catalog_identity", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "variant_coverage")}, "spatial_placement": "observed"},
		},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(), "inputs": dev.inputs(), "outputs": dev.outputs(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance(CORE, RT_SWITCH)}],
		"mechanisms": mechanisms(), "relationships": [], "sources": sources(),
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"}, "conflicts": [],
	}
	register.apply(definition, measured or register.measure())
	return definition


ABOVE = "Photographs from above of two machines, or of one machine with a second blind reader, solved with every lens their own controls allow."
UNDERSIDES = "Undersides of two machines whose controls enclose the part."
# (what still stands open, which photographs would settle it) by device address, or by emitter number for the G.I. output.
OPEN_POINTS: dict[tuple[str, int], tuple[str, str]] = {
	**{("switch", n): ("The gate hangs above the playfield, and only the retained table places it.", ABOVE) for n in (14, 54, 58)},
	**{("switch", n): ("It lies in the trough, which no drawing or photograph with enclosing controls shows; the place is counted off along the trough's slot.", UNDERSIDES) for n in (18, 19, 20, 21, 22)},
	**{("switch", n): ("It belongs to the suitcase above the playfield, which only the retained table places.", ABOVE) for n in (43, 44, 45, 48)},
	("solenoid", 1): ("The up-kicker's opening lies outside the controls of the drawing that shows it.", UNDERSIDES),
	**{("solenoid", n): ("The gate hangs on the back panel, and only the retained table places it.", ABOVE) for n in (6, 7)},
	**{("solenoid", n): ("It belongs to a house above the playfield, which only the retained table places.", ABOVE) for n in (12, 14, 19)},
	("solenoid", 20): ("The socket is in the back panel, whose drawing alone places it along the panel.", "A photograph of a back panel with controls on both sides, or a bare panel with a ruler."),
	**{("solenoid", n): ("It belongs to the suitcase above the playfield, which only the retained table places.", ABOVE) for n in (21, 23, 25, 28, 30)},
	("solenoid", 26): ("The drawing shows three sockets in the slot between the bumpers and four machines have two.", "Reads of the two sockets on undersides of two machines."),
	**{("solenoid", n): ("The lamp sits under a cover above the playfield, and only the retained table places it.", ABOVE) for n in (27, 31, 32)},
	**{("gi", n): ("The socket lies below a slingshot's plastic, and only the retained table places it.", "Reads of the slingshots' sockets on undersides of two machines, or on a bare board.") for n in (3, 4, 5, 7)},
	**{("gi", n): ("The lamp is in the back panel, whose drawing alone places it along the panel.", "A photograph of a back panel with controls on both sides, or a bare panel with a ruler.") for n in range(29, 36)},
	**{("gi", n): ("Only the drawing of the top shows the reflector lamp.", ABOVE) for n in (36, 37, 38)},
}
CATEGORIES = {group: category for category, group in register.GROUPS.items()}


def unresolved(definition: dict[str, Any]) -> list[dict[str, str]]:
	"""Every placement that is not validated, with its reason and the evidence that would settle it."""
	rows, used = [], set()
	for device in [*definition["inputs"], *definition["outputs"]]:
		for place in device["spatial"].get("placements", []):
			if place["provenance"]["status"] == "validated":
				continue
			lighting = device["binding"]["group"] == "pinmame.output.gi"
			key = ("gi", int(place["id"].rsplit(".", 1)[1])) if lighting else (CATEGORIES[device["binding"]["group"]], device["binding"]["device"])
			reason, needed = OPEN_POINTS[key]
			used.add(key)
			rows.append({"placement": place["id"], "reason": reason, "needed": needed})
	if used != set(OPEN_POINTS):
		raise ValueError(f"settled places are still listed as open: {sorted(set(OPEN_POINTS) - used)}")
	return rows


def audit(definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if device["spatial"].get("placements")]
	placements = [place for device in placed for place in device["spatial"]["placements"]]
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": 979.0, "bottom": 2300.0}, "x": "x/979; 0=left, 1=right", "y": "y/2300; 0=rear/backglass, 1=apron/player"},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256},
		"placed_device_count": len(placed), "placement_count": len(placements),
		"validated_placement_count": sum(place["provenance"]["status"] == "validated" for place in placements),
		"not_applicable_device_count": sum(device["spatial"].get("status") == "not_applicable" for device in devices),
		"unresolved_geometry": unresolved(definition),
		"register": register.report(measured),
		"projections": {
			"bumpers (coils 9-11, switches 30-32, lamps 60-62)": "The bumper's centre.",
			"flippers (coils 15 and 16) and end-of-stroke switches (81 and 83)": "The flipper's shaft; coils and contacts sit on the flipper assembly below the playfield.",
			"autoplunger (coil 2)": "Shooter-lane switch 23, where the ball it strikes rests.",
			"Safe House eject (coil 3)": "The eject hole it clears.",
			"drop-target resets (coils 4, 5 and 13)": "The targets they raise.",
			"suitcase motor (coils 21, 23, 25 and 30) and home switch 48": "The retained table's suitcase, whose hinge the motor turns.",
			"insert lamps (3-8, 10-59 and 63-80)": "The insert the lamp lights from below.",
		},
		"disclosures": [
			"The manual's drawings are pages of one manual and count as one source, so none of them checks another. The table's picture of the bare board is the only photograph of a bare board that was found.",
			"The undersides of three more machines were retained, and only what they show of wiring and construction is used; one underside is in the register.",
			"The trough's openings lie outside the controls of the drawing of the underside, so nothing checks the four ball places along the trough's slot.",
			"The slot between the bumpers holds two sockets of Q26 on four machines, while the drawing of the underside shows three.",
			"The three reflector lamps come from the drawing of the top alone. The parts list has four, and the fourth has no place here.",
			"The back panel stands upright at the rear edge, so y is 0 for its lamps, which stand at one height; only the panel's drawing gives their x.",
		],
		"promotion_decision": (
			"partial: the placements in unresolved_geometry rest on one weak source each. They are parts above the playfield (gates, houses, suitcase, domes and lamps on the plastics), the lamps of the back panel, the trough, two sockets of Q26 and three reflector lamps. "
			"Every other used or optional playfield device has a place that the bare board, a drawing, a photograph or the table's own object confirms, or a disclosed projection onto such a place."
		),
	}


MANUAL_RELATIVE = "by-machine/stern.24.2009/official-stern/24Manual.pdf"
TABLE_RELATIVE = "stern/twenty-four-2009/source/24 (Stern 2009).vpx"


def verify_external() -> list[str]:
	"""Check every retained input whose root is configured; a configured root without its files fails."""
	manuals, reviews, tables = (os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT"))
	pins = []
	if manuals:
		pins.append((Path(manuals) / MANUAL_RELATIVE, MANUAL_SHA256))
	if tables:
		pins.append((Path(tables) / TABLE_RELATIVE, TABLE_SHA256))
	if reviews:
		pins += [(Path(reviews) / CHART_PICTURE, COIL_CHART_SHA256), (Path(reviews) / "stern/twenty-four-2009/extracted/script.vbs", EMBEDDED_SCRIPT_SHA256)]
	for path, pin in pins:
		if not path.is_file() or sha256_file(path) != pin:
			raise SystemExit(f"the retained {path} is missing or differs from its pin")
	register.verify_external(ROOT)
	return [path.name for path, _ in pins]


def knowledge_text(measured: dict[str, Any]) -> str:
	"""The note, with the drawings' figures filled in from the register."""
	text = KNOWLEDGE_SEED.read_text(encoding="utf-8")
	pages = measured["figures"]["pages"]
	rows = [f"| {register.PAGES[key]} | {page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f} |" for key, page in pages.items() if "residual_max" in page]
	return text.replace("{PAGE_TABLE}", "\n".join(["| Page | Controls | Worst residual | Worst leave-one-out |", "| --- | ---: | ---: | ---: |", *rows]))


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
		KNOWLEDGE_PATH: knowledge_text(measured).encode("utf-8"),
		AUDIT_PATH: canonical_bytes(audit(definition, measured)),
	}
	if args.write:
		for path, wanted in artifacts.items():
			write_bytes(path, wanted)
		print("wrote " + ", ".join(path.relative_to(ROOT).as_posix() for path in artifacts))
		return
	problems = [path.relative_to(ROOT).as_posix() for path, wanted in artifacts.items() if not path.is_file() or path.read_bytes() != wanted]
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print("24's artifacts are current")


if __name__ == "__main__":
	main()
