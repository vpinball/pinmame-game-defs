"""Summarize the retained Stern Indiana Jones harness runs into compact committed evidence.

The raw runs (``run.json``, DMD frames, isolated state) stay under the working root's
``review-artifacts/indiana-jones-2008/harness/<kind>-sweep-ij4_210/``; this script writes one summary
per run to ``evidence/runtime/sam/``. Every ``interpreted_text`` is a visual reading pinned with its
frame's pixel hash in ``tools/seeds/stern/indiana-jones-2008-frame-readings.json``; a run whose frame,
manifest or reading differs from its pin is refused. Run directories are never resealed: changed raw
evidence belongs in a successor directory with a new pin in ``RUN_MANIFESTS``.

Usage (needs ``PINMAME_REVIEW_ARTIFACTS_ROOT``)::

	python tools/indiana_jones_stern_runtime.py --check
	python tools/indiana_jones_stern_runtime.py --write
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import build_external_evidence_manifest as manifest  # noqa: E402
import indiana_jones_stern_devices as dev  # noqa: E402

ROOT = TOOLS.parent
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
MACHINE_ID = "stern.indiana-jones.2008"
DRIVER = "ij4_210"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCENARIOS = {
	"switch": ROOT / "tools/harness-scenarios/stern/bbh-switch-test-sweep.json",
	"dedicated": ROOT / "tools/harness-scenarios/stern/family-guy-2007-dedicated-switch-sweep.json",
	"coil": ROOT / "tools/harness-scenarios/stern/indiana-jones-2008-coil-sweep.json",
	"lamp": ROOT / "tools/harness-scenarios/stern/family-guy-2007-lamp-sweep.json",
}
HARNESS_RELATIVE = "indiana-jones-2008/harness"
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/indiana-jones-2008-frame-readings.json"
BOOT_TEXT = "INDIANA JONES / U.S.A. V2.1 / ENGLISH"
PGM_HEADER = b"P5\n128 32\n255\n"
# The archive in the read-only ROM library the runs booted from. The raw traces record only that
# library's directory, so the archive was hashed after the runs, on ROM_HASHED_ON.
ROM_ARCHIVE = {"sha256": "a4795a58f50be8f741fd565a4fc5545bc3525472d3dfce923914cf3d4fc3501b", "member": "IND_V2-1_A.BIN", "size": 29809124, "crc32": "b96e6fd2", "sha1": "f59cbdefc5ab6b21662981b3eb681fd8bd7ade54"}
ROM_HASHED_ON = "2026-12-23"
# The reviewed manifest digest of every retained run directory.
RUN_MANIFESTS: dict[str, str] = {
	"boot-start-ij4_210": "d7946dcc427bc666ab594e5facf3cedf9609d4c590d0e3b1bcf17b3b749046ee",
	"coil-sweep-ij4_210": "76bd8d0b3f22f674e48ddb104740ddc3ee55660e92e8f155b4a00083ad0b789b",
	"dedicated-sweep-ij4_210": "1f30d4c180f041f547769e6b37ad6d1b6011844392dc583373210daa14b96c8e",
	"lamp-sweep-ij4_210": "c012fad3b7d96f9a0aed05d41e977bea010b647d9042f36284fff295c68c70d3",
	"switch-sweep-ij4_210": "f3440f8a0ea87f690029244b70c457708901901f87f5223ef23e2810db736f81",
}

DEDICATED_ADDRESSES = list(range(65, 73)) + list(range(81, 89)) + [-7, -6, -5, -4]
# What the switch test printed for each held dedicated address (read from the frames).
DEDICATED_TEXT = {
	65: "LEFT COIN SLOT / LAST SW. D-1", 66: "CENTER COIN SLOT / LAST SW. D-2", 67: "RIGHT COIN SLOT / LAST SW. D-3", 68: "FOURTH COIN SLOT / LAST SW. D-4",
	69: "FIFTH COIN SLOT / LAST SW. D-5", 70: "DEDICATED SW. #6 / LAST SW. D-6", 71: "DEDICATED SW. #7 / LAST SW. D-7", 72: "DEDICATED SW. #8 / LAST SW. D-8",
	81: "RIGHT FLIPPER E.O.S. / LAST SW. D-12", 82: "RIGHT FLIPPER E.O.S. / LAST SW. D-12", 83: "LEFT FLIPPER E.O.S. / LAST SW. D-10", 84: "LEFT FLIPPER E.O.S. / LAST SW. D-10",
	85: "DEDICATED SW. #16 / LAST SW. D-16", 86: "DEDICATED SW. #16 / LAST SW. D-16", 87: "DEDICATED SW. #14 / LAST SW. D-14", 88: "DEDICATED SW. #14 / LAST SW. D-14",
	-7: "TILT PENDULUM / LAST SW. D-17", -6: "SLAM TILT / LAST SW. D-18", -5: "TICKET NOTCH / LAST SW. D-19", -4: "DEDICATED SW. #20 / LAST SW. D-20",
}
# Coil test: selector position -> public solenoid it drives (None: nothing published). Positions 33-35 are the
# auxiliary LED flash rows #36-#38; position 36 wraps to #1.
COIL_SELECTOR: list[int | None] = [*range(1, 24), None, *range(25, 33), 54, 55, 56, 1, 2, 3, 4, 5]
# Motor tests: the responder step that ends each motor run, and what the scenario did there.
MOTOR_STOPS = {6: ("temple leaves home: switch 53 open", 53, 0), 27: ("ark reaches far stop: switch 50 closed", 50, 1), 30: ("swordsman reaches far stop: switch 64 closed", 64, 1)}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def artifacts_root() -> Path:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	return Path(value)


def snapshot_map(run: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {snapshot["label"]: snapshot for snapshot in run["snapshots"]}


def solenoids_changed(step: dict[str, Any]) -> list[int]:
	return sorted(item["number"] for item in step.get("transitions", {}).get("solenoids", []))


def frame_readings() -> dict[str, dict[str, dict[str, str]]]:
	seed = json.loads(FRAME_READINGS_PATH.read_text(encoding="utf-8"))
	if seed.get("format") != "pinmame-frame-readings" or seed.get("machine_id") != MACHINE_ID:
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} is not this machine's frame-readings seed")
	return seed["runs"]


def frame_file_sha256(path: Path, depth: int) -> set[str]:
	"""The pixel hashes a retained 128x32 PGM can stand for: its levels as stored, or scaled back to the layout depth."""
	data = path.read_bytes()
	if not data.startswith(PGM_HEADER) or len(data) != len(PGM_HEADER) + 128 * 32:
		raise RuntimeError(f"{path} is not a 128x32 binary PGM with maxval 255 and a 4,096-byte payload")
	body = data[len(PGM_HEADER):]
	max_level = (1 << depth) - 1
	return {hashlib.sha256(body).hexdigest(), hashlib.sha256(bytes(round(value * max_level / 255) for value in body)).hexdigest()}


def snapshot_record(run_dir: Path, snapshot: dict[str, Any], label: str, text: str, suffix: str = "") -> dict[str, Any]:
	"""A snapshot whose text is the pinned reading of its frame; the device tables must print the same text."""
	display = snapshot["displays"][0]
	where = f"{run_dir.name} / {snapshot['label']!r}"
	pin = frame_readings().get(run_dir.name, {}).get(snapshot["label"])
	if pin is None:
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} does not pin {where}")
	if display["pixel_sha256"] != pin["pixel_sha256"]:
		raise RuntimeError(f"{where} does not carry the frame the curator read")
	frame = run_dir / "dmd" / re.split(r"[\\/]", display["artifact"])[-1]
	if pin["pixel_sha256"] not in frame_file_sha256(frame, int(display["layout"]["depth"])):
		raise RuntimeError(f"{frame} is not the frame the curator read")
	if pin["reading"] != text:
		raise RuntimeError(f"{where}: the pinned reading {pin['reading']!r} differs from the device tables' {text!r}")
	return {"active_solenoid_addresses": sorted(snapshot.get("active_solenoids", [])), "display_index": display["index"], "interpreted_text": pin["reading"] + suffix, "label": label, "nonzero_pixels": display["nonzero_pixels"], "pixel_sha256": display["pixel_sha256"]}


ROM_NOTE = (f"The raw trace records only the ROM library directory it booted from; rom_archive_sha256 is the digest of {DRIVER}.zip in that read-only library, hashed on {ROM_HASHED_ON} after the run. "
            f"Its image member {ROM_ARCHIVE['member']} ({ROM_ARCHIVE['size']} bytes, CRC {ROM_ARCHIVE['crc32']}, SHA-1 {ROM_ARCHIVE['sha1']}) is the image pinned sam.c lists.")


def verify_rom_library(roms: Path) -> None:
	"""Check a configured ROM library's archive against its pin."""
	import zipfile

	path = roms / f"{DRIVER}.zip"
	if not path.is_file() or sha256_file(path) != ROM_ARCHIVE["sha256"]:
		raise RuntimeError(f"{path} is missing or is not the pinned archive")
	with zipfile.ZipFile(path) as archive:
		info = archive.getinfo(ROM_ARCHIVE["member"])
		if (info.file_size, format(info.CRC, "08x"), hashlib.sha1(archive.read(info)).hexdigest()) != (ROM_ARCHIVE["size"], ROM_ARCHIVE["crc32"], ROM_ARCHIVE["sha1"]):
			raise RuntimeError(f"{path} member {ROM_ARCHIVE['member']} differs from its pin")


