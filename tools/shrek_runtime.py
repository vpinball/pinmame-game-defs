"""Summarize the retained Stern Shrek (2008) harness runs into compact committed evidence.

The raw runs (``run.json``, DMD frames, isolated state) stay under the working root's
``review-artifacts/shrek-2008/harness/<kind>-<driver>/``. ``--seal-new`` copies the scenario beside
each run that has no manifest yet and seals its directory with ``build_external_evidence_manifest``;
it never reseals one. ``--write`` verifies every seal and writes one summary per run to
``evidence/runtime/sam/``; ``--check`` verifies the seals the same way and refuses drift.
Every ``interpreted_text`` is the curator's visual reading of the frame whose pixel hash it carries,
pinned in ``tools/seeds/stern/shrek-2008-frame-readings.json`` (and transcribed in
``evidence/excerpts/stern.shrek.2008/rom-service-tests.md``). The builder refuses a cited snapshot
that carries another frame, a retained PGM that does not hash to the pinned pixels, and device
tables that would print a different text; the pixel hashes and nonzero-pixel counts are copied from
the raw run, so a misreading cannot change them. The ``shr_141`` gameplay
probe ran under the fast-flip memory wrapper retained in its directory; its log is transcribed in
``evidence/excerpts/stern.shrek.2008/fast-flip-diagnostic.md`` and parsed here, so the summary's
account of the word, the getter and the callback stream is rebuilt from the log and trace. The
castle-guard and latch-gate pulse sequences and the Donkey stepper's boot pulses are likewise read from the raw traces.
Each summary's ROM archive digest is the pin in ``ROM_ARCHIVES``, never a hash of today's library,
and its attribution says that the pin was hashed after the run because the trace records no digest;
with ``PINMAME_ROM_LIBRARY_ROOT`` set, both modes also check that library against the pins.

Usage (needs ``PINMAME_REVIEW_ARTIFACTS_ROOT``)::

	python tools/shrek_runtime.py --seal-new   # seal run directories that have no manifest yet
	python tools/shrek_runtime.py --write      # rebuild from the sealed runs and write the summaries
	python tools/shrek_runtime.py --check      # rebuild from the sealed runs and refuse drift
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
import shrek_devices as dev  # noqa: E402

ROOT = TOOLS.parent
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
MACHINE_ID = "stern.shrek.2008"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCENARIOS = {
	"switch": ROOT / "tools/harness-scenarios/stern/nba-2009-switch-test-sweep.json",
	"coil": ROOT / "tools/harness-scenarios/stern/nba-2009-coil-sweep.json",
	"lamp": ROOT / "tools/harness-scenarios/stern/nba-2009-lamp-sweep.json",
	"gameplay": ROOT / "tools/harness-scenarios/stern/shrek-2008-gameplay-probe.json",
	"guard-closed": ROOT / "tools/harness-scenarios/stern/shrek-2008-castle-guard-probe.json",
	"guard-open": ROOT / "tools/harness-scenarios/stern/shrek-2008-castle-guard-probe-open.json",
	"latch": ROOT / "tools/harness-scenarios/stern/shrek-2008-latch-gate-probe.json",
}
RUN_DIRECTORIES = {"switch": "switch-sweep", "coil": "coil-sweep", "lamp": "lamp-sweep", "gameplay": "gameplay-probe", "guard-closed": "castle-guard-probe-closed", "guard-open": "castle-guard-probe-open", "latch": "latch-gate-probe"}
DRIVERS = ("shr_141", "shr_130")
VERSIONS = {"shr_141": "V1.41", "shr_130": "V1.3"}
HARNESS_RELATIVE = "shrek-2008/harness"
# The curator's visual reading of every cited DMD frame, pinned by pixel SHA-256 (read on 3x contact sheets of the retained PGMs).
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/shrek-2008-frame-readings.json"
SWITCH_ADDRESSES = [*range(1, 73), *range(81, 89), -7, -6, -5, -4]
COIL_POSITIONS = 40
# The selector's 31 positions before it wraps: #1-#19, #21, #23, #25-#32, then the two auxiliary positions.
COIL_SEQUENCE: list[int | str] = [*range(1, 20), 21, 23, *range(25, 33), "AUX 1", "AUX 3"]
AUX_TEXT = {"AUX 1": ("AUX 1: TICKET ADVANCE", 33, "BRN / WHT"), "AUX 3": ("AUX 3: TICKET ENABLE", 35, "BRN / ORG")}
FASTFLIP_ADDRESS = "0x01068fde"
# The archives in the read-only ROM library the runs booted from. The raw traces record only that
# library's directory, never an archive digest, so these were hashed after the runs, on ROM_HASHED_ON;
# each archive's file time predates the runs. The summaries carry these pins and say how they were
# taken, and a configured ROM library is checked against them rather than hashed into the evidence.
ROM_ARCHIVES: dict[str, dict[str, Any]] = {
	"shr_130": {"sha256": "75429cbd3f18ee9667be2ee83ef882b52cfd0110d25f5d54b74e68567cb6268d", "member": "shr_130.bin", "size": 29034532, "crc32": "0c4efde5", "sha1": "58e156a43fef983d48f6676e8d65fb30d45f8ec3",
	            "driver_crc32": "0c4efde5", "driver_sha1": "58e156a43fef983d48f6676e8d65fb30d45f8ec3", "file_time": "2016-03-12T07:53:14Z"},
	"shr_141": {"sha256": "70c118d6e4c8affad9f2e926c81aabe0c95988be02aa1d8ba7ef3b9c94f2e283", "member": "shr_141.bin", "size": 29708944, "crc32": "362f3a3b", "sha1": "3de2cc7ddafaf818216a56d33314e08241d61bf0",
	            "driver_crc32": "f4f847ce", "driver_sha1": "d28f9186bb04036e9ff56d540e70a50f0816051b", "file_time": "2022-04-15T14:26:20Z"},
}
ROM_HASHED_ON = "2026-11-27"
# The reviewed manifest digest of every retained run directory. --write and --check refuse a directory
# whose manifest no longer has its pinned digest, and --seal-new refuses to seal a pinned directory:
# changed raw evidence belongs in a successor directory with a new pin.
RUN_MANIFESTS: dict[str, str] = {
	"switch-sweep-shr_141": "16f6f3b6c18f5b92136b4fb9d0932e20ca42fa4b98eca5271ba2f8bc3207751c",
	"switch-sweep-shr_130": "ef3a1bbdb60e66ee7af3f37ede87dd42bcc7a420903a665f3dd2cf5954fbaad1",
	"coil-sweep-shr_141": "1c397d03130a4f8fc0702228a22c2e044a695cede8e10dbf20bcbe7cb21ee549",
	"coil-sweep-shr_130": "f11919a951270f7a45aabc790a5a162661bf50c567da936c88e81a23a0af118b",
	"lamp-sweep-shr_141": "e16b8b1faff39bed41b3cdcd3da804e7443aa3cb375e4efcb329c62610d4f438",
	"lamp-sweep-shr_130": "76ae5a10e2f7a42eb22b4b047a4ab6333858120f64cd602cf2740b8ec668e426",
	"gameplay-probe-shr_141": "12c15c672fe496fe8cb272c423059899df595b4f011c80fc7022895858fb372a",
	"gameplay-probe-shr_130": "8af05b320ba18b5794a49e47ec6205426dea8968d476a968fdc5e1270b9178bf",
	"castle-guard-probe-closed-shr_141": "4e481bcb556f87124c9bfd47f46ec302eca3bf8297d40fab6b5cdec4dac50430",
	"castle-guard-probe-closed-shr_130": "14202141ca40da994313d2feb2d6c98347ab5a5b0137ab103a32d7e635575dce",
	"castle-guard-probe-open-shr_141": "d76d943bca90318e2cda926e8ab8b5eec2d97b27f7f3b895b94277bfb176383c",
	"castle-guard-probe-open-shr_130": "55569418cbb8e3bd85cd43173b7514e2a344dc8edc43c717649641827e533f2b",
	"latch-gate-probe-shr_141": "99919e1dd5de251e5367ff50876b6f95413f584fb76221bc1f24d263d9eac3d6",
	"latch-gate-probe-shr_130": "3da8b04b8812d23eabe36fec9c498435748af4b0969cd9d707446d552b775780",
}
PGM_HEADER = b"P5\n128 32\n255\n"
CASTLE_COIL = 19
LATCH_STIMULI = {16: "Start", 3: "Puss In Boots target (3) hit", 8: "control target (8) hit", 23: "ball in the shooter lane"}
DONKEY_COIL = 20
FAST_FLIP_SOLENOID = 33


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


def boot_text(driver: str) -> str:
	return f"SHREK / U.S.A. {VERSIONS[driver]} / ENGLISH"


def rom_attribution(driver: str) -> str:
	pin = ROM_ARCHIVES[driver]
	same = pin["sha1"] == pin["driver_sha1"] and pin["crc32"] == pin["driver_crc32"]
	driver_rom = (f"pinned sam.c lists CRC {pin['driver_crc32']} and SHA-1 {pin['driver_sha1']} for {pin['member']}, "
	              + ("the same image" if same else "so the archive holds a different dump of the same size, which PinMAME boots with a checksum warning"))
	return (f"The raw trace records only the ROM library directory it booted {driver} from, never an archive digest; rom_archive_sha256 is the digest of "
	        f"{driver}.zip in that read-only library (sole member {pin['member']}, {pin['size']} bytes, CRC {pin['crc32']}, SHA-1 {pin['sha1']}; {driver_rom}), hashed on {ROM_HASHED_ON} after the run. "
	        f"The archive's file time ({pin['file_time']}) predates the run, so the attribution rests on that library archive being unchanged between the run and the hash.")


def rom_archive_sha256(driver: str) -> str:
	"""The pinned digest of the archive the retained runs booted; never today's library."""
	return ROM_ARCHIVES[driver]["sha256"]


