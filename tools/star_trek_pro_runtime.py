"""Summarize the retained Star Trek Pro harness runs into compact committed evidence.

The raw runs (``run.json``, display frames, isolated state) stay under the working root's
``review-artifacts/star-trek-pro-2013/harness/<kind>-st_161/``. ``--seal`` copies each run's scenario beside it and
seals the directory with ``build_external_evidence_manifest``; ``--write`` writes one summary per run to
``evidence/runtime/sam/``. The names, numbers and wire colours were read by eye on the frames and stand in
``tools/seeds/stern/star-trek-pro-2013-service-tests.json``. Each summary carries the pixel hash of the frame it reads,
copied from the raw run, and the build stops where a test position moves any other public address than the one the seed
names. Both options need ``PINMAME_REVIEW_ARTIFACTS_ROOT``.
"""

from __future__ import annotations

import argparse
import hashlib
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

MACHINE_ID = "stern.star-trek-pro.2013"
DRIVER = "st_161"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
SEED = json.loads((ROOT / "tools/seeds/stern/star-trek-pro-2013-service-tests.json").read_text(encoding="utf-8"))
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS = "star-trek-pro-2013/harness"
SCENARIO_ROOT = "tools/harness-scenarios/stern"
RUNS = {
	"lamp-test-sweep": "nba-2009-lamp-sweep.json",
	"coil-test-sweep": "nba-2009-coil-sweep.json",
	"switch-test-sweep": "nba-2009-switch-test-sweep.json",
	"gameplay-probe": "star-trek-pro-gameplay-probe.json",
}
SWITCHES = [*range(1, 73), *range(81, 89), -7, -6, -5, -4]
# PinMAME copies the flipper buttons into these bits on every update, so the host's own write need not read back.
END_OF_STROKE = (81, 83, 85, 87)
COIL_ORDER = [int(number) for number in SEED["coils"]]
LAST_COIL_POSITION = 40


def output_name(kind: str) -> str:
	return f"star-trek-pro-{DRIVER}-{kind}.json"


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def artifacts_root() -> Path:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	return Path(value)


def coil_at(position: int) -> int:
	return COIL_ORDER[(position - 1) % len(COIL_ORDER)]


def lamp_at(position: int) -> int:
	return (position - 1) % 80 + 1


def changed(step: dict[str, Any], kind: str) -> dict[int, list[int]]:
	return {item["number"]: item["states"] for item in step.get("transitions", {}).get(kind, [])}


def snapshot(source: dict[str, Any], label: str, text: str) -> dict[str, Any]:
	display = source["displays"][0]
	return {"active_solenoid_addresses": sorted(source.get("active_solenoids", [])), "display_index": display["index"], "interpreted_text": text, "label": label, "nonzero_pixels": display["nonzero_pixels"], "pixel_sha256": display["pixel_sha256"]}


def action(label: str, kind: str, host: list[int], solenoids: list[int], **extra: Any) -> dict[str, Any]:
	return {"active_solenoid_addresses": [], "host_stimulus_switch_addresses": host, "input_kind": kind, "label": label, "observed_switch_addresses": [], "result": "observed" if solenoids else "no_matching_transition", "transitioned_solenoid_addresses": solenoids, **extra}


def load_run(root: Path, kind: str) -> tuple[Path, dict[str, Any]]:
	path = root / HARNESS / f"{kind}-{DRIVER}" / "run.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	scenario = ROOT / SCENARIO_ROOT / RUNS[kind]
	if run.get("failure") or run["game"] != DRIVER or run["library_sha256"] != LIBRARY_SHA256 or run["scenario"]["sha256"] != sha256_file(scenario):
		raise SystemExit(f"{path}: not a finished run of {DRIVER} with the pinned library and the committed scenario")
	return path, run


def lamp_observations(run: dict[str, Any]) -> dict[str, Any]:
	shots, steps = {item["label"]: item for item in run["snapshots"]}, {item["label"]: item for item in run["steps"]}
	records, actions = [], []
	for position in range(1, 83):
		number = lamp_at(position)
		name, drive, back = SEED["lamps"][str(number)]
		label = "Select 5: single lamp test, lamp 1 shown" if position == 1 else f"advance lamp test {position}"
		records.append(snapshot(shots[label], f"selector position {position}", f"SINGLE LAMP TEST / {name} / LAMP #{number} / {drive} / {back}"))
		lit = {address for address, states in changed(steps[label], "lamps").items() if any(states)}
		if number not in lit or lit - {number, lamp_at(position - 1) if position > 1 else number}:
			raise SystemExit(f"lamp test position {position} shows lamp {number} but lights {sorted(lit)}")
		actions.append(action(f"selector position {position} ({name}, lamp {number}): lamp {number} is the only lamp address that turns on while the position is shown", "key", [], [], input_name="service_plus"))
	return {"diagnostic_snapshots": records, "named_action_observations": actions, "lamp_addresses_seen": sorted({address for step in run["steps"] for address in changed(step, "lamps")})}