def evidence_shell(kind: str, run: dict[str, Any], run_path: Path, directory_digest: str, command_template: str, observations: dict[str, Any], scenario_path: Path | None, extra_raw: dict[str, Any]) -> dict[str, Any]:
	raw = {
		"action_count": run["scenario"]["action_count"] if run.get("scenario") else 0,
		"initial_switches": run["initial_switches"],
		"name": f"{kind}-{DRIVER}",
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and the ROM reached attract mode without a factory-reset message to dismiss",
		"retained_from": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{run_path.parent.name}/run.json",
		"self_test_pulses": 0,
		"sha256": sha256_file(run_path),
		"snapshot_count": len(run["snapshots"]),
	}
	if scenario_path is not None:
		raw["scenario_path"] = scenario_path.relative_to(ROOT).as_posix()
		raw["scenario_sha256"] = run["scenario"]["sha256"]
	raw.update(extra_raw)
	return {
		"driver_ids": [DRIVER], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": command_template,
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": DRIVER, "observations": observations, "raw_runs": [raw],
			"rom_archive_sha256": ROM_ARCHIVE["sha256"],
		},
		"source": {
			"attribution": f"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are host stimuli, never ROM observations. The runner can checkpoint only segment-display text, so the DMD service-menu navigation is counted key pulses; each diagnostic snapshot's interpreted_text is the curator's visual reading of the frame with its pixel SHA-256, pinned in tools/seeds/stern/indiana-jones-2008-frame-readings.json. {ROM_NOTE} Exact external directory manifest {run_path.parent.name}/manifest.json SHA-256 {directory_digest} (built by tools/build_external_evidence_manifest.py); it lists the raw trace, {"the copied scenario, " if scenario_path is not None else ""}the DMD frames and the isolated mutable state, with no ROM bytes.",
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{run_path.parent.name}", "quality": "validated",
			"repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": raw["sha256"],
		},
		"states": [], "switches": [], "version": 1,
	}