def verify_rom_library(roms: Path) -> int:
	"""Check a configured ROM library against the pinned archives: digest, sole member, size, CRC and the member's SHA-1."""
	import zipfile

	for driver, pin in sorted(ROM_ARCHIVES.items()):
		path = roms / f"{driver}.zip"
		if not path.is_file() or sha256_file(path) != pin["sha256"]:
			raise RuntimeError(f"{path} is missing or is not the archive the retained runs booted")
		with zipfile.ZipFile(path) as archive:
			members = [(item.filename, item.file_size, format(item.CRC, "08x")) for item in archive.infolist()]
			if members != [(pin["member"], pin["size"], pin["crc32"])]:
				raise RuntimeError(f"{path} members {members} differ from the pinned {pin['member']}")
			sha1 = hashlib.sha1(archive.read(pin["member"])).hexdigest()
		if sha1 != pin["sha1"]:
			raise RuntimeError(f"{path} member {pin['member']} has SHA-1 {sha1}, not the pinned {pin['sha1']}")
	return len(ROM_ARCHIVES)


def command(driver: str, scenario: Path) -> str:
	return f"python tools/run_pinmame_harness.py --library <libpinmame> --game {driver} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 --ready-timeout 90 --scenario {scenario.relative_to(ROOT).as_posix()} --dmd-dir <external-dmd-dir> --output <external-run.json>"


