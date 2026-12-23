"""Deterministic builder for evidence/runtime/system-11/fire-l3-service-and-mechanisms.json."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from curate_fire import ROM_LAMP_NAMES, ROM_SOLENOID_NAMES

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = ROOT / "evidence/runtime/system-11/fire-l3-service-and-mechanisms.json"

DLL_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
MANIFEST_SHA256 = "97b9f8b13b24888a195b10cd114fc816da3fe02f6a0f90befd87f1d40af65be8"
ROM_ARCHIVE_SHA256 = "7f65358177d704a968e60fa56d9de3e8553075c6e9192bb3d4b816992933e591"

RAW_RUN_SPECS = (
	("nvram-init", "fire-l3-nvram-init.json", "2233c452d04718185f7259d017ec728973771960a957eef048e30d5b6198f161", 2),
	("coil-test", "fire-l3-coil-test.json", "2b9a788cefef408d2505d99222beb477e37a8294e0bfaf3c23db36d64eed1e15", 7),
	("single-lamps", "fire-l3-single-lamps.json", "7c2d2b77e3354eb7a6d7377d3e5374332e2760e0626d81a5075f76dccd96f981", 70),
	("switch-levels", "fire-l3-switch-levels.json", "367ac476d86a94f20197f2727da98052f8a8c8b1bbe206e18aaf121ff21e2166", 151),
	("gameplay", "fire-l3-gameplay.json", "cab34285739e865eb3aef89b0f4152144d8dd8f0520e248bc08772fe95076b0a", 30),
)

COIL_STEP_ORDER = (
	(1, 1), (2, 25), (3, 2), (4, 26), (5, 3), (6, 27), (7, 4), (8, 28),
	(9, 5), (10, 29), (11, 6), (12, 30), (13, 7), (14, 31), (15, 8), (16, 32),
	(17, 9), (18, 10), (19, 11), (20, 12), (21, 13), (22, 14), (23, 15), (24, 16),
	(25, 17), (26, 18), (27, 19), (28, 20), (29, 21), (30, 22),
)


def _slug(text: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")


def _sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def build_payload(root: Path = ROOT, raw_dir: Path | None = None) -> dict[str, Any]:
	named_outputs: dict[str, int] = {}
	for step, addr in COIL_STEP_ORDER:
		named_outputs[f"coil-{step:02d}-{_slug(ROM_SOLENOID_NAMES[addr])}"] = addr
	for lamp_no in range(1, 65):
		named_outputs[f"lamp-{lamp_no:02d}-{_slug(ROM_LAMP_NAMES[lamp_no])}"] = lamp_no

	raw_runs = []
	for key, fname, pinned_sha, pinned_snaps in RAW_RUN_SPECS:
		scen_path = root / f"tools/harness-scenarios/system-11/fire-{key}.json"
		scen = json.loads(scen_path.read_text(encoding="utf-8"))
		run_sha = pinned_sha
		snaps = pinned_snaps
		if raw_dir is not None:
			raw_path = raw_dir / fname
			run_sha = _sha256(raw_path)
			snaps = len(json.loads(raw_path.read_text(encoding="utf-8")).get("snapshots", []))
		raw_runs.append({
			"action_count": len(scen.get("actions", [])),
			"boot_wait_s": 0,
			"initial_switches": [],
			"name": key,
			"nvram_initialization": (
				"Empty state directory (factory initialization)."
				if key == "nvram-init"
				else "Fresh state directory holding only nvram/fire_l3.nv from the retained initialization run."
			),
			"scenario_path": f"tools/harness-scenarios/system-11/fire-{key}.json",
			"scenario_sha256": _sha256(scen_path),
			"self_test_pulses": 0,
			"sha256": run_sha,
			"snapshot_count": snaps,
			"watch_switches": scen.get("watch_switches", []),
		})

	return {
		"driver_ids": ["fire_l3"],
		"extractor": {"id": "fire-harness-runs", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": ["williams.fire.1987"],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game fire_l3 --rom-path <vpinmame-roms> --work-dir <run>/state --scenario tools/harness-scenarios/system-11/fire-<run>.json --output <run>.json",
			"emulator": {
				"binary": "pinmame64.dll",
				"built_from_revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
				"sha256": DLL_SHA256,
			},
			"game": "fire_l3",
			"observations": {
				"named_output_addresses": named_outputs,
				"runs": {
					"coil-test": {
						"note": "All 30 steps pulsed in order (A/C pairs 1/25..8/32, controlled 9-16, special 17-22) matching fire_u27.l3.",
					},
					"single-lamps": {
						"note": "All 64 steps blinked 1-to-1; lamp 51 displayed UL CORN BUILDIN, lamp 60 displayed NOT USED.",
					},
					"switch-levels": {
						"note": "56 of 64 matrix switches displayed names at public 1, plus flipper-column 82->24 (RITE LN CHANGE) and 84->23 (LEFT LN CHANGE); 8 addresses (33, 48, 51, 58, 61, 62, 63, 64) did not display during the 1.0 s hold window.",
					},
					"gameplay": {
						"note": "Closing sw 59 stopped Sol 9 (center ramp homing); Start enabled Sol 23 and pulsed Sol 2; flipper 84/82 synthesized 47/48 and 45/46; slingshots 61/62/57/58 pulsed special solenoids 19/20/21/22; sw 50 pulsed Sol 15; sw 53 pulsed Sol 6; sw 10 pulsed Sol 1.",
					},
				},
			},
			"raw_runs": raw_runs,
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "source.sha256 is SHA-256 of manifest.json written by tools/build_external_evidence_manifest.py.",
			"path": "external:pinmame-runtime-evidence/williams.fire.1987",
			"quality": "observed",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
			"sha256": MANIFEST_SHA256,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def main() -> None:
	raw_dir = Path(r"E:\_vpe-2025\pinmame-game-defs-working-dir\runtime-evidence\williams.fire.1987")
	payload = build_payload(ROOT, raw_dir if raw_dir.is_dir() else None)
	OUTPUT_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
	print(f"Wrote {OUTPUT_PATH} (sha256={_sha256(OUTPUT_PATH)})")


if __name__ == "__main__":
	main()