def command(scenario: Path) -> str:
	return f"python tools/run_pinmame_harness.py --library <libpinmame> --game {DRIVER} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario {scenario.relative_to(ROOT).as_posix()} --dmd-dir <external-dmd-dir> --output <external-run.json>"


def sealed_digest(run_path: Path) -> str:
	"""The run directory's manifest digest; refuses a directory changed since it was sealed or whose manifest is not the pinned one."""
	try:
		digest = manifest.check_manifest(run_path.parent, DRIVER)
	except ValueError as error:
		raise RuntimeError(str(error)) from error
	pinned = RUN_MANIFESTS.get(run_path.parent.name)
	if digest != pinned:
		raise RuntimeError(f"{run_path.parent.name}: manifest digest {digest} is not the pinned {pinned}; put changed evidence in a successor directory")
	return digest


def load_run(root: Path, kind: str) -> tuple[Path, dict[str, Any]]:
	path = root / HARNESS_RELATIVE / f"{kind}-sweep-{DRIVER}" / "run.json"
	if not path.is_file():
		raise SystemExit(f"missing retained run {path}")
	run = json.loads(path.read_text(encoding="utf-8"))
	if run.get("failure"):
		raise SystemExit(f"{path}: the run failed")
	if run["library_sha256"] != PINNED_LIBRARY_SHA256:
		raise SystemExit(f"{path}: unexpected library")
	if run["game"] != DRIVER:
		raise SystemExit(f"{path}: driver {run['game']!r}")
	scenario = SCENARIOS[kind]
	if run["scenario"]["sha256"] != sha256_file(scenario):
		raise SystemExit(f"{path}: scenario differs from {scenario}")
	return path, run


