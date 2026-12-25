"""Build the reviewed Stern NBA (2009) machine definition.

Deterministic and side-effect free until ``--write`` is passed. The device tables live in
``nba_devices.py`` and the spatial placements in ``nba_spatial.py``; the recreation note is the seed
``tools/seeds/stern/nba-2009-knowledge.md``. Excerpts under ``evidence/excerpts/stern.nba.2009/``
and the compact runtime summaries under ``evidence/runtime/sam/nba-*.json`` are committed inputs:
this script digests them into the source records and refuses to run when one is missing or changed.

Usage::

	python tools/curate_nba.py --check    # fail if the committed artifacts drift
	python tools/curate_nba.py --write    # regenerate the definition, knowledge note and spatial report
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import nba_devices as dev  # noqa: E402
import nba_register as register  # noqa: E402
import nba_spatial as spatial  # noqa: E402
from nba_devices import CATALOG, CORE, IPDB, MANUAL, OWNER_MANUAL, PHOTOS, REGISTER, ROM, RT_BOOT, RT_COIL, RT_DIVERTER, RT_FASTFLIP, RT_LAMP, RT_MECHANISM, RT_PLAY, RT_POPS, RT_SWITCH, SCRIPT, TABLE, provenance  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.nba.2009"
DEFINITION_PATH = ROOT / "machines/partial/stern/nba-2009.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/nba-2009.md"
KNOWLEDGE_SEED = ROOT / "tools/seeds/stern/nba-2009-knowledge.md"
AUDIT_PATH = ROOT / "reports/spatial/stern/nba-2009.json"
EXCERPT_ROOT = ROOT / "evidence/excerpts/stern.nba.2009"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"

MANUAL_SHA256 = "f74e8c1c8ad5c724d51b8f472b9163ee2f5de685558f99686863e35e4d268243"
TABLE_SHA256 = "ae322910ad7f74f984e0216c5bf05cd0984ab727bff455f13992d5afb708eb58"
SCRIPT_SHA256 = "c903c5acfe44d5db0d0477845abc7d223955435713c5f65e23dff005dc9db9ce"
IPDB_SHA256 = "c568a8cdbfa26d9009f5c600b4cd2594fab5146b2b969bcce27a2722e4a7f95f"
FASTFLIP_RUN_SHA256 = "23659cef818fbfb042917f94f4a188fbac7c5d1238902cd9548bf69b53d6ec51"

# acquired_at of each retained artifact: the table copy's creation time in the working root, the
# script's extraction time, the IPDB capture's retention time, and each harness run.json's write time.
TABLE_ACQUIRED_AT = "2026-10-30T18:44:21Z"
SCRIPT_ACQUIRED_AT = "2026-10-30T18:44:31Z"
IPDB_ACQUIRED_AT = "2026-10-30T19:36:18Z"
PHOTOS_ACQUIRED_AT = "2026-12-25T03:38:05Z"
FASTFLIP_RUN_AT = "2026-10-30T19:12:07Z"
RUN_AT = {
	"nba-nba_802-boot-start.json": "2026-10-30T18:57:54Z", "nba-nba_801-boot-start.json": "2026-10-30T18:57:54Z",
	"nba-nba_802-gameplay-probe.json": "2026-10-30T19:00:57Z", "nba-nba_801-gameplay-probe.json": "2026-10-30T19:00:57Z",
	"nba-nba_802-bumper-sling-probe.json": "2026-10-30T19:15:59Z",
	"nba-nba_802-mechanism-probe.json": "2026-12-25T22:12:46Z", "nba-nba_802-diverter-probe.json": "2026-12-25T22:18:55Z",
	"nba-nba_802-switch-test-sweep.json": "2026-10-30T18:47:45Z", "nba-nba_802-coil-test-sweep.json": "2026-10-30T18:47:15Z", "nba-nba_802-lamp-test-sweep.json": "2026-10-30T18:46:56Z",
	"nba-nba_801-switch-test-sweep.json": "2026-10-30T19:01:24Z", "nba-nba_801-coil-test-sweep.json": "2026-10-30T19:00:54Z", "nba-nba_801-lamp-test-sweep.json": "2026-10-30T19:00:35Z",
	"nba-nba_700-switch-test-sweep.json": "2026-10-30T19:04:54Z", "nba-nba_700-coil-test-sweep.json": "2026-10-30T19:04:23Z", "nba-nba_700-lamp-test-sweep.json": "2026-10-30T19:04:04Z",
	"nba-nba_600-switch-test-sweep.json": "2026-10-30T19:08:23Z", "nba-nba_600-coil-test-sweep.json": "2026-10-30T19:07:53Z", "nba-nba_600-lamp-test-sweep.json": "2026-10-30T19:07:34Z",
	"nba-nba_500-switch-test-sweep.json": "2026-10-30T19:11:53Z", "nba-nba_500-coil-test-sweep.json": "2026-10-30T19:11:23Z", "nba-nba_500-lamp-test-sweep.json": "2026-10-30T19:11:04Z",
}

CATALOG_JSON = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG_JSON["drivers"] if driver["id"].startswith("nba_")}
OLDER_DRIVERS = ("nba_801", "nba_700", "nba_600", "nba_500")
VERSIONS = {"nba_802": "V8.02", "nba_801": "V8.01", "nba_700": "V7.0", "nba_600": "V6.0", "nba_500": "V5.0"}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(identifier: str, filename: str, locator: str, method: str = "manual", reviewed: bool = False, transcribed_by: str = "curator, 2026-10-30") -> dict[str, Any]:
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
		"id": identifier, "kind": "runtime_scenario", "uri": f"internal:evidence/runtime/sam/{filename}", "acquired_at": RUN_AT[filename],
		"revision": PINMAME_REVISION, "sha256": raw["sha256"], "locator": locator, "license": "NOASSERTION",
		"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
	}
	if excerpts:
		source["excerpts"] = excerpts
	return source


def sources() -> list[dict[str, Any]]:
	boot = runtime_summary("nba-nba_802-boot-start.json")
	rom_sha = boot["runtime"]["rom_archive_sha256"]
	result: list[dict[str, Any]] = [
		{"attribution": "PinMAME contributors", "id": CATALOG, "kind": "pinmame_catalog", "license": "BSD-3-Clause", "locator": "PinmameGetGames nba_ driver records and clone graph (root nba_802; clones nba_500, nba_600, nba_700, nba_801).", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{"attribution": "PinMAME contributors", "id": CORE, "kind": "pinmame_core", "license": "BSD-3-Clause", "locator": "src/wpc/sam.c: INITGAME(nba, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_NO_AUX) and the five SAM1_ROM32MB nba_ ROM declarations (lines 3088-3094); the nba_ output typing that makes solenoids 13-14, 19, 23 and 25-32 #89 bulbs (lines 1492-1497); samlocals.fastflipaddr 0x010609be for nba_802 only (lines 1707-1708) and the VBLANK handler that publishes it as solenoid 33 (lines 2258-2268); samswitch_r (line 426) and the public switch, lamp, GI and DIP conversions shared by every S.A.M. game.", "revision": PINMAME_REVISION, "uri": "https://github.com/vpinball/pinmame"},
		{
			"acquired_at": "2026-10-30T18:41:53Z", "attribution": "Stern Pinball, Inc.", "id": MANUAL, "kind": "manual", "license": "NOASSERTION", "original_filename": "NBA-Manual.pdf", "rights": "NOASSERTION",
			"sha256": MANUAL_SHA256, "source_id": "stern", "uri": "https://wp.sternpinball.com/wp-content/uploads/2018/11/NBA-Manual.pdf",
			"locator": "Stern Pinball's NBA partial manual as published on its manuals page https://www.sternpinball.com/manuals/ and linked from IPDB 5442 as a \"Partial Manual ('Pink' and 'Blue' pages only)\": 33 scanned pages without a text layer (9,950,207 bytes). It holds only the parts book: the Blue Pages (Major Assemblies & Ramps, printed b1-b17 = PDF pages 1-17) and the Pink Pages (Parts Identification, printed p1-p16 = PDF pages 18-33). It has no switch, lamp or coil table, no location drawings and no wiring or schematic pages. Every cell was read from 300 dpi renders.",
			"excerpts": [
				excerpt("excerpt.nba.manual-blue-pages", "manual-blue-pages.md", "PDF pages 1-17 (printed b1-b17): optional kits, ball shooter and autoplunger, 4-ball trough, flippers, slingshots, spinning disk, steel ramp, 40-degree kicker, 3-bank drop target, plastic ramp, bumpers, Magna-hoop, lift-ramp up post, 30-degree eject and back panel"),
				excerpt("excerpt.nba.manual-pink-pages", "manual-pink-pages.md", "PDF pages 18-33 (printed p1-p16): backbox, cabinet parts and switches, coin door, playfield parts, rubbers, sockets and bulbs"),
			],
		},
		{
			"acquired_at": PHOTOS_ACQUIRED_AT, "attribution": "Stern Pinball, Inc.; photographed by an owner who posted it on Pinside", "id": OWNER_MANUAL, "kind": "manual", "license": "NOASSERTION",
			"locator": "Page 8 of the manual that came with an NBA, photographed by its owner: the COILS DETAILED CHART TABLE and the coil location drawing beside it. No other page of that manual was found; Stern publishes only the parts book. Retained as review-artifacts/stern/nba-2009/placement-20261226/10.jpg; sources.json there gives the page and the address.",
			"sha256": register.load_json(ROOT / register.REGISTER_SEED)["pages"]["drawing"]["image"]["sha256"], "uri": "https://pinside.com/pinball/forum/topic/stern-nba-2009-owners-discussion",
			"excerpts": [excerpt("excerpt.nba.coil-chart", "coil-chart.md", "Printed page 8: coil chart #1-#32 and the numbers on the coil location drawing", reviewed=True, transcribed_by="curator, 2026-12-26")],
		},
		{
			"acquired_at": PHOTOS_ACQUIRED_AT, "attribution": "The sellers and members who posted the pictures on Pinside", "id": PHOTOS, "kind": "human_review", "license": "NOASSERTION",
			"locator": "Photographs of five offered machines from the Pinside market, two of them from below. Retained under review-artifacts/stern/nba-2009/placement-20261226/; sources.json there gives the page and address of every picture and manifest.json its SHA-256.",
			"uri": "https://pinside.com/pinball/machine/nba",
		},
		{
			"attribution": "PinMAME game definitions contributors", "acquired_at": PHOTOS_ACQUIRED_AT, "id": REGISTER, "kind": "human_review", "license": "NOASSERTION",
			"locator": f"2026-12-26 register of the playfield: the retained table's bare playfield picture, the coil location drawing, three undersides' and three playfields' photographs in one frame. {register.CAMERA_SEED} (SHA-256 {sha256_file(ROOT / register.CAMERA_SEED)}) adds the photographs that place the parts above the playfield. tools/nba_register.py fits every page and refuses a position that no page of other art, table object or photograph confirms.",
			"sha256": sha256_file(ROOT / register.REGISTER_SEED), "uri": f"internal:{register.REGISTER_SEED}",
		},
		{"acquired_at": IPDB_ACQUIRED_AT, "attribution": "Internet Pinball Database", "id": IPDB, "kind": "human_review", "license": "NOASSERTION", "locator": "IPDB 5442 \"NBA\" (Stern Pinball, 2009, 4 players, Stern S.A.M. Board System): flippers (2), pop bumpers (3), slingshots (2), standup targets (9), 3-bank drop targets (1), captive ball (1), spinning disc (1), 2- and 3-ball multiball, a trajectory up-kicker that sends the ball airborne towards the hoop and a ramp-on-a-ramp that elevates to send a fast ball airborne towards the hoop; a large basketball hemisphere that glows. Designer John Borg's note: he added the free throw kicker that shoots the ball through the air at the backboard, the lift flap assembly in the plastic ramp, the spinning disc and the wire ramp / divert mechanism. Fetched as the Wayback Machine's 2024 id_ capture of https://www.ipdb.org/machine.cgi?id=5442; page SHA-256 " + IPDB_SHA256 + ", retained under the working root's review-artifacts/nba-2009/ipdb/.", "sha256": IPDB_SHA256, "uri": "https://www.ipdb.org/machine.cgi?id=5442"},
		{
			"acquired_at": TABLE_ACQUIRED_AT, "attribution": "Bambi Plattfuss (VPX recreation, with help of Team PP, JPJ, Chucky, DJrobx, Arngrim and Vogldiance)", "id": TABLE, "kind": "vpx_table", "license": "NOASSERTION",
			"locator": "NBA (Stern 2009).vpx, table version 1.2 released 08.08.2020, from the user's VPX archive (55,160,832 bytes; extracted with vpxtool git:v0.33.3 into a 570-file extraction sealed by the working root's vpx-sources/stern/nba-2009/manifest.json). Script cGameName nba_802. Playfield bounds left 0, top 0, right 952, bottom 2115. The project has not verified it as known-working; it names its two lower pop-bumper objects the other way round from the ROM and the manual's coil drawing (object sw31 is the right bumper, sw32 the left) and models the trough in its script.",
			"sha256": TABLE_SHA256, "uri": "external:vpx-sources/stern/nba-2009/source/NBA (Stern 2009).vpx",
		},
		{
			"acquired_at": SCRIPT_ACQUIRED_AT, "attribution": "Bambi Plattfuss and the contributors credited in the script", "id": SCRIPT, "kind": "vpx_script", "license": "NOASSERTION",
			"locator": "Embedded Script stream of the exact retained table, extracted with vpxtool extractvbs (1,213 lines, cGameName \"nba_802\", LoadVPM \"03000000\", \"SAM.VBS\", 3.50; it differs from the extraction's script.vbs only in how four comment lines' non-ASCII characters are decoded). Used for controller-facing behaviour only: which public switches it pulses (vpmTimer.PulseSw) or holds (Controller.Switch), its cvpmTrough, cvpmSaucer, cvpmDropTarget and cvpmImpulseP objects, the SolCallback and SolModCallback lists (Q8-Q11, Q17, Q18 and Q22 commented out or empty), InitVpmFFlipsSAM, and the FadeLamp bindings 3-64.",
			"sha256": SCRIPT_SHA256, "uri": "external:vpx-sources/stern/nba-2009/source/NBA (Stern 2009).vbs",
		},
		{
			"attribution": "Stern Pinball game code; ROM bytes remain external", "id": ROM, "kind": "rom_static_analysis", "revision": "V8.02 U.S.A. English",
			"locator": "Read-only user-authorized archive nba_802.zip (member nba_802.bin, CRC ba681dac). The archives nba_801.zip (nba_v8-01_a.bin, CRC 0f8b146e), nba_700.zip (nba_v7-0_a.bin, CRC 15ece43b), nba_600.zip (nba_v6-0a.bin, CRC af2fbcf4) and nba_500.zip (nba_v5-0_a.bin, CRC 01b0c27a) hold the CRCs pinned sam.c declares. The ROM's own service tests are the definition's naming source; they are read from the harness frames, not from static analysis.",
			"sha256": rom_sha, "uri": "external:vpinmame-roms/nba_802.zip",
		},
	]
	result.append(runtime_source(RT_SWITCH, "nba-nba_802-switch-test-sweep.json", "Fresh-NVRAM nba_802 switch test: every matrix switch 1-64, dedicated 65-72 and 81-88 and -7 to -4 held for 1.2 s; the ROM prints the name, LAST SW line and wire colours of the switch it reads closed.", [excerpt("excerpt.nba.rom-service-tests", "rom-service-tests.md", "ROM switch, dedicated-switch, coil and lamp test names and wire colours transcribed from the retained DMD frames of all five firmware revisions")]))
	result.append(runtime_source(RT_COIL, "nba-nba_802-coil-test-sweep.json", "Fresh-NVRAM nba_802 Single Coil Test: 40 selector positions (#1-#32, then wrapping) each fired once and paired with the public solenoid addresses that changed."))
	result.append(runtime_source(RT_LAMP, "nba-nba_802-lamp-test-sweep.json", "Fresh-NVRAM nba_802 Single Lamp Test: 82 selector positions (lamps 1-80, then wrapping); every position lights its own public lamp."))
	result.append(runtime_source(RT_BOOT, "nba-nba_802-boot-start.json", "nba_802 boot, four coins and Start with trough switches 18-21 closed: observes the 128x32 DMD, GI 0, the attract-mode lamps, the trough up-kicker Q1 and the optional coil Q24 pulsing once per coin."))
	result.append(runtime_source(RT_PLAY, "nba-nba_802-gameplay-probe.json", "nba_802 gameplay probe: coins and Start, a served and plunged ball, the left orbit, both flipper buttons, a ball in each eject hole (35 and 9), the three MVP drop targets going down and back up, and the basket opto; each step lists the public solenoids that changed and the lamps that turned on."))
	result.append(runtime_source(RT_POPS, "nba-nba_802-bumper-sling-probe.json", "nba_802 probe that hits each pop bumper switch (30, 31, 32) and slingshot switch (26, 27) twice, in two passes of opposite order: each bumper switch fires its own coil and lamp (30: Q9, lamp 60; 31: Q10, lamp 61; 32: Q11, lamp 62) and each slingshot switch its own coil (26: Q17; 27: Q18)."))
	result.append(runtime_source(RT_MECHANISM, "nba-nba_802-mechanism-probe.json", "nba_802 probe of the basket, the ramps, the orbits and the disk, with the switches in the order a ball reaches them: when each mechanism coil fires after a switch, and for how long."))
	result.append(runtime_source(RT_DIVERTER, "nba-nba_802-diverter-probe.json", "nba_802 probe with 36 right-ramp shots before and after the drop targets, the star targets, baskets and ejects, and in multiball: when each mechanism coil fires after a switch, and for how long. The ramp diverter Q5 never fires."))
	result.append({
		"id": RT_FASTFLIP, "kind": "runtime_scenario", "uri": "external:pinmame-review-artifacts/nba-2009/diagnostics/fastflip-getter-nba_802", "acquired_at": FASTFLIP_RUN_AT, "revision": PINMAME_REVISION, "sha256": FASTFLIP_RUN_SHA256,
		"locator": "nba_802 gameplay probe re-run under a diagnostic wrapper that reads game RAM at sam.c's fast-flip address 0x010609be and PinmameGetSolenoid(33) after every output poll, with a Family Guy boot run on the same emulator build for comparison; the logs are transcribed in the excerpt.",
		"license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
		"excerpts": [excerpt("excerpt.nba.fast-flip-diagnostic", "fast-flip-diagnostic.md", "Diagnostic log fastflip-word.json of the retained run, the run's envelope and the Family Guy comparison run", method="manual")],
	})
	result.append(runtime_source("runtime.nba.nba-801.boot-start", "nba-nba_801-boot-start.json", "nba_801 boot with the same switches, coins and Start as the nba_802 run."))
	result.append(runtime_source("runtime.nba.nba-801.gameplay-probe", "nba-nba_801-gameplay-probe.json", "nba_801 gameplay probe with the same scenario as the nba_802 run."))
	for driver in OLDER_DRIVERS:
		for kind in ("switch", "coil", "lamp"):
			result.append(runtime_source(f"runtime.nba.{driver.replace('_', '-')}.{kind}-test-sweep", f"nba-{driver}-{kind}-test-sweep.json", f"Fresh-NVRAM {driver} ({VERSIONS[driver]}) {kind} test sweep with the same scenario as the nba_802 run, retained to compare the ROM's names and public addresses across firmware."))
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
	text = f"Firmware revision {VERSIONS[driver_id]} (U.S.A., English) of the same 2009 NBA machine; PinMAME initializes every nba_ driver with the same game data (S.A.M. generation, 128x32 DMD, SAM_2COL lamp matrix, no auxiliary board). The retained switch, coil and lamp test sweeps of all five revisions show the same test frames, pixel for pixel, and fire the same public solenoids."
	stem = f"runtime.nba.{driver_id.replace('_', '-')}"
	text += f" This revision's sweeps are sources {stem}.switch-test-sweep, {stem}.coil-test-sweep and {stem}.lamp-test-sweep."
	if driver_id == "nba_801":
		text += f" Its boot and gameplay probes ({stem}.boot-start, {stem}.gameplay-probe) repeat the nba_802 scenarios and change the same public solenoids at every step, except that in two of the drop-target reset steps the last MVP reset pulse or basketball flash falls on the other side of the step boundary."
	if driver_id == "nba_802":
		return text + " Only nba_802 has a fast-flip RAM address in pinned sam.c, so only it publishes the synthetic game-on solenoid 33."
	return text + " Pinned sam.c gives it no fast-flip RAM address, so public solenoid 33 stays 0 on it."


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
		mechanism("mechanism.trough", "Four-ball trough, shooter lane and autoplunger", "kicker", [o(1), o(2)], [s(n) for n in (18, 19, 20, 21, 22, 23)],
			"Four balls rest in the trough assembly 500-6318-24-ND on micro switches 18, 19 and 20 and on the beam of the dual opto boards at position 21, the right-hand end where the up-kicker sits (the ROM names 18 TROUGH #4 (L) and 21 TROUGH #1 (R)). Q1 (26-1200) lifts the right-most ball past the jam beam 22 into the shooter lane, where it rests on switch 23 (shooter lane switch 180-5157-00). The player plunges it with the ball shooter assembly, or the autoplunger Q2 (24-940) fires it. In the retained gameplay probes the ROM pulsed Q1 at Start and did not fire Q2 for the first ball while switch 23 was closed. Keep per-position occupancy rather than a count.", script + (RT_PLAY,), assembly="500-6318-24-ND"),
		mechanism("mechanism.left-eject", "Left eject (switch 35, Q4): the shot through the air at the hoop", "kicker", [o(4)], [s(35)],
			"A ball in the hole closes switch 35. The ROM fires Q4 for about 0.12 s about 1.3 s later (7.3 s in one of the nine retained shots), and the kicker throws the ball through the air at the hoop. About 0.1 s after the ball has left, the ROM switches the basket magnet Q3 on for about 0.6 s. This is IPDB's trajectory up-kicker: the parts book's 40-degree long-throw kicker 500-7157-01, because its other eject, the 30-degree one, carries the 24-940 coil that the coil chart gives to the right eject. The chart prints a 26-1200 coil for Q4, the parts book a 27-1400 one.", script + (OWNER_MANUAL, RT_MECHANISM, RT_DIVERTER, RT_PLAY, IPDB), assembly="500-7157-01"),
		mechanism("mechanism.right-eject", "Right eject (switch 9, Q20)", "kicker", [o(20)], [s(9)],
			"The 30-degree eject 500-6511-01-ND: the only one in the parts book with the 24-940 coil that the coil chart prints for Q20. A ball in the hole closes the micro switch 9; the ROM shows its award first and then fires Q20 for about 0.2 s, 0.8 to 5.7 s after the ball arrived in the retained probe. The ball rolls out onto the playfield, as the retained table shows.", script + (OWNER_MANUAL, RT_DIVERTER, RT_PLAY), assembly="500-6511-01-ND"),
		mechanism("mechanism.mvp-drop-targets", "M-V-P 3-bank drop target", "drop_target_bank", [o(7)], [s(13), s(12), s(11)],
			"Three drop targets M, V, P, from the rear: (M)VP switch 13, M(V)P 12 and MV(P) 11, each on its own interrupter of the slotted opto PCB 520-5252-03. A target's switch reads closed while it is down; Q7 (24-940) raises the whole bank. Lamps 57-59 spell the same letters. The ROM fires Q7 for about 0.13 s about 0.05 s after the third target went down, runs the shaker Q8, and repeats the pulse about every 0.25 s for as long as the switches still read down.", script + (OWNER_MANUAL, RT_DIVERTER, RT_PLAY), [{"id": "position.up", "label": "Bank up", "sensors": []}, {"id": "position.down", "label": "Target down", "sensors": [s(13), s(12), s(11)]}], assembly="500-7029-03-00"),
		mechanism("mechanism.magna-hoop", "Magna-hoop basket magnet", "other", [o(3)], [s(34)],
			"The Magna-hoop assembly 500-7162-00 carries a magnet and connector assembly 511-5221-00 behind its backboard plastic (IPDB photo: 'Electromagnet Behind Hoop Backboard') above a hoop; opto 34 sees a ball drop through it. The ROM switches Q3 on for each of the three shots that throw a ball at the backboard: about 0.1 s after the left ramp opto 33, 0.1 s after the left eject has thrown the ball, and 0.1 s after the right ramp's entrance 8, together with the lift ramp Q12. It stays on for 0.6 to 0.8 s by its own timer, whether or not opto 34 closes, so the ball is caught at the backboard and drops through the hoop when the magnet lets go.", script + (OWNER_MANUAL, RT_MECHANISM, RT_DIVERTER, RT_PLAY, IPDB), assembly="500-7162-00"),
		mechanism("mechanism.ramp-diverter", "Ramp diverter (Q5)", "diverter", [o(5)], [s(37), s(25), s(28)],
			"The lever of the diverter assembly 515-6596-00-A9 at the end of the plastic ramp 500-7158-00, on the left side of the playfield behind the exit switch 37. The coil location drawing draws the lever with number 5 beside it, and the wire ramp that crosses from there to the right return lane. In the retained table a ball drops into the left return lane (switch 25) while Q5 is off and crosses to the right return lane (switch 28) while it is on; no second source says which way the lever rests. The ROM did not fire Q5 on any of the 40 right-ramp shots of the retained probes. It fired it once, for 1.56 s, in the ball search of the gameplay probe. Which game mode uses it is not known.", script + (OWNER_MANUAL, RT_MECHANISM, RT_DIVERTER, RT_PLAY, IPDB), status="observed", assembly="515-6596-00-A9"),
		mechanism("mechanism.basket-diverter", "Basket diverter (Q12): the lift flap of the right ramp", "diverter", [o(12)], [s(8)],
			"The up post under the lift flap of the plastic ramp, which the parts book lists as 'UP POST ASSEMBLY - LIFT RAMP - NBA' 500-7161-00; the coil location drawing draws the post with number 12 beside it, in front of the hoop. The ROM fires Q12 for about 0.75 s about 0.04 s after every ball that passes the ramp entrance 8, and the basket magnet 0.07 s later. The raised flap throws a fast ball at the hoop; a slow one stays on the ramp and leaves it past the exit switch 37 (IPDB: a ramp-on-a-ramp that elevates to send a fast ball airborne towards the hoop). The chart prints a 23-800 coil, the parts book a 26-1200 one.", script + (OWNER_MANUAL, RT_MECHANISM, RT_DIVERTER, IPDB), assembly="500-7161-00"),
		mechanism("mechanism.orbit-post", "Orbit up/down post (Q21)", "gate", [o(21)], [s(14), s(36)],
			"A post at the rear of the orbit, which the coil location drawing draws at the rear edge of the playfield with number 21 beside it. It stands up while Q21 is energized. The ROM raises it for about 6.2 s when the ball leaves the shooter lane, so a plunged ball stops at it and drops into the pop bumpers, for about 3.2 s together with every autoplunger shot Q2 in multiball, and for about 3.3 s on the retained probe's first left-orbit shot (switch 14), not on its later orbit shots in either direction.", script + (OWNER_MANUAL, RT_MECHANISM, RT_DIVERTER, RT_PLAY, RT_POPS)),
		mechanism("mechanism.spinning-disk", "Spinning disk", "motorized", [o(6), o(22)], [],
			"A motorized disk in the centre of the playfield: spinning disk assembly 500-7144-01 with motor 511-5190-00 and disk/hub weldment 515-7714-00 under an adhesive art pad. The coil chart lists the motor on Q6 and its relay (190-5004-00, relay and cable assembly 511-5211-00) on Q22, and the ROM switches the two on and off within 0.02 s of each other in every retained run, so they make one on/off drive without a second direction. In the retained probe the disk starts with the first pop-bumper hit and runs for about 8.2 s. The retained table turns it clockwise as the player sees it; no second source gives the direction or the speed.", common + (OWNER_MANUAL, RT_POPS, RT_MECHANISM, SCRIPT), status="observed", assembly="500-7144-01"),
		mechanism("mechanism.captive-ball", "Captive ball", "other", [], [s(10)],
			"IPDB lists one captive ball; switch 10 (CAPTIVE BALL) reports a hit and flash Q30 and lamp 22 (captive ball arrow) belong to it. It stands in its own lane on the upper left, beside the steel ramp, and a ball that hits it drives it against the stand-up target of switch 10.", script + (IPDB, PHOTOS)),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "other", [o(9), o(10), o(11)], [s(30), s(31), s(32)],
			"Three pop bumpers with 26-1200 coils Q9-Q11, stack switches 180-5015-04 and white wedge-base LED modules. The retained probe pairs switch 30 with Q9 and lamp 60 (TOP), 31 with Q10 and lamp 61 and 32 with Q11 and lamp 62; every hit also runs the shaker Q8 and flashes Q31. The ROM names 31/Q10/61 LEFT and 32/Q11/62 RIGHT, and the coil location drawing of the machine's own manual draws 10 on the left bumper and 11 on the right one. The parts book's bumper page prints the two the other way round, which is a misprint.", common + (OWNER_MANUAL, RT_POPS, SCRIPT)),
		mechanism("mechanism.slingshots", "Slingshots", "other", [o(17), o(18)], [s(26), s(27)],
			"Left slingshot Q17 with switch 26 and right slingshot Q18 with switch 27 (23-800 coils, assembly 500-5849-00-ND with two stack switches 180-5054-00 each). The retained probe shows each switch firing its own coil and the slingshot flash Q32.", common + (RT_POPS, SCRIPT), assembly="500-5849-00-ND"),
		mechanism("mechanism.flippers", "Lower flippers", "other", [o(15), o(16)], [d(9), d(10), d(11), d(12)],
			"Q15 drives the left flipper assembly and Q16 the right one. The coil chart of the machine's own manual prints a 23-1500 coil for both; Stern's later partial parts book lists the left assembly 500-6543-15-ND with a 23-1500 coil and the right one 500-6543-05-ND with a 23-900 coil. Each has a power (EOS) switch 180-5149-00 on dedicated D-10 / D-12. The cabinet buttons are single-stack switches on D-9 / D-11; no upper flipper is fitted. In the retained gameplay probe each held button made the ROM energize its own flipper coil.", common + (OWNER_MANUAL, RT_PLAY)),
		mechanism("mechanism.lanes-and-targets", "Lanes, orbits, ramps and stand-up targets", "other", [], [s(n) for n in (1, 2, 3, 4, 5, 6, 7, 8, 14, 24, 25, 28, 29, 33, 36, 37, 47)],
			"The remaining playfield switches at their enumerated addresses: the left 4-bank (1-4, rear to front) and right 3-bank (5-7) stand-up targets, the pop-bumper target 47, the left and right orbits (14, 36), the right ramp entrance and exit (8, 37), the left ramp entrance (33), and the outlanes and return lanes (24, 25, 28, 29). A ball passes 8 on its way up the plastic ramp and 37 at its end, and 33 at the top of the steel left ramp. Use the pulse flag recorded on each switch.", script + (PHOTOS,)),
		mechanism("mechanism.optional-devices", "Optional shaker motor and optional coil", "other", [o(8), o(24)], [],
			"The ROM and the coil chart name Q8 SHAKER MOTOR (OPTIONAL); the ROM drives it on every pop-bumper hit and the MVP bank reset in the retained probes; the parts book lists no shaker. Q24 OPTIONAL COIL is skipped by the coil test but pulsed for about 130 ms once per coin in the retained runs, as a coin meter needs, which is the example the coil chart prints; the parts book lists an optional +12 V meter that was not included with this machine.", common + (OWNER_MANUAL, RT_BOOT, RT_PLAY, RT_POPS)),
	]


def measured() -> dict[str, Any]:
	return register.measure(spatial.objects(spatial.load_seed()))


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "NBA", "manufacturer": "Stern", "year": 2009, "kind": "physical_pinball", "ipdb_id": 5442, "opdb_id": "G5K19-MBRlz"},
		"coverage": {
			"status": "partial",
			"missing": ["mechanism_behavior", "spatial_placement"],
			"dimensions": {"address_enumeration": "validated", "catalog_identity": "validated", "mechanisms": "observed", "physical_wiring": "observed", "recreation_knowledge": "observed", "semantic_naming": "validated", "spatial_placement": "observed", "variant_coverage": "validated"},
		},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(), "inputs": dev.inputs(), "outputs": dev.outputs(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance(CORE, RT_BOOT), "spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance(CORE, MANUAL)}}],
		"mechanisms": mechanisms(), "relationships": [], "sources": sources(),
		"knowledge": {"path": "knowledge/stern/nba-2009.md", "status": "partial"}, "conflicts": [],
	}
	spatial.attach(definition, measured()["positions"])
	return definition


def audit(definition: dict[str, Any]) -> dict[str, Any]:
	seed = spatial.load_seed()
	groups = ("inputs", "outputs", "displays")
	missing = [x["id"] for group in groups for x in definition[group] if x.get("availability", "used") in {"used", "optional"} and "spatial" not in x]
	placements = [pl for group in groups for x in definition[group] for pl in (x.get("spatial") or {}).get("placements", [])]
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "promotion": "partial",
		"table_sha256": seed["table_sha256"], "extraction_manifest_sha256": seed["table_manifest_sha256"],
		"coordinates": "x=raw_x/952, y=raw_y/2115 of the retained table; player view, y rear to apron. Every page is fitted to that frame.",
		"source_seed_sha256": sha256_file(spatial.SEED_PATH), "manual_sha256": MANUAL_SHA256, "embedded_script_sha256": SCRIPT_SHA256,
		"located_placements": len(placements),
		"validated_placements": sum(pl["provenance"]["status"] == "validated" for pl in placements),
		"observed_spatial_ids": [x["id"] for group in groups for x in definition[group] if (x.get("spatial") or {}).get("status") == "observed"],
		"missing_spatial_ids": missing,
		"unresolved_conflict_ids": [x["id"] for x in definition["conflicts"] if x.get("status", "unresolved") == "unresolved"],
		"what_observed_places_lack": register.OBSERVED,
		"projection_classes": {
			"flat_page": "a point of the drilled playfield or of an insert, measured on the bare playfield picture or on a fitted page and confirmed by another page or by the table's object",
			"bank_division": "the targets of a bank stand at equal steps along the bank's slot in the bare playfield",
			"sight_lines": "a part above the playfield, from photographs of one or more machines; validated only when the strict stability figure, the machines among themselves and the table's object all stay within the limit",
			"coil_mechanism_anchor": "a coil is placed at the part it moves (flipper shaft, bumper, eject hole, post, lever, slingshot, disk, middle of the bank, magnet disc), not at its winding",
			"back_panel": "along the panel from the parts book's drawing, tied to x by sight lines; depth is the rear edge",
			"cabinet_or_service": "not applicable", "virtual_or_unused": "not applicable"},
		"register": register.report(measured()),
		"reason": "Two of the three pop-bumper flash lamps Q31 are on no photograph. The back-panel lamps, the trough, the shooter lane, the basket magnet and hoop opto, the spotlights, the posts of Q12 and Q21, the diverter lever, the rear lamp of Q14, the captive ball's flash lamp and five G.I. lamps have a place that no second source confirms. Photographs of the playfield's rear half from below and of the trough, or an owner tracing the BLK-VIO wire of Q31, would settle them.",
	}


def knowledge_text() -> str:
	return KNOWLEDGE_SEED.read_text(encoding="utf-8")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true")
	group.add_argument("--write", action="store_true")
	args = parser.parse_args()
	definition = build()
	artifacts = {
		DEFINITION_PATH: canonical_bytes(definition),
		KNOWLEDGE_PATH: knowledge_text().encode("utf-8"),
		AUDIT_PATH: canonical_bytes(audit(definition)),
	}
	if args.write:
		for path, wanted in artifacts.items():
			write_bytes(path, wanted)
		print("wrote " + ", ".join(str(path.relative_to(ROOT)) for path in artifacts))
		return
	problems = [str(path.relative_to(ROOT)) for path, wanted in artifacts.items() if not path.is_file() or path.read_bytes() != wanted]
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print("nba artifacts are current")


if __name__ == "__main__":
	main()