def wrapped_command(driver: str, scenario: Path) -> str:
	inner = command(driver, scenario).removeprefix("python tools/run_pinmame_harness.py ")
	return f"HARNESS_TOOLS=<repository>/tools FF_ADDR={FASTFLIP_ADDRESS} FF_SPAN=8 FF_LOG=<run-dir>/fastflip-word.json python <run-dir>/memprobe.py {inner}"


def seal(directory: Path, driver: str, scenario: Path) -> str:
	shutil.copyfile(scenario, directory / "scenario.json")
	return manifest.write_manifest(directory, driver)


def sealed_digest(run_path: Path, driver: str) -> str:
	"""The retained directory's manifest digest; refuses a directory changed since it was sealed or whose manifest is not the pinned one."""
	try:
		digest = manifest.check_manifest(run_path.parent, driver)
	except ValueError as error:
		raise RuntimeError(str(error)) from error
	pinned = RUN_MANIFESTS.get(run_path.parent.name)
	if digest != pinned:
		raise RuntimeError(f"{run_path.parent.name}: manifest digest {digest} is not the pinned {pinned}; put changed evidence in a successor directory")
	return digest


def load_run(root: Path, kind: str, driver: str) -> tuple[Path, dict[str, Any]]:
	path = root / HARNESS_RELATIVE / f"{RUN_DIRECTORIES[kind]}-{driver}" / "run.json"
	if not path.is_file():
		raise SystemExit(f"missing retained run {path}")
	run = json.loads(path.read_text(encoding="utf-8"))
	if run.get("failure"):
		raise SystemExit(f"{path}: the run failed")
	if run["library_sha256"] != PINNED_LIBRARY_SHA256:
		raise SystemExit(f"{path}: unexpected library")
	if run["game"] != driver:
		raise SystemExit(f"{path}: driver {run['game']!r}")
	scenario = SCENARIOS[kind]
	if run["scenario"]["sha256"] != sha256_file(scenario):
		raise SystemExit(f"{path}: scenario differs from {scenario}")
	return path, run


