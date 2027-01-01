"""Summarize a Williams System 11 game's retained harness runs into compact runtime evidence.

A game's data module (``tools/<game>_data.py``) names its runs in ``RUNTIME`` and holds the names its ROM displays. Each raw
``pinmame-harness-run`` record lies under the working root's ``review-artifacts/<folder>/harness/<run>/run.json`` and was
written by ``tools/run_pinmame_harness.py`` with the pinned library. One initialization run per ROM revision boots from an
empty state directory and writes the NVRAM; every other run starts from a fresh state directory that holds only that file.

The builder refuses a run that failed, used another library, game or scenario text, or whose cited display frames differ from
the readings pinned in the game's frame seed. It walks the ROM's Coil Test, Single Lamps and Switch Levels tests and compares
every name and number they display with the data module, and for the probes it lists each scripted action with the outputs that
rose in its window and the display at its end.

Display readings are decoded from the raw segment values. The ROM draws the numeral 1 as 0x0006 and an opening quotation mark as 0x0202, one glyph serves 0 and O and
another 5 and S (written O and S), and bit 15 is the period. Rows are joined with " | ". Two optional keys of ``RUNTIME`` serve games with
numeric displays: ``commas`` reads bit 7 as the comma of a score and three more letters, and ``low_byte_rows`` names the displays that use only the low byte of their
words because a second display shares them through the high byte; ``joined_rows`` names displays that stand side by side and share one line of text. ``test_numbers`` gives the
numbers that the ROM prints for its coil, lamp and switch tests when they are not 05, 04 and 06. A game entry's optional ``names`` gives the names its ROM words differently from the data module's tables.

    python tools/system11_service_evidence.py jokerz_data               # write
    python tools/system11_service_evidence.py jokerz_data --check       # re-derive and compare, write nothing
    python tools/system11_service_evidence.py jokerz_data --pin-frames  # write the frame seed for the curator to review
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(ROOT / "src")]

from build_external_evidence_manifest import build_manifest, check_manifest, write_manifest  # noqa: E402
from build_external_evidence_manifest import canonical_bytes as manifest_bytes  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from run_pinmame_harness import SEGMENT_16_CHARACTERS  # noqa: E402

LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCENARIOS = "tools/harness-scenarios/system-11"
Frame = tuple[tuple[int, ...], ...]

MANIFEST_ALGORITHM = (
	"source.sha256 is SHA-256 of manifest.json's exact bytes. manifest.json is compact canonical JSON with sorted keys, "
	"separators=(',', ':'), ensure_ascii=False, plus one LF, of {files: [{path, sha256, size}], format: "
	"'pinmame-external-evidence-manifest', game, version: 1}; files lists every file under source.path recursively except "
	"manifest.json and manifest.sha256, sorted by POSIX relative path. tools/build_external_evidence_manifest.py writes and re-checks it."
)
COMMAND_TEMPLATE = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <set> --rom-path <vpinmame-roms> "
	"--work-dir <run>/state --scenario <scenario> --output <run>/run.json. The initialization run starts from an empty state "
	"directory; every other run starts from a new one that holds only the NVRAM file the initialization wrote. Service scenarios "
	"set Manual-Down (-6 = 0), pulse Advance (-7) to enter the tests, set Auto-Up (-6 = 1) and pulse Advance until the test's title is displayed."
)
LIMITATION = (
	"The host answers the ROM's drives only with the scripted switch changes; an output the ROM raises proves that the address "
	"changed under these conditions, not a mechanism's travel time or the identity of the load."
)
ROM_GLYPHS = {0x0006: "1", 0x0202: '"'}
# A seven-segment display draws these digits and letters with codes that no sixteen-segment character uses.
SEVEN_SEGMENT = {0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x7F: "8", 0x6F: "9", 0x77: "A", 0x5E: "D", 0x10: "I", 0x20: "'"}
# Letters that the lower display of a game with numeric displays shows beside its scores.
NUMERIC_LETTERS = {0x7C: "B", 0x50: "R", 0x78: "T"}


def working_root() -> Path:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is required: the raw runs live under the working root's review-artifacts")
	return Path(value).expanduser().resolve()


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def decode(values: tuple[int, ...], commas: bool = False) -> str:
	text = []
	for value in values:
		comma = commas and value & 0x80
		code = value & (0x7F7F if comma else 0x7FFF)
		glyph = ROM_GLYPHS.get(code) or SEGMENT_16_CHARACTERS.get(code) or SEVEN_SEGMENT.get(code) or (NUMERIC_LETTERS.get(code) if commas else None)
		text.append((" " if not code else "?") if glyph is None else glyph)
		if comma:
			text.append(",")
		elif value & 0x8000:
			text.append(".")
	return "".join(text)


def normalized(text: str) -> str:
	return " ".join(text.split())


def folded(text: str) -> str:
	"""A name as the display draws it: one glyph for 0 and O, one for 5 and S; spaces do not count."""
	return "".join(text.split()).replace("0", "O").replace("5", "S")


def reading(frame: Frame, commas: bool = False, joined: tuple[int, ...] = ()) -> str:
	rows = [normalized(decode(row, commas)) for row in frame]
	if joined and rows:
		rows[joined[0]] = normalized(" ".join(rows[index] for index in joined))
	return " | ".join(row for index, row in enumerate(rows) if index not in joined[1:])


def digest(frame: Frame) -> str:
	return hashlib.sha256(json.dumps([list(row) for row in frame], separators=(",", ":")).encode("ascii")).hexdigest()


def for_game(data: ModuleType, game: str) -> SimpleNamespace:
	"""The data module as one ROM sees it: the tables of displayed names with the entries that this ROM words differently."""
	changed = data.RUNTIME["games"][game].get("names", {})
	tables = {"switch": "ROM_SWITCH_NAMES", "lamp": "ROM_LAMP_NAMES", "coil": "ROM_COIL_NAMES"}
	return SimpleNamespace(**{**vars(data), **{table: {**getattr(data, table), **changed.get(kind, {})} for kind, table in tables.items()}})


def slug(text: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


class Run:
	"""One raw record with its display timeline."""

	def __init__(self, harness: Path, name: str, game: str, config: dict[str, Any]):
		self.name, self.game = name, game
		self.path = harness / name / "run.json"
		self.record = record = json.loads(self.path.read_text(encoding="utf-8"))
		self.scenario = f"{SCENARIOS}/{config['prefix']}-{config['init'] if name.startswith('init-') else name.rsplit('-', 1)[0]}.json"
		if record.get("failure") is not None or record.get("game") != game:
			raise RuntimeError(f"{name}: not a successful {game} run")
		if record.get("library_sha256") != LIBRARY_SHA256 or record.get("handle_mechanics") != 0:
			raise RuntimeError(f"{name}: not run on the pinned library with PinMAME's mechanics off")
		if record["scenario"]["sha256"] != sha256(ROOT / self.scenario):
			raise RuntimeError(f"{name}: the scenario drifted from {self.scenario}")
		self.rows, self.commas = config["display_rows"], config.get("commas", False)
		self.joined = tuple(config.get("joined_rows", ()))
		low = config.get("low_byte_rows", ())
		self.masks = {index: 0xFF if index in low else 0xFFFF for index in range(self.rows)}
		shown: dict[int, tuple[int, ...]] = {index: () for index in range(self.rows)}
		self.timeline: list[tuple[float, Frame]] = []
		for event in record["events"]:
			if event["event"] == "display" and event.get("index") in shown and isinstance(event.get("segments"), list):
				shown[event["index"]] = self.row(event)
				self.timeline.append((event["time_s"], tuple(shown[index] for index in range(self.rows))))
		self.end = round(max(event["time_s"] for event in record["events"]), 2)

	def row(self, display: dict[str, Any]) -> tuple[int, ...]:
		return tuple(value & self.masks[display["index"]] for value in display["segments"])

	def read(self, frame: Frame) -> str:
		return reading(frame, self.commas, self.joined)

	def frame_at(self, time: float) -> Frame:
		current: Frame = tuple(() for _ in range(self.rows))
		for at, frame in self.timeline:
			if at > time:
				break
			current = frame
		return current

	def longest(self, start: float, end: float) -> Frame:
		"""The frame shown longest between two times."""
		durations: dict[Frame, float] = {}
		current, at = self.frame_at(start), start
		for when, frame in self.timeline:
			if start < when < end:
				durations[current] = durations.get(current, 0.0) + when - at
				current, at = frame, when
		durations[current] = durations.get(current, 0.0) + end - at
		return max(sorted(durations), key=lambda frame: durations[frame])

	def snapshot(self, label: str) -> dict[str, Any]:
		return next(item for item in self.record["snapshots"] if item.get("label") == label)

	def snapshot_frame(self, label: str) -> Frame:
		shown = {display["index"]: self.row(display) for display in self.snapshot(label)["displays"] if isinstance(display.get("segments"), list)}
		return tuple(shown[index] for index in range(self.rows))

	def rises(self, start: float = 0.0, end: float | None = None) -> list[tuple[float, int]]:
		return [(e["time_s"], e["number"]) for e in self.record["events"] if e["event"] == "solenoid" and e["state"] and start < e["time_s"] <= (end or self.end + 1)]

	def spans(self) -> dict[int, list[tuple[float, float | None]]]:
		opened: dict[int, float] = {}
		spans: dict[int, list[tuple[float, float | None]]] = {}
		for event in self.record["events"]:
			if event["event"] == "solenoid":
				number, time = event["number"], round(event["time_s"], 2)
				if event["state"]:
					opened.setdefault(number, time)
				elif number in opened:
					spans.setdefault(number, []).append((opened.pop(number), time))
		for number, time in opened.items():
			spans.setdefault(number, []).append((time, None))
		return spans

	def first_time(self, title: str) -> float:
		return next(at for at, frame in self.timeline if folded(title) in folded(self.read(frame)))


def describe(run: Run, skip: set[int]) -> str:
	parts = []
	for number, items in sorted(run.spans().items()):
		if number in skip:
			continue
		if len(items) <= 4:
			parts.append(f"{number}: " + ", ".join(f"{a}-{'end' if b is None else b} s" for a, b in items))
		else:
			gaps = [round(b[0] - a[0], 2) for a, b in zip(items, items[1:])]
			parts.append(f"{number}: {len(items)} pulses from {items[0][0]} to {items[-1][0]} s, {min(gaps)}-{max(gaps)} s apart")
	return "; ".join(parts) + f" (observed to {run.end} s)"


# ---------------------------------------------------------------- service tests


def test_number(data: ModuleType, test: str) -> str:
	"""The number that the ROM prints before each step of its Coil Test, Single Lamps and Switch Levels tests."""
	return {"coils": "05", "lamps": "04", "switches": "06", **data.RUNTIME.get("test_numbers", {})}[test]


def coil_test(run: Run, data: ModuleType, cited: dict[str, Frame]) -> list[dict[str, Any]]:
	"""Each pulse of the first cycle with the ROM's step number and name; the second cycle has to repeat it."""
	begin = run.first_time("COIL TEST")
	pulses = []
	for time, number in run.rises(begin):
		if number == 23:
			continue
		frame = run.frame_at(time)
		match = re.search(rf"\b{folded(test_number(data, 'coils'))} ([O\d][OS\d])\b", run.read(frame).replace("5", "S"))
		if not match:
			raise RuntimeError(f"{run.name}: the pulse of {number} at {time} s shows no step number")
		step = int(match.group(1).replace("O", "0").replace("S", "5"))
		# The A/C select relay (12) is switched around every C-side pulse; it is a step of its own only at step 12.
		if number != 12 or step == 12:
			pulses.append((step, number, frame))
	period = next(index for index in range(2, len(pulses)) if pulses[index][:2] == pulses[0][:2])
	expected = [pair for step in range(1, 23) if step in data.ROM_COIL_NAMES for pair in ([(step, step), (step, step + 24)] if step <= 8 else [(step, step)])]
	first = pulses[:period]
	second = pulses[period:2 * period]
	if [p[:2] for p in first] != expected or [p[:2] for p in second] != expected[:len(second)]:
		raise RuntimeError(f"{run.name}: the coil test did not walk the expected steps: {[p[:2] for p in first]}")
	relay = run.spans()[12]
	result = []
	for step, number, frame in first:
		name = data.ROM_COIL_NAMES[step][1 if number > 24 else 0]
		shown = run.read(frame)
		if not any(folded(row).startswith(folded(name)) for row in shown.split(" | ")):
			raise RuntimeError(f"{run.name}: step {step} shows {shown!r}, not {name!r}")
		time = next(t for t, n in run.rises(begin) if n == number)
		held = any(a <= time and (b is None or time < b) for a, b in relay)
		if number != 12 and held != (number > 24):
			raise RuntimeError(f"{run.name}: the A/C relay is {'on' if held else 'off'} while {number} is pulsed")
		cited[f"coil step {step:02d} public {number}"] = frame
		result.append({"step": step, "address": number, "name": name, "shown": shown})
	return result


