"""Summarize the retained Rollergames harness runs into compact runtime evidence.

Reads the raw ``pinmame-harness-run`` records under the working root's
``review-artifacts/rollergames-1990/runtime/`` (written by ``tools/run_pinmame_harness.py`` with the
pinned library; every set's initialization run starts from an empty state directory and every other
run of that set from a new state directory holding only that initialization run's NVRAM), checks that
every run succeeded on the pinned emulator binary with an unchanged committed scenario, and writes:

* ``evidence/runtime/system-11/rollergames-l2-service-tests.json``: the rollr_l2 Coil Test, Single
  Lamps and Switch Levels names;
* ``evidence/runtime/system-11/rollergames-<set>-service-tests.json`` for each other local rollr_*
  set: the same three tests, compared address by address with rollr_l2, except rollr_ex, whose
  record notes the display text its boot and its stopped Switch Levels walk show.

Display text is decoded from the raw sixteen-segment values of the two alphanumeric rows: the low
fifteen bits are the glyph and bit 15 is the period; the ROM draws the numeral 1 as 0x0006 and uses
one glyph for 0 and O and one for 5 and S, which the decoder writes as O and S. A Coil Test step is the
upper- and lower-row text 0.3 s after the step's output rises (the ROM writes a controlled or special
step's name just after the pulse); its number in the evidence is its position in the observed sequence,
and the lower row carries the ROM's own step designator. A Single Lamps step is the upper-row text shown longest between two Start
presses; a Switch Levels step is the snapshot taken while the address is held. Every number written is
recomputed from the raw runs, and ``--check`` refuses any drift.

    python tools/rollergames_runtime_evidence.py            # write
    python tools/rollergames_runtime_evidence.py --check    # re-derive and compare, write nothing
The German rollr_g3 runs were made later and stand in a folder of their own with its own manifest,
``review-artifacts/williams.rollergames.1990/runtime-g3/``. That set's test titles are German.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from run_pinmame_harness import SEGMENT_16_CHARACTERS  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_external_evidence_manifest", TOOLS / "build_external_evidence_manifest.py")
manifests = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(manifests)

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
MACHINE_ID = "williams.rollergames.1990"
GAME = "rollr_l2"
VARIANT_GAMES = ("rollr_p2", "rollr_e1", "rollr_l3", "rollr_ta2")
GERMAN_GAMES = ("rollr_g3",)
# rollr_ex boots to a U26 ROM FAILURE report and its Advance walk enters the audits, not the tests, so its Switch Levels
# run stops at the walk; only its boot and walk display text is summarized.
BOOT_ONLY_GAMES = ("rollr_ex",)
BOOT_ONLY_FAILURE = ("switch-levels", "locate SWITCH LEVELS")
STABLE_TEXT_S = 0.5
ROM_ARCHIVE_SHA256 = {
	"rollr_l2": "e745ec886c2d5e45eeaf76f0ef75c8445bdb1de32275df94d1996ea185d843bb",
	"rollr_p2": "f2b02d870d2787d7e4e83cb1fe4db59f1f336b193a32be29124ec114cffb2106",
	"rollr_e1": "a198df93bcf0d74013bd9b6b3b4e7916b55a1329d520354fb696f49b854a609d",
	"rollr_ex": "efd06af8769c0176c26832633a918dd729ce8b47c5189447d8c0f2882863f4a2",
	"rollr_l3": "04cc9294f936cb89ce136df89d46beb7917d54207f4a5dd706ce0195c696f680",
	"rollr_g3": "24a1de457e9399247135e79b52f65334f239a602628ea9750e3da9ba6a849666",
	"rollr_ta2": "1e6110061dc67c314634fb4fe5dfc438ae88e4fe9ed0f776fb0df5d197cc4168",
}
SCENARIO_DIRECTORY = "tools/harness-scenarios/system-11"
RUN_DATE = "20261127"
RUNTIME_RELATIVE = Path("rollergames-1990/runtime")
GERMAN_RUN_DATE = "20261225"
GERMAN_RUNTIME_RELATIVE = Path("williams.rollergames.1990/runtime-g3")
MANIFEST_ALGORITHM = (
	"source.sha256 is SHA-256 of manifest.json's exact bytes. manifest.json is compact canonical JSON with sorted keys, "
	"separators=(',', ':'), ensure_ascii=False, plus one LF, of {files: [{path, sha256, size}], format: "
	"'pinmame-external-evidence-manifest', game, version: 1}; files lists every file under source.path recursively (the raw "
	"run JSON and log of every run, and every state-directory file including the inherited and written NVRAM) except "
	"manifest.json and manifest.sha256, sorted by POSIX relative path. tools/build_external_evidence_manifest.py writes and "
	"re-checks it."
)
COMMAND_TEMPLATE = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <set> --rom-path <vpinmame-roms> "
	"--work-dir <new-state-directory> --scenario tools/harness-scenarios/system-11/rollr-<name>.json --boot-wait 0 "
	"--ready-timeout 30 --handle-mechanics 0 --output <external-run.json>. Each set's initialization run "
	"(rollr-nvram-init.json) starts from an empty state directory; every other run of that set starts from a new state "
	"directory holding only that run's NVRAM. Diagnostic scenarios wait 8 s, set Manual-Down (-6 = 0), pulse Advance (-7) "
	"to enter the tests, set Auto-Up (-6 = 1) and pulse Advance until the checkpoint text is displayed."
)
TITLES = {"coil-test": "COIL TEST", "single-lamps": "SINGLE LAMPS", "switch-levels": "SWITCH LEVELS"}
GERMAN_TITLES = {"coil-test": "SPULEN TEST", "single-lamps": "EINZEL LAMPEN", "switch-levels": "GESCHLO. KONTAKT"}
INIT_RUN = "init"
RUN_NAMES = ("init", "coil-test", "single-lamps", "switch-levels")
ROM_GLYPHS = {0x0006: "1"}
NAME_DELAY_S = 0.3
# The ROM's font draws 0 and 5 as O and S, so a designator on the lower row reads "O4 1S" for test 04, step 15.
DIGIT_FOLD = str.maketrans("OS", "05")


def working_root() -> Path:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is required: the raw runs live under the working root's review-artifacts")
	return Path(value).expanduser().resolve()


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def set_name(game: str) -> str:
	return game.split("_", 1)[1]


def evidence_path(game: str) -> Path:
	return ROOT / f"evidence/runtime/system-11/rollergames-{set_name(game)}-service-tests.json"


def scenario_name(game: str, name: str) -> str:
	if name == INIT_RUN:
		return "nvram-init"
	return f"{name}-german" if game in GERMAN_GAMES else name


def run_date(game: str) -> str:
	return GERMAN_RUN_DATE if game in GERMAN_GAMES else RUN_DATE


def runtime_relative(game: str) -> Path:
	return GERMAN_RUNTIME_RELATIVE if game in GERMAN_GAMES else RUNTIME_RELATIVE


def title(game: str, name: str) -> str:
	return (GERMAN_TITLES if game in GERMAN_GAMES else TITLES)[name]


def decode_alpha(values: list[int]) -> str:
	text = []
	for value in values:
		glyph = ROM_GLYPHS.get(value & 0x7FFF, SEGMENT_16_CHARACTERS.get(value & 0x7FFF))
		text.append(("?" if value & 0x7FFF else " ") if glyph is None else glyph)
		if value & 0x8000:
			text.append(".")
	return "".join(text)


def normalized(text: str) -> str:
	return " ".join(text.split())


def designator_number(text: str, test: int) -> int:
	"""The step number a lower row such as "O4 1S" shows after the test number."""
	match = re.fullmatch(rf"O{test} ([0-9OS]{{2}})", text)
	if match is None:
		raise RuntimeError(f"lower row {text!r} is not a test {test:02d} designator")
	return int(match.group(1).translate(DIGIT_FOLD))


def run_file(runtime: Path, game: str, name: str) -> Path:
	return runtime / f"{set_name(game)}-{name}-{run_date(game)}.json"


def load_run(runtime: Path, game: str, name: str, expected_failure: str | None = None) -> dict[str, Any]:
	run = json.loads(run_file(runtime, game, name).read_text(encoding="utf-8"))
	failure = run.get("failure")
	if run.get("game") != game or (failure.get("label") if failure else None) != expected_failure:
		raise RuntimeError(f"{game} {name}: not a successful run" if expected_failure is None else f"{game} {name}: did not stop at {expected_failure!r}")
	if run.get("library_sha256") != LIBRARY_SHA256:
		raise RuntimeError(f"{game} {name}: not produced by the pinned library")
	scenario = ROOT / SCENARIO_DIRECTORY / f"rollr-{scenario_name(game, name)}.json"
	if run["scenario"]["sha256"] != sha256(scenario):
		raise RuntimeError(f"{game} {name}: scenario drift against {scenario}")
	return run


def row_timeline(run: dict[str, Any], index: int) -> list[tuple[float, str]]:
	timeline = []
	for event in run["events"]:
		if event["event"] == "display" and event.get("index") == index and isinstance(event.get("segments"), list):
			timeline.append((event["time_s"], normalized(decode_alpha(event["segments"]))))
	return timeline


def upper_timeline(run: dict[str, Any]) -> list[tuple[float, str]]:
	return row_timeline(run, 0)


def text_at(timeline: list[tuple[float, str]], time: float) -> str:
	current = ""
	for at, text in timeline:
		if at > time:
			break
		current = text
	return current


def longest_text(timeline: list[tuple[float, str]], start: float, end: float) -> str:
	durations: dict[str, float] = {}
	current = text_at(timeline, start)
	at = start
	for when, text in timeline:
		if when <= start:
			continue
		if when >= end:
			break
		durations[current] = durations.get(current, 0.0) + (when - at)
		current, at = text, when
	durations[current] = durations.get(current, 0.0) + (end - at)
	return max(sorted(durations), key=lambda text: durations[text])


def solenoid_spans(run: dict[str, Any]) -> dict[int, list[tuple[float, float | None]]]:
	open_at: dict[int, float] = {}
	spans: dict[int, list[tuple[float, float | None]]] = {}
	for event in run["events"]:
		if event["event"] != "solenoid":
			continue
		number, time = event["number"], round(event["time_s"], 3)
		if event["state"]:
			open_at.setdefault(number, time)
		elif number in open_at:
			spans.setdefault(number, []).append((open_at.pop(number), time))
	for number, time in open_at.items():
		spans.setdefault(number, []).append((time, None))
	return spans


def service_pulses(run: dict[str, Any]) -> int:
	"""Advance presses: every write of 1 to public -7 in the raw events, a stopped search's presses included.

	A run that completed must press exactly as often as its recorded steps say.
	"""
	presses = sum(1 for event in run["events"] if event["event"] == "switch" and event["number"] == -7 and event["state"] == 1)
	if run.get("failure") is None:
		planned = 0
		for step in run["steps"]:
			if step.get("type") == "pulse" and step.get("switch") == -7:
				planned += 1
			elif step.get("type") == "pulse_until_display" and step.get("switch") == -7:
				planned += step["pulses"]
		if presses != planned:
			raise RuntimeError(f"{run['game']}: {presses} Advance presses in the events, {planned} in the steps")
	return presses


def checkpoints(run: dict[str, Any]) -> list[dict[str, Any]]:
	return [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]}
	        for step in run["steps"] if step.get("type") == "pulse_until_display"]


def coil_rises(run: dict[str, Any]) -> list[tuple[float, int, str, str]]:
	timeline, lower = upper_timeline(run), row_timeline(run, 1)
	begin = next(at for at, text in timeline if text == title(run["game"], "coil-test"))
	return [
		(event["time_s"], event["number"], text_at(timeline, event["time_s"] + NAME_DELAY_S), text_at(lower, event["time_s"] + NAME_DELAY_S))
		for event in run["events"]
		if event["event"] == "solenoid" and event["state"] and event["time_s"] > begin and event["number"] != 23
	]


def coil_test(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each first-cycle coil-test step: the address that rises, its rise time, the upper-row name and the lower-row designator.

	The test repeats its cycle, and the second pass must repeat the first.
	"""
	steps = []
	for time, number, text, designator in coil_rises(run):
		# The A/C select relay (12) is energized ahead of every C-side step; it is a step of its own only where the ROM names it.
		if number == 12 and text != "A/C SELECT":
			continue
		steps.append({"address": number, "display": text, "designator": designator, "time_s": round(time, 3)})
	period = next(index for index in range(1, len(steps)) if steps[index]["address"] == steps[0]["address"] and index > 2)
	first, second = steps[:period], steps[period:2 * period]
	if [step["address"] for step in first] != [step["address"] for step in second]:
		raise RuntimeError("coil test second cycle differs from the first")
	if [(step["display"], step["designator"]) for step in first] != [(step["display"], step["designator"]) for step in second]:
		raise RuntimeError("coil test second cycle names differ from the first")
	return [
		{"position": index, "address": step["address"], "display": step["display"], "designator": step["designator"], "time_s": step["time_s"]}
		for index, step in enumerate(first, start=1)
	]


