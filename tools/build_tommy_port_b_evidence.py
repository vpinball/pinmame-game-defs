"""Collect how Tommy's CPU ROMs use PIA2, whose port B PinMAME publishes at 37-44, and the Green coin-door button.

Reads four authorized ROM archives for every instruction that can write port B ($2802), the interrupt routine that builds
the byte, every instruction that can write the routine's RAM cells, and every read of port A ($2800), where jumper W7 is
bit 7. Reads the retained harness runs: three coins on each of the four sets and the Green button at both levels.
Opcode bytes are never exported: addresses, mnemonics, digests and measured times are derived facts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import build_external_evidence_manifest as manifest

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tools/tommy_port_b.json"
SESSION = "data-east.the-who-s-tommy-pinball-wizard.1994/runs-20270101"
SCENARIOS = "tools/harness-scenarios/data-east"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
LIBRARY_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CPU_ROMS = {"tomy_102": "tomcpua.102", "tomy_h30": "tomcpuh.300", "tomy_400": "tomcpua.400", "tomy_500": "tomcpua.500"}
COINS = {6: "left", 5: "center", 4: "right"}
# What the frame after each Black press shows, read from the retained frame with this pixel digest.
READINGS = {
	0: (("First Black press", "305279ae40000fd11f475a141405130d4bf92e444835e5c8d05d3f40bb96fa9a", "AUDITS & ADJUSTMENTS"), ("Second Black press", "d0eb15136974501e38b6834d2d72d21de2dcf9e560787093e2bef0ed604c88b8", "-AUDIT- 01 TOTAL PAID CREDITS 00")),
	1: (("First Black press", "c624ef15703c49f8f1e98d404a973207b64f19bdaf5f61e5921fd153d9e06c3e", "DIAGNOSTICS"), ("Second Black press", "c986b1677e5bd9fd0fd9b2e5d7597be53fd24dfc1eee1eb3701bf8a23f11a44f", "FOR SERVICE CALL: 1-800-KICKERS")),
}

PORT_A, PORT_B = 0x2800, 0x2802
# Opcodes of the 6800 family that store to, or modify, an extended address, and those that load or test one.
STORES = {0xB7: "sta", 0xF7: "stb", 0xFF: "stx", 0xBF: "sts", 0x7F: "clr", 0x73: "com", 0x7C: "inc", 0x7A: "dec",
	0x70: "neg", 0x74: "lsr", 0x76: "ror", 0x77: "asr", 0x78: "asl", 0x79: "rol"}
READS = {0xB6: "lda", 0xF6: "ldb", 0xFE: "ldx", 0xBE: "lds", 0x7D: "tst", 0xB5: "bita", 0xF5: "bitb", 0xB4: "anda", 0xF4: "andb",
	0xB1: "cmpa", 0xF1: "cmpb", 0xBA: "oraa", 0xFA: "orab", 0xB8: "eora", 0xF8: "eorb", 0xB0: "suba", 0xF0: "subb", 0xBB: "adda",
	0xFB: "addb", 0xBC: "cpx", 0xB9: "adca", 0xF9: "adcb", 0xB2: "sbca", 0xF2: "sbcb"}
# The interrupt routine that writes port B: it takes bit 7 of $0122, then bits 3-0 from the four down-counters $0121-$011E,
# and leaves bits 6-4 at 0. Kept as the digest of its bytes from the LDX #$0121 up to and including the STA $2802.
ROUTINE_START, ROUTINE_LENGTH = bytes((0xCE, 0x01, 0x21)), 23
ROUTINE_SHA256 = "a46989d4e5bb73555b8965eb720e6f4fc64e2d0f3333c3bad8fc603c999bc883"
BLINDER_CELL, COUNTERS = 0x0122, (0x011E, 0x011F, 0x0120, 0x0121)
# What follows a read of port A: the value is overwritten or dropped, or goes back to the port with bit 4, the LED, flipped.
DROPPED = {bytes((0xB6, 0x28, 0x03)): "overwritten by the next load", bytes((0xCE, 0x00, 0x00)): "overwritten after the next load",
	bytes((0x0E, 0x39)): "dropped at the return", bytes((0x88, 0x10, 0xB7, 0x28, 0x00)): "written back with bit 4, the LED, flipped"}


def sha(data: bytes) -> str:
	return hashlib.sha256(data).hexdigest()


def uses(data: bytes, address: int, opcodes: dict[int, str]) -> list[dict]:
	"""Every byte offset of a 64K image that can decode as one of the opcodes on an extended address."""
	target = address.to_bytes(2, "big")
	return [{"pc": at, "op": opcodes[data[at]]} for at in range(len(data) - 2) if data[at] in opcodes and data[at + 1:at + 3] == target]


def rom_facts(rom_root: Path, driver: str) -> dict:
	with zipfile.ZipFile(rom_root / f"{driver}.zip") as bundle:
		data = bundle.read(CPU_ROMS[driver])
	if len(data) != 0x10000 or data.count(ROUTINE_START) != 1:
		raise SystemExit(f"{driver}: not one port B routine in a 64K CPU image")
	start = data.index(ROUTINE_START)
	if sha(data[start:start + ROUTINE_LENGTH]) != ROUTINE_SHA256:
		raise SystemExit(f"{driver}: the port B routine differs: {sha(data[start:start + ROUTINE_LENGTH])}")
	counters = [use for cell in COUNTERS for use in uses(data, cell, STORES)]
	in_jsr = [use["pc"] for use in counters if data[use["pc"] - 1] == 0xBD]
	reads = []
	for read in uses(data, PORT_A, READS):
		after = data[read["pc"] + 3:read["pc"] + 8]
		(fate,) = [text for start_bytes, text in DROPPED.items() if after.startswith(start_bytes)]
		reads.append({**read, "value": fate})
	return {
		"cpu_rom": CPU_ROMS[driver], "cpu_rom_sha256": sha(data),
		"port_b_stores": uses(data, PORT_B, STORES), "port_b_routine": start,
		"blinder_cell_stores": uses(data, BLINDER_CELL, STORES),
		"counter_stores": [use for use in counters if use["pc"] not in in_jsr], "counter_store_lookalikes_inside_a_jsr": in_jsr,
		"port_a_reads": reads,
	}


def load(base: Path, folder: str, game: str, scenario: str) -> dict:
	run = json.loads((base / folder / "run.json").read_text(encoding="utf-8"))
	digest = sha((ROOT / SCENARIOS / f"{scenario}.json").read_bytes())
	if run["game"] != game or run["library_sha256"] != LIBRARY_SHA256 or run["failure"] or run["scenario"]["sha256"] != digest or sha((base / folder / "scenario.json").read_bytes()) != digest:
		raise SystemExit(f"{folder}: not a clean {game} run of the committed scenario")
	return run


def port_edges(run: dict) -> list[dict]:
	return [{"output": e["number"], "state": e["state"], "s": round(e["time_s"], 2)} for e in run["events"] if e["event"] == "solenoid" and 37 <= e["number"] <= 44]


def coin_run(run: dict) -> dict:
	pressed = [COINS[e["number"]] for e in run["events"] if e["event"] == "switch" and e["number"] in COINS and e["state"]]
	if pressed != list(COINS.values()):
		raise SystemExit("the run does not close each coin switch once")
	edges = port_edges(run)
	first = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] in COINS)
	if any(edge["s"] > first for edge in edges):
		raise SystemExit("a port B output moved with a coin")
	return {"coins": pressed, "moved": sorted({e["output"] for e in edges}), "blinder_on_for_s": round(edges[1]["s"] - edges[0]["s"], 1) if edges else 0}


def green_run(run: dict, folder: Path, level: int) -> list[dict]:
	(state,) = {e["state"] for e in run["events"] if e["event"] == "switch" and e["number"] == -6} or {level}
	if state != level:
		raise SystemExit("the Green button's input does not have the level the run is named for")
	out = []
	for label, digest, text in READINGS[level]:
		(shot,) = [s for s in run["snapshots"] if s["label"] == label]
		(display,) = shot["displays"]
		if display["pixel_sha256"] != digest or not (folder / "dmd" / Path(display["artifact"].replace("\\", "/")).name).is_file():
			raise SystemExit(f"Green {level}, {label}: not the frame that was read: {display['pixel_sha256']}")
		out.append({"after": label, "pixel_sha256": digest, "read": text})
	return out


def build(rom_root: Path, review_root: Path) -> dict:
	base = review_root / SESSION
	scenario = {game: game.replace("_", "-") + "-coins" for game in CPU_ROMS}
	return {
		"machine_id": "data-east.the-who-s-tommy-pinball-wizard.1994",
		"generator": "tools/build_tommy_port_b_evidence.py",
		"retained": {"directory": SESSION, "manifest_sha256": manifest.check_manifest(base, "tomy_400")},
		"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": LIBRARY_REVISION},
		"roms": {driver: rom_facts(rom_root, driver) for driver in CPU_ROMS},
		"coin_runs": {game: {"scenario": f"{SCENARIOS}/{name}.json", **coin_run(load(base, f"coins-{game}", game, name))} for game, name in scenario.items()},
		"green_runs": {str(level): {"scenario": f"{SCENARIOS}/tomy-400-green-button-{level}.json", "screens": green_run(load(base, f"green-{level}", "tomy_400", f"tomy-400-green-button-{level}"), base / f"green-{level}", level)} for level in READINGS},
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
			raise SystemExit("tools/tommy_port_b.json drift")
	else:
		OUTPUT.write_bytes(payload)


if __name__ == "__main__":
	main()