def single_lamps(run: Run, data: ModuleType, cited: dict[str, Frame]) -> list[dict[str, Any]]:
	presses = [e["time_s"] for e in run.record["events"] if e["event"] == "switch" and e.get("number") == 3 and e.get("state") == 1]
	title = run.first_time("SINGLE LAMPS")
	begin = next(at for at, frame in run.timeline if at > title and folded("SINGLE LAMPS") not in folded(run.read(frame)))
	presses = [time for time in presses if time > begin]
	bounds = [begin, *presses, run.end]
	result = []
	for number in range(1, 65):
		start, end = bounds[number - 1] + 0.3, bounds[number]
		blinked = sorted({e["number"] for e in run.record["events"] if e["event"] == "lamp" and start <= e["time_s"] < end})
		frame = run.longest(start, end)
		shown = run.read(frame)
		if blinked != [number] or folded(data.ROM_LAMP_NAMES[number]) not in folded(shown) or folded(f"{test_number(data, 'lamps')} {number:02d}") not in folded(shown):
			raise RuntimeError(f"{run.name}: designator {number} blinked {blinked} and shows {shown!r}")
		cited[f"lamp designator {number:02d}"] = frame
		result.append({"address": number, "shown": shown})
	return result


def switch_levels(run: Run, data: ModuleType, cited: dict[str, Frame]) -> list[dict[str, Any]]:
	"""The name and number the ROM shows while each public switch is held at 1 alone."""
	result = []
	for step in run.record["steps"]:
		label = step.get("label", "")
		if not label.startswith("hold public switch"):
			continue
		address = int(label.rsplit(" ", 1)[1])
		held = {item["number"]: item["state"] for item in run.snapshot(f"{label} (held)")["watched_switches"]}
		frame = run.snapshot_frame(f"{label} (held)")
		shown = run.read(frame)
		number = address if address <= 64 else data.FLIPPER_COLUMN.get(address)
		if held.get(address) != 1:
			raise RuntimeError(f"{run.name}: {address} is not held at 1")
		if number is None:
			if folded("SWITCH LEVELS") not in folded(shown):
				raise RuntimeError(f"{run.name}: {address} shows {shown!r}")
		elif folded(data.ROM_SWITCH_NAMES[number]) not in folded(shown) or folded(f"{test_number(data, 'switches')} {number:02d}") not in folded(shown):
			raise RuntimeError(f"{run.name}: {address} shows {shown!r}")
		cited[f"{label} (held)"] = frame
		result.append({"address": address, "shown": shown})
	if [item["address"] for item in result] != [*range(1, 65), *range(81, 89)]:
		raise RuntimeError(f"{run.name}: not every public address was held")
	return result


