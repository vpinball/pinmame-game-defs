"""Re-derive the flip-up target evidence of Elvira and the Party Monsters L-4 from its retained traces."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes, write_json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence/runtime/system-11/elvira-l4-flip-up-targets.json"
SCENARIOS = "tools/harness-scenarios/system-11"
HARNESS = "elvira-and-the-party-monsters-1989/harness/flip-up-2026-12-25"
GAME = "eatpm_l4"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "37b2c5e47489e31f62d460a471d1e80413a907600a1d88f830e3b76a27fc49cf"
NVRAM = "fc1af4a1b16d294e58437925895858ab40f422b93dbc2c81ce5125d45b9f7905"
MANIFEST = "a222be79cc34552479138fef2350a9ea0bb7e2fffb876c11c339d3aa7cb9ff8c"
# Directory, scenario file, digest of the trace, digest of the scenario.
RUNS = {
	"init": ("eatpm-nvram-init.json", "8f081a08fd2a825de4dfcd0b969beb0f62f9f808b5556959c81edf990f97d3be", "f9e2cf8fdaeb306c371be0584bee4599388fb7d2ad030c4a38412a5e2da03a9e"),
	"targets": ("eatpm-flip-up-targets.json", "e734bdd13544ecb3a091c726e27d7e2351f10281c4c0c65149dfbc8077dc2227", "603fcd194474c4929a932a540bb413ab067913bf8e921edbe901a2fd491da6ea"),
	"standups-only": ("eatpm-flip-up-standups-only.json", "38feff138f805d10481b808391546f1eab1e68936dd2ff7b2dd6f78f3128e838", "0c15cd14ef294a10a1e50e041de8f88b5c13efbcf8649d68fe567edc4d903da4"),
}
# What each step must show: switch, its level (None for a pulse), pulses that begin on solenoid 22, and the last state of lamps 14 and 15 if they change.
EXPECTED = {
	"targets": [
		("53 while 55 open", 53, None, 0, {}),
		("55 held", 55, 1, 0, {14: 1}),
		("53 while 55 closed", 53, None, 0, {}),
		("53 again while 55 closed", 53, None, 0, {}),
		("54 while 56 open", 54, None, 0, {}),
		("56 held", 56, 1, 0, {15: 1}),
		("54 while 56 closed", 54, None, 0, {}),
		("53 with both closed", 53, None, 0, {}),
		("54 with both closed", 54, None, 0, {}),
		("ball in the eject hole", 48, 1, 2, {14: 0, 15: 0}),
		("ball leaves the eject hole", 48, 0, 2, {}),
		("55 opens", 55, 0, 1, {}),
		("56 opens", 56, 0, 0, {}),
		("53 after the reset", 53, None, 0, {}),
		("55 held again", 55, 1, 0, {14: 1}),
		("53 while 55 closed, second round", 53, None, 0, {}),
	],
	"standups-only": [
		("53 pulse only", 53, None, 0, {}),
		("54 pulse only", 54, None, 0, {}),
		("ball in the eject hole", 48, 1, 1, {}),
		("ball leaves the eject hole", 48, 0, 0, {}),
	],
}
NOTES = {
	"targets": {
		"note": (
			"Closing 55 lights lamp 14 (Left Flip Up) and closing 56 lights lamp 15 (Right Flip Up); a pulse of 53 or 54 changes neither lamp, whether 55 "
			"and 56 are open or closed. With 55 and 56 held closed the ball in the eject hole puts both lamps out and starts solenoid 22, which is fired "
			"again and again until both 55 and 56 are open; afterwards 55 lights lamp 14 again. Steps: "
		),
		"limitation": "The run shows which addresses the ROM reads as the position of the targets. It does not show how fast the coil raises or drops them.",
	},
	"standups-only": {
		"note": "With 55 and 56 open throughout, a pulse each of 53 and 54 lights neither lamp 14 nor 15, and the ball in the eject hole gives solenoid 22 one single pulse. Steps: ",
		"limitation": "Both standups also score, which this run does not tell apart from other scores.",
	},
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def steps_of(name: str, run: dict[str, Any]) -> list[dict[str, Any]]:
	"""The expected steps with what the trace shows for them; raises on any difference."""
	rows = []
	for label, switch, level, resets, lamps in EXPECTED[name]:
		found = [step for step in run["steps"] if step["label"] == label]
		if len(found) != 1:
			raise ValueError(f"{name}: expected one step {label!r}")
		step = found[0]
		if step["switch"] != switch or (step["type"], step.get("state")) != (("pulse", None) if level is None else ("set_switch", level)):
			raise ValueError(f"{name}: bad stimulus at {label!r}")
		changes = {channel: {item["number"]: item["states"] for item in step["transitions"][channel]} for channel in ("solenoids", "lamps")}
		seen = changes["solenoids"].get(22, []).count(1), {lamp: changes["lamps"][lamp][-1] for lamp in (14, 15) if lamp in changes["lamps"]}
		if seen != (resets, lamps):
			raise ValueError(f"{name}: {label!r} shows {seen}, not {(resets, lamps)}")
		rows.append({"step": label, "switch": switch, "level": "pulse" if level is None else level, "solenoid_22_pulses": resets, "lamps": {str(lamp): state for lamp, state in lamps.items()}})
	return rows


def build(review_root: Path) -> dict[str, Any]:
	folder = review_root / HARNESS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("external harness manifest differs from its pin")
	if sha(folder / "init/state/nvram/eatpm_l4.nv") != NVRAM:
		raise ValueError("initial NVRAM drift")
	raw, observations = [], {}
	for name, (scenario, digest, scenario_digest) in RUNS.items():
		path = folder / name / "run.json"
		if sha(path) != digest or sha(folder / name / "scenario.json") != scenario_digest or sha(ROOT / SCENARIOS / scenario) != scenario_digest:
			raise ValueError(f"raw run or scenario drift: {name}")
		run = json.loads(path.read_bytes())
		if run["failure"] is not None or run["game"] != GAME or run["library_sha256"] != LIBRARY or run["handle_mechanics"] != 0 or run["scenario"]["sha256"] != scenario_digest:
			raise ValueError(f"invalid run parameters: {name}")
		raw.append({
			"name": name, "sha256": digest, "self_test_pulses": 0, "scenario_path": f"{SCENARIOS}/{scenario}", "scenario_sha256": scenario_digest,
			"action_count": run["scenario"]["action_count"], "snapshot_count": len(run["snapshots"]), "watch_switches": run["watch_switches"],
			"initial_switches": run["initial_switches"], "retained_from": f"external:pinmame-review-artifacts/{HARNESS}/{name}/run.json",
			"nvram_initialization": "Empty state directory." if name == "init" else f"Fresh state directory with only the eatpm_l4.nv that the init run wrote, SHA-256 {NVRAM}.",
		})
		if name in EXPECTED:
			observations[name] = {**NOTES[name], "note": NOTES[name]["note"] + json.dumps(steps_of(name, run), separators=(",", ":"))}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.elvira-and-the-party-monsters.1989"], "driver_ids": [GAME],
		"extractor": {"id": "tools/elvira_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {
			"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a user-authorized ROM; ROM bytes and NVRAM remain external.",
		},
		"runtime": {
			"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game eatpm_l4 --rom-path <read-only-roms> --work-dir <fresh-state> --scenario <committed-scenario> --output <external-run.json>",
			"raw_runs": raw, "observations": {"service_language": "English", "runs": observations},
		},
	}


def validate_compact(document: dict[str, Any]) -> None:
	"""Check the core assertions without the external evidence."""
	if document["source"]["sha256"] != MANIFEST or document["runtime"]["game"] != GAME:
		raise ValueError("wrong compact source or driver")
	for name, expected in EXPECTED.items():
		rows = json.loads(document["runtime"]["observations"]["runs"][name]["note"].split(" Steps: ", 1)[1])
		if [(row["step"], row["switch"], None if row["level"] == "pulse" else row["level"], row["solenoid_22_pulses"], {int(k): v for k, v in row["lamps"].items()}) for row in rows] != expected:
			raise ValueError(f"compact steps differ: {name}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-root", type=Path)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	root = args.review_root or (Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) if os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") else None)
	if root is None:
		if args.write:
			raise SystemExit("the review root is required for generation")
		validate_compact(json.loads(OUT.read_bytes()))
		print("External evidence root not configured; retained trace check skipped.")
		return
	document = build(root)
	validate_compact(document)
	if args.write:
		write_json(OUT, document)
	elif not OUT.is_file() or OUT.read_bytes() != canonical_bytes(document):
		raise SystemExit("Elvira runtime evidence drift")
	print("Elvira runtime evidence matches the retained traces.")


if __name__ == "__main__":
	main()
