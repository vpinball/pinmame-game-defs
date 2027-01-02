"""Reproduce the compact evidence of SlugFest's service tests, pitches, home runs and card dispenser runs.

Every number in a note is measured from the retained raw run, and every display text is a visual reading pinned to the
digest of the frame it was read from. Without the raw runs the committed file cannot be rebuilt, only validated.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.slugfest-l-1.1991"
OUTPUT_PATH = ROOT / "evidence/runtime/wpc-alpha/slugfest-mechanisms-and-service-tests.json"
RUN_DIRECTORY = f"{MACHINE_ID}/harness-2027"
MANIFEST_SHA256 = "a0c4112a21b4dd3bc6651aeb414f5e00b251c1a678d838c5d40c576691aeb2e1"
DLL_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "df2ef598bb12ca24e6a85415095e34ddcf1b0c4c454f8c513ed7148f4abf1ee6"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
RAMP_MOTOR, RAMP_OPTO, PITCH_OPTO, MAGNET, CARD_MOTOR, CARD_OPTO = 21, 55, 54, 2, 27, 23
PITCH_OUTPUTS = (22, 23, 24)
BUTTONS = {32: "Fast Ball", 33: "Changeup", 34: "Curve", 35: "Screw Ball"}

# run: scenario, options of the host model that differ from its defaults.
RUNS = {
	"gi-wiring": ("gi-wiring", ""),
	"ramp-two-openings": ("ramp-test", ""),
	"ramp-openings-swapped": ("ramp-test", "--ramp-windows 0.3-0.7,0.82-1"),
	"ramp-opto-clear": ("ramp-test", "--ramp-stuck clear"),
	"pitch-test": ("pitch-test", ""),
	"two-player-pitches": ("two-player-pitches", ""),
	"one-player-pitches": ("one-player-pitches", ""),
	"home-runs": ("home-runs", "--card-delay 0.5"),
	"dispenser-jam": ("dispenser-jam", ""),
	"pitch-opto-stuck": ("pitch-opto-stuck", "--pitch-stuck clear"),
}
# First digits of the frame digest and what the frame reads; the full digest is taken from the run.
READINGS: dict[str, dict[str, str]] = {
	"gi-wiring": {
		"4a9c96fd": "G.I. Infield Top / WHT-BRN BRN", "ad5bcebd": "G.I. Infield Top / P.F. J120-7 120-1", "f12b829d": "G.I. Infield Top / B.B. J121-7 121-1",
		"7da0eff0": "G.I. Infield Top / F110 5 AMP S.B.", "5046d25d": "G.I. Infield Top / DRIVER Q18",
		"7b36262b": "G.I. BackBox / WHT-ORN ORN", "54e81a3d": "G.I. BackBox / P.F. J120-8 120-2", "fa65c1ab": "G.I. BackBox / B.B. J121-8 121-2",
		"d62f79be": "G.I. BackBox / F109 5 AMP S.B.", "a2513a43": "G.I. BackBox / DRIVER Q10",
		"bff37513": "G.I. Pitch Lamps / WHT-YEL YEL", "6f28b035": "G.I. Pitch Lamps / P.F. J120-9 120-3", "5b39d1fd": "G.I. Pitch Lamps / B.B. J121-9 121-3",
		"68798d3f": "G.I. Pitch Lamps / F108 5 AMP S.B.", "3c05806c": "G.I. Pitch Lamps / DRIVER Q14",
		"99eb2ab7": "G.I. Outfield / WHT-GRN GRN", "a80643bb": "G.I. Outfield / P.F. J120-10 120-5", "3d7ecc98": "G.I. Outfield / B.B. J121-10 121-5",
		"caa1b4ee": "G.I. Outfield / F107 5 AMP S.B.", "e7deed77": "G.I. Outfield / DRIVER Q16",
		"004c64ac": "G.I. Infield Bot. / WHT-VIO VIO", "6fc73ed1": "G.I. Infield Bot. / P.F. J120-11 120-6", "53ddd4f7": "G.I. Infield Bot. / B.B. J121-11 121-6",
		"68d3bcf9": "G.I. Infield Bot. / F106 5 AMP S.B.", "e186d494": "G.I. Infield Bot. / DRIVER Q12",
	},
	"ramp-two-openings": {
		"65347959": "Move Ramp Down / T.12 RUNNING / OPTO BEAM UNBLOCKED", "2cffecf6": "Move Ramp Up / T.12 Moving / OPTO BEAM UNBLOCKED",
		"6a983461": "Move Ramp Up / T.12 RUNNING / OPTO BEAM UNBLOCKED", "a2ce15df": "Move Ramp Up / T.12 Moving / OPTO BEAM BLOCKED",
	},
	"ramp-openings-swapped": {
		"95d4beb0": "Error, Not Down / T.12 RUNNING / OPTO BEAM UNBLOCKED", "da012c46": "Error, Not Up / T.12 RUNNING / OPTO BEAM UNBLOCKED",
	},
	"ramp-opto-clear": {
		"95d4beb0": "Error, Not Down / T.12 RUNNING / OPTO BEAM UNBLOCKED", "da012c46": "Error, Not Up / T.12 RUNNING / OPTO BEAM UNBLOCKED",
	},
	"pitch-test": {
		"07d4dd70": "Fast / No Magnet / T.13 REPEAT / OPTO BEAM UNBLOCKED", "848ffd97": "Fast / Magnet / T.13 REPEAT / OPTO BEAM UNBLOCKED",
		"f5bdb11d": "Med.+Slow/No Mag. / T.13 Pitching / OPTO BEAM BLOCKED", "b2342af8": "Med.+Slow/ Mag. / T.13 REPEAT / OPTO BEAM UNBLOCKED",
		"055b8a20": "Med. / No Magnet / T.13 REPEAT / OPTO BEAM UNBLOCKED", "d0f40d58": "Med. / Magnet / T.13 REPEAT / OPTO BEAM UNBLOCKED",
		"0ccb314b": "Slow / No Magnet / T.13 Pitching / OPTO BEAM BLOCKED", "024bb74f": "Slow / Magnet / T.13 REPEAT / OPTO BEAM UNBLOCKED",
	},
	"one-player-pitches": {
		"180a3998": "INNING / RUNS 0 / SCORE 0 / IVAN GOLDAROUN 0-0", "ce4ac0eb": "INNING 1 / VISITOR 0 / RUNS 0 / SCORE 0 / IVAN GOLDAROUN 0-0",
		"e124bdbf": "INNING 1 / VISITOR 0 / RUNS 0 / SCORE 0 / JACQUE HITCH 0-0", "99ebcfd1": "INNING / RUNS 0 / SCORE 0 / JACQUE HITCH 0-0",
	},
	"home-runs": {
		"9a56ac42": "HOME RUN", "a861ef0b": "INNING 1 / VISITOR 1 / RUNS 1 / SCORE 103,160 / WILLIE BONNILLIE 0-0", "1079f485": "HOME RUN",
		"2591e102": "INNING 1 / VISITOR 2 / RUNS 2 / SCORE 156,320 / BALLS 0 STRIKES 0 OUTS 0",
	},
	"dispenser-jam": {"0eb31787": "INNING / RUNS 1 / SCORE 103,160 / PRESS ANY PITCH BUTTON", "add95a59": "INNING / RUNS 1 / SCORE 103,160 / PRESS ANY PITCH BUTTON"},
}


def _sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def pulses(raw: dict[str, Any], output: int, after: float = 60.0) -> list[tuple[float, float]]:
	"""On and off time of every pulse of one solenoid after the machine has left its start-up screens."""
	found, start = [], None
	for event in raw["events"]:
		if event["event"] != "solenoid" or event["number"] != output or event["time_s"] < after:
			continue
		if event["state"] and start is None:
			start = event["time_s"]
		elif not event["state"] and start is not None:
			found.append((start, event["time_s"]))
			start = None
	return found


def opto_edges(raw: dict[str, Any], opto: int, state: int) -> list[float]:
	return [event["time_s"] for event in raw["events"] if event["event"].startswith("host_") and event["number"] == opto and event["state"] == state]


def span(values: list[float], digits: int = 2) -> str:
	low, high = round(min(values), digits), round(max(values), digits)
	return f"{low:.{digits}f} s" if low == high else f"{low:.{digits}f}-{high:.{digits}f} s"


def pitches(raw: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each pitch: motor circuits that ran, and the stop and the magnet measured from the opto's return to clear."""
	runs: dict[float, dict[str, Any]] = {}
	for output in PITCH_OUTPUTS:
		for start, stop in pulses(raw, output):
			key = next((known for known in runs if abs(known - start) < 0.05), start)
			runs.setdefault(key, {"start": start, "stop": stop, "circuits": set()})["circuits"].add(output)
	clears, magnets = opto_edges(raw, PITCH_OPTO, 0), pulses(raw, MAGNET)
	buttons = [(event["time_s"], event["number"]) for event in raw["events"] if event["event"] == "switch" and event.get("state") == 1 and event["number"] in BUTTONS]
	result = []
	for key in sorted(runs):
		pitch = runs[key]
		cleared = [time for time in clears if pitch["start"] < time <= pitch["stop"]]
		magnet = [item for item in magnets if pitch["start"] < item[0] < pitch["stop"] + 0.5]
		pitch["circuits"] = tuple(sorted(pitch["circuits"]))
		pitch["run"] = pitch["stop"] - pitch["start"]
		pitch["stop_after_clear"] = pitch["stop"] - cleared[-1] if cleared else None
		pitch["magnet"] = (magnet[0][0] - cleared[-1], magnet[0][1] - magnet[0][0]) if magnet and cleared else None
		pitch["button"] = next((number for time, number in reversed(buttons) if time < pitch["start"]), None)
		result.append(pitch)
	return result