# ---------------------------------------------------------------- probes


def actions(run: Run, cited: dict[str, Frame]) -> list[dict[str, Any]]:
	"""Every step of a probe with the outputs that rose in its window and the display at its end."""
	result, start, seen = [], 0.0, 0
	snapshots = run.record["snapshots"]
	for step in run.record["steps"]:
		label = step["label"]
		index = next(i for i in range(seen, len(snapshots)) if snapshots[i].get("label") == label)
		end, seen = snapshots[index]["time_s"], index + 1
		frame = run.frame_at(end)
		if any(frame):
			cited[f"step {len(result) + 1}"] = frame
		item = {"label": label, "start": round(start, 2), "end": round(end, 2), "risen": [], "shown": run.read(frame)}
		for time, number in run.rises(start, end):
			item["risen"].append(f"{number} at {time:.2f}")
		item["numbers"] = sorted({number for _, number in run.rises(start, end)})
		if step.get("switch") is not None and step.get("type") in ("pulse", "set_switch", "pulse_until_output"):
			item["switch"] = step["switch"]
			item["state"] = step.get("state", 1)
		result.append(item)
		start = end
	return result


def summarized(rises: list[str]) -> str:
	"""Rises in order; an address that repeats is counted."""
	order: dict[str, list[str]] = {}
	for rise in rises:
		number, time = rise.split(" at ")
		order.setdefault(number, []).append(time)
	return ", ".join(f"{number} at {times[0]}" + (f" ({len(times)} times, last {times[-1]})" if len(times) > 1 else "") for number, times in order.items())