def evidence_shell(name: str, driver: str, run: dict[str, Any], run_path: Path, directory_digest: str, command_template: str, observations: dict[str, Any], scenario_path: Path, extra_raw: dict[str, Any]) -> dict[str, Any]:
	raw = {
		"action_count": run["scenario"]["action_count"],
		"initial_switches": run["initial_switches"],
		"name": name,
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and the ROM reached attract mode without a factory-reset message to dismiss",
		"retained_from": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{run_path.parent.name}/run.json",
		"scenario_path": scenario_path.relative_to(ROOT).as_posix(),
		"scenario_sha256": run["scenario"]["sha256"],
		"self_test_pulses": 0,
		"sha256": sha256_file(run_path),
		"snapshot_count": len(run["snapshots"]),
	}
	raw.update(extra_raw)
	return {
		"driver_ids": [driver], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": command_template,
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": driver, "observations": observations, "raw_runs": [raw],
			"rom_archive_sha256": rom_archive_sha256(driver),
		},
		"source": {
			"attribution": f"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are host stimuli, never ROM observations. The runner can checkpoint only segment-display text, so the DMD service-menu navigation is counted key pulses; every retained DMD frame cited here was read visually and each diagnostic snapshot's interpreted_text is that reading of its pixel SHA-256. Exact external directory manifest {run_path.parent.name}/manifest.json SHA-256 {directory_digest} (built by tools/build_external_evidence_manifest.py); it lists the raw trace, the copied scenario, the DMD frames and the isolated mutable state, with no ROM bytes. {rom_attribution(driver)}",
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{run_path.parent.name}", "quality": "validated",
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


def switch_text(address: int) -> str:
	if 1 <= address <= 64:
		name = dev.SWITCHES[address][6] if address in dev.SWITCHES else dev.ROM_UNUSED_SWITCH_NAME.format(n=address)
		wires = " / ".join(dev.matrix_wires(address))
		return f"SWITCH TEST / {name} / LAST SW. #{address} / {wires}"
	name, last, wires = dev.DEDICATED_ROM_TEXT[address]
	return f"SWITCH TEST / {name} / LAST SW. {last} / {wires}"


def switch_summary(root: Path, driver: str) -> dict[str, Any]:
	path, run = load_run(root, "switch", driver)
	digest = sealed_digest(path, driver)
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", boot_text(driver)), snapshot_record(path.parent, snaps["Select 5: switch test"], "switch test started with every public switch at 0; the grid marks no switch active", "SWITCH TEST / NONE")]
	actions = []
	for address in SWITCH_ADDRESSES:
		text = switch_text(address)
		records.append(snapshot_record(path.parent, snaps[f"hold {address} (held)"], f"switch test while public {address} is held at 1", text))
		step = steps[f"hold {address}"]
		if step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise SystemExit(f"{driver}: public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {text.split(' / ')[1]}", "switch", [address], sorted(solenoid_changes(step)), address=address, observed=True))
	observations = {"diagnostic_snapshots": records, "named_action_observations": actions}
	note = ". The scenario uses the named S.A.M. Back and Select keys only to reach the switch test; every held address is a direct public switch write. Public 81-88 are the flipper button and EOS pairs: pinned sam.c samswitch_r copies each button bit (D-9, D-11, D-13, D-15) into its EOS bit as the CPU reads the dedicated word, so the test names the EOS of the pair whichever bit is held. Each held frame's interpreted_text transcribes the four display lines: title, name, LAST SW line and wire colours."
	return evidence_shell(f"switch-test-sweep-{driver}", driver, run, path, digest, command(driver, SCENARIOS["switch"]) + note, observations, SCENARIOS["switch"], {"watch_switches": run["watch_switches"]})


def coil_entry(position: int) -> int | str:
	return COIL_SEQUENCE[(position - 1) % len(COIL_SEQUENCE)]


def coil_text(entry: int | str) -> str:
	if isinstance(entry, str):
		name, number, wires = AUX_TEXT[entry]
		return f"COIL TEST / {name} / #{number} / {wires}"
	coil = dev.COILS[entry]
	return f"COIL TEST / {coil[3]} / #{entry} / {coil[4]} / {coil[5]}"


