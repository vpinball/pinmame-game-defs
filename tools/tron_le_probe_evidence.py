"""Derive the TRON: Legacy Limited Edition's target and light tube evidence from two retained harness runs.

``target-probe`` hits the four TRON targets twice, in the orders 2, 4, 1, 3 and 3, 1, 4, 2. A lamp blinks
until its own target is down, so the lamp that stops blinking after a hit belongs to that target.
``light-tube-test`` switches each colour that the ROM's own FIBER OPTIC LIGHT TUBE TEST names on and off.
Lamps 101 and 104 were still lit from the attract mode when the test opened; 104 stayed on through the
first colour, so a colour's lamp is the one that is lit while the colour is on and dark when it is off.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

EVIDENCE = Path("evidence/runtime/sam/tron-legacy-limited-edition-targets-and-light-tubes.json")
SCENARIOS = Path("tools/harness-scenarios/stern")
RETAINED = Path("stern/tron-legacy-limited-edition-2011/harness")
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
ROM_ARCHIVE_SHA = "7ae5392a3bf6f9a7d282bf3ca002eea00a84ffd8cf39ff9af2e77a75e0eac44b"
RUNS = ("target-probe", "light-tube-test")
CHANNELS = [(ramp, colour) for ramp in ("left", "right") for colour in ("red", "green", "blue")]
# A blinking lamp changes several times a second; one that is still for this long has stopped.
STILL_SECONDS = 1.5


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def targets_to_lamps(run: dict[str, Any]) -> dict[int, int]:
	"""The lamp that each target completes, which both passes must give alike."""
	hits = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "switch" and e["number"] in (1, 2, 3, 4) and e["state"] == 1]
	changes = {lamp: [e["time_s"] for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp] for lamp in (1, 2, 3, 4)}
	if [number for _, number in hits] != [2, 4, 1, 3, 3, 1, 4, 2]:
		raise ValueError("the targets were not hit in the scenario's two orders")

	def blinking(start: float, end: float) -> set[int]:
		return {lamp for lamp, times in changes.items() if any(start < time < end for time in times)}

	passes = []
	for one in (hits[:4], hits[4:]):
		found: dict[int, int] = {}
		for (time, number), (following, _) in zip(one, one[1:]):
			stopped = blinking(time - STILL_SECONDS, time) - blinking(following - STILL_SECONDS, following)
			if len(stopped) != 1:
				raise ValueError(f"target {number}: {sorted(stopped)} stopped blinking")
			found[number] = stopped.pop()
		rest = {1, 2, 3, 4} - set(found.values())
		found[one[-1][1]] = rest.pop()
		passes.append(found)
	if passes[0] != passes[1]:
		raise ValueError("the two passes disagree")
	return dict(sorted(passes[0].items()))


def light_tubes(run: dict[str, Any]) -> tuple[dict[str, int], list[dict[str, Any]]]:
	"""The one lamp that goes on and off with each colour, and the display while it is on."""
	by_label = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
	named, frames = {}, []
	for ramp, colour in CHANNELS:
		on, off = by_label[f"{ramp} ramp {colour} on"], by_label[f"{ramp} ramp {colour} off"]
		lit = set(on["active_lamps"]) - set(off["active_lamps"])
		if len(lit) != 1 or set(off["active_lamps"]) - set(on["active_lamps"]):
			raise ValueError(f"{ramp} {colour}: lamps {on['active_lamps']} on, {off['active_lamps']} off")
		named[f"{ramp}-ramp-{colour}"] = lit.pop()
		display = on["displays"][0]
		row = {name: "ON" if (ramp, colour) == name else "OFF" for name in CHANNELS}
		text = " / ".join(f"{side[0].upper()}. RAMP: " + " ".join(f"{tone[0].upper()}: {row[side, tone]}" for tone in ("red", "green", "blue")) for side in ("left", "right"))
		frames.append({"label": f"{ramp} ramp {colour} on", "display_index": 0, "interpreted_text": f"LIGHT TUBE TEST / {text} / USE -/+ OR 'SELECT' TO TEST", "nonzero_pixels": display["nonzero_pixels"],
			"pixel_sha256": display["pixel_sha256"], "active_solenoid_addresses": sorted(on["active_solenoids"])})
	if len(set(named.values())) != len(CHANNELS):
		raise ValueError("two colours share a lamp")
	return named, frames


def build(harness: Path) -> dict[str, Any]:
	runs = {name: load_json(harness / name / "run.json") for name in RUNS}
	for name, run in runs.items():
		if run["library_sha256"] != LIBRARY_SHA or run["game"] != "trn_174h" or run["failure"]:
			raise ValueError(f"{name}: not a complete run of the pinned library")
	named, frames = light_tubes(runs["light-tube-test"])
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["stern.tron-legacy-limited-edition.2011"], "driver_ids": ["trn_174h"],
		"extractor": {"id": "tools/tron_le_probe_evidence.py", "version": 1}, "switches": [], "outputs": [], "mechanisms": [], "states": [], "recreation_notes": [],
		"runtime": {
			"game": "trn_174h", "rom_archive_sha256": ROM_ARCHIVE_SHA,
			"command_template": "python tools/run_pinmame_harness.py --library <libpinmame> --game trn_174h --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario <scenario> --dmd-dir <external-dmd-dir> --ready-timeout 60 --boot-wait 1 --observe 1 --output <external-run.json>",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
			"raw_runs": [{"name": name, "sha256": sha(harness / name / "run.json"), "self_test_pulses": 0, "scenario_path": (scenario := SCENARIOS / f"tron-legacy-limited-edition-{name}.json").as_posix(), "scenario_sha256": sha(ROOT / scenario)} for name in RUNS],
			"observations": {"switch_to_lamp": {str(k): v for k, v in targets_to_lamps(runs["target-probe"]).items()}, "named_output_addresses": named, "diagnostic_snapshots": frames},
		},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"external:pinmame-review-artifacts/{RETAINED.as_posix()}", "sha256": sha(harness / RUNS[0] / "run.json"),
			"license": "NOASSERTION", "quality": "validated", "attribution": "Generated locally from PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	}


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-artifacts", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	data = canonical_bytes(build(args.review_artifacts / RETAINED))
	if not args.check:
		(ROOT / EVIDENCE).write_bytes(data)
	elif (ROOT / EVIDENCE).read_bytes() != data:
		raise SystemExit("the committed evidence differs from the retained runs")
	print(f"{EVIDENCE.as_posix()} {'is current' if args.check else 'written'}")