def circuits(pitch: dict[str, Any]) -> str:
	return "+".join(str(number) for number in pitch["circuits"]) + (" with magnet 2" if pitch["magnet"] else " without the magnet")


def _switch_times(raw: dict[str, Any], number: int) -> list[float]:
	return [event["time_s"] for event in raw["events"] if event["event"] == "switch" and event["number"] == number and event.get("state") == 1]


def _ramp_note(raw: dict[str, Any]) -> str:
	moves = pulses(raw, RAMP_MOTOR, 70)
	clears = opto_edges(raw, RAMP_OPTO, 0)
	text = f"{len(moves)} complete ramp moves, motor 21 on for {span([stop - start for start, stop in moves])} each."
	after = [stop - max(time for time in clears if time <= stop) for start, stop in moves if any(start < time <= stop for time in clears)]
	return text + (f" It stopped {span(after)} after opto 55 had cleared." if len(after) == len(moves) else " Opto 55 never changed.")


def _openings(raw: dict[str, Any], after: float) -> list[tuple[float, str]]:
	"""Stop time of every ramp move with the opening of the default cam in which it stopped."""
	clears = [(event["time_s"], event["phase"]) for event in raw["events"] if event["event"] == "host_cam_feedback" and event["number"] == RAMP_OPTO and not event["state"]]
	found = []
	for start, stop in pulses(raw, RAMP_MOTOR, after):
		phase = [phase for time, phase in clears if start < time <= stop][-1]
		found.append((stop, "short" if 0.45 < phase < 0.6 else "long" if phase < 0.3 else "other"))
	return found