def action(label: str, kind: str, host: list[int], transitioned: list[int], address: int | None = None, name: str | None = None, active: list[int] | None = None) -> dict[str, Any]:
	item: dict[str, Any] = {"active_solenoid_addresses": sorted(active or []), "host_stimulus_switch_addresses": host, "input_kind": kind, "label": label, "observed_switch_addresses": [], "result": "observed" if transitioned else "no_matching_transition", "transitioned_solenoid_addresses": transitioned}
	if address is not None:
		item["input_address"] = address
	if name is not None:
		item["input_name"] = name
	return item


def switch_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "switch")
	digest = sealed_digest(path)
	snaps = snapshot_map(run)
	steps = {step["label"]: step for step in run["steps"]}
	records = [snapshot_record(path.parent, snaps["booted"], "power-up display", BOOT_TEXT), snapshot_record(path.parent, snaps["Select 5: switch test"], "switch test started with every public switch at 0", "SWITCH TEST / NONE")]
	actions = []
	for address in range(1, 65):
		name = dev.SWITCHES[address][7] if address in dev.SWITCHES else f"SWITCH #{address}"
		records.append(snapshot_record(path.parent, snaps[f"hold {address} (held)"], f"switch test while public {address} is held at 1", f"SWITCH TEST / {name} / LAST SW. #{address}"))
		step = steps[f"hold {address}"]
		if step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise SystemExit(f"public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {name}", "switch", [address], solenoids_changed(step), address=address, active=snaps[f"hold {address} (held)"]["active_solenoids"]))
	return evidence_shell("switch-test-sweep", run, path, digest, command(SCENARIOS["switch"]) + ". The scenario uses the named S.A.M. Back and Select keys only to reach the switch test; every held address is a direct public switch write in the playfield matrix. Each held frame's interpreted_text transcribes the switch name and LAST SW line; the wire-colour line below them is not transcribed.", {"diagnostic_snapshots": records, "named_action_observations": actions}, SCENARIOS["switch"], {"watch_switches": run["watch_switches"]})


def dedicated_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "dedicated")
	digest = sealed_digest(path)
	snaps = snapshot_map(run)
	steps = {step["label"]: step for step in run["steps"]}
	records = [snapshot_record(path.parent, snaps["booted"], "power-up display", BOOT_TEXT), snapshot_record(path.parent, snaps["Select 5: switch test"], "switch test started", "SWITCH TEST / NONE")]
	actions = []
	for address in DEDICATED_ADDRESSES:
		text = DEDICATED_TEXT[address]
		records.append(snapshot_record(path.parent, snaps[f"hold {address} (held)"], f"switch test while public {address} is held at 1", f"SWITCH TEST / {text}"))
		step = steps[f"hold {address}"]
		if step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise SystemExit(f"public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {text.split(' / ')[0]}", "switch", [address], solenoids_changed(step), address=address, active=snaps[f"hold {address} (held)"]["active_solenoids"]))
	return evidence_shell("dedicated-switch-sweep", run, path, digest, command(SCENARIOS["dedicated"]) + ". Public 81-88 are the flipper button and EOS pairs: pinned sam.c samswitch_r copies each button bit (D-9, D-11, D-13, D-15) into its EOS bit as the CPU reads the dedicated word, so the switch test names the EOS of the pair whichever bit is held. The copy does not reach the public switches: a held button leaves its public EOS switch at 0. Holding the lower flipper buttons 84 and 82 also energizes the flipper coils 15 and 16 in the switch test.", {"diagnostic_snapshots": records, "named_action_observations": actions}, SCENARIOS["dedicated"], {})


