"""Summarize the retained harness runs of Stern 24 (2009) into compact committed evidence.

The raw runs (``run.json``, DMD frames, isolated state) stay under the working root's
``review-artifacts/stern/twenty-four-2009/harness-2026-12-25/``. ``--seal-new`` copies the scenario beside each run that has
no manifest yet and seals its directory; it never reseals one. ``--write`` verifies every seal and writes one summary per run
to ``evidence/runtime/sam/``; ``--check`` verifies the seals the same way and refuses drift. Every ``interpreted_text`` is the
visual reading of the frame whose pixel hash it carries, pinned in ``tools/seeds/stern/twenty-four-2009-frame-readings.json``.
The suitcase motor test ran twice: with the pinned library, and with a library built from the same source plus the retained
patch that logs the two output latches. The motor's phase order is read from that log here, so the summary cannot disagree with it.

Usage (needs ``PINMAME_REVIEW_ARTIFACTS_ROOT``)::

	python tools/twenty_four_runtime.py --seal-new   # seal run directories that have no manifest yet
	python tools/twenty_four_runtime.py --write      # rebuild from the sealed runs and write the summaries
	python tools/twenty_four_runtime.py --check      # rebuild from the sealed runs and refuse drift
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import build_external_evidence_manifest as manifest  # noqa: E402
import twenty_four_devices as dev  # noqa: E402

ROOT = TOOLS.parent
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
MACHINE_ID = "stern.twenty-four.2009"
DRIVER = "twenty4_150"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
LOGGING_LIBRARY_SHA256 = "9ca9409e7bfd08adbed4c342aeb767655e163bb1558faceb7389aa7d4bc28e79"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCENARIO_ROOT = ROOT / "tools/harness-scenarios/stern"
SCENARIOS = {
	"switch": SCENARIO_ROOT / "nba-2009-switch-test-sweep.json",
	"coil": SCENARIO_ROOT / "nba-2009-coil-sweep.json",
	"lamp": SCENARIO_ROOT / "nba-2009-lamp-sweep.json",
	"suitcase": SCENARIO_ROOT / "twenty-four-2009-suitcase-motor-test.json",
	"latch": SCENARIO_ROOT / "twenty-four-2009-suitcase-motor-test.json",
	"gameplay": SCENARIO_ROOT / "twenty-four-2009-gameplay-probe.json",
}
RUN_DIRECTORIES = {"switch": "switch-test-sweep-twenty4_150", "coil": "coil-sweep-twenty4_150", "lamp": "lamp-sweep-twenty4_150", "suitcase": "suitcase-motor-test-twenty4_150", "latch": "suitcase-motor-test-latch-log", "gameplay": "gameplay-probe-twenty4_150"}
SUMMARIES = {"switch": "twenty-four-switch-test-sweep.json", "coil": "twenty-four-coil-test-sweep.json", "lamp": "twenty-four-lamp-test-sweep.json", "suitcase": "twenty-four-suitcase-motor-test.json", "latch": "twenty-four-suitcase-motor-latches.json", "gameplay": "twenty-four-gameplay-probe.json"}
HARNESS_RELATIVE = "stern/twenty-four-2009/harness-2026-12-25"
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/twenty-four-2009-frame-readings.json"
SWITCH_ADDRESSES = [*range(1, 73), *range(81, 89), -7, -6, -5, -4]
COIL_POSITIONS = 40
BOOT_TEXT = "24 / U.S.A. V1.5 / ENGLISH"
# The archive in the read-only ROM library the runs booted from, hashed on ROM_HASHED_ON.
ROM_ARCHIVE: dict[str, Any] = {
	"sha256": "f6ea60175911fe259f45d7d10bc792c2f3e6f2b06583b5311d62cccb76f5a1b4", "member": "24_V1-5_E.BIN", "size": 30051920, "crc32": "9d7d87cc", "sha1": "df6b2f60b87226fdda33bdbbe03ea87d690fc563", "file_time": "2016-03-12T06:28:38Z",
}
ROM_HASHED_ON = "2026-12-25"
# The digest of every retained run directory's manifest. Changed raw evidence belongs in a successor directory with a new pin.
RUN_MANIFESTS: dict[str, str] = {
	"switch-test-sweep-twenty4_150": "669067b6ea9e07727f4de1f311805ef6db49c72272be8c07581276a9afa5dc6f",
	"coil-sweep-twenty4_150": "f63730d8449050cbca6f7b4c8d8bf16c7d182a5ea1270ef0582a4287e47a5a6f",
	"lamp-sweep-twenty4_150": "9250591b96b3c3be02481a82edd388885298c4b6fa2a102e345b7ab3b7795828",
	"suitcase-motor-test-twenty4_150": "c7480a40d704d50bf4a43b13589cef820102e458e5a253c9bd6d9af5f3bd1c3f",
	"suitcase-motor-test-latch-log": "2db32f1347f0afff33196b757a303ed6cd480b69a73558f2362c400a7b44e1d3",
	"gameplay-probe-twenty4_150": "954beaca8254be673ba2e0616c114e59c2d59cbffe280811df1c438512c9999a",
}
PGM_HEADER = b"P5\n128 32\n255\n"
# Bits of the two output latches that drive the stepper motor: (bank, mask) -> public solenoid.
PHASE_BITS = {(0, 0x10): 21, (0, 0x40): 23, (1, 0x01): 25, (1, 0x20): 30}
PHASE_ORDER = ((21, 30), (23, 30), (23, 25), (21, 25))
# What the Suitcase Motor Test's frames show, by snapshot label.
SUITCASE_TEXT = {
	"booted": BOOT_TEXT, "boot": "REPLAY AT / 20,000,000", "Select 1": "24 / V1.5 SYS. 1.56 HDW. 1 / SERVICE MENU / PRESS 'SELECT' TO CONTINUE", "Select 2": "GO TO DIAGNOSTICS MENU", "Select 3": "GO TO SWITCH MENU",
	"Plus 1": "GO TO COIL MENU", "Plus 2": "GO TO FLASH LAMPS MENU", "Plus 3": "GO TO LAMP MENU", "Plus 4": "GAME-SPECIFIC TESTS", "Select 4": "CASE DROP PREV QUIT HELP / SUITCASE MOTOR TEST",
	"Select 5": "SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST", "Plus: open": "SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST",
	"home opens after open": "SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (dim) / USE -/+ OR 'SELECT' TO TEST",
	"Minus: close": "SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (dim) / CLOSING SUITCASE", "home closes during close": "SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST",
	"Plus: open again": "SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (lit) / OPENING SUITCASE", "home opens during open": "SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (dim) / USE -/+ OR 'SELECT' TO TEST",
	"Minus: close again": "SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (dim) / CLOSING SUITCASE", "home closes during close again": "SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST",
	"end": "SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST",
}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def artifacts_root() -> Path:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	return Path(value)


def snapshot_map(run: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {snapshot["label"]: snapshot for snapshot in run["snapshots"]}


def step_map(run: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {step["label"]: step for step in run["steps"]}


def solenoid_changes(step: dict[str, Any]) -> dict[int, int]:
	return {item["number"]: len(item["states"]) for item in step.get("transitions", {}).get("solenoids", [])}


def frame_readings() -> dict[str, dict[str, dict[str, str]]]:
	seed = json.loads(FRAME_READINGS_PATH.read_text(encoding="utf-8"))
	if seed.get("format") != "pinmame-frame-readings" or seed.get("machine_id") != MACHINE_ID:
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} is not this machine's frame-readings seed")
	return seed["runs"]


def frame_file_sha256(path: Path, depth: int) -> set[str]:
	"""The pixel hashes a retained PGM can stand for: the harness scales levels to 0-255 unless a frame exceeds the layout depth.

	The file must be a binary 128x32 PGM with maxval 255 and exactly one frame of payload, so a frame
	with other dimensions cannot pass on its last 4,096 bytes alone.
	"""
	data = path.read_bytes()
	if not data.startswith(PGM_HEADER) or len(data) != len(PGM_HEADER) + 128 * 32:
		raise RuntimeError(f"{path} is not a 128x32 binary PGM with maxval 255 and a 4,096-byte payload")
	body = data[len(PGM_HEADER):]
	max_level = (1 << depth) - 1
	return {hashlib.sha256(body).hexdigest(), hashlib.sha256(bytes(round(value * max_level / 255) for value in body)).hexdigest()}


def snapshot_record(run_dir: Path, snapshot: dict[str, Any], label: str, text: str, suffix: str = "") -> dict[str, Any]:
	"""A diagnostic snapshot whose text is the pinned reading of its frame; the device tables must print the same text."""
	display = snapshot["displays"][0]
	pin = frame_readings().get(run_dir.name, {}).get(snapshot["label"])
	if pin is None:
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} does not pin {run_dir.name!r} / {snapshot['label']!r}")
	if display["pixel_sha256"] != pin["pixel_sha256"]:
		raise RuntimeError(f"{run_dir.name} / {snapshot['label']!r} does not carry the frame the curator read")
	frame = run_dir / "dmd" / re.split(r"[\\/]", display["artifact"])[-1]
	if pin["pixel_sha256"] not in frame_file_sha256(frame, int(display["layout"]["depth"])):
		raise RuntimeError(f"{frame} is not the frame the curator read")
	if pin["reading"] != text:
		raise RuntimeError(f"{run_dir.name} / {snapshot['label']!r}: the pinned reading {pin['reading']!r} differs from the device tables' {text!r}")
	return {"active_solenoid_addresses": sorted(snapshot.get("active_solenoids", [])), "display_index": display["index"], "interpreted_text": pin["reading"] + suffix, "label": label, "nonzero_pixels": display["nonzero_pixels"], "pixel_sha256": display["pixel_sha256"]}


def rom_attribution() -> str:
	pin = ROM_ARCHIVE
	return (f"The raw trace records only the ROM library directory it booted {DRIVER} from; rom_archive_sha256 is the digest of {DRIVER}.zip in that read-only library ({pin['member']}, {pin['size']} bytes, CRC {pin['crc32']}, SHA-1 {pin['sha1']}, the image pinned sam.c lists), "
	        f"hashed on {ROM_HASHED_ON} after the run. The archive's file time ({pin['file_time']}) predates the run.")


def verify_rom_library(roms: Path) -> None:
	"""Check a configured ROM library against the pinned archive."""
	import zipfile

	path = roms / f"{DRIVER}.zip"
	if not path.is_file() or sha256_file(path) != ROM_ARCHIVE["sha256"]:
		raise RuntimeError(f"{path} is missing or is not the archive the retained runs booted")
	with zipfile.ZipFile(path) as archive:
		item = archive.getinfo(ROM_ARCHIVE["member"])
		if (item.file_size, format(item.CRC, "08x"), hashlib.sha1(archive.read(item)).hexdigest()) != (ROM_ARCHIVE["size"], ROM_ARCHIVE["crc32"], ROM_ARCHIVE["sha1"]):
			raise RuntimeError(f"{path}: {ROM_ARCHIVE['member']} is not the pinned image")


def command(scenario: Path) -> str:
	return f"python tools/run_pinmame_harness.py --library <libpinmame> --game {DRIVER} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 --ready-timeout 90 --scenario {scenario.relative_to(ROOT).as_posix()} --dmd-dir <external-dmd-dir> --output <external-run.json>"


def seal_new(root: Path) -> list[str]:
	"""Seal each retained run directory that has no manifest and no pin yet; a sealed one is never rewritten."""
	sealed = []
	for kind in RUN_DIRECTORIES:
		path, _ = load_run(root, kind)
		if (path.parent / manifest.MANIFEST_FILENAME).exists():
			continue
		if path.parent.name in RUN_MANIFESTS:
			raise RuntimeError(f"{path.parent.name} is pinned but has no manifest: restore it, or put changed evidence in a successor directory")
		shutil.copyfile(SCENARIOS[kind], path.parent / "scenario.json")
		sealed.append(f"{path.parent.name} {manifest.write_manifest(path.parent, DRIVER)}")
	return sealed


def sealed_digest(run_path: Path) -> str:
	try:
		digest = manifest.check_manifest(run_path.parent, DRIVER)
	except ValueError as error:
		raise RuntimeError(str(error)) from error
	pinned = RUN_MANIFESTS.get(run_path.parent.name)
	if digest != pinned:
		raise RuntimeError(f"{run_path.parent.name}: manifest digest {digest} is not the pinned {pinned}; put changed evidence in a successor directory")
	return digest


def load_run(root: Path, kind: str) -> tuple[Path, dict[str, Any]]:
	path = root / HARNESS_RELATIVE / RUN_DIRECTORIES[kind] / "run.json"
	if not path.is_file():
		raise SystemExit(f"missing retained run {path}")
	run = json.loads(path.read_text(encoding="utf-8"))
	expected = LOGGING_LIBRARY_SHA256 if kind == "latch" else PINNED_LIBRARY_SHA256
	if run.get("failure") or run["library_sha256"] != expected or run["game"] != DRIVER:
		raise SystemExit(f"{path}: the run failed, or used another library or driver")
	if run["scenario"]["sha256"] != sha256_file(SCENARIOS[kind]):
		raise SystemExit(f"{path}: scenario differs from {SCENARIOS[kind]}")
	return path, run


def evidence_shell(root: Path, kind: str, note: str, observations: dict[str, Any], extra_raw: dict[str, Any] | None = None) -> dict[str, Any]:
	path, run = load_run(root, kind)
	digest = sealed_digest(path)
	raw = {
		"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": RUN_DIRECTORIES[kind],
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and the ROM reached attract mode without a factory-reset message to dismiss",
		"retained_from": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{path.parent.name}/run.json", "scenario_path": SCENARIOS[kind].relative_to(ROOT).as_posix(), "scenario_sha256": run["scenario"]["sha256"],
		"self_test_pulses": 0, "sha256": sha256_file(path), "snapshot_count": len(run["snapshots"]), **(extra_raw or {}),
	}
	library = "Generated locally from pinned PinMAME and the user-authorized ROM corpus" if kind != "latch" else "Generated locally with a library built from the pinned PinMAME source plus the retained sam-latch-log.patch, which writes every change of the two output latches to a file and changes nothing else"
	return {
		"driver_ids": [DRIVER], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": command(SCENARIOS[kind]) + note, "emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": DRIVER, "observations": observations, "raw_runs": [raw], "rom_archive_sha256": ROM_ARCHIVE["sha256"],
		},
		"source": {
			"attribution": f"{library}; ROM bytes remain external. Public switch writes are host stimuli, never ROM observations. Every retained DMD frame cited here was read visually, and each diagnostic snapshot's interpreted_text is that reading of its pixel SHA-256. Exact external directory manifest {path.parent.name}/{manifest.MANIFEST_FILENAME} SHA-256 {digest} (built by tools/build_external_evidence_manifest.py); it lists the raw trace, the copied scenario, the DMD frames and the isolated state, with no ROM bytes. {rom_attribution()}",
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{path.parent.name}", "quality": "validated",
			"repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": raw["sha256"],
		},
		"states": [], "switches": [], "version": 1,
	}


def action(label: str, kind: str, host: list[int], transitioned: list[int], address: int | None = None, name: str | None = None, observed: bool = False) -> dict[str, Any]:
	"""One named action; ``observed`` marks an action whose checked observation is not a solenoid transition (a verified DMD reading or a recorded lamp rise)."""
	item: dict[str, Any] = {"active_solenoid_addresses": [], "host_stimulus_switch_addresses": host, "input_kind": kind, "label": label, "observed_switch_addresses": [], "result": "observed" if transitioned or observed else "no_matching_transition", "transitioned_solenoid_addresses": transitioned}
	if address is not None:
		item["input_address"] = address
	if name is not None:
		item["input_name"] = name
	return item


def seen_addresses(run: dict[str, Any]) -> dict[str, Any]:
	seen: dict[str, set[int]] = {"solenoid": set(), "lamp": set(), "gi": set()}
	for event in run["events"]:
		if event.get("event") in seen:
			seen[event["event"]].add(event["number"])
	layouts = sorted({(event["depth"], event["height"], event["type"], event["width"]) for event in run["events"] if event.get("event") == "display_available"})
	return {
		"display_layouts_seen": [{"depth": depth, "height": height, "type": kind, "width": width} for depth, height, kind, width in layouts],
		"gi_addresses_seen": sorted(seen["gi"]), "lamp_addresses_seen": sorted(seen["lamp"]), "solenoid_addresses_seen": sorted(seen["solenoid"]),
	}


def switch_text(address: int) -> str:
	if 1 <= address <= 64:
		name = dev.SWITCHES[address][6] if address in dev.SWITCHES else dev.ROM_UNUSED_SWITCH_NAME.format(n=address)
		return f"SWITCH TEST / {name} / LAST SW. #{address} / {' / '.join(dev.matrix_wires(address))}"
	name, last, wires = dev.DEDICATED_ROM_TEXT[address]
	return f"SWITCH TEST / {name} / LAST SW. {last} / {wires}"


def switch_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "switch")
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", BOOT_TEXT), snapshot_record(path.parent, snaps["Select 5: switch test"], "switch test started with every public switch at 0; the grid marks no switch active", "SWITCH TEST / NONE")]
	actions = []
	for address in SWITCH_ADDRESSES:
		text = switch_text(address)
		records.append(snapshot_record(path.parent, snaps[f"hold {address} (held)"], f"switch test while public {address} is held at 1", text))
		step = steps[f"hold {address}"]
		if step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise SystemExit(f"public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {text.split(' / ')[1]}", "switch", [address], sorted(solenoid_changes(step)), address=address, observed=True))
	note = ". The scenario uses the named S.A.M. Back and Select keys only to reach the switch test; every held address is a direct public switch write. Public 81-88 are the flipper button and EOS pairs: pinned sam.c samswitch_r copies each button bit (D-9, D-11, D-13, D-15) into its EOS bit as the CPU reads the dedicated word, so the test names the EOS of the pair whichever bit is held."
	return evidence_shell(root, "switch", note, {"diagnostic_snapshots": records, "named_action_observations": actions}, {"watch_switches": run["watch_switches"]})


def coil_entry(position: int) -> int:
	return dev.COIL_SEQUENCE[(position - 1) % len(dev.COIL_SEQUENCE)]


def coil_text(entry: int) -> str:
	coil = dev.COILS[entry]
	return f"COIL TEST / {coil[3]} / #{entry} / {coil[4]} / {coil[5]}"


def coil_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "coil")
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", BOOT_TEXT), snapshot_record(path.parent, snaps["Select 4: coil menu"], "coil menu", "TEST CYC PREV QUIT HELP / SINGLE COIL TEST")]
	actions = []
	for position in range(1, COIL_POSITIONS + 1):
		entry = coil_entry(position)
		label = "Select 5: single coil test, coil 1 shown" if position == 1 else f"advance coil test {position}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", coil_text(entry), " (selector wrapped)" if position > len(dev.COIL_SEQUENCE) else ""))
		changed = sorted(solenoid_changes(steps[f"fire coil test {position}"]))
		if changed != ([] if entry == 24 else [entry]):
			raise SystemExit(f"selector position {position} shows {entry} but fired {changed}")
		actions.append(action(f"selector position {position} ({dev.COILS[entry][3]}, #{entry}): SELECT " + (f"fires public solenoid {entry}" if changed else "changes no public solenoid"), "key", [], changed, name="service_select"))
	note = ". SELECT energizes the coil on display. The selector visits #1-#20, #22, #24, #26-#29, #31 and #32 in that order and wraps to #1 at position 29; it skips #21, #23, #25 and #30, the windings of the suitcase's stepper motor, which has its own test. SELECT at #24, the optional coil, changes no public solenoid."
	return evidence_shell(root, "coil", note, {"diagnostic_snapshots": records, "named_action_observations": actions})


def lamp_text(number: int) -> str:
	return f"SINGLE LAMP TEST / {dev.LAMPS[number][1]} / LAMP #{number} / {' / '.join(dev.lamp_wires(number))}"


def lamp_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "lamp")
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", BOOT_TEXT), snapshot_record(path.parent, snaps["Select 4: lamp menu, ONE highlighted"], "lamp menu", "ONE ALL ROW COL PREV QUIT HELP / SINGLE LAMP TEST")]
	actions = []
	for position in range(1, 83):
		number = (position - 1) % 80 + 1
		label = "Select 5: single lamp test, lamp 1 shown" if position == 1 else f"advance lamp test {position}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", lamp_text(number), " (selector wrapped)" if position > 80 else ""))
		lit = {item["number"] for item in steps[label].get("transitions", {}).get("lamps", []) if any(item["states"]) and item["number"] <= 80}
		previous = (position - 2) % 80 + 1 if position > 1 else None
		if number not in lit or lit - {number, previous}:
			raise SystemExit(f"lamp test position {position} shows lamp {number} but the lamps lit are {sorted(lit)}")
		text = f"lamp {number} turns on while the position is shown; the only other lamp that turns on in the step is lamp {previous}, the previous position's, as the selector moves" if previous in lit else f"lamp {number} is the only lamp that turns on while the position is shown"
		actions.append(action(f"selector position {position} ({dev.LAMPS[number][1]}, lamp {number}): {text}", "key", [], [], name=steps[label]["key"], observed=True))
	note = ". Positions 81 and 82 wrap to lamps 1 and 2. While a position is shown its lamp blinks. lamp_addresses_seen also includes the attract-mode lamps published before the test was entered."
	return evidence_shell(root, "lamp", note, {"diagnostic_snapshots": records, "named_action_observations": actions, "lamp_addresses_seen": seen_addresses(run)["lamp_addresses_seen"]})


def suitcase_records(root: Path, kind: str) -> tuple[Path, dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
	path, run = load_run(root, kind)
	snaps, records, actions = snapshot_map(run), [], []
	for label, text in SUITCASE_TEXT.items():
		records.append(snapshot_record(path.parent, snaps[label], label, text))
	for step in run["steps"]:
		if "switch" in step and step["label"] in SUITCASE_TEXT:
			changes = {item["number"]: item["states"] for item in step.get("transitions", {}).get("solenoids", [])}
			if changes and sorted(changes) != sorted(dev.STEPPERS):
				raise SystemExit(f"{step['label']}: public solenoids {sorted(changes)} changed, not the four motor windings together")
			motion = "the four motor windings " + ("turn on together" if any(next(iter(changes.values()))) else "turn off together") if changes else "no public solenoid changes"
			actions.append(action(f"{step['label']}: {motion}; the display then reads {SUITCASE_TEXT[step['label']]}", "switch", [step["switch"]], sorted(changes), address=step["switch"], observed=True))
	return path, run, records, actions


SUITCASE_NOTE = ". Public 0, -1 and -2 are the coin door's Select, Plus and Minus buttons, pressed as switches. Switch 48 is written by the host where the motor's cam would work it: it is held closed from power-up to the test, opened after the first Plus, and then closed and opened during the movements. The test calls the suitcase open at first, although 48 is held closed; the held switch did not follow the movement the ROM made at power-up, as the cam would have. A closing movement ends when 48 closes."


def suitcase_summary(root: Path) -> dict[str, Any]:
	_, run, records, actions = suitcase_records(root, "suitcase")
	return evidence_shell(root, "suitcase", SUITCASE_NOTE, {"diagnostic_snapshots": records, "named_action_observations": actions, **seen_addresses(run)}, {"watch_switches": run["watch_switches"]})


def latch_movements(directory: Path) -> list[dict[str, Any]]:
	"""The motor's movements in the latch log: pairs of energized windings, 10 ms apart, always one place on in ``PHASE_ORDER``."""
	latches, pairs = {0: 0, 1: 0}, []
	for line in (directory / "suitcase-latches.txt").read_text(encoding="ascii").splitlines():
		when, bank, value = line.split()
		latches[int(bank)] = int(value, 16)
		on = tuple(sorted((number for (at, mask), number in PHASE_BITS.items() if latches[at] & mask), key=lambda number: (number not in (21, 23), number)))
		if pairs and abs(pairs[-1][0] - float(when)) < 1e-6:
			pairs[-1] = (float(when), on)
		else:
			pairs.append((float(when), on))
	movements: list[list[tuple[float, tuple[int, ...]]]] = []
	for when, on in pairs:
		if len(on) != 2:
			if len(on) == 1 and movements and when - movements[-1][-1][0] < 0.05:
				raise RuntimeError(f"a single winding is on at {when} s inside a movement")
			continue
		if on not in PHASE_ORDER:
			raise RuntimeError(f"windings {on} are on together at {when} s")
		if movements and when - movements[-1][-1][0] < 0.05:
			before = PHASE_ORDER.index(movements[-1][-1][1])
			if PHASE_ORDER.index(on) != (before + 1) % 4:
				raise RuntimeError(f"the phases jump from {movements[-1][-1][1]} to {on} at {when} s")
			movements[-1].append((when, on))
		else:
			movements.append([(when, on)])
	return [{"start_s": round(item[0][0], 3), "end_s": round(item[-1][0], 3), "steps": len(item) - 1, "first_pair": list(item[0][1]), "last_pair": list(item[-1][1]), "step_ms": [round(1000 * min(b[0] - a[0] for a, b in zip(item, item[1:])), 2), round(1000 * max(b[0] - a[0] for a, b in zip(item, item[1:])), 2)]} for item in movements]