def coil_summary(root: Path, driver: str) -> dict[str, Any]:
	path, run = load_run(root, "coil", driver)
	digest = sealed_digest(path, driver)
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", boot_text(driver)), snapshot_record(path.parent, snaps["Select 4: coil menu"], "coil menu", "TEST CYC PREV QUIT HELP / SINGLE COIL TEST")]
	actions = []
	for position in range(1, COIL_POSITIONS + 1):
		entry = coil_entry(position)
		label = "Select 5: single coil test, coil 1 shown" if position == 1 else f"advance coil test {position}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", coil_text(entry), " (selector wrapped)" if position > len(COIL_SEQUENCE) else ""))
		changed = sorted(solenoid_changes(steps[f"fire coil test {position}"]))
		expected = [] if isinstance(entry, str) else [entry]
		if changed != expected:
			raise SystemExit(f"{driver}: selector position {position} shows {entry} but fired {changed}")
		shown = AUX_TEXT[entry][0] + f", #{AUX_TEXT[entry][1]}" if isinstance(entry, str) else f"{dev.COILS[entry][3]}, #{entry}"
		actions.append(action(f"selector position {position} ({shown}): SELECT fires public solenoid {', '.join(map(str, changed))}" if changed else f"selector position {position} ({shown}): SELECT changes no public solenoid", "key", [], changed, name="service_select"))
	note = ". SELECT energizes the coil on display. The selector visits #1-#19, #21, #23, #25-#32 and the auxiliary positions #33 (AUX 1: TICKET ADVANCE) and #35 (AUX 3: TICKET ENABLE) in that order and wraps to #1 at position 32; it skips #20 (the Donkey stepper, which has its own motor test), #22 (not used) and #24 (the optional coil). Pressing SELECT at an auxiliary position changes no public solenoid; PinMAME publishes no auxiliary-board output, so the trace records the press and the empty transition set, not what the board does."
	return evidence_shell(f"coil-test-sweep-{driver}", driver, run, path, digest, command(driver, SCENARIOS["coil"]) + note, {"diagnostic_snapshots": records, "named_action_observations": actions}, SCENARIOS["coil"], {})


def lamp_text(number: int) -> str:
	return f"SINGLE LAMP TEST / {dev.LAMPS[number][1]} / LAMP #{number} / {' / '.join(dev.lamp_wires(number))}"


def lamp_summary(root: Path, driver: str) -> dict[str, Any]:
	path, run = load_run(root, "lamp", driver)
	digest = sealed_digest(path, driver)
	snaps, steps = snapshot_map(run), step_map(run)
	records = [snapshot_record(path.parent, snaps["booted"], "power-up version screen", boot_text(driver)), snapshot_record(path.parent, snaps["Select 4: lamp menu, ONE highlighted"], "lamp menu", "ONE ALL ROW COL PREV QUIT HELP / SINGLE LAMP TEST")]
	actions = []
	for position in range(1, 83):
		number = (position - 1) % 80 + 1
		label = "Select 5: single lamp test, lamp 1 shown" if position == 1 else f"advance lamp test {position}"
		records.append(snapshot_record(path.parent, snaps[label], f"selector position {position}", lamp_text(number), " (selector wrapped)" if position > 80 else ""))
		lamps = steps[label].get("transitions", {}).get("lamps", [])
		lit = {item["number"] for item in lamps if any(item["states"]) and item["number"] <= 80}
		previous = (position - 2) % 80 + 1 if position > 1 else None
		if number not in lit or lit - {number, previous}:
			raise SystemExit(f"{driver}: lamp test position {position} shows lamp {number} but the lamps lit are {sorted(lit)}")
		if previous in lit:
			text = f"lamp {number} turns on while the position is shown; the only other lamp-matrix address (1-80) that turns on in the step is lamp {previous}, the previous position's, as the selector moves"
		else:
			text = f"lamp {number} is the only lamp-matrix address (1-80) that turns on while the position is shown"
		actions.append(action(f"selector position {position} ({dev.LAMPS[number][1]}, lamp {number}): {text}", "key", [], [], name=steps[label]["key"], observed=True))
	seen: set[int] = set()
	for step in run["steps"]:
		seen.update(item["number"] for item in step.get("transitions", {}).get("lamps", []))
	observations = {"diagnostic_snapshots": records, "named_action_observations": actions, "lamp_addresses_seen": sorted(seen)}
	note = ". Positions 81 and 82 wrap to lamps 1 and 2. While a position is shown its lamp blinks; in many steps the previous position's lamp also rises once more and goes out as the selector moves, and no other lamp-matrix address turns on. The mini-playfield LED-board addresses 81-128 are not driven by this test and keep cycling the pattern they showed on entering it, so the check covers lamps 1-80 only. lamp_addresses_seen also includes the attract-mode lamps published before the test was entered."
	return evidence_shell(f"lamp-test-sweep-{driver}", driver, run, path, digest, command(driver, SCENARIOS["lamp"]) + note, observations, SCENARIOS["lamp"], {})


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


def rises(states: list[int]) -> int:
	"""Rising edges in one address's transition list (each pulse is one rise and one fall)."""
	return sum(1 for index, value in enumerate(states) if value and (index == 0 or not states[index - 1]))


