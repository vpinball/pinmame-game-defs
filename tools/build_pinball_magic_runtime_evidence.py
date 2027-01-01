"""Build Pinball Magic's compact runtime evidence from the retained pmv112 harness runs.

Seven runs (Switch Test, Solenoid Test, Lamp Test, three short games and the feature tests) stay outside Git under the
review-artifacts root. ``tools/seeds/capcom/pinball-magic-1995-service-readings.json`` pins, for every DMD
frame this record cites, the frame's pixel digest and the curator's literal reading of it, and for
every cited step the solenoid addresses that went active, apart from the flasher outputs, whose
effects run on a clock of their own. This builder refuses to write unless each retained run still
matches its committed scenario, each cited frame's retained image still hashes to the pinned digest,
and each cited step still fires the pinned addresses; it then writes
``evidence/runtime/capcom/pinball-magic-service-diagnostics.json`` and the service-test excerpt.

``--check`` compares the committed evidence with a fresh build; both need
``PINMAME_REVIEW_ARTIFACTS_ROOT``. ``check_seed_against_evidence`` needs no external root.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_breakshot_runtime_evidence import LIBRARY_SHA256, MANIFEST_ALGORITHM, PINMAME_REVISION, _fired, _sha256, _snapshot, _step, frame_digest
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "capcom.pinball-magic.1995"
GAME = "pmv112"
SEED_PATH = ROOT / "tools/seeds/capcom/pinball-magic-1995-service-readings.json"
EVIDENCE_PATH = ROOT / "evidence/runtime/capcom/pinball-magic-service-diagnostics.json"
SERVICE_EXCERPT_PATH = ROOT / "evidence/excerpts/capcom.pinball-magic.1995/service-tests.md"
ROM_ARCHIVE_SHA256 = "9f94804e628cb842f8d2e00b140f9ce2507ed2521a8cc41ee223fe3a8c8d38cc"
GAMES = {
	"gameplay": "One ball past the playfield switches once, with a full trough, then a tilt and a slam tilt",
	"locks": "Three balls locked in the trunk one after the other, and the trunk letting them go",
	"stage": "The stage shot with its elevator, the captive ball and Amateur Hour",
	"feature-tests": "The ROM's own feature tests for the hidden balls, the floating ball and the magic wand",
}
# Flasher outputs: the ROM's light shows drive them on a clock of their own.
FLASHERS = frozenset(range(21, 33))
COMMAND_TEMPLATE = (
	"python tools/run_pinmame_harness.py --library <release-libpinmame built from 46e1a01a> --game pmv112 "
	"--rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario tools/harness-scenarios/capcom/pmv112-<name>.json "
	"--dmd-dir <external-frame-dir> --output <external-run.json>"
)


def load_seed() -> dict[str, Any]:
	seed = load_json(SEED_PATH)
	if SEED_PATH.read_bytes() != canonical_bytes(seed):
		raise ValueError(f"{SEED_PATH} is not in canonical byte format")
	if seed.get("format") != "pinmame-service-readings" or seed.get("machine_id") != MACHINE_ID:
		raise ValueError("not the Pinball Magic service-readings seed")
	return seed


def coils(step: dict[str, Any]) -> list[int]:
	"""The addresses, flashers aside, that went active during a step."""
	return [number for number in _fired(step) if number not in FLASHERS]


def load_runs(review_root: Path, seed: dict[str, Any]) -> dict[str, tuple[dict[str, Any], str]]:
	runs = {}
	for name, item in sorted(seed["runs"].items()):
		path = review_root / item["retained"] / "run.json"
		run = load_json(path)
		if run["game"] != GAME or run["failure"] is not None:
			raise ValueError(f"{path}: not a completed {GAME} run")
		if run["scenario"]["sha256"] != _sha256(ROOT / item["scenario"]):
			raise ValueError(f"{path}: ran a different scenario than {item['scenario']}")
		if run["library_sha256"] != LIBRARY_SHA256:
			raise ValueError(f"{path}: produced by an unpinned LibPinMAME build")
		runs[name] = (run, _sha256(path))
	return runs


def build(review_root: Path) -> bytes:
	seed = load_seed()
	runs = load_runs(review_root, seed)
	snapshots = []

	def frame(name: str, item: dict[str, Any], snapshot: dict[str, Any] | None = None) -> None:
		snapshot = snapshot or _snapshot(runs[name][0], item["snapshot"])
		if frame_digest(review_root / seed["runs"][name]["retained"], snapshot) != item["pixel_sha256"]:
			raise ValueError(f"{name}, frame {snapshot['label']!r} no longer has the pinned digest")

	def record(label: str, item: dict[str, Any], fired: list[int]) -> None:
		snapshots.append({"label": label, "display_index": 0, "pixel_sha256": item["pixel_sha256"], "interpreted_text": item["reading"], "active_solenoid_addresses": fired})

	for item in seed["switch_test"]:
		frame("pmv112-switch-test", item)
		record(f"switch test, public {item['public']}: {item['snapshot']}", item, [])
	for item in seed["solenoid_test"]:
		frame("pmv112-solenoid-test", item)
		if _fired(_step(runs["pmv112-solenoid-test"][0], item["fire_step"])) != item["fired"]:
			raise ValueError(f"solenoid test S{item['public']:02d}: the fired addresses do not reproduce")
		record(f"solenoid test, S{item['public']:02d} selected: {item['snapshot']}; fired on {item['fire_step']}", item, item["fired"])
	for item in seed["lamp_test"]:
		frame("pmv112-lamp-test", item)
		lit = sorted(t["number"] for t in _step(runs["pmv112-lamp-test"][0], item["snapshot"])["transitions"]["lamps"] if t["states"] and t["states"][-1])
		if lit != [item["public"]]:
			raise ValueError(f"lamp test, public {item['public']}: the step leaves {lit} lit")
		record(f"lamp test, public {item['public']}: {item['snapshot']}", item, [])
	observed = {}
	for short in GAMES:
		name = f"pmv112-{short}"
		run = runs[name][0]
		scenario = load_json(ROOT / seed["runs"][name]["scenario"])["actions"]
		items = seed["games"][short]
		# The first snapshot is taken before the first action; labels may repeat, so steps are matched in order.
		shots = run["snapshots"][1:]
		if not [a["label"] for a in scenario] == [s["label"] for s in run["steps"]] == [s["label"] for s in shots] == [i["step"] for i in items]:
			raise ValueError(f"{name}: the seed does not list the run's steps in order")
		actions = []
		for item, action, step, shot in zip(items, scenario, run["steps"], shots):
			if coils(step) != item["fired"]:
				raise ValueError(f"{name}, step {item['step']!r}: fired {coils(step)}, pinned {item['fired']}")
			if "reading" in item:
				frame(name, item, shot)
			if "switch" not in action:
				if "reading" in item:
					record(f"{name}: {item['step']}", item, item["fired"])
				continue
			actions.append({
				"label": item["step"] + (f"; DMD: {item['reading']}" if "reading" in item else ""),
				"input_kind": "switch", "input_address": action["switch"], "host_stimulus_switch_addresses": [action["switch"]],
				"observed_switch_addresses": [], "active_solenoid_addresses": item["fired"],
				"result": "observed" if item["fired"] or "reading" in item else "no_matching_transition",
			})
		observed[name] = {"named_action_observations": actions}
	layouts = sorted({json.dumps({k: d["layout"][k] for k in ("type", "width", "height", "depth")}, sort_keys=True)
	                  for run, _ in runs.values() for s in run["snapshots"] for d in s["displays"]})
	digests = {name: digest for name, (_, digest) in runs.items()}
	return canonical_bytes({
		"format": "pinmame-machine-evidence",
		"version": 1,
		"extractor": {"id": "tools/build_pinball_magic_runtime_evidence.py", "version": 1},
		"source": {
			"kind": "service_diagnostic",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"path": "external:pinmame-review-artifacts/pinball-magic-1995/harness-runs",
			"sha256": hashlib.sha256(json.dumps(digests, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
			"manifest_algorithm": MANIFEST_ALGORITHM,
			"license": "NOASSERTION",
			"attribution": "Capcom Coin-Op pmv112 service menu and games, executed locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
			"quality": "validated",
		},
		"driver_ids": [GAME],
		"machine_ids": [MACHINE_ID],
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": GAME,
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"command_template": COMMAND_TEMPLATE,
			"raw_runs": [
				{
					"name": name, "sha256": digest, "scenario_path": seed["runs"][name]["scenario"], "scenario_sha256": run["scenario"]["sha256"],
					"action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"], "self_test_pulses": 0,
					"nvram_initialization": "empty isolated state directory", "snapshot_count": len(run["snapshots"]),
					**({"initial_switches": [{"switch": s["switch"], "state": s["state"]} for s in run["initial_switches"]]} if run["initial_switches"] else {}),
				}
				for name, (run, digest) in sorted(runs.items())
			],
			"observations": {
				"service_language": "English",
				"display_indices_seen": [0],
				"display_layouts_seen": [json.loads(layout) for layout in layouts],
				"solenoid_addresses_seen": sorted({n for item in seed["solenoid_test"] for n in item["fired"]}),
				"lamp_addresses_seen": [item["public"] for item in seed["lamp_test"]],
				"diagnostic_snapshots": snapshots,
				"runs": observed,
			},
		},
	})


def check_seed_against_evidence() -> None:
	"""Without external roots: the committed evidence carries exactly the seed's pinned readings."""
	seed = load_seed()
	evidence = load_json(EVIDENCE_PATH)
	if EVIDENCE_PATH.read_bytes() != canonical_bytes(evidence):
		raise ValueError(f"{EVIDENCE_PATH} is not in canonical byte format")
	observations = evidence["runtime"]["observations"]
	actual = {(s["pixel_sha256"], s["interpreted_text"], tuple(s["active_solenoid_addresses"])) for s in observations["diagnostic_snapshots"]}
	expected = {(item["pixel_sha256"], item["reading"], tuple(item.get("fired", []))) for test in ("switch_test", "solenoid_test", "lamp_test") for item in seed[test]}
	if expected - actual:
		raise ValueError(f"evidence lacks pinned readings: {sorted(expected - actual)[:3]}")
	for short, items in seed["games"].items():
		actions = [(a["label"], a["active_solenoid_addresses"]) for a in observations["runs"][f"pmv112-{short}"]["named_action_observations"]]
		pinned = [(item["step"] + (f"; DMD: {item['reading']}" if "reading" in item else ""), item["fired"]) for item in items]
		if [pair for pair in pinned if pair in actions] != actions:
			raise ValueError(f"evidence of the {short} run differs from the seed")