def latch_summary(root: Path) -> dict[str, Any]:
	path, run, records, actions = suitcase_records(root, "latch")
	movements = latch_movements(path.parent)
	note = SUITCASE_NOTE + (" The retained suitcase-latches.txt lists the time, the latch (0 drives Q17-Q24, 1 drives Q25-Q32) and the byte written. Read from it: the motor makes " + str(len(movements)) + " movements; in each, two windings are on at a time in the order Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25 and round again, for opening and closing alike: "
	                        + "; ".join(f"{item['start_s']} to {item['end_s']} s, {item['steps']} steps of {item['step_ms'][0]} to {item['step_ms'][1]} ms, from Q{item['first_pair'][0]}+Q{item['first_pair'][1]} to Q{item['last_pair'][0]}+Q{item['last_pair'][1]}" for item in movements) + ".")
	return evidence_shell(root, "latch", note, {"diagnostic_snapshots": records, "named_action_observations": actions, **seen_addresses(run)}, {"watch_switches": run["watch_switches"]})


GAMEPLAY_NOTE = ". Every public switch write is a host stimulus, never a ROM observation; each observation lists the public solenoids that changed during the step and the lamps that turned on. The first steps only seat the four trough balls and hold the suitcase's home switch 48 closed."


def gameplay_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "gameplay")
	snaps, actions = snapshot_map(run), []
	readings = frame_readings()[path.parent.name]
	for step in run["steps"]:
		if "switch" not in step or step["label"].startswith("initial "):
			continue
		changes = solenoid_changes(step)
		detail = ", ".join(f"public {number} changed {count} times" for number, count in sorted(changes.items())) or "no public solenoid changed"
		lamps = sorted(item["number"] for item in step.get("transitions", {}).get("lamps", []) if any(item["states"]))
		actions.append(action(f"{step['label']}: {detail}; lamps turned on: {', '.join(map(str, lamps)) or 'none'}", "switch", [step["switch"]], sorted(changes), address=step["switch"], observed=bool(lamps)))
	records = [snapshot_record(path.parent, snaps[label], label, pin["reading"]) for label, pin in readings.items()]
	return evidence_shell(root, "gameplay", GAMEPLAY_NOTE, {"diagnostic_snapshots": records, "named_action_observations": actions, **seen_addresses(run)}, {"watch_switches": run["watch_switches"]})