def relay_held(run: dict[str, Any], steps: list[dict[str, Any]]) -> list[int]:
	"""Addresses whose whole first-cycle coil-test pulse lies inside one energized span of the A/C relay (12).

	Every C-side step 25-32 must lie wholly inside such a span, no A-side step 1-8 may overlap one, and the relay's
	own A/C SELECT step must be a pulse that no other output overlaps (the game-on output 23 aside).
	"""
	spans = solenoid_spans(run)
	relay = spans.get(12, [])
	end_of_run = float("inf")

	def interval(step: dict[str, Any]) -> tuple[float, float]:
		start, end = next(span for span in spans[step["address"]] if span[0] == step["time_s"])
		return start, end_of_run if end is None else end

	def overlaps(a: tuple[float, float], b: tuple[float, float | None]) -> bool:
		return a[0] < (end_of_run if b[1] is None else b[1]) and b[0] < a[1]

	own = [step for step in steps if step["address"] == 12]
	if len(own) != 1 or own[0]["display"] != "A/C SELECT":
		raise RuntimeError("the coil test has no single A/C SELECT step of its own")
	own_span = interval(own[0])
	for number, number_spans in spans.items():
		if number not in (12, 23) and any(overlaps(own_span, span) for span in number_spans):
			raise RuntimeError(f"output {number} is on during the A/C relay's own step")
	held = []
	for step in steps:
		if step["address"] == 12:
			continue
		pulse = interval(step)
		if any(start <= pulse[0] and pulse[1] <= (end_of_run if end is None else end) for start, end in relay):
			held.append(step["address"])
		elif step["address"] in range(25, 33):
			raise RuntimeError(f"C-side step {step['address']} is not wholly inside an A/C relay span")
		if step["address"] in range(1, 9) and any(overlaps(pulse, span) for span in relay):
			raise RuntimeError(f"A-side step {step['address']} overlaps an A/C relay span")
	return held