def _ramp_ends(raw: dict[str, Any]) -> str:
	names = {digest: text.split(" / ")[0] for digest, text in READINGS["ramp-two-openings"].items() if "RUNNING" in text}
	shown = [(snapshot["time_s"], names[snapshot["displays"][0]["pixel_sha256"][:8]]) for snapshot in raw["snapshots"] if snapshot["displays"][0]["pixel_sha256"][:8] in names]
	ends = {(next(name for time, name in shown if time > stop), opening) for stop, opening in _openings(raw, 70) if any(time > stop for time, _ in shown)}
	if ends != {("Move Ramp Down", "short"), ("Move Ramp Up", "long")}:
		raise ValueError(f"ramp moves ended elsewhere: {sorted(ends)}")
	return " Every Move Ramp Down stopped in the short opening and every Move Ramp Up in the long one."


def _pitch_notes(raw: dict[str, Any], *, by_button: bool) -> str:
	thrown = pitches(raw)
	groups: dict[str, list[dict[str, Any]]] = {}
	for pitch in thrown:
		name = f"{BUTTONS[pitch['button']]} button {pitch['button']}: " if by_button else ""
		groups.setdefault(name + circuits(pitch), []).append(pitch)
	listed = "; ".join(f"{name} ({len(items)})" for name, items in groups.items())
	magnets = [pitch["magnet"] for pitch in thrown if pitch["magnet"]]
	return (f"{len(thrown)} pitches: {listed}. The motor stopped {span([pitch['stop_after_clear'] for pitch in thrown])} after opto 54 had cleared. "
	        f"The magnet came on {span([start for start, _ in magnets])} after the opto had cleared and stayed on for {span([on for _, on in magnets])}.")