BUILDERS = {"switch": switch_summary, "coil": coil_summary, "lamp": lamp_summary, "suitcase": suitcase_summary, "latch": latch_summary, "gameplay": gameplay_summary}


def build_all(root: Path) -> dict[str, dict[str, Any]]:
	"""Every committed summary, keyed by file name, derived from the retained runs under ``root``."""
	return {SUMMARIES[kind]: builder(root) for kind, builder in BUILDERS.items()}


def document_bytes(document: dict[str, Any]) -> bytes:
	return (json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true", help="rebuild every summary from the sealed runs and refuse drift")
	group.add_argument("--write", action="store_true", help="rebuild every summary from the sealed runs and write them")
	group.add_argument("--seal-new", action="store_true", help="seal the retained run directories that have no manifest yet; never reseals one")
	args = parser.parse_args()
	root = artifacts_root()
	roms = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
	if roms:
		verify_rom_library(Path(roms))
	if args.seal_new:
		print("\n".join(seal_new(root)) or "every run directory already has a manifest")
		return
	documents = build_all(root)
	if args.write:
		for name, document in documents.items():
			(RUNTIME_ROOT / name).write_bytes(document_bytes(document))
		print(f"wrote {len(documents)} summaries")
		return
	drift = [name for name, document in documents.items() if not (RUNTIME_ROOT / name).is_file() or (RUNTIME_ROOT / name).read_bytes() != document_bytes(document)]
	if drift:
		raise SystemExit("drift in: " + ", ".join(drift))
	print(f"{len(documents)} runtime summaries of 24 are current")


if __name__ == "__main__":
	main()