def coil_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "coil")
	digest = sealed_digest(path)
	snaps = snapshot_map(run)
	steps = {step["label"]: step for step in run["steps"]}
	records = [snapshot_record(path.parent, snaps["booted"], "power-up display", BOOT_TEXT)]
	actions = []
	for position, number in enumerate(COIL_SELECTOR, start=1):
		label = f"fire coil test {position}"
		if number is None:
			text = "COIL TEST / OPTIONAL COIL / #24 / RED / VIO-GRY"
		else:
			name, wires = dev.COIL_ROM_NAMES[number]
			shown = name if number < 54 else name.rsplit(" #", 1)[0]
			manual_number = number if number < 54 else int(name.rsplit("#", 1)[1])
			text = f"COIL TEST / {shown} / #{manual_number} / {wires}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", text, " (selector wrapped)" if position > 35 else ""))
		step = steps[label]
		changed = solenoids_changed(step)
		expected = [] if number is None else [number]
		if changed != expected:
			raise SystemExit(f"selector position {position} expected {expected} but changed {changed}")
		detail = f"public solenoid {number}" if number is not None else "no public solenoid"
		actions.append(action(f"selector position {position} ({text.replace(' / ', '; ')}): SELECT changes {detail}", "key", [], changed, name="service_select", active=snaps[label]["active_solenoids"]))
		if number in MOTOR_STOPS:
			stop_label, switch, state = MOTOR_STOPS[number]
			stop = steps[stop_label]
			stopped = [item["number"] for item in stop.get("transitions", {}).get("solenoids", []) if item["states"] == [0]]
			if stopped != [number]:
				raise SystemExit(f"motor {number} did not stop at {stop_label!r}")
			actions.append(action(f"motor test #{number}: public solenoid {number} stays on until the host writes switch {switch} to {state} ({stop_label}), then turns off", "switch", [switch], [number], address=switch))
	return evidence_shell("coil-test-sweep", run, path, digest, command(SCENARIOS["coil"]) + ". SELECT energizes the coil on display. The motor home switches 53, 51 and 63 are written closed after boot; after each motor test fires, the scenario opens the home switch, closes the far switch, opens it and closes the home switch again, so the ROM's motor test can finish. Position 24 (OPTIONAL COIL #24) publishes nothing; positions 33-35 are the auxiliary LED flash rows #36-#38, which drive public solenoids 54-56; position 36 wraps to #1.", {"diagnostic_snapshots": records, "named_action_observations": actions}, SCENARIOS["coil"], {"watch_switches": run["watch_switches"]})