def coil_observations(run: dict[str, Any]) -> dict[str, Any]:
	shots, steps = {item["label"]: item for item in run["snapshots"]}, {item["label"]: item for item in run["steps"]}
	records, actions = [], []
	for position in range(1, LAST_COIL_POSITION + 1):
		number = coil_at(position)
		name, power, control = SEED["coils"][str(number)]
		label = "Select 5: single coil test, coil 1 shown" if position == 1 else f"advance coil test {position}"
		records.append(snapshot(shots[label], f"selector position {position}", f"COIL TEST / {name} / #{number} / {power} / {control}"))
		fired = sorted(changed(steps[f"fire coil test {position}"], "solenoids"))
		if fired != ([] if number == 24 else [number]):
			raise SystemExit(f"coil test position {position} shows #{number} but fires {fired}")
		actions.append(action(f"selector position {position} ({name}, #{number}): SELECT fires public solenoid {', '.join(map(str, fired)) or 'none'}", "key", [], fired, input_name="service_select"))
	return {"diagnostic_snapshots": records, "named_action_observations": actions}


def switch_observations(run: dict[str, Any]) -> dict[str, Any]:
	shots, steps = {item["label"]: item for item in run["snapshots"]}, {item["label"]: item for item in run["steps"]}
	records, actions = [], []
	for address in SWITCHES:
		name, number, first, second = SEED["switches"][str(address)]
		records.append(snapshot(shots[f"hold {address} (held)"], f"switch test while public {address} is held at 1", f"SWITCH TEST / {name} / LAST SW. {number} / {first} / {second}"))
		step = steps[f"hold {address}"]
		if address not in END_OF_STROKE and step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise SystemExit(f"public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {name}", "switch", [address], sorted(changed(step, "solenoids")), input_address=address))
	return {"diagnostic_snapshots": records, "named_action_observations": actions}


def gameplay_observations(run: dict[str, Any]) -> dict[str, Any]:
	actions = []
	for step in run["steps"]:
		if "switch" not in step or step["label"].startswith("initial switch"):
			continue
		solenoids = changed(step, "solenoids")
		detail = ", ".join(f"public {number} changed {len(states)} times" for number, states in sorted(solenoids.items())) or "no public solenoid changed"
		actions.append(action(f"{step['label']}: {detail}", "switch", [step["switch"]], sorted(solenoids), input_address=step["switch"]))
	return {"named_action_observations": actions, "solenoid_addresses_seen": sorted({address for step in run["steps"] for address in changed(step, "solenoids")})}


OBSERVATIONS = {"lamp-test-sweep": lamp_observations, "coil-test-sweep": coil_observations, "switch-test-sweep": switch_observations, "gameplay-probe": gameplay_observations}
NOTES = {
	"lamp-test-sweep": "Positions 81 and 82 wrap to lamps 1 and 2.",
	"coil-test-sweep": "The selector shows #1-#16, #19-#21, #23-#31 and #51-#53 and then returns to #1; it never shows #17, #18, #22 or #32. Firing #24 changes no public solenoid.",
	"switch-test-sweep": "Public 82, 84, 86 and 88 are flipper-button bits that PinMAME copies into the end-of-stroke bit beside them, so the test names the second switch of the pair.",
	"gameplay-probe": "Every switch write is a host stimulus. Public 17, 18, 22, 32 and 54-66 never change in this run.",
}


def seal(root: Path) -> None:
	for kind, scenario in RUNS.items():
		directory = root / HARNESS / f"{kind}-{DRIVER}"
		if (directory / "manifest.json").exists():
			raise SystemExit(f"{directory}: already sealed")
		load_run(root, kind)
		shutil.copyfile(ROOT / SCENARIO_ROOT / scenario, directory / "scenario.json")
		print(kind, manifest.write_manifest(directory, DRIVER))


def summary(root: Path, kind: str) -> dict[str, Any]:
	path, run = load_run(root, kind)
	digest = manifest.check_manifest(path.parent, DRIVER)
	scenario = f"{SCENARIO_ROOT}/{RUNS[kind]}"
	directory = f"external:pinmame-review-artifacts/{HARNESS}/{path.parent.name}"
	roms = Path(os.environ.get("PINMAME_ROM_LIBRARY_ROOT", r"L:\Visual Pinball\VPinMAME\roms"))
	return {
		"driver_ids": [DRIVER], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {DRIVER} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 --ready-timeout 90 --scenario {scenario} --dmd-dir <external-dmd-dir> --output <external-run.json>. {NOTES[kind]}",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": DRIVER, "observations": OBSERVATIONS[kind](run),
			"raw_runs": [{
				"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": f"{kind}-{DRIVER}",
				"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
				"retained_from": f"{directory}/run.json", "scenario_path": scenario, "scenario_sha256": run["scenario"]["sha256"],
				"self_test_pulses": 0, "sha256": sha256_file(path), "snapshot_count": len(run["snapshots"]),
			}],
			"rom_archive_sha256": sha256_file(roms / f"{DRIVER}.zip"),
		},
		"source": {
			"attribution": f"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. The interpreted texts are readings by eye of the frames whose pixel SHA-256 they stand beside. Directory manifest {path.parent.name}/manifest.json SHA-256 {digest}.",
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": directory, "quality": "validated",
			"repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": sha256_file(path),
		},
		"states": [], "switches": [], "version": 1,
	}


def build_all(root: Path) -> dict[str, bytes]:
	return {output_name(kind): (json.dumps(summary(root, kind), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8") for kind in RUNS}


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--seal", action="store_true")
	group.add_argument("--write", action="store_true")
	arguments = parser.parse_args()
	if arguments.seal:
		seal(artifacts_root())
	else:
		for name, content in build_all(artifacts_root()).items():
			(RUNTIME_ROOT / name).write_bytes(content)
			print("wrote", name)