def single_lamps(run: dict[str, Any]) -> list[dict[str, Any]]:
	timeline, lower = upper_timeline(run), row_timeline(run, 1)
	presses = [event["time_s"] for event in run["events"] if event["event"] == "switch" and event.get("number") == 3 and event.get("state") == 1]
	steps = [step for step in run["steps"] if step.get("label", "").startswith(("Start: step to designator", "first lamp"))]
	heading = title(run["game"], "single-lamps")
	shown_at = next(at for at, text in timeline if text == heading)
	# The first lamp's window starts when the test title gives way to the first lamp name.
	begin = next(at for at, text in timeline if at > shown_at and text != heading)
	bounds = [begin] + presses
	pairs = []
	for index, step in enumerate(steps):
		planned = 1 if step["label"].startswith("first lamp") else int(step["label"].rsplit(" ", 1)[1])
		start, end = bounds[index] + 0.3, bounds[index + 1]
		shown = longest_text(lower, start, end)
		designator = designator_number(shown, 4)
		if designator != planned:
			raise RuntimeError(f"single lamps step {planned} shows designator {shown!r}")
		events = [event for event in run["events"] if event["event"] == "lamp" and start <= event["time_s"] < end]
		blinked = sorted({event["number"] for event in events})
		if blinked != [designator] or {event["state"] for event in events} != {0, 1}:
			raise RuntimeError(f"single lamps designator {designator} blinked {blinked} without going both on and off")
		pairs.append({"designator": designator, "address": designator, "display": longest_text(timeline, start, end), "lower": shown})
	if [pair["designator"] for pair in pairs] != list(range(1, 65)):
		raise RuntimeError("single lamps did not step through designators 01-64")
	return pairs