def lamp_summary(root: Path) -> dict[str, Any]:
	path, run = load_run(root, "lamp")
	digest = sealed_digest(path)
	snaps = snapshot_map(run)
	steps = {step["label"]: step for step in run["steps"]}
	records = [snapshot_record(path.parent, snaps["booted"], "power-up display", BOOT_TEXT)]
	actions = []
	seen: set[int] = set()
	for position in range(1, 82):
		number = position if position <= 80 else 1
		label = "Select 5: single lamp test, lamp 1 shown" if position == 1 else f"advance lamp test {position}"
		name = dev.LAMPS[number][2] if number in dev.LAMPS else f"NOT USED #{number}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", f"SINGLE LAMP TEST / {name} / LAMP #{number}"))
		lamps = steps[label].get("transitions", {}).get("lamps", [])
		lit = {item["number"] for item in lamps if any(item["states"])}
		previous = (position - 2) % 80 + 1 if position > 1 else None
		if number not in lit or lit - {number, previous}:
			raise SystemExit(f"lamp test position {position} shows lamp {number} but the lamps lit are {sorted(lit)}")
		item = action(f"selector position {position} ({name}, lamp {number}): lamp {number} is the only lamp-matrix address that turns on for the position (the lamp before it may finish its blink)", "key", [], [], name=steps[label]["key"])
		item["result"] = "observed"
		seen |= lit
		actions.append(item)
	return evidence_shell("lamp-test-sweep", run, path, digest, command(SCENARIOS["lamp"]) + ". Position 81 wraps to lamp 1. The action records carry no lamp field: each label names the lamp the raw trace shows turning on, checked when this summary is built, and transitioned_solenoid_addresses is empty because the lamp test drives no solenoid.", {"diagnostic_snapshots": records, "lamp_addresses_seen": sorted(seen), "named_action_observations": actions}, SCENARIOS["lamp"], {})


def boot_summary(root: Path) -> dict[str, Any]:
	path = root / HARNESS_RELATIVE / f"boot-start-{DRIVER}" / "run.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	if run.get("failure") or run["library_sha256"] != PINNED_LIBRARY_SHA256 or run["game"] != DRIVER:
		raise SystemExit(f"{path}: unusable boot run")
	digest = sealed_digest(path)
	seen: dict[str, set[int]] = {"solenoid": set(), "lamp": set(), "gi": set()}
	for event in run["events"]:
		if event.get("event") in seen:
			seen[event["event"]].add(event["number"])
	observations = {
		"display_layouts_seen": [{"depth": 4, "height": 32, "type": 14, "width": 128}],
		"gi_addresses_seen": sorted(seen["gi"]), "lamp_addresses_seen": sorted(seen["lamp"]), "solenoid_addresses_seen": sorted(seen["solenoid"]),
	}
	command_template = f"python tools/run_pinmame_harness.py --library <libpinmame> --game {DRIVER} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --ready-timeout 90 --boot-wait 30 --initial-switch 18 --initial-switch 19 --initial-switch 20 --initial-switch 21 --initial-switch 51 --initial-switch 53 --initial-switch 63 --initial-switch 83 --initial-switch 81 --pulse 65:300:0.7 (six times) --pulse 16:500:4 --observe 6 --dmd-dir <external-dmd-dir> --output <external-run.json>. The run has no scenario, so action_count is 0: its {len(run['steps'])} host pulses (six coins and Start) are the runner's own --pulse options."
	return evidence_shell("boot-start", run, path, digest, command_template, observations, None, {})


def build_all(root: Path) -> dict[str, dict[str, Any]]:
	return {
		f"indiana-jones-stern-{DRIVER}-boot-start.json": boot_summary(root),
		f"indiana-jones-stern-{DRIVER}-switch-test-sweep.json": switch_summary(root),
		f"indiana-jones-stern-{DRIVER}-dedicated-switch-sweep.json": dedicated_summary(root),
		f"indiana-jones-stern-{DRIVER}-coil-test-sweep.json": coil_summary(root),
		f"indiana-jones-stern-{DRIVER}-lamp-test-sweep.json": lamp_summary(root),
	}


def document_bytes(document: dict[str, Any]) -> bytes:
	return (json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true", help="rebuild every summary from the sealed runs and refuse drift")
	group.add_argument("--write", action="store_true", help="rebuild every summary from the sealed runs and write them")
	args = parser.parse_args()
	roms = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
	if roms:
		verify_rom_library(Path(roms))
	documents = {RUNTIME_ROOT / name: document_bytes(document) for name, document in build_all(artifacts_root()).items()}
	if args.write:
		for path, wanted in documents.items():
			path.write_bytes(wanted)
			print(f"wrote {path.name}")
		return
	drift = [path.name for path, wanted in documents.items() if not path.is_file() or path.read_bytes() != wanted]
	if drift:
		raise SystemExit("drift in: " + ", ".join(drift))
	print(f"{len(documents)} runtime summaries are current")


if __name__ == "__main__":
	main()