def solenoid_times(run: dict[str, Any], number: int) -> tuple[list[float], list[float]]:
	on = [event["time_s"] for event in run["events"] if event.get("event") == "solenoid" and event["number"] == number and event["state"]]
	off = [event["time_s"] for event in run["events"] if event.get("event") == "solenoid" and event["number"] == number and not event["state"]]
	return on, off


def times(values: list[float]) -> str:
	return ", ".join(f"{value:.3f}" for value in values)


def eos_readback(run: dict[str, Any]) -> str:
	"""What the initial writes to the lower EOS pair read back after their settle."""
	reads = {step["switch"]: step["observed_state"] for step in run["steps"] if step.get("type") == "set_switch" and step["switch"] in (81, 83)}
	return ", ".join(f"public {address} reads back {reads[address]}" for address in (83, 81))


def guard_timeline(run: dict[str, Any]) -> str:
	"""The castle-guard probe's stimuli and Q19 pulses, read from the raw trace."""
	presses = {number: [event["time_s"] for event in run["events"] if event.get("event") == "switch" and event["number"] == number and event["state"] and event.get("step", 0) >= 16] for number in (16, 3)}
	writes = [f"{event['state']} at {event['time_s']:.3f} s" for event in run["events"] if event.get("event") == "switch" and event["number"] == 35 and event.get("step", 0) >= 16]
	on, off = solenoid_times(run, CASTLE_COIL)
	coil = f"public 19 rose {len(on)} times, at {times(on)} s, and last fell at {off[-1]:.3f} s" if on else "public 19 never changed"
	return (f" Sequence from the raw trace: Start (public 16) pressed at {times(presses[16])} s; the Puss In Boots target (public 3) pressed at {times(presses[3])} s; "
	        f"public 35 written {' and '.join(writes)}; {coil}. After the settle of the initial EOS writes, {eos_readback(run)}.")


def latch_timeline(run: dict[str, Any]) -> str:
	"""The latch-gate probe's writes to 35, its target hits and the trip coil's pulses, in the order of the raw trace."""
	entries: list[tuple[str, list[float]]] = []
	for event in run["events"]:
		if event.get("event") == "switch" and event.get("step", 0) >= 16:
			number, state, at = event["number"], event["state"], event["time_s"]
			if number == 35:
				entries.append((f"35 {'closed' if state else 'opened'} at {at:.3f} s", []))
			elif state and number in LATCH_STIMULI:
				entries.append((f"{LATCH_STIMULI[number]} at {at:.3f} s", []))
		elif event.get("event") == "solenoid" and event["number"] == CASTLE_COIL and event["state"]:
			if not entries:
				raise RuntimeError("public 19 rose before the first stimulus")
			entries[-1][1].append(event["time_s"])
	return " Sequence from the raw trace, each stimulus with the rises of public 19 that followed it before the next: " + "; ".join(f"{text}: {times(pulses) + ' s' if pulses else 'none'}" for text, pulses in entries) + "."


def donkey_boot_pulses(run: dict[str, Any]) -> str:
	step = step_map(run)["boot stabilization"]
	states = next((item["states"] for item in step.get("transitions", {}).get("solenoids", []) if item["number"] == DONKEY_COIL), [])
	return f" During the {step['seconds']} s boot wait public 20 (the Donkey stepper) rose {rises(states)} times."