def observation(run: Run, data: ModuleType, cited: dict[str, Frame], named: dict[str, int]) -> dict[str, Any]:
	result: dict[str, Any] = {"solenoid_addresses_seen": sorted(run.spans())}
	reached = [{"matched_text": s["matched_text"], "after_service_pulses": s["pulses"]} for s in run.record["steps"] if s.get("type") == "pulse_until_display"]
	if reached:
		result["diagnostic_checkpoints"] = reached
	if run.name.startswith("coil-test"):
		steps = coil_test(run, data, cited)
		for step in steps:
			named[f"coil-{step['step']:02d}{'c' if step['address'] > 24 else ''}-{slug(step['name'])}"] = step["address"]
		result["ordered_solenoid_on_sequence"] = [step["address"] for step in steps]
		result["note"] = (
			f"Coil Test, {len(steps)} pulses a cycle. Address = display: " + "; ".join(f"{s['address']} = {s['shown']}" for s in steps)
			+ ". Steps 01-08 pulse address n with the A/C select relay (12) off and then n + 24 with it on."
		)
		result["limitation"] = "A pulsed address is ROM activity, not proof that a load is fitted."
	elif run.name.startswith("single-lamps"):
		lamps = single_lamps(run, data, cited)
		for lamp in lamps:
			named[f"lamp-{lamp['address']:02d}-{slug(data.ROM_LAMP_NAMES[lamp['address']])}"] = lamp["address"]
		result["note"] = (
			"Single Lamps: each Credit press (3) steps the designator, and designator n blinks public lamp n alone for every n from 1 to 64. "
			"Lamp = display: " + "; ".join(f"{lamp['address']} = {lamp['shown']}" for lamp in lamps) + "."
		)
	elif run.name.startswith("switch-levels"):
		held = switch_levels(run, data, cited)
		result["note"] = (
			"Switch Levels: each public address 1-64 and 81-88 held at 1 alone for 1.5 s. Address = display while held: "
			+ "; ".join(f"{item['address']} = {item['shown']}" for item in held) + "."
		)
		result["limitation"] = "A name shown while public n is held at 1 means that the ROM reads that address as active at 1."
	else:
		steps = actions(run, cited)
		if run.name.startswith("gameplay"):
			observed = []
			for switch, coil in sorted(data.SPECIAL_RESPONSES.items()):
				step = next(item for item in steps if item.get("switch") == switch)
				if [number for number in step["numbers"] if 17 <= number <= 22] != [coil]:
					raise RuntimeError(f"{run.name}: closing {switch} raised {step['numbers']}, not {coil}")
				observed.append({
					"label": step["label"], "input_kind": "switch", "input_address": switch, "observed_switch_addresses": [],
					"host_stimulus_switch_addresses": [switch], "transitioned_solenoid_addresses": step["numbers"], "result": "observed",
				})
			result["named_action_observations"] = observed
		held = ", ".join(f"{item['switch']} = {item['state']}" for item in run.record["initial_switches"])
		result["note"] = (
			(f"Held from power-up: {held}. " if held else "")
			+ "Steps (window; outputs that rose, with their times in seconds; display at the end): "
			+ "; ".join(f"{item['label']} ({item['start']}-{item['end']} s: {summarized(item['risen']) or 'none'}; {item['shown'] or 'blank'})" for item in steps)
			+ f". On-times by address: {describe(run, set(data.ATTRACT_OUTPUTS) if run.name.startswith('boot-') else set())}."
		)
		result["limitation"] = LIMITATION
	return result


