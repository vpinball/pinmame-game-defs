#!/usr/bin/env python3
"""Build compact derived runtime evidence for Stern Austin Powers (2001) from retained LibPinMAME runs.

Emits ``evidence/runtime/whitestar/austin-service-tests-and-gameplay.json`` in ``pinmame-machine-evidence``
format matching ``schemas/evidence.schema.json``, including per-step ``named_action_observations`` for all
three retained runs (``austin-stacking-opto``, ``austin-gameplay``, and ``austin-single-coil-test``).
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
	sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json  # noqa: E402

MACHINE_ID = "stern.austin-powers.2001"
GAME = "austin"
OUTPUT_PATH = ROOT / "evidence/runtime/whitestar/austin-service-tests-and-gameplay.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
ROM_ARCHIVE_SHA256 = "2030eb1a3a0184ffa36dcfeefb15ec49cf5d22c2ea770e30d07e464a8577d8ff"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"

RUN_MANIFEST_SHA256 = {
	"austin-stacking-opto": "5a92f3f9c4841b50e8081ddfe3b40e967011964bd0faba47676f93a53aeca997",
	"austin-gameplay": "24187ec82c5c46581647f03e95ab6d574a1cfec5b1dbd6a2d577f81177956332",
	"austin-single-coil-test": "c160aa9872d7e66c038adec24fa64c860f554484814a9013f8554e37d59cc0ae",
}

ATTRIBUTION = (
	"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public "
	"switch writes are host stimuli, never ROM observations. Each run directory's manifest "
	"(tools/build_external_evidence_manifest.py) lists the raw trace, DMD frames, and isolated state without ROM bytes."
)


def _sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def _runtime_root() -> Path:
	env = os.environ.get("PINMAME_RUNTIME_EVIDENCE_ROOT")
	if env:
		return Path(env)
	working_root = ROOT.parent.parent if ROOT.parent.name == "worktrees" else ROOT.parent / "pinmame-game-defs-working-dir"
	return working_root / "runtime-evidence"


def _addresses(run: dict[str, Any], kind: str) -> list[int]:
	return sorted({int(e["number"]) for e in run["events"] if e.get("event") == kind})


def _step_observations(name: str, run: dict[str, Any]) -> list[dict[str, Any]]:
	observations: list[dict[str, Any]] = []
	for step in run.get("steps", []):
		step_type = step.get("type")
		if step_type not in ("pulse", "set_switch"):
			continue
		sw = int(step["switch"])
		label = f"{name}: {step.get('label', '')}"
		tr = step.get("transitions", {})
		sol_tr = tr.get("solenoids", []) if isinstance(tr, dict) else []
		changed = sorted(int(item["number"]) for item in sol_tr)
		active = sorted(int(item["number"]) for item in sol_tr if any(item.get("states", [])))
		observations.append({
			"label": label,
			"input_kind": "switch",
			"input_address": sw,
			"observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [sw],
			"active_solenoid_addresses": active,
			"transitioned_solenoid_addresses": changed,
			"result": "observed" if changed else "no_matching_transition",
		})
	return observations


def build_payload(runtime_root: Path) -> dict[str, Any]:
	raw_runs = []
	observations: list[dict[str, Any]] = []
	lamps: set[int] = set()
	solenoids: set[int] = set()
	gis: set[int] = set()
	displays: set[int] = set()
	library_sha256 = ""

	for name, expected_manifest in RUN_MANIFEST_SHA256.items():
		run_dir = runtime_root / "whitestar" / name
		manifest_path = run_dir / "manifest.json"
		run_path = run_dir / "run.json"
		manifest_sha = _sha256(manifest_path)
		if manifest_sha != expected_manifest:
			raise SystemExit(f"{name}: manifest.json sha256 {manifest_sha} != expected {expected_manifest}")
		run = load_json(run_path)
		if run.get("failure") is not None or run.get("game") != GAME or run.get("handle_mechanics") != 0:
			raise SystemExit(f"{name}: invalid harness run state")
		if not library_sha256:
			library_sha256 = run["library_sha256"]
		scenario_path = f"{SCENARIO_DIRECTORY}/{name}.json"
		raw_runs.append({
			"name": name,
			"retained_from": f"external:pinmame-runtime-evidence/whitestar/{name}/run.json",
			"sha256": _sha256(run_path),
			"scenario_path": scenario_path,
			"scenario_sha256": _sha256(ROOT / scenario_path),
			"initial_switches": run["initial_switches"],
			"nvram_initialization": "empty; each run created its own isolated PinMAME state directory",
			"action_count": len(run.get("steps", [])),
			"self_test_pulses": 0,
		})
		observations.extend(_step_observations(name, run))
		lamps.update(_addresses(run, "lamp"))
		solenoids.update(_addresses(run, "solenoid"))
		gis.update(_addresses(run, "gi"))
		displays.update(int(e["index"]) for e in run["events"] if e.get("event") == "display_available")

	return {
		"format": "pinmame-machine-evidence",
		"version": 1,
		"machine_ids": [MACHINE_ID],
		"driver_ids": [GAME],
		"extractor": {"id": "tools/austin_runtime_evidence.py", "version": 1},
		"switches": [],
		"outputs": [],
		"mechanisms": [],
		"states": [],
		"recreation_notes": [],
		"runtime": {
			"game": GAME,
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game austin --rom-path <vpinmame-roms> "
				"--work-dir <new-isolated-state> --scenario tools/harness-scenarios/whitestar/<run>.json "
				"--dmd-dir <external-dmd-dir> --output <external-run.json>; --handle-mechanics 0"
			),
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": library_sha256},
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
			"raw_runs": raw_runs,
			"observations": {
				"display_indices_seen": sorted(displays),
				"lamp_addresses_seen": sorted(lamps),
				"solenoid_addresses_seen": sorted(solenoids),
				"gi_addresses_seen": sorted(gis),
				"diagnostic_snapshots": [],
				"named_action_observations": observations,
			},
		},
		"source": {
			"kind": "runtime_scenario",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"path": "external:pinmame-runtime-evidence/whitestar/austin-gameplay/manifest.json",
			"sha256": RUN_MANIFEST_SHA256["austin-gameplay"],
			"license": "NOASSERTION",
			"quality": "validated",
			"attribution": ATTRIBUTION,
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, default=None)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()

	runtime_root = args.runtime_root or _runtime_root()
	payload = build_payload(runtime_root)
	rendered = canonical_bytes(payload)
	if args.check:
		if not OUTPUT_PATH.exists():
			raise SystemExit(f"Missing {OUTPUT_PATH}")
		if OUTPUT_PATH.read_bytes() != rendered:
			raise SystemExit(f"Drift detected in {OUTPUT_PATH}")
		print(f"OK: {OUTPUT_PATH.relative_to(ROOT)} matches retained runs.")
		return 0
	write_json(OUTPUT_PATH, payload)
	print(f"Wrote {OUTPUT_PATH.relative_to(ROOT)} ({len(rendered)} bytes).")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