def switch_levels(run: dict[str, Any]) -> list[dict[str, Any]]:
	results = []
	for step in run["steps"]:
		label = step.get("label", "")
		if not label.startswith("hold public switch"):
			continue
		address = int(label.rsplit(" ", 1)[1])
		snapshot = next(item for item in run["snapshots"] if item.get("label") == label + " (held)")
		rows = {display["index"]: normalized(decode_alpha(display["segments"])) for display in snapshot["displays"] if display["index"] in (0, 1)}
		results.append({"address": address, "upper": rows.get(0, ""), "lower": rows.get(1, "")})
	return results


def slug(text: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def raw_entry(runtime: Path, game: str, name: str, run: dict[str, Any]) -> dict[str, Any]:
	init_nv = sha256(runtime / f"{set_name(game)}-{INIT_RUN}-{run_date(game)}" / "nvram" / f"{game}.nv")
	entry: dict[str, Any] = {
		"name": name,
		"sha256": sha256(run_file(runtime, game, name)),
		"scenario_path": f"{SCENARIO_DIRECTORY}/rollr-{scenario_name(game, name)}.json",
		"scenario_sha256": run["scenario"]["sha256"],
		"action_count": run["scenario"]["action_count"],
		"watch_switches": run["watch_switches"],
		"self_test_pulses": service_pulses(run),
		"boot_wait_s": 0,
		"snapshot_count": len(run["snapshots"]),
		"nvram_initialization": (
			f"Fresh empty state directory; this is the one retained {game} initialization run, whose nvram/{game}.nv is the "
			f"only state any later {game} run inherits."
			if name == INIT_RUN
			else f"Fresh state directory holding only nvram/{game}.nv (SHA-256 {init_nv}) from the retained {game} initialization run."
		),
	}
	if run["initial_switches"]:
		entry["initial_switches"] = [{"switch": item["switch"], "state": item["state"]} for item in run["initial_switches"]]
	return entry


def service_observations(run: dict[str, Any], name: str) -> tuple[dict[str, Any], dict[str, int], list[Any]]:
	"""The observation for a Coil, Single Lamps or Switch Levels run, its named addresses and its raw pairing."""
	spans = solenoid_spans(run)
	observation: dict[str, Any] = {"solenoid_addresses_seen": sorted(spans), "diagnostic_checkpoints": checkpoints(run)}
	named: dict[str, int] = {}
	if name == "coil-test":
		timed = coil_test(run)
		held = relay_held(run, timed)
		steps = [{key: value for key, value in step.items() if key != "time_s"} for step in timed]
		for step in steps:
			named[f"coil-position-{step['position']:02d}-{slug(step['display'])}"] = step["address"]
		observation.update({
			"ordered_solenoid_on_sequence": [step["address"] for step in steps],
			"note": (
				f"Advance walk to {title(run['game'], name)} (lower display 05), which repeats a cycle of {len(steps)} named steps; the run captures "
				"two passes and the start of a third, and the first two passes are compared and identical. "
				"Position in the observed sequence:address = upper display / lower display 0.3 s after the rise; the lower row "
				"carries the ROM's own step designator after the test number 05: "
				+ "; ".join(f"{s['position']}:{s['address']} = {s['display']} / {s['designator']}" for s in steps)
				+ f". The A/C select relay (12) is energized before each C-side step. In the first pass, the whole pulse of {', '.join(map(str, held))} "
				"lies inside one of its energized spans, no output but the game-on output 23 is on during its own A/C SELECT step, "
				"and no A-side pulse overlaps a relay span."
			),
			"limitation": "A pulsed address is ROM activity, not proof that a load is fitted.",
		})
		return observation, named, steps
	if name == "single-lamps":
		pairs = single_lamps(run)
		for pair in pairs:
			named[f"lamp-{pair['designator']:02d}-{slug(pair['display'])}"] = pair["address"]
		observation.update({
			"note": (
				f"Advance walk to {title(run['game'], name)} (lower display 04); each Start press (public 3) steps the designator the lower row shows "
				"after 04 (O4 O1 to O4 64, 0 and 5 drawn as O and S), and designator n blinks public lamp n alone, on and off, for "
				"every n from 1 to 64. Designator = upper display: "
				+ "; ".join(f"{p['designator']} = {p['display']}" for p in pairs) + "."
			),
		})
		return observation, named, [{"address": p["address"], "display": p["display"], "lower": p["lower"]} for p in pairs]
	results = switch_levels(run)
	observation.update({
		"note": (
			f"Advance walk to {title(run['game'], name)} (lower display 06); each public address 1-64 and 81-88 held at 1 alone for 1.5 s. "
			"Address = upper display / lower display while held: " + "; ".join(f"{r['address']} = {r['upper']} / {r['lower']}" for r in results) + "."
		),
		"limitation": "Host-held levels written on every poll; a name shown while public n is held at 1 means the ROM reads that address as active at 1.",
	})
	return observation, named, results


def differences(name: str, pairing: list[Any], reference: list[Any]) -> str:
	"""Compare a set's whole pairing with rollr_l2's: the address and both display rows of every step."""
	fields = {"coil-test": ("display", "designator"), "single-lamps": ("display", "lower")}.get(name, ("upper", "lower"))

	def rows(item: dict[str, Any]) -> str:
		return " / ".join(item[field] for field in fields)

	mine = {item["address"]: rows(item) for item in pairing}
	theirs = {item["address"]: rows(item) for item in reference}
	if name == "coil-test" and [item["address"] for item in pairing] != [item["address"] for item in reference]:
		return " The step order differs from the rollr_l2 run of the same test."
	changed = [address for address in sorted(set(mine) | set(theirs)) if mine.get(address) != theirs.get(address)]
	if not changed:
		return " Every pairing and both display rows are identical to the rollr_l2 run of the same test."
	return " Addresses whose display rows differ from the rollr_l2 run (upper / lower row, this set against rollr_l2): " + "; ".join(
		f"{address} = {mine.get(address, '-')} against {theirs.get(address, '-')}" for address in changed
	) + "."


def evidence_record(game: str, extractor: str, manifest_bytes: bytes, raw_runs: list[dict[str, Any]], observations: dict[str, Any]) -> dict[str, Any]:
	return {
		"format": "pinmame-machine-evidence",
		"version": 1,
		"extractor": {"id": extractor, "version": 1},
		"source": {
			"kind": "runtime_scenario",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
			"path": f"external:pinmame-review-artifacts/{runtime_relative(game).as_posix()}",
			"sha256": hashlib.sha256(manifest_bytes).hexdigest(),
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external.",
			"quality": "observed",
			"manifest_algorithm": MANIFEST_ALGORITHM,
		},
		"driver_ids": [game],
		"machine_ids": [MACHINE_ID],
		"switches": [],
		"outputs": [],
		"states": [],
		"mechanisms": [],
		"recreation_notes": [],
		"runtime": {
			"game": game,
			"rom_archive_sha256": ROM_ARCHIVE_SHA256[game],
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"raw_runs": raw_runs,
			"command_template": COMMAND_TEMPLATE,
			"observations": observations,
		},
	}


def stable_texts(run: dict[str, Any]) -> list[str]:
	"""Distinct upper / lower display pairs shown for at least STABLE_TEXT_S in total, in order of first appearance.

	A pair counts only when either row holds a letter or digit. Totals rather than single spans keep a blinking report.
	"""
	rows = {0: "", 1: ""}
	states: list[tuple[float, str]] = []
	for event in run["events"]:
		if event["event"] == "display" and event.get("index") in rows and isinstance(event.get("segments"), list):
			rows[event["index"]] = normalized(decode_alpha(event["segments"]))
			states.append((event["time_s"], f"{rows[0]} / {rows[1]}"))
	end = max(event["time_s"] for event in run["events"])
	totals: dict[str, float] = {}
	for index, (at, text) in enumerate(states):
		until = states[index + 1][0] if index + 1 < len(states) else end
		totals[text] = totals.get(text, 0.0) + (until - at)
	return [text for text in totals if totals[text] >= STABLE_TEXT_S and any(ch.isalnum() for ch in text)]


def displayed(run: dict[str, Any]) -> str:
	return (
		f" Upper / lower display text shown for at least {STABLE_TEXT_S} s in total, in order of first appearance: "
		+ "; ".join(stable_texts(run)) + "."
	)


def boot_record(runtime: Path, game: str, manifest_bytes: bytes) -> dict[str, Any]:
	raw_runs, observations = [], {}
	init = load_run(runtime, game, INIT_RUN)
	raw_runs.append(raw_entry(runtime, game, INIT_RUN, init))
	observations[INIT_RUN] = {
		"solenoid_addresses_seen": sorted(solenoid_spans(init)),
		"note": f"Boot from an empty state directory for 30 s; the NVRAM written on stop is the only state later {game} runs inherit." + displayed(init),
	}
	name, label = BOOT_ONLY_FAILURE
	walk = load_run(runtime, game, name, label)
	raw_runs.append(raw_entry(runtime, game, name, walk))
	observations[name] = {
		"solenoid_addresses_seen": sorted(solenoid_spans(walk)),
		"note": (
			"The Switch Levels scenario run as for every other set: Manual-Down, one Advance press, Auto-Up, then Advance presses "
			"looking for SWITCH LEVELS. This set shows its identification and then the audits instead of the diagnostic tests, so "
			f"the walk stops with: {walk['failure']['message']}." + displayed(walk)
		),
		"limitation": "No service test ran; nothing here names an address.",
	}
	return evidence_record(game, "rollergames-variant-boot-runs", manifest_bytes, raw_runs, {
		"service_language": "English",
		"solenoid_addresses_seen": sorted(set(observations[INIT_RUN]["solenoid_addresses_seen"]) | set(observations[name]["solenoid_addresses_seen"])),
		"runs": observations,
	})


def game_record(runtime: Path, game: str, manifest_bytes: bytes, reference: dict[str, list[Any]] | None) -> tuple[dict[str, Any], dict[str, list[Any]]]:
	raw_runs, observations, named = [], {}, {}
	seen: set[int] = set()
	pairings: dict[str, list[Any]] = {}
	for name in RUN_NAMES:
		run = load_run(runtime, game, name)
		raw_runs.append(raw_entry(runtime, game, name, run))
		spans = solenoid_spans(run)
		seen.update(spans)
		if name == INIT_RUN:
			observations[name] = {
				"solenoid_addresses_seen": sorted(spans),
				"note": f"Boot from an empty state directory for 30 s; the NVRAM written on stop is the only state later {game} runs inherit.",
			}
			continue
		observation, run_named, pairings[name] = service_observations(run, name)
		named.update(run_named)
		if reference is not None:
			observation["note"] += differences(name, pairings[name], reference[name])
		observations[name] = observation
	extractor = "rollergames-harness-runs" if reference is None else "rollergames-variant-harness-runs"
	record = evidence_record(game, extractor, manifest_bytes, raw_runs, {
		"service_language": "German" if game in GERMAN_GAMES else "English",
		"solenoid_addresses_seen": sorted(seen),
		"named_output_addresses": named,
		"runs": observations,
	})
	return record, pairings


def manifest_of(runtime: Path, game: str) -> bytes:
	return (json.dumps(manifests.build_manifest(runtime, game), ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n").encode("utf-8")


def build(review_root: Path) -> tuple[dict[tuple[Path, str], bytes], dict[str, dict[str, Any]]]:
	"""The manifest of each run folder and the evidence record of each set."""
	runtime = review_root / RUNTIME_RELATIVE
	manifest_bytes = manifest_of(runtime, GAME)
	written = {(runtime, GAME): manifest_bytes}
	records: dict[str, dict[str, Any]] = {}
	records[GAME], reference = game_record(runtime, GAME, manifest_bytes, None)
	for game in VARIANT_GAMES:
		records[game], _ = game_record(runtime, game, manifest_bytes, reference)
	for game in GERMAN_GAMES:
		folder = review_root / runtime_relative(game)
		written[folder, game] = manifest_of(folder, game)
		records[game], _ = game_record(folder, game, written[folder, game], reference)
	for game in BOOT_ONLY_GAMES:
		records[game] = boot_record(runtime, game, manifest_bytes)
	return written, records


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	written, records = build(working_root())
	if args.check:
		for (folder, game), manifest_bytes in written.items():
			if (folder / "manifest.json").read_bytes() != manifest_bytes:
				raise SystemExit(f"{folder / 'manifest.json'} does not match the files beside it")
			manifests.check_manifest(folder, game)
		for game, record in records.items():
			if evidence_path(game).read_bytes() != canonical_bytes(record):
				raise SystemExit(f"{evidence_path(game)} is not the summary of its raw runs")
		print("Rollergames runtime evidence and manifests match the raw runs.")
		return
	for folder, game in written:
		if not (folder / "manifest.json").is_file() or (folder / "manifest.json").read_bytes() != written[folder, game]:
			manifests.write_manifest(folder, game)
	for game, record in records.items():
		evidence_path(game).parent.mkdir(parents=True, exist_ok=True)
		evidence_path(game).write_bytes(canonical_bytes(record))
	print(f"wrote {len(records)} runtime evidence files")


if __name__ == "__main__":
	main()