def fastflip_reading(run_dir: Path, run: dict[str, Any]) -> str:
	"""Parse the wrapper's log against the trace: when the fast-flip word and the getter turn on, and whether the callback stream reports 33.

	The wrapper logs the recorder's event count, so a row's sample was taken after trace event
	``event_index - 1`` and before trace event ``event_index``. Every row before the first (1, 1) row
	must read (0, 0) and every row from it on (1, 1).
	"""
	log = json.loads((run_dir / "fastflip-word.json").read_text(encoding="utf-8"))
	rows = []
	for entry in log:
		memory, getter = entry["bytes"].split(" ")
		raw = bytes.fromhex(memory)
		if entry["got"] != 8 or len(raw) != 8 or not getter.startswith("get33="):
			raise RuntimeError(f"unexpected fast-flip log row {entry}")
		rows.append((entry["event_index"], int.from_bytes(raw[:2], "little"), int(getter.removeprefix("get33="))))
	on = next((index for index, (_, word, getter) in enumerate(rows) if (word, getter) == (1, 1)), None)
	if on is None or on == 0 or any((word, getter) != (0, 0) for _, word, getter in rows[:on]) or any((word, getter) != (1, 1) for _, word, getter in rows[on:]):
		raise RuntimeError("the fast-flip log does not read the word and PinmameGetSolenoid(33) as 0 before one sample and as 1 from it to the end")
	index = rows[on][0]
	if not 0 < index < len(run["events"]):
		raise RuntimeError(f"the fast-flip log's recorder position {index} lies outside the trace")
	after, before = run["events"][index - 1]["time_s"], run["events"][index]["time_s"]
	start = next(event["time_s"] for event in run["events"] if event.get("event") == "switch" and event["number"] == 16 and event["state"])
	callbacks = [event for event in run["events"] if event.get("event") == "solenoid" and event["number"] == FAST_FLIP_SOLENOID]
	if callbacks:
		raise RuntimeError("the trace records solenoid callback events for public 33")
	return (f" Read from the log against the trace: the fast-flip word and PinmameGetSolenoid(33) read 0 in the {on} rows before the sample logged at "
	        f"recorder position {index}, which was taken after trace event {index - 1} ({after:.3f} s) and before trace event {index} ({before:.3f} s), so "
	        f"{round((after - start) * 1000)} to {round((before - start) * 1000)} ms after Start was pressed at {start:.3f} s; both are first observed on in that "
	        f"sample (the wrapper logs only changes, so the last poll that still read 0 carries no time) and are logged unchanged to the end of the run at "
	        f"{run['events'][-1]['time_s']:.3f} s; the run's solenoid callback stream holds no event for public 33.")


def probe_summary(root: Path, kind: str, driver: str, first_step: int, note: str, wrapped: bool = False) -> dict[str, Any]:
	path, run = load_run(root, kind, driver)
	digest = sealed_digest(path, driver)
	if kind.startswith("guard"):
		note += guard_timeline(run)
	elif kind == "latch":
		note += latch_timeline(run)
	elif kind == "gameplay":
		note += donkey_boot_pulses(run)
	actions = []
	for step in run["steps"]:
		if step["step"] < first_step or "switch" not in step:
			continue
		changes = solenoid_changes(step)
		detail = ", ".join(f"public {number} changed {count} times" for number, count in sorted(changes.items())) or "no public solenoid changed"
		lamps = sorted(item["number"] for item in step.get("transitions", {}).get("lamps", []) if any(item["states"]) and item["number"] <= 80)
		text = f"{step['label']}: {detail}; lamp-matrix lamps turned on: {', '.join(map(str, lamps)) or 'none'}"
		actions.append(action(text, "switch", [step["switch"]], sorted(changes), address=step["switch"], observed=bool(lamps)))
	observations: dict[str, Any] = {"named_action_observations": actions}
	observations.update(seen_addresses(run))
	template = (wrapped_command if wrapped else command)(driver, SCENARIOS[kind])
	if wrapped:
		note += f" Wrapper memprobe.py SHA-256 {sha256_file(path.parent / 'memprobe.py')}; log fastflip-word.json SHA-256 {sha256_file(path.parent / 'fastflip-word.json')}."
		note += fastflip_reading(path.parent, run)
	return evidence_shell(f"{RUN_DIRECTORIES[kind]}-{driver}", driver, run, path, digest, template + note, observations, SCENARIOS[kind], {"watch_switches": run["watch_switches"]})


GAMEPLAY_NOTE = ". Every public switch write is a host stimulus, never a ROM observation; each observation lists the public solenoids that changed during the step and the lamp-matrix lamps (1-80) that turned on. Steps before the coins only seat the four trough balls, the mini-pinball on switch 55 and the closed castle-guard switch 35. Public solenoid 33 (the synthetic game-on state) never appears here: this run's solenoid callback stream carries no event for it."
WRAPPED_NOTE = " This run went through the retained memprobe.py wrapper, which runs tools/run_pinmame_harness.py unchanged and after each output poll reads 8 bytes of main-CPU memory at the shr_141 fast-flip address and PinmameGetSolenoid(33), logging a line to fastflip-word.json whenever either changes (fast-flip diagnostic excerpt)."
GUARD_NOTE = ". Every public switch write is a host stimulus, never a ROM observation. The run seats the four trough balls and the mini-pinball on switch 55, writes 1 to the lower flipper EOS pair (83, 81), sets castle-guard switch 35 {state} with those initial writes before the 30 s boot-stabilization wait (the harness writes no switch before power-up; the writes land about 2.8 s into the trace, with the emulator already running), inserts six coins, starts a game, models a served and plunged ball, hits the Puss In Boots target (switch 3), writes 35 open, closes it again and hits switch 3 once more; each observation lists the public solenoids that changed during the step and the lamp-matrix lamps that turned on. The EOS writes do not hold: PinMAME's core switch update rewrites the public EOS bits on every update from its flipper-coil stroke timer, which never runs on S.A.M. because the platform drives none of PinMAME's flipper solenoid outputs, so they read back 0. Separately, the S.A.M. dedicated-switch read copies each flipper button bit into its EOS bit in the word the CPU sees. No flipper is exercised."