def _card_note(raw: dict[str, Any]) -> str:
	cards = [time for time in opto_edges(raw, CARD_OPTO, 1)]
	motor = pulses(raw, CARD_MOTOR)
	knocks = pulses(raw, 7)
	homers = [(number, _switch_times(raw, number)[0]) for number in (62, 61)]
	up, down = pulses(raw, RAMP_MOTOR)
	if [opening for _, opening in _openings(raw, 60)] != ["long", "short"]:
		raise ValueError("the ramp did not rise for the Pinch Hit and fall after the home run")
	return (f"Grandstand opto 62 with the ramp down and 61 after a Pinch Hit each read HOME RUN and dispensed two cards: {len(motor)} runs of motor 27 and {len(cards)} cards past opto 23. "
	        f"The first run began {span([min(start for start, _ in motor if start > time) - time for _, time in homers])} after the grandstand opto. "
	        f"The motor stopped {span([min(stop for _, stop in motor if stop > time) - time for time in cards])} after the card reached opto 23, and knocker 7 struck once per card ({len(knocks)}). "
	        f"Pinch Hit 31 ran ramp motor 21 {span([up[0] - _switch_times(raw, 31)[0]])} after the press, up to the long opening; the home run that followed ran it on to the short one, {span([down[0] - homers[1][1]])} after the grandstand opto. "
	        f"Coil 1 came on {span([start - time for (start, _), time in zip(pulses(raw, 1), _switch_times(raw, 26))])} after bat button 26 for {span([stop - start for start, stop in pulses(raw, 1)])}.")


def _jam_note(raw: dict[str, Any]) -> str:
	press = _switch_times(raw, 28)[0]
	tries = pulses(raw, CARD_MOTOR)
	first, second = [item for item in tries if item[0] < press], [item for item in tries if item[0] > press]
	pauses = [after[0] - before[1] for group in (first, second) for before, after in zip(group, group[1:])]
	lamp = [item for item in pulses(raw, 28) if item[0] < press]
	return (f"No card ever passed opto 23. Motor 27 tried {len(first)} times, {span([stop - start for start, stop in tries])} on and {span(pauses)} apart; no knock followed. "
	        f"Lamp 28 then came on {span([lamp[0][0] - first[-1][1]])} after the last try and flashed until the Unjammed button was pressed. "
	        f"Button 28 started {len(second)} more tries {span([second[0][0] - press])} after the press. The game went on all the while.")


def _stuck_note(raw: dict[str, Any]) -> str:
	runs = [stop - start for output in PITCH_OUTPUTS for start, stop in pulses(raw, output)]
	if len(runs) != 1 or pulses(raw, MAGNET):
		raise ValueError("the run with a stuck pitch opto shows more than one unfinished pitch")
	return f"Opto 54 was held clear. The pitch motor ran for {span(runs)} and stopped without having seen the cam. No magnet pulse and no second try followed in the rest of the run."


def notes(raw: dict[str, dict[str, Any]]) -> dict[str, dict[str, str]]:
	model = "The cam, its openings and its speed are inputs of the host model, not measurements of the factory part."
	return {
		"gi-wiring": {"note": "T.6 with Start held on each circuit prints wires, playfield and backbox connector pins, fuse and driver of all five strings."},
		"ramp-two-openings": {"note": "A cam with one long and one short opening per turn, the blocked part after the long one being the shorter (0.18 and 0.40 of a turn). "
		                      + _ramp_note(raw["ramp-two-openings"]) + _ramp_ends(raw["ramp-two-openings"]) + " No error was shown.", "limitation": model},
		"ramp-openings-swapped": {"note": "The same openings with the two blocked parts exchanged. " + _ramp_note(raw["ramp-openings-swapped"]) + " Every move ended in Error, Not Down or Error, Not Up.", "limitation": model},
		"ramp-opto-clear": {"note": _ramp_note(raw["ramp-opto-clear"]) + " Every move ended in Error, Not Down or Error, Not Up.", "limitation": model},
		"pitch-test": {"note": "T.13. " + _pitch_notes(raw["pitch-test"], by_button=False), "limitation": model},
		"two-player-pitches": {"note": "Two-player game. " + _pitch_notes(raw["two-player-pitches"], by_button=True), "limitation": model},
		"one-player-pitches": {"note": "One-player game, the same button for every pitch. " + _pitch_notes(raw["one-player-pitches"], by_button=False), "limitation": model},
		"home-runs": {"note": _card_note(raw["home-runs"]), "limitation": "The host model passed a card 0.5 s after the motor had started. " + model},
		"dispenser-jam": {"note": _jam_note(raw["dispenser-jam"]), "limitation": "The dispenser was absent, which the ROM cannot tell from a jam."},
		"pitch-opto-stuck": {"note": _stuck_note(raw["pitch-opto-stuck"]), "limitation": model},
	}


