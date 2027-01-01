"""Summarize retained harness runs of S.A.M. service tests and game probes into compact committed evidence.

A seed ``tools/seeds/stern/<stem>-service-readings.json`` names the record, the driver and its runs. Each run lists the
frames read by eye (step label, text on the display, addresses that must light or fire there) and, for a game probe, the
steps in which a watched output must fire and no other step may. The raw runs stay under the working root's ``review-artifacts/<folder>/``.
``--seal`` copies each run's scenario beside it and seals the directory; ``--write`` checks every reading against the raw
run and writes one summary per run to ``evidence/runtime/sam/``. Both need ``PINMAME_REVIEW_ARTIFACTS_ROOT``.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import sys
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import build_external_evidence_manifest as manifest  # noqa: E402
from star_trek_pro_runtime import LIBRARY_SHA256, PINMAME_REVISION, RUNTIME_ROOT, action, artifacts_root, changed, sha256_file, snapshot  # noqa: E402

SEED_ROOT = ROOT / "tools/seeds/stern"
SCENARIO_ROOT = "tools/harness-scenarios/stern"


def load_seed(stem: str) -> dict[str, Any]:
	seed = json.loads((SEED_ROOT / f"{stem}-service-readings.json").read_text(encoding="utf-8"))
	if seed["format"] != "sam-service-readings" or seed["stem"] != stem:
		raise SystemExit(f"{stem}: not a service-readings seed")
	return seed


def output_name(seed: dict[str, Any], run: dict[str, Any]) -> str:
	return f"{seed['stem']}-{seed['driver']}-{run['kind']}.json"


def load_run(root: Path, seed: dict[str, Any], entry: dict[str, Any]) -> tuple[Path, dict[str, Any]]:
	path = root / seed["folder"] / f"{entry['kind']}-{seed['driver']}" / "run.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	scenario = ROOT / SCENARIO_ROOT / entry["scenario"]
	if run.get("failure") or run["game"] != seed["driver"] or run["library_sha256"] != LIBRARY_SHA256 or run["scenario"]["sha256"] != sha256_file(scenario):
		raise SystemExit(f"{path}: not a finished run of {seed['driver']} with the pinned library and the committed scenario")
	return path, run


def lit(step: dict[str, Any], kind: str) -> set[int]:
	return {number for number, states in changed(step, kind).items() if any(states)}


def lamp_map(run: dict[str, Any], positions: dict[str, list[int]]) -> list[dict[str, Any]]:
	"""Check that each position of the single lamp test lights exactly its addresses, apart from those of the position before."""
	steps = {step["label"]: step for step in run["steps"]}
	actions, before = [], set()
	for position in sorted(positions, key=int):
		label = "Select 5: single lamp test, lamp 1 shown" if position == "1" else f"advance lamp test {position}"
		expected, seen = set(positions[position]), lit(steps[label], "lamps")
		if not expected <= seen or seen - expected - before:
			raise SystemExit(f"lamp test position {position} should light {sorted(expected)} but lights {sorted(seen)}")
		actions.append(action(f"selector position {position}: public {', '.join(map(str, positions[position]))} light and nothing else turns on", "key", [], [], input_name="service_plus"))
		before = expected
	return actions


def observations(run: dict[str, Any], entry: dict[str, Any]) -> dict[str, Any]:
	shots, steps = {item["label"]: item for item in run["snapshots"]}, {item["label"]: item for item in run["steps"]}
	result: dict[str, Any] = {"named_action_observations": []}
	records = []
	for frame in entry.get("frames", []):
		records.append(snapshot(shots[frame["label"]], frame["label"], frame["text"]))
		step = steps[frame["label"].removesuffix(" (held)")]
		for kind in ("lamps", "solenoids"):
			if kind in frame and not set(frame[kind]) <= lit(step, kind):
				raise SystemExit(f"{frame['label']}: expected {kind} {frame[kind]}, saw {sorted(lit(step, kind))}")
	if records:
		result["diagnostic_snapshots"] = records
	if "lamp_map" in entry:
		result["named_action_observations"] += lamp_map(run, entry["lamp_map"])
	for label, held in entry.get("lamps_after", {}).items():
		if not set(held) <= set(shots[label]["active_lamps"]):
			raise SystemExit(f"{label}: lamps {held} should be on")
	watched = entry.get("fires", {})
	for number, labels in watched.items():
		fired = [step["label"] for step in run["steps"] if int(number) in lit(step, "solenoids")]
		if fired != labels:
			raise SystemExit(f"public solenoid {number} should fire in {labels} but fires in {fired}")
	if watched:
		for step in run["steps"]:
			if "switch" not in step or step["label"].startswith("initial switch"):
				continue
			solenoids = changed(step, "solenoids")
			lamps = changed(step, "lamps")
			shown = "".join(f"; lamp {number} changed {len(lamps[number])} times and ends at {lamps[number][-1]}" for number in entry.get("watched_lamps", []) if number in lamps)
			detail = ", ".join(f"public {number} changed {len(states)} times" for number, states in sorted(solenoids.items())) or "no public solenoid changed"
			result["named_action_observations"].append(action(f"{step['label']}: {detail}{shown}", "switch", [step["switch"]], sorted(solenoids), input_address=step["switch"]))
	return result


def summary(root: Path, seed: dict[str, Any], entry: dict[str, Any]) -> dict[str, Any]:
	path, run = load_run(root, seed, entry)
	driver, scenario = seed["driver"], f"{SCENARIO_ROOT}/{entry['scenario']}"
	digest = manifest.check_manifest(path.parent, driver)
	directory = f"external:pinmame-review-artifacts/{seed['folder']}/{path.parent.name}"
	roms = Path(os.environ.get("PINMAME_ROM_LIBRARY_ROOT", r"L:\Visual Pinball\VPinMAME\roms"))
	return {
		"driver_ids": [driver], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [seed["machine_id"]],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {driver} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics {run['handle_mechanics']} --ready-timeout 90 --scenario {scenario} --dmd-dir <external-dmd-dir> --output <external-run.json>. {entry['note']}",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": driver, "observations": observations(run, entry),
			"raw_runs": [{
				"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": f"{entry['kind']}-{driver}",
				"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
				"retained_from": f"{directory}/run.json", "scenario_path": scenario, "scenario_sha256": run["scenario"]["sha256"],
				"self_test_pulses": 0, "sha256": sha256_file(path), "snapshot_count": len(run["snapshots"]),
			}],
			"rom_archive_sha256": sha256_file(roms / f"{driver}.zip"),
		},
		"source": {
			"attribution": f"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. The interpreted texts are readings by eye of the frames whose pixel SHA-256 they stand beside. Directory manifest {path.parent.name}/manifest.json SHA-256 {digest}.",
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": directory, "quality": "validated",
			"repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": sha256_file(path),
		},
		"states": [], "switches": [], "version": 1,
	}


def source_records(stem: str) -> dict[str, dict[str, Any]]:
	"""The definition's source record for each run of a seed, by kind."""
	seed = load_seed(stem)
	records = {}
	for entry in seed["runs"]:
		path = RUNTIME_ROOT / output_name(seed, entry)
		records[entry["kind"]] = {
			"id": f"runtime.{stem}.{entry['kind']}", "kind": "runtime_scenario", "uri": f"internal:{path.relative_to(ROOT).as_posix()}",
			"revision": PINMAME_REVISION, "sha256": sha256_file(path), "locator": entry["locator"], "license": "NOASSERTION",
			"attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external",
		}
	return records


def build_all(root: Path, stem: str) -> dict[str, bytes]:
	seed = load_seed(stem)
	return {output_name(seed, entry): (json.dumps(summary(root, seed, entry), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8") for entry in seed["runs"]}


def seal(root: Path, stem: str) -> None:
	seed = load_seed(stem)
	for entry in seed["runs"]:
		path, _ = load_run(root, seed, entry)
		if (path.parent / "manifest.json").exists():
			print(entry["kind"], "is sealed already")
			continue
		shutil.copyfile(ROOT / SCENARIO_ROOT / entry["scenario"], path.parent / "scenario.json")
		print(entry["kind"], manifest.write_manifest(path.parent, seed["driver"]))


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("stem")
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--seal", action="store_true")
	group.add_argument("--write", action="store_true")
	arguments = parser.parse_args()
	if arguments.seal:
		seal(artifacts_root(), arguments.stem)
	else:
		for name, content in build_all(artifacts_root(), arguments.stem).items():
			(RUNTIME_ROOT / name).write_bytes(content)
			print("wrote", name)
