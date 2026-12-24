"""Compare the four F-14 Tomcat game ROM sets: their name tables and their Coil Test.

The service text lies in the 16 KiB U26 ROM as fixed 14-byte records, seven characters for the player 1 display
followed by seven for the player 2 display. ``--names`` decodes the lamp, switch and coil records of every set and
writes the excerpt; no ROM byte is written. The other modes read the retained Coil Test runs (one initialization from
an empty state directory and one run per set, made with ``tools/run_pinmame_harness.py`` and the pinned library),
check every step against the pinned frame seed and the names above, and write one evidence file per set under
``evidence/runtime/system-11/``.

    python tools/f14_rom_evidence.py --names <vpinmame-roms>
    python tools/f14_rom_evidence.py               # write the runtime evidence
    python tools/f14_rom_evidence.py --check       # re-derive and compare, write nothing
    python tools/f14_rom_evidence.py --pin-frames  # curator only: rewrite the frame seed from the runs
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path
from typing import Any

import cyclone_runtime_evidence as base
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.f-14-tomcat.1987"
MANIFEST_GAME = "f14_l1"
SETS = ("f14_l1", "f14_p3", "f14_p4", "f14_p5")
EXCERPT = Path(f"evidence/excerpts/{MACHINE_ID}/rom-name-tables.md")
FRAMES = Path("tools/seeds/williams/f-14-tomcat-1987-coil-test-frames.json")
RUNS = Path(MACHINE_ID) / "coil-tests"
SCENARIOS = "tools/harness-scenarios/system-11"
LIBRARY_SHA256 = base.data.LIBRARY_SHA256
PINMAME_REVISION = base.data.PINMAME_REVISION
ROM_ARCHIVE_SHA256 = {
	"f14_l1": "3be6ca9ececeed410af9b03784c1aa916c5a9b7927e88b626184c4afdcddc1f9",
	"f14_p3": "3a34876d7a01e5fd9a3431c9f986ff20d1d4c488fa87ffdcf3d85f959b4defc9",
	"f14_p4": "f6db1e34dcab69d069a86e9acddb14cd5c0f08dd6792bca50076a94a9d68e7f2",
	"f14_p5": "eaeeaeb4aabbdeda96c0362ee8b6c7db66ae06ff3e4e8f64501cc2436267b82d",
}
RECORD, HALF = 14, 7
# Offsets of the record tables in U26, the same in every set.
TABLES = {"lamp": (0x5A9, 45), "switch": (0x81F, 64), "coil": (0xBF7, 21)}
RELAY = 14


def evidence_path(game: str) -> Path:
	return Path(f"evidence/runtime/system-11/{game.replace('_', '-')}-coil-test.json")


def _text(raw: bytes) -> str:
	return " ".join(part for part in ("".join(map(chr, raw[:HALF])).strip(), "".join(map(chr, raw[HALF:])).strip()) if part)


def names(archive: Path) -> dict[str, Any]:
	with zipfile.ZipFile(archive) as file:
		members = [name for name in file.namelist() if "u26" in name.casefold()]
		if len(members) != 1:
			raise RuntimeError(f"{archive.name}: no single U26 ROM")
		rom = file.read(members[0])
	result: dict[str, Any] = {"archive": hashlib.sha256(archive.read_bytes()).hexdigest(), "member": members[0], "rom": hashlib.sha256(rom).hexdigest()}
	for table, (start, count) in TABLES.items():
		records = [rom[start + index * RECORD:start + (index + 1) * RECORD] for index in range(count)]
		if any(not 32 <= value < 127 for record in records for value in record):
			raise RuntimeError(f"{archive.name}: the {table} table is not at 0x{start:04x}")
		result[table] = [_text(record) for record in records]
	if result["switch"][0] != "PLUMB TILT" or result["switch"][9] != "OUTHOLE" or result["coil"][0] != "OUTHOLE" or result["lamp"][0] != "LITES LOCK ON":
		raise RuntimeError(f"{archive.name}: the name tables do not start with the expected records")
	return result


def names_markdown(roms: Path) -> str:
	results = {game: names(roms / f"{game}.zip") for game in SETS}
	for game, result in results.items():
		if result["archive"] != ROM_ARCHIVE_SHA256[game]:
			raise RuntimeError(f"{game}: another ROM archive")
	lines = [
		"# F-14 Tomcat: ROM name tables of the four sets", "",
		"Decoded by `tools/f14_rom_evidence.py` from the user-authorized local ROM archives; no ROM bytes are reproduced. Every name is a",
		"fixed 14-byte record in the 16 KiB U26 ROM: seven characters for the player 1 display, then seven for the player 2 display. The",
		"two halves are trimmed and joined with one space.", "",
		"| Set | ROM archive SHA-256 | Member | Member SHA-256 |", "| --- | --- | --- | --- |",
	]
	lines += [f"| {game} | `{result['archive']}` | {result['member']} | `{result['rom']}` |" for game, result in results.items()]
	titles = {"lamp": "Lamp records (table order; lamps that share a switch's name have no record here)", "switch": "Switch records (record number = public switch address)", "coil": "Coil records (table order; coils that share a switch's name have no record here)"}
	for table, title in titles.items():
		lines += ["", f"## {title}", "", "| Record | " + " | ".join(SETS) + " |", "| --- |" + " --- |" * len(SETS)]
		lines += [f"| {index + 1} | " + " | ".join(result[table][index] for result in results.values()) + " |" for index in range(TABLES[table][1])]
	differing = [f"{table} record {index + 1}" for table, (_, count) in TABLES.items() for index in range(count) if len({result[table][index] for result in results.values()}) > 1]
	lines += ["", f"Records that differ between the sets: {', '.join(differing)}.", ""]
	return "\n".join(lines)


def excerpt_names() -> dict[str, set[str]]:
	"""The names of every set in the committed excerpt, by set."""
	rows = re.findall(r"^\| \d+ \|(.+)\|$", (ROOT / EXCERPT).read_text(encoding="utf-8"), re.M)
	columns = [[cell.strip() for cell in row.split("|")] for row in rows]
	return {game: {row[index] for row in columns} for index, game in enumerate(SETS)}


def coil_steps(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""The pulses of the first complete cycle: step, address, display and frame digest."""
	timeline = base.frames(run)
	text = lambda frame: base.normalized(base.decode_alpha(list(frame[0])) + " " + base.decode_alpha(list(frame[1])))
	begin = next(at for at, frame in timeline if text(frame).replace(" ", "") == "COILTEST")
	pulses = []
	for event in run["events"]:
		if event["event"] != "solenoid" or not event["state"] or event["time_s"] <= begin or event["number"] == 23:
			continue
		frame = base.frame_at(timeline, event["time_s"])
		shown = re.fullmatch(r"04 (\d\d)", base.normalized(base.decode_numeric(list(frame[2]))))
		if not shown:
			raise RuntimeError(f"a pulse of {event['number']} shows no step number")
		step = int(shown.group(1))
		# The A/C select relay is switched around every C-side pulse; it is a step of its own only at step 14.
		if event["number"] == RELAY and step != RELAY:
			continue
		pulses.append({"step": step, "address": event["number"], "display": text(frame), "frame": base.frame_digest(frame)})
	expected = [(step, address) for step in range(1, 23) for address in ((step, step + 24) if step <= 8 else (step,))]
	size = len(expected)
	for cycle in (pulses[:size], pulses[size:2 * size]):
		if [(item["step"], item["address"]) for item in cycle] != expected:
			raise RuntimeError(f"the Coil Test does not walk the expected addresses: {[(item['step'], item['address']) for item in cycle]}")
	return pulses[:size]