def render_service_excerpt(seed: dict[str, Any]) -> bytes:
	"""The committed service-test excerpt: every reading the seed pins, in test order."""
	method = seed["read_by"]["method"]
	lines = [
		"# Pinball Magic: ROM service tests, three short games and the feature tests (pmv112)",
		"",
		"Read from the ROM itself, run on LibPinMAME by the seven retained harness runs that the seed",
		"`tools/seeds/capcom/pinball-magic-1995-service-readings.json` names. Each row pairs the public address the",
		"step drove or that changed with the 128x32 DMD frame shown at that step. The text is literal, with ` / `",
		"between display lines; `Frame` is the first 16 hex digits of the frame's pixel SHA-256 (the seed and",
		f"`evidence/runtime/capcom/pinball-magic-service-diagnostics.json` carry the full digests). {method[0].upper()}{method[1:]}.",
		"",
		"## Switch Test",
		"",
		"Each public switch was held at 1 on its own while the test was showing, and the test named the position. 5-8, 15",
		"and 16 are read from the test's own browsing with the right flipper button instead: 5-8 operate the menu, and while 15 or 16 is",
		"held only the switch grid changes. The grid draws an opto sign instead of a contact at 25-30, 35, 60 and 74-76, and a plain contact at 61 and 62.",
		"",
		"| Public | Display | Frame |",
		"| ---: | --- | --- |",
	]
	lines += [f"| {item['public']} | {item['reading']} | `{item['pixel_sha256'][:16]}` |" for item in seed["switch_test"]]
	lines += [
		"",
		"## Solenoid Test",
		"",
		"Each output selected with the right flipper button and fired with Start. `Fired` lists the public solenoid",
		"addresses that went active on the fire step.",
		"",
		"| Public | Display | Fired | Frame |",
		"| ---: | --- | --- | --- |",
	]
	lines += [f"| {item['public']} | {item['reading']} | {', '.join(map(str, item['fired']))} | `{item['pixel_sha256'][:16]}` |" for item in seed["solenoid_test"]]
	lines += [
		"",
		"## Lamp Test",
		"",
		"The single-lamp walk; at each step only the listed public lamp was lit.",
		"",
		"| Public | Display | Frame |",
		"| ---: | --- | --- |",
	]
	lines += [f"| {item['public']} | {item['reading']} | `{item['pixel_sha256'][:16]}` |" for item in seed["lamp_test"]]
	for short, title in GAMES.items():
		lines += [
			"",
			f"## Run: {short}",
			"",
			f"{title}, on fresh state. `Fired` lists the public solenoid addresses that went active during the step, without the",
			"flashers 21-32, which the ROM's light shows pulse on a clock of their own; a dash means none.",
			"",
			"| Step | Display | Fired | Frame |",
			"| --- | --- | --- | --- |",
		]
		lines += [f"| {item['step']} | {item.get('reading', '')} | {', '.join(map(str, item['fired'])) or '-'} | {'`' + item['pixel_sha256'][:16] + '`' if 'reading' in item else ''} |" for item in seed["games"][short]]
	return ("\n".join(lines) + "\n").encode("utf-8")


def check_service_excerpt() -> None:
	if not SERVICE_EXCERPT_PATH.is_file() or SERVICE_EXCERPT_PATH.read_bytes() != render_service_excerpt(load_seed()):
		raise ValueError(f"{SERVICE_EXCERPT_PATH} differs from the seed's rendering")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--write", action="store_true")
	args = parser.parse_args()
	root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	try:
		if not root:
			raise ValueError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained runs")
		payload = build(Path(root))
		if args.write:
			EVIDENCE_PATH.write_bytes(payload)
			SERVICE_EXCERPT_PATH.write_bytes(render_service_excerpt(load_seed()))
			print(f"Wrote {EVIDENCE_PATH} and {SERVICE_EXCERPT_PATH}")
		elif not EVIDENCE_PATH.is_file() or EVIDENCE_PATH.read_bytes() != payload:
			raise ValueError(f"{EVIDENCE_PATH} differs from a fresh build")
		else:
			check_seed_against_evidence()
			check_service_excerpt()
			print("Pinball Magic runtime evidence matches the retained runs")
	except (OSError, ValueError, KeyError) as exc:
		parser.exit(1, f"{exc}\n")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
