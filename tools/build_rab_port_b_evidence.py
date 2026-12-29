"""Collect how the Rocky and Bullwinkle CPU ROMs use PIA2 port B and the Green coin-door button.

Reads the authorized ROM archives for every place that can write port B ($2802, public outputs 37-44) and the retained
harness runs of one coin per slot (``rab_320``, ``rab_130``, ``rab_103``) and of the Green button at both levels.
Opcode bytes are never exported: addresses, mnemonics, digests and measured pulses are derived facts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import build_external_evidence_manifest as manifest

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tools/rab_port_b.json"
SESSION = "adventures-of-rocky-and-bullwinkle-and-friends-1993/coin-and-service-20261225"
SCENARIOS = "tools/harness-scenarios/data-east"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
CPU_ROMS = {"rab_320": "rabcpua.320", "rab_130": "rabcpua.130", "rab_110be": "Rocky-Bull_1.10_Belgium-C5.bin", "rab_103": "rabcpu.103", "rab_103it": "rabcpu.103"}
COIN_RUNS = {"rab_320": "rab-320-coins", "rab_130": "rab-130-coins", "rab_103": "rab-103-coins"}
GREEN_RUNS = {0: "rab-320-green-button-0", 1: "rab-320-green-button-1"}
COINS = {6: "left", 5: "center", 4: "right"}
# What the frame after each Black press shows, read from the retained frame with this pixel digest.
READINGS = {
	0: (("First Black press", "305279ae40000fd11f475a141405130d4bf92e444835e5c8d05d3f40bb96fa9a", "AUDITS & ADJUSTMENTS"),
		("Second Black press", "b3ab80a431cc0de08d948a0505d760f429705ee37f5152a97b39c1af3f72c6f8", "-AUDIT- 01 TOTAL PAID 00")),
	1: (("First Black press", "c624ef15703c49f8f1e98d404a973207b64f19bdaf5f61e5921fd153d9e06c3e", "DIAGNOSTICS"),
		("Second Black press", "64d6c84e73e43c67e92907fe9fa28784591a770e43225a62f643ec69d6e5d540", "FOR SERVICE CALL: 1-708-345-7700")),
}

PORT_B = 0x2802
# Opcodes of the 6800 family that store to, or modify, an extended address.
STORES = {0xB7: "sta", 0xF7: "stb", 0xFF: "stx", 0xBF: "sts", 0x7F: "clr", 0x73: "com", 0x7C: "inc", 0x7A: "dec",
	0x70: "neg", 0x74: "lsr", 0x76: "ror", 0x77: "asr", 0x78: "asl", 0x79: "rol"}


def sha(data: bytes) -> str:
	return hashlib.sha256(data).hexdigest()


def port_b_access(rom_root: Path, driver: str) -> dict:
	"""Every byte offset of one CPU image that can decode as a write to port B."""
	with zipfile.ZipFile(rom_root / f"{driver}.zip") as bundle:
		data = bundle.read(CPU_ROMS[driver])
	target = PORT_B.to_bytes(2, "big")
	return {
		"cpu_rom": CPU_ROMS[driver], "cpu_rom_sha256": sha(data),
		"stores": [{"pc": at, "op": STORES[data[at]]} for at in range(len(data) - 2) if data[at] in STORES and data[at + 1:at + 3] == target],
	}


def load(base: Path, folder: str, game: str, scenario: str) -> dict:
	run = json.loads((base / folder / "run.json").read_text(encoding="utf-8"))
	digest = sha((ROOT / SCENARIOS / f"{scenario}.json").read_bytes())
	if run["game"] != game or run["library_sha256"] != LIBRARY_SHA256 or run["failure"] or run["scenario"]["sha256"] != digest or sha((base / folder / "scenario.json").read_bytes()) != digest:
		raise SystemExit(f"{folder}: not a clean {game} run of the committed scenario")
	return run


def coin_run(run: dict) -> dict:
	events = [e for e in run["events"] if e["event"] == "solenoid" and 33 <= e["number"] <= 44]
	starts = {e["number"]: e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] in COINS and e["state"]}
	order = sorted(starts, key=starts.get)
	pulses = {}
	for i, coin in enumerate(order):
		end = starts[order[i + 1]] if i + 1 < len(order) else float("inf")
		window = [e for e in events if e["number"] == 44 and starts[coin] <= e["time_s"] < end]
		if [e["state"] for e in window] != [1, 0] * (len(window) // 2):
			raise SystemExit("output 44 does not pulse cleanly")
		pulses[COINS[coin]] = [round(off["time_s"] - on["time_s"], 2) for on, off in zip(window[::2], window[1::2])]
	held = sorted({e["number"] for e in events if e["state"]} - {e["number"] for e in events if not e["state"]})
	return {"outputs_moved": sorted({e["number"] for e in events}), "held_on_from_the_first_coin": held, "pulses_of_44_s": pulses}


def green_run(run: dict, folder: Path, level: int) -> list[dict]:
	(state,) = {e["state"] for e in run["events"] if e["event"] == "switch" and e["number"] == -6} or {level}
	if state != level:
		raise SystemExit("the Green button's input does not have the level the run is named for")
	out = []
	for label, digest, text in READINGS[level]:
		(shot,) = [s for s in run["snapshots"] if s["label"] == label]
		(display,) = shot["displays"]
		if display["pixel_sha256"] != digest or not (folder / "dmd" / Path(display["artifact"].replace("\\", "/")).name).is_file():
			raise SystemExit(f"Green {level}, {label}: not the frame that was read")
		out.append({"after": label, "pixel_sha256": digest, "read": text})
	return out


def build(rom_root: Path, review_root: Path) -> dict:
	base = review_root / SESSION
	return {
		"machine_id": "data-east.adventures-of-rocky-and-bullwinkle-and-friends.1993",
		"generator": "tools/build_rab_port_b_evidence.py",
		"retained": {"directory": SESSION, "manifest_sha256": manifest.check_manifest(base, "rab_320")},
		"library_sha256": LIBRARY_SHA256,
		"port_b_access": {driver: port_b_access(rom_root, driver) for driver in CPU_ROMS},
		"coin_runs": {game: {"scenario": f"{SCENARIOS}/{name}.json", **coin_run(load(base, game, game, name))} for game, name in COIN_RUNS.items()},
		"green_runs": {str(level): {"scenario": f"{SCENARIOS}/{name}.json", "screens": green_run(load(base, f"green{level}", "rab_320", name), base / f"green{level}", level)}
			for level, name in GREEN_RUNS.items()},
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-root", required=True, type=Path)
	parser.add_argument("--review-root", required=True, type=Path)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = (json.dumps(build(args.rom_root, args.review_root), indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode()
	if args.check:
		if not OUTPUT.is_file() or OUTPUT.read_bytes() != payload:
			raise SystemExit("tools/rab_port_b.json drift")
	else:
		OUTPUT.write_bytes(payload)


if __name__ == "__main__":
	main()