# ---------------------------------------------------------------- evidence


def raw_entry(run: Run, initialization: Run) -> dict[str, Any]:
	entry: dict[str, Any] = {
		"name": run.name, "sha256": sha256(run.path), "scenario_path": run.scenario, "scenario_sha256": run.record["scenario"]["sha256"],
		"action_count": run.record["scenario"]["action_count"], "watch_switches": run.record["watch_switches"],
		"self_test_pulses": sum(s.get("pulses", 1) for s in run.record["steps"] if s.get("switch") == -7 and s.get("type") in ("pulse", "pulse_until_display")),
		"boot_wait_s": 0, "snapshot_count": len(run.record["snapshots"]),
		"nvram_initialization": (
			f"The initialization run {initialization.name}/run.json (scenario {Path(initialization.scenario).name}, record SHA-256 {sha256(initialization.path)}) "
			f"booted {run.game} from an empty state directory and wrote nvram/{run.game}.nv; this run started from a new state directory holding a copy of that file."
		),
	}
	if run.record["initial_switches"]:
		entry["initial_switches"] = [{"switch": item["switch"], "state": item["state"]} for item in run.record["initial_switches"]]
	return entry


def build(data: ModuleType, review_root: Path) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, list[str]]]]:
	"""The evidence records by path and the cited frames by run."""
	config = data.RUNTIME
	harness = review_root / config["folder"]
	source = hashlib.sha256(manifest_bytes(build_manifest(harness, config["game"])) + b"\n").hexdigest()
	records, pins = {}, {}
	for game, item in config["games"].items():
		initialization = Run(harness, item["init"], game, config)
		raw_runs, observations, named, seen = [], {}, {}, set()
		worded = for_game(data, game)
		for name in item["runs"]:
			run = Run(harness, name, game, config)
			raw_runs.append(raw_entry(run, initialization))
			cited: dict[str, Frame] = {}
			observations[name] = observation(run, worded, cited, named)
			seen.update(run.spans())
			pins[name] = {label: [digest(frame), run.read(frame)] for label, frame in sorted(cited.items())}
		records[item["evidence"]] = {
			"format": "pinmame-machine-evidence", "version": 1,
			"extractor": {"id": "system11-service-evidence", "version": 1},
			"source": {
				"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
				"path": f"external:pinmame-review-artifacts/{config['folder']}", "sha256": source, "license": "NOASSERTION",
				"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external.",
				"quality": "observed", "manifest_algorithm": MANIFEST_ALGORITHM,
			},
			"driver_ids": [game], "machine_ids": [data.MACHINE_ID],
			"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
			"runtime": {
				"game": game, "rom_archive_sha256": data.ROM_ARCHIVE_SHA256[game],
				"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
				"raw_runs": raw_runs, "command_template": COMMAND_TEMPLATE,
				"observations": {"service_language": "English", "solenoid_addresses_seen": sorted(seen), "named_output_addresses": named, "runs": observations},
			},
		}
	return records, pins