def load(review_root: Path, game: str) -> dict[str, Any]:
	directory = review_root / RUNS / game
	records = {}
	for name, scenario in (("init", "f14-coil-test-init.json"), ("run", "f14-coil-test.json")):
		record = json.loads((directory / f"{name}.json").read_text(encoding="utf-8"))
		if record.get("failure") is not None or record.get("game") != game or record.get("library_sha256") != LIBRARY_SHA256:
			raise RuntimeError(f"{game}: {name}.json is not a successful run of the pinned library")
		if record["scenario"]["sha256"] != base.sha256(ROOT / SCENARIOS / scenario):
			raise RuntimeError(f"{game}: {name}.json ran another scenario")
		records[name] = record
	return records["run"]


def build(review_root: Path) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	manifest = hashlib.sha256((review_root / RUNS / "manifest.json").read_bytes()).hexdigest()
	known, evidence, pins = excerpt_names(), {}, {}
	for game in SETS:
		run = load(review_root, game)
		steps = coil_steps(run)
		pins[game] = [[item["step"], item["address"], item["display"], item["frame"]] for item in steps]
		folded = {base.rom_folded(name) for name in known[game]}
		for item in steps:
			if item["display"].replace(" ", "") not in folded:
				raise RuntimeError(f"{game} step {item['step']}: {item['display']!r} is no name of the ROM")
		sequence = [item["address"] for item in steps]
		seen = sorted(base.solenoid_spans(run))
		evidence[game] = {
			"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "f14-coil-tests", "version": 1},
			"source": {
				"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
				"path": f"external:pinmame-review-artifacts/{RUNS.as_posix()}", "sha256": manifest, "license": "NOASSERTION",
				"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external.",
				"quality": "observed", "manifest_algorithm": "source.sha256 is the SHA-256 of manifest.json, which tools/build_external_evidence_manifest.py writes and checks over every file of the folder.",
			},
			"driver_ids": [game], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
			"runtime": {
				"game": game, "rom_archive_sha256": ROM_ARCHIVE_SHA256[game],
				"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
				"raw_runs": [{
					"name": game.replace("_", "-"), "sha256": base.sha256(review_root / RUNS / game / "run.json"),
					"scenario_path": f"{SCENARIOS}/f14-coil-test.json", "scenario_sha256": run["scenario"]["sha256"],
					"action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"],
					"self_test_pulses": base.service_pulses(run), "boot_wait_s": 0, "snapshot_count": len(run["snapshots"]),
					"nvram_initialization": f"Newly created state directory: the run {game}/init.json (scenario f14-coil-test-init.json, SHA-256 of its record {base.sha256(review_root / RUNS / game / 'init.json')}) booted {game} from empty NVRAM, which this run inherited and no other run shares.",
				}],
				"command_template": f"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <set> --rom-path <vpinmame-roms> --work-dir <set>/state --scenario {SCENARIOS}/f14-coil-test-init.json --output <set>/init.json, then the same command with f14-coil-test.json and --output <set>/run.json in the same, newly created state directory.",
				"observations": {
					"service_language": "English", "solenoid_addresses_seen": seen,
					"named_output_addresses": {f"coil-{item['step']:02d}-{base.slug(item['display'])}": item["address"] for item in steps},
					"runs": {game.replace("_", "-"): {
						"solenoid_addresses_seen": seen, "diagnostic_checkpoints": base.checkpoints(run), "ordered_solenoid_on_sequence": sequence,
						"note": f"Two identical cycles of {len(steps)} pulses. Step:address = player 1 and 2 displays: " + "; ".join(f"{item['step']:02d}:{item['address']} = {item['display']}" for item in steps) + f". Steps 01-08 pulse the A-side address n with the A/C select relay ({RELAY}) released and then, with it energized, the C-side address n+24. The display draws 5 as S and 0 as O.",
						"limitation": "A pulsed address is ROM activity, not proof that a load is fitted: steps 04, 08 (A side) and 19 pulse drives the ROM names SPARE.",
					}},
				},
			},
		}
	return evidence, {"format": "f14-coil-test-frames", "version": 1, "machine_id": MACHINE_ID, "frame_digest": "SHA-256 of the compact JSON of the four displays' raw segment values", "row": "step, public address, player 1 and 2 displays, frame digest", "runs": pins}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--names", type=Path, metavar="ROMS")
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--pin-frames", action="store_true")
	args = parser.parse_args()
	if args.names:
		(ROOT / EXCERPT).write_bytes(names_markdown(args.names).encode("utf-8"))
		return
	review_root = base.working_root()
	check_manifest(review_root / RUNS, MANIFEST_GAME)
	evidence, pins = build(review_root)
	if args.pin_frames:
		(ROOT / FRAMES).write_bytes(canonical_bytes(pins))
		return
	if json.loads((ROOT / FRAMES).read_bytes()) != pins:
		raise SystemExit("the Coil Test frames differ from the pinned seed")
	for game, record in evidence.items():
		path = ROOT / evidence_path(game)
		if args.check:
			if path.read_bytes() != canonical_bytes(record):
				raise SystemExit(f"{path} is not the summary of the retained run")
		else:
			path.write_bytes(canonical_bytes(record))


if __name__ == "__main__":
	main()
