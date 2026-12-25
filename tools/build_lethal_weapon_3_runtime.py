"""Rebuild the compact lw3_208 service-test evidence from its retained runs.

The names below were read by eye from the DMD frames. The code selects the frames and pins them to the
controller events; it does not recognize display text, and a name says nothing about what is fitted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any
import zipfile

from build_external_evidence_manifest import build_manifest, canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
GAME = "lw3_208"
FOLDER = Path("data-east.lethal-weapon-3.1992/session-20261224")
TARGET = ROOT / "tools/lethal_weapon_3_runtime.json"
EVIDENCE = ROOT / "evidence/runtime/data-east/lethal-weapon-3-lw3_208-service-tests.json"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
RUNS = {"switches": "switch-test", "lamps": "lamp-test", "solenoids": "cycling-coils"}
UNUSED = "NOT USED"
SWITCH_NAMES = (
	"PLUMB TILT", "4TH COIN", "CREDIT BUTTON", "RIGHT COIN", "CENTER COIN", "LEFT COIN", "SLAM TILT", UNUSED,
	"LAUNCH TRIGGER", "OUTHOLE", "TROUGH #1 LEFT", "TROUGH #2 CENTER", "TROUGH #3 RIGHT", "SHOOTER LANE", "LEFT FLIPPER EOS", "RIGHT FLIPPER EOS",
	"LEFT 4 BANK #4, TOP", "LEFT 4 BANK #3", "LEFT 4 BANK #2", "LEFT 4 BANK #1 BOT.", "LEFT ORBIT ROLLEROVER", "RIGHT ORBIT ROLLOVER", UNUSED, UNUSED,
	"CENTER DROP TAR. LEFT", "CENTER DROP TAR. MID.", "CENTER DROP TAR. RIGHT", "LEFT OUTLANE", "LEFT RETURN", "LEFT SLINGSHOT", "VUK", "RIGHT SAUCER",
	"RIGHT DROP TAR. TOP", "RIGHT DROP TAR. MID", "RIGHT DROP TAR. BOT.", "RIGHT OUTLANE", "RIGHT RETURN", "RIGHT SLINGSHOT", "LEFT STAND-UP TARGET", "LEFT SAUCER",
	"LEFT TOP LANE", "CENTER TOP LANE", "RIGHT TOP LANE", "LEFT TURBO BUMPER", "CENTER TURBO BUMPER", "RIGHT TURBO BUMPER", "LEFT SPINNER", "RIGHT SPINNER",
	"RAMP ENTRANCE", "RAMP EXIT", UNUSED, "RIGHT 10 POINT", UNUSED, "LEFT ORBIT R.O. BACKUP", "RIGHT ORBIT R.O. BACKUP", UNUSED,
	*[UNUSED] * 8,
)
LAMP_NAMES = (
	"UZI CLIP 1, BOTTOM", "UZI CLIP 2", "UZI CLIP 3", "UZI CLIP 4", "UZI CLIP 5", "UZI CLIP 6, TOP", "UZI FIRE", "BULLET PROOF VEST",
	"START GETAWAY", "3 MILLION", "BONUS MULTIPLIER", "LITE SUPER LEO GETZ", "LITE VIDEO", "START CRAZY RIGGS", "FREEWAY LOOPS", "LETHAL 1-2-3, 10 MIL.",
	"SHOOT AGAIN", "MURTOUGH'S RETIREMENT", "CENTER DROP TAR. LEFT", "CENTER DROP TAR. MID.", "CENTER DROP TAR. RIGHT", "RIGHT DROP TAR. TOP", "RIGHT DROP TAR. MID.", "RIGHT DROP TAR. BOT.",
	"LITE KARATE KICK", "MILLION PLUS", "SUBWAY", "2X", "4X", "6X", "8X", "BONUS MULTIPLIER & HOLD",
	"CABINET: START BUTTON", "CENTER TURBO BUMPER", "TOP LEFT LANE", "TOP MIDDLE LANE", "TOP RIGHT LANE", "COLLECT 1 L.W. 123", "LITE JACKPOT 1", "EXTRA BALL",
	"RAMP LOOPING", "DOUBLE JACKPOT", "VICTORY LAP", "SILENT ALARM", "LEFT BANK #1, TOP", "LEFT BANK #2", "LEFT BANK #3", "LEFT BANK #4, BOT.",
	"5 MILLION", "10 MILLION", "15 MILLION", "20 MILLION", "25 MILLION", "COLLECT 2 L.W. 123", "LITE JACKPOT 2", "VIDEO MODE",
	"KARATE KICK", "COLLECT JACKPOT", "FREEWAY FOR EXTRA BALL", "LEFT TURBO BUMPER", "RIGHT TURBO BUMPER", "COLLECT 3 L.W. 123", "LITE JACKPOT 3", "LEO GETZ",
)
COIL_NAMES = {
	1: "COIL: OUTHOLE", 2: "COIL: TROUGH EJECT", 3: "COIL: NOT USED", 4: "COIL: LEFT SAUCER", 5: "COIL: RIGHT SAUCER", 6: "COIL: CENTER DROP TARGT", 7: "COIL: RIGHT DROP TARGET", 8: "COIL: KNOCKER",
	9: "FLASH: JOE'S JOINT", 11: "RELAY: G.I. RELAY", 12: "COIL: BALL LAUNCHER", 13: "COIL: NOT USED", 14: "LIGHT: MARS", 15: "COIL: VUK", 16: "FLASH: 1-INSERT 3-PLFD",
	17: "COIL: LEFT BUMPER", 18: "COIL: CENTER BUMPER", 19: "COIL: RIGHT BUMPER", 20: "COIL: LEFT SLING", 21: "COIL: RIGHT SLING", 22: "COIL: LASERKICK",
	25: "FLASH: 2-INSERT 2-PLFD", 26: "FLASH: 3-PANEL 1-PLFD", 27: "FLASH: 1-INSERT 3-PLFD", 28: "FLASH: 3-PLFD", 29: "FLASH: 2-INSERT 2-PLFD", 30: "FLASH: 3-PLFD", 31: "FLASH: 2-INSERT 2-PLFD", 32: "FLASH: 1-INSERT 3-PLFD",
}
# The wire colours that each frame prints, by column and row of the matrix.
SWITCH_COLUMNS, SWITCH_ROWS = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY"), ("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
LAMP_COLUMNS, LAMP_ROWS = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY"), ("BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
# Holding a cabinet flipper button lights the matrix address that the emulator copies it into.
FLIPPER_BUTTONS = {82: 16, 84: 15}


def canonical(value: Any) -> bytes:
	return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def frame(snapshot: dict[str, Any], folder: Path, root: Path) -> dict[str, Any]:
	display = snapshot["displays"][0]
	path = folder / "dmd" / display["artifact"].replace("\\", "/").rsplit("/", 1)[-1]
	header, pixels = path.read_bytes().split(b"\n255\n", 1)
	layout = display["layout"]
	if header != f"P5\n{layout['width']} {layout['height']}".encode("ascii") or len(pixels) != layout["width"] * layout["height"]:
		raise ValueError(f"unexpected DMD picture: {path}")
	raw = bytes(round(value * ((1 << layout["depth"]) - 1) / 255) for value in pixels)
	if display["pixel_sha256"] not in {hashlib.sha256(raw).hexdigest(), hashlib.sha256(pixels).hexdigest()}:
		raise ValueError(f"the DMD picture is not the one of the trace: {path}")
	return {"path": path.relative_to(root).as_posix(), "sha256": digest(path), "pixel_sha256": display["pixel_sha256"], "time_s": snapshot["time_s"]}


def load_runs(root: Path) -> dict[str, dict[str, Any]]:
	runs = {name: json.loads((root / name / "run.json").read_text(encoding="utf-8")) for name in RUNS.values()}
	for name, raw in runs.items():
		if raw["failure"] or raw["game"] != GAME or raw["library_sha256"] != LIBRARY_SHA:
			raise ValueError(f"wrong or failed run: {name}")
	return runs


def switch_facts(raw: dict[str, Any], folder: Path, root: Path) -> dict[str, Any]:
	facts = {}
	for snapshot in raw["snapshots"]:
		if not snapshot["label"].endswith("(held)"):
			continue
		number = int(snapshot["label"].split()[1])
		shown = FLIPPER_BUTTONS.get(number, number)
		facts[str(number)] = {"name": SWITCH_NAMES[shown - 1], "diagnostic_number": shown, "public_active": 1, "frame": frame(snapshot, folder, root),
			"drive_wire": "GRN-" + SWITCH_COLUMNS[(shown - 1) // 8], "return_wire": "WHT-" + SWITCH_ROWS[(shown - 1) % 8]}
	if set(map(int, facts)) != {*range(1, 65), *FLIPPER_BUTTONS}:
		raise ValueError("the switch run left out an address")
	return facts


def lamp_facts(raw: dict[str, Any], folder: Path, root: Path) -> dict[str, Any]:
	facts: dict[str, Any] = {}
	for snapshot in raw["snapshots"]:
		if not snapshot["label"].startswith("lamp step"):
			continue
		[number] = snapshot["active_lamps"]
		facts.setdefault(str(number), {"name": LAMP_NAMES[number - 1], "frame": frame(snapshot, folder, root),
			"drive_wire": "YEL-" + LAMP_COLUMNS[(number - 1) // 8], "return_wire": "RED-" + LAMP_ROWS[(number - 1) % 8]})
	if set(map(int, facts)) != set(range(1, 65)):
		raise ValueError("the lamp run left out an address")
	return facts


def coil_facts(raw: dict[str, Any], folder: Path, root: Path) -> dict[str, Any]:
	begun = next(s["time_s"] for s in raw["snapshots"] if s["label"] == "checkpoint CYCLING COILS")
	facts: dict[str, Any] = {}
	for event in raw["events"]:
		number = event.get("number")
		if event["event"] != "solenoid" or not event["state"] or number not in COIL_NAMES or str(number) in facts or event["time_s"] <= begun:
			continue
		# The name stays on the display until the next coil, 1.2 s later.
		snapshot = next(s for s in raw["snapshots"] if s["time_s"] >= event["time_s"] + .35)
		if snapshot["time_s"] >= event["time_s"] + .9:
			raise ValueError(f"no frame shows the name of solenoid {number}")
		facts[str(number)] = {"name": COIL_NAMES[number], "event_time_s": event["time_s"], "frame": frame(snapshot, folder, root)}
	if set(map(int, facts)) != set(COIL_NAMES):
		raise ValueError("the coil run left out an address")
	return facts


def build(root: Path) -> dict[str, Any]:
	if len(SWITCH_NAMES) != 64 or len(LAMP_NAMES) != 64:
		raise ValueError("a matrix has 64 names")
	runs = load_runs(root)
	read = {"switches": switch_facts, "lamps": lamp_facts, "solenoids": coil_facts}
	facts = {kind: read[kind](runs[name], root / name, root) for kind, name in RUNS.items()}
	files = [root / name / "run.json" for name in runs] + [path for name in runs for path in (root / name / "dmd").glob("*.pgm")]
	artifacts = [{"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size, "sha256": digest(path)} for path in sorted(files, key=lambda p: p.relative_to(root).as_posix())]
	return {"format": "pinmame-diagnostic-observations", "version": 1, "game": GAME, "pinmame_revision": REVISION, "library_sha256": LIBRARY_SHA,
		"retained_root": f"external:pinmame-review-artifacts/{FOLDER.as_posix()}",
		"method": "Service names read by eye from the display. Every switch address was held closed in turn in the Active Switch Test, which shows no name while all are open; the Lamp Test was stepped once through "
			"all 64 lamps, one public address each; Cycling Coils fired each output once, and the frame 0.35 to 0.9 s after an output's first pulse shows its name.",
		"limitations": "The runs show what CPU 2.08 / display A2.06 call each address, not what is fitted, how many bulbs a group has or how a mechanism moves. A host write to matrix 15 or 16 reaches the ROM only between two "
			"of the emulator's own updates; a consumer uses 84 and 82.",
		**facts, "artifact_count": len(artifacts), "artifact_bytes": sum(a["bytes"] for a in artifacts), "artifact_manifest_sha256": hashlib.sha256(canonical(artifacts)).hexdigest(),
		"artifact_manifest_algorithm": "The three run.json files and all their DMD pictures; case-sensitive POSIX path order; path, bytes, SHA-256; canonical() of the builder.",
		"dmd_manifests": {name: {"sha256": hashlib.sha256(canonical_bytes(build_manifest(root / name / "dmd", GAME)) + b"\n").hexdigest(),
			"algorithm": "tools/build_external_evidence_manifest.py; canonical compact sorted-key UTF-8 JSON plus LF"} for name in runs}}


def shown_text(item: dict[str, Any], number: str) -> str:
	return item["name"] + (f" | {item['drive_wire']} {item['return_wire']} #{item.get('diagnostic_number', int(number)):02}" if "drive_wire" in item else "")


def envelope(facts: dict[str, Any], root: Path, rom_root: Path) -> dict[str, Any]:
	runs, snapshots = load_runs(root), []
	for kind, name in RUNS.items():
		by_time = {s["time_s"]: s for s in runs[name]["snapshots"]}
		for number, item in facts[kind].items():
			snapshots.append({"label": f"{kind} public {number}; {item['frame']['path']}", "display_index": 0, "pixel_sha256": item["frame"]["pixel_sha256"], "interpreted_text": shown_text(item, number),
				"active_solenoid_addresses": by_time[item["frame"]["time_s"]]["active_solenoids"]})
	archive = rom_root / f"{GAME}.zip"
	with zipfile.ZipFile(archive) as bundle:
		members = [{"name": n, "sha256": hashlib.sha256(bundle.read(n)).hexdigest(), "sha1": hashlib.sha1(bundle.read(n)).hexdigest(), "crc32": f"{bundle.getinfo(n).CRC:08x}", "bytes": bundle.getinfo(n).file_size}
			for n in sorted(bundle.namelist()) if not n.endswith("/")]
	facts["rom_archive"] = {"name": archive.name, "sha256": digest(archive), "members": members}
	events = [e for raw in runs.values() for e in raw["events"] if e.get("state")]
	return {"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_lethal_weapon_3_runtime.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": TARGET.relative_to(ROOT).as_posix(),
			"sha256": hashlib.sha256(canonical(facts)).hexdigest(), "license": "NOASSERTION", "attribution": "LibPinMAME runs on a contributor-authorized ROM; no ROM bytes redistributed", "quality": "observed"},
		"driver_ids": [GAME], "machine_ids": ["data-east.lethal-weapon-3.1992"], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {"game": GAME, "rom_archive_sha256": digest(archive), "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA, "built_from_revision": REVISION},
			"raw_runs": [{"name": name, "sha256": digest(root / name / "run.json"), "self_test_pulses": sum(int(s.get("pulses", 0)) for s in raw["steps"] if s["type"] == "pulse_until_display"),
				"snapshot_count": len(raw["snapshots"]), "boot_wait_s": 10, "nvram_initialization": "new empty isolated work directory; no inherited NVRAM"} for name, raw in runs.items()],
			"command_template": f"python -B tools/lethal_weapon_3_harness.py --library <pinned-native-DLL> --game {GAME} --rom-path <authorized-read-only-ROM-root> --work-dir <new-isolated-state> "
				"--scenario tools/harness-scenarios/data-east/lw3-208-<switch-test|lamp-test|cycling-coils>.json --boot-wait 10 --dmd-dir <retained-DMD-folder> --output <retained-run.json>",
			"observations": {"diagnostic_snapshots": snapshots, "lamp_addresses_seen": sorted({e["number"] for e in events if e["event"] == "lamp"}),
				"solenoid_addresses_seen": sorted({e["number"] for e in events if e["event"] == "solenoid"}), "gi_addresses_seen": [], "display_indices_seen": [0], "service_language": "English"}}}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-root", type=Path, required=True)
	parser.add_argument("--rom-root", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	root = args.review_root / FOLDER
	facts = build(root)
	evidence = envelope(facts, root, args.rom_root)
	for path, data in ((TARGET, canonical(facts)), (EVIDENCE, canonical(evidence))):
		if args.check:
			if path.read_bytes().replace(b"\r\n", b"\n") != data:
				raise SystemExit(f"runtime evidence drift: {path}")
		else:
			path.parent.mkdir(parents=True, exist_ok=True)
			path.write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