def frame_seed(data: ModuleType, pins: dict[str, dict[str, list[str]]]) -> bytes:
	return canonical_bytes({
		"format": "system11-display-frame-readings", "version": 1, "machine_id": data.MACHINE_ID,
		"frame_digest": "SHA-256 of the compact JSON list of the display rows' raw segment values",
		"reading": "the rows decoded and joined with ' | ', read by the curator from the cited frame",
		"runs": pins,
	})


def verify(data: ModuleType, review_root: Path) -> None:
	"""Refuse any difference between the raw runs, the pinned frames and the committed evidence."""
	check_manifest(review_root / data.RUNTIME["folder"], data.RUNTIME["game"])
	records, pins = build(data, review_root)
	if (ROOT / data.RUNTIME["frames"]).read_bytes() != frame_seed(data, pins):
		raise RuntimeError(f"cited frames or readings differ from {data.RUNTIME['frames']}")
	for path, record in records.items():
		if (ROOT / path).read_bytes() != canonical_bytes(record):
			raise RuntimeError(f"{path} is not the summary of the raw runs")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("module", help="the game's data module, for example jokerz_data")
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--pin-frames", action="store_true")
	arguments = parser.parse_args()
	data = importlib.import_module(arguments.module)
	review_root = working_root()
	if arguments.check:
		verify(data, review_root)
		print("Runtime evidence, frame seed and manifest match the raw runs.")
		return
	write_manifest(review_root / data.RUNTIME["folder"], data.RUNTIME["game"])
	records, pins = build(data, review_root)
	seed = ROOT / data.RUNTIME["frames"]
	if arguments.pin_frames:
		seed.write_bytes(frame_seed(data, pins))
		print(f"wrote {seed}; review every reading against its frame before committing it")
		return
	if seed.read_bytes() != frame_seed(data, pins):
		raise SystemExit(f"cited frames or readings differ from {seed}")
	for path, record in records.items():
		(ROOT / path).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / path).write_bytes(canonical_bytes(record))
		print(f"wrote {path}")


if __name__ == "__main__":
	main()