def build_payload(folder: Path) -> dict[str, Any]:
	"""The evidence, rebuilt from the retained runs."""
	raw, raw_runs, snapshots = {}, [], []
	for name, (scenario, options) in RUNS.items():
		path = folder / f"{name}.json"
		run = raw[name] = load_json(path)
		scenario_path = f"tools/harness-scenarios/wpc-alpha/sf-{scenario}.json"
		if run["failure"] is not None or run["library_sha256"] != DLL_SHA256 or run["scenario"]["sha256"] != _sha256(ROOT / scenario_path):
			raise ValueError(f"SlugFest run {name} failed or belongs to another scenario or library")
		if run["host_model"]["implementation_sha256"] != _sha256(ROOT / "tools/slugfest_mechanism_probe.py"):
			raise ValueError(f"SlugFest run {name} used another host model")
		raw_runs.append({
			"action_count": len(run["steps"]), "boot_wait_s": 45, "initial_switches": run["initial_switches"], "name": name,
			"nvram_initialization": "Empty state directory (factory initialization)." + (f" Host model options: {options}." if options else " Host model defaults."),
			"scenario_path": scenario_path, "scenario_sha256": run["scenario"]["sha256"], "self_test_pulses": 0, "sha256": _sha256(path),
			"snapshot_count": len(run["snapshots"]), "watch_switches": load_json(ROOT / scenario_path)["watch_switches"],
		})
		wanted = dict(READINGS.get(name, {}))
		for snapshot in run["snapshots"]:
			display = snapshot["displays"][0]
			text = wanted.pop(display["pixel_sha256"][:8], None)
			if text:
				snapshots.append({"label": f"{name}: {snapshot['label']}", "display_index": 0, "pixel_sha256": display["pixel_sha256"],
				                  "interpreted_text": text, "active_solenoid_addresses": snapshot["active_solenoids"]})
		if wanted:
			raise ValueError(f"SlugFest run {name} lacks the frames read as {sorted(wanted.values())}")
	return {
		"driver_ids": ["sf_l1"], "extractor": {"id": "slugfest-mechanism-runs", "version": 1}, "format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID], "mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": "python -B tools/slugfest_mechanism_probe.py --library <pinned-pinmame64.dll> --game sf_l1 --rom-path <authorized-read-only-roms> --work-dir <new-empty-state> --boot-wait 45 --observe 2 --scenario tools/harness-scenarios/wpc-alpha/sf-<scenario>.json [host model options] --dmd-dir <retained-dmd> --output <run>.json",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": DLL_SHA256},
			"game": "sf_l1", "observations": {"diagnostic_snapshots": snapshots, "runs": notes(raw)},
			"raw_runs": raw_runs, "rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Williams sf_l1 firmware; PinMAME contributors; visual frame transcription", "kind": "runtime_scenario",
			"license": "BSD-3-Clause (harness/emulator); ROM bytes and full traces not redistributed",
			"manifest_algorithm": "source.sha256 is SHA-256 of manifest.json written by tools/build_external_evidence_manifest.py.",
			"path": f"review-artifacts/{RUN_DIRECTORY}", "quality": "observed", "repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION, "sha256": MANIFEST_SHA256,
		},
		"states": [], "switches": [], "version": 1,
	}


def verify(review_root: Path) -> None:
	"""Rebuild the committed evidence from the retained runs."""
	folder = review_root / RUN_DIRECTORY
	if check_manifest(folder, "sf_l1") != MANIFEST_SHA256:
		raise ValueError("retained SlugFest mechanism runs changed")
	if build_payload(folder) != load_json(OUTPUT_PATH):
		raise ValueError("SlugFest mechanism evidence does not follow from the retained runs")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("review_root", type=Path)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	if args.check:
		verify(args.review_root)
	else:
		write_json(OUTPUT_PATH, build_payload(args.review_root / RUN_DIRECTORY))
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