LATCH_NOTE = ". Every public switch write is a host stimulus, never a ROM observation. The run seats the four trough balls and the mini-pinball on switch 55 and starts a game with castle-guard switch 35 open, closes 35 during the coil pulses that follow, plunges a ball, and then opens and closes 35 five times as five balls lifting the gate would, with a control stand-up target (8) and the Puss In Boots target (3) hit while it is open; each observation lists the public solenoids that changed during the step and the lamp-matrix lamps that turned on."


def build_all(root: Path) -> dict[str, dict[str, Any]]:
	"""Every committed summary, keyed by file name, derived from the retained runs under ``root``."""
	outputs: dict[str, dict[str, Any]] = {}
	for driver in DRIVERS:
		wrapped = driver == "shr_141"
		outputs[f"shrek-{driver}-gameplay-probe.json"] = probe_summary(root, "gameplay", driver, 8, GAMEPLAY_NOTE + (WRAPPED_NOTE if wrapped else ""), wrapped=wrapped)
		outputs[f"shrek-{driver}-castle-guard-probe-closed.json"] = probe_summary(root, "guard-closed", driver, 10, GUARD_NOTE.format(state="closed"))
		outputs[f"shrek-{driver}-castle-guard-probe-open.json"] = probe_summary(root, "guard-open", driver, 10, GUARD_NOTE.format(state="open"))
		outputs[f"shrek-{driver}-latch-gate-probe.json"] = probe_summary(root, "latch", driver, 16, LATCH_NOTE)
		outputs[f"shrek-{driver}-switch-test-sweep.json"] = switch_summary(root, driver)
		outputs[f"shrek-{driver}-coil-test-sweep.json"] = coil_summary(root, driver)
		outputs[f"shrek-{driver}-lamp-test-sweep.json"] = lamp_summary(root, driver)
	return outputs


def document_bytes(document: dict[str, Any]) -> bytes:
	return (json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def seal_new(root: Path) -> list[str]:
	"""Seal each retained run directory that has no manifest and no pin yet: copy its scenario beside it and write the manifest.

	A directory that already has a manifest is never rewritten, and a pinned one is never sealed again:
	changed raw evidence belongs in a successor directory with a new pin in RUN_MANIFESTS, and --write and
	--check refuse a directory that no longer matches its pinned seal.
	"""
	sealed = []
	for kind in RUN_DIRECTORIES:
		for driver in DRIVERS:
			path, _ = load_run(root, kind, driver)
			if (path.parent / "manifest.json").exists():
				continue
			if path.parent.name in RUN_MANIFESTS:
				raise RuntimeError(f"{path.parent.name} is pinned but has no manifest: restore it, or put changed evidence in a successor directory")
			seal(path.parent, driver, SCENARIOS[kind])
			sealed.append(path.parent.name)
	return sealed


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true", help="rebuild every summary from the sealed runs and refuse drift")
	group.add_argument("--write", action="store_true", help="rebuild every summary from the sealed runs and write them; refuses an unsealed or changed run directory")
	group.add_argument("--seal-new", action="store_true", help="seal the retained run directories that have no manifest yet; never reseals one")
	args = parser.parse_args()
	root = artifacts_root()
	roms = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
	if roms:
		print(f"{verify_rom_library(Path(roms))} ROM archives match the pinned run-time archives")
	if args.seal_new:
		sealed = seal_new(root)
		print("sealed " + (", ".join(sealed) if sealed else "nothing: every run directory already has a manifest"))
		return
	documents = build_all(root)
	if args.write:
		RUNTIME_ROOT.mkdir(parents=True, exist_ok=True)
		for name, document in documents.items():
			(RUNTIME_ROOT / name).write_bytes(document_bytes(document))
			print(f"wrote {name}: {document['source']['attribution'].split('SHA-256 ')[1].split(' ')[0]}")
		return
	drift = [name for name, document in documents.items() if not (RUNTIME_ROOT / name).is_file() or (RUNTIME_ROOT / name).read_bytes() != document_bytes(document)]
	if drift:
		raise SystemExit("drift in: " + ", ".join(drift))
	print(f"{len(documents)} shrek runtime summaries are current")


if __name__ == "__main__":
	main()
