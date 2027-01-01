"""Collect how Last Action Hero's CPU ROMs use PIA2 port B, the Green coin-door button, the crane and flash drive 9.

Reads the authorized ROM archives for every place that can write port B ($2802, public outputs 37-44) and the retained
harness runs: one coin per slot on five ROM sets, the Green button at both levels, one crane delivery, the coils
that answer the playfield's switches and one M-BALL. The service-test
and game runs of ``build_lah_runtime_evidence`` are read again for the order of relay 10 and flash drive 9.
Opcode bytes are never exported: addresses, mnemonics, digests and measured times are derived facts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import build_external_evidence_manifest as manifest
import build_lah_runtime_evidence as service

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tools/lah_port_b.json"
SESSION = "data-east.last-action-hero.1993/runs-20270101"
SCENARIOS = "tools/harness-scenarios/data-east"
LIBRARY_SHA256 = service.LIBRARY_SHA256
CPU_ROMS = {"lah_112": "lahcpua.112", "lah_113": "lahcpua.113", "lah_110": "lahcpua.110", "lah_l108": "lahcpua.108", "lah_l104": "lahcpua.104"}
COIN_RUNS = {game: game.replace("_", "-") + "-coins" for game in ("lah_112", "lah_113", "lah_110", "lah_l108", "lah_l104")}
GREEN_RUNS = {0: "lah-112-green-button-0", 1: "lah-112-green-button-1"}
CRANE_RUN = "lah-112-crane-delivery"
COIL_RUN = "lah-112-playfield-coils"
MAGNET_RUN = "lah-112-multiball"
COINS = {6: "left", 5: "center", 4: "right"}
# What the frame after each Black press shows, read from the retained frame with this pixel digest.
READINGS = {
	0: (("First Black press", "305279ae40000fd11f475a141405130d4bf92e444835e5c8d05d3f40bb96fa9a", "AUDITS & ADJUSTMENTS"), ("Second Black press", "b3ab80a431cc0de08d948a0505d760f429705ee37f5152a97b39c1af3f72c6f8", "-AUDIT- 01 TOTAL PAID 00")),
	1: (("First Black press", "c624ef15703c49f8f1e98d404a973207b64f19bdaf5f61e5921fd153d9e06c3e", "DIAGNOSTICS"), ("Second Black press", "64d6c84e73e43c67e92907fe9fa28784591a770e43225a62f643ec69d6e5d540", "FOR SERVICE CALL: 1-708-345-7700")),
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
	pressed = [COINS[e["number"]] for e in run["events"] if e["event"] == "switch" and e["number"] in COINS and e["state"]]
	if pressed != list(COINS.values()):
		raise SystemExit("the run does not close each coin switch once")
	return {"coins": pressed, "printer_outputs_moved": sorted({e["number"] for e in run["events"] if e["event"] == "solenoid" and 37 <= e["number"] <= 44})}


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


def crane_run(run: dict) -> dict:
	"""The times of one power-up, one bank completion and one delivery, in seconds."""
	events = [(e["time_s"], "switch" if e["event"] == "switch" else "coil", e["number"], e["state"]) for e in run["events"] if e["event"] in ("switch", "solenoid")]

	def after(start: float, kind: str, number: int, state: int) -> float:
		return next(t for t, *what in events if t >= start and what == [kind, number, state])

	def gap(begin: float, end: float) -> float:
		return round(end - begin, 2)

	lock = after(0, "coil", 7, 1)
	home, home_end = after(lock, "coil", 14, 1), after(lock, "switch", 60, 1)
	park = after(home_end, "coil", 4, 1)
	bank = [t for t, *what in events if what == ["switch", 21, 1]]
	first = [what for t, *what in events if bank[0] <= t < bank[1] and what == ["coil", 14, 1]]
	out_reset = after(bank[1], "coil", 13, 1)
	out = after(bank[1], "coil", 14, 1)
	right = after(out, "switch", 61, 1)
	ball = after(right, "switch", 47, 1)
	kick = after(ball, "coil", 5, 1)
	release = after(kick, "coil", 4, 1)
	back = after(kick, "coil", 14, 1)
	left = after(back, "switch", 60, 1)
	stop = after(left, "coil", 14, 0)
	drop = after(stop, "coil", 4, 1)
	return {
		"power_up": {"left_lock_7_on_for": gap(lock, after(lock, "coil", 7, 0)), "motor_14_on_after_left_lock_goes_off": gap(after(lock, "coil", 7, 0), home),
			"motor_off_after_left_limit_60": gap(home_end, after(home_end, "coil", 14, 0)), "crane_lock_4_on_for": gap(park, after(park, "coil", 4, 0))},
		"first_bank_completion_starts_the_motor": bool(first),
		"second_bank_completion": {"motor_on_after_reset_13": gap(out_reset, out), "motor_off_after_right_limit_61": gap(right, after(right, "coil", 14, 0))},
		"delivery": {"up_kicker_5_after_ball_on_47": gap(ball, kick), "crane_lock_4_on_after_up_kicker": gap(kick, release), "motor_on_after_crane_lock": gap(release, back),
			"crane_lock_on_for": gap(release, after(release, "coil", 4, 0)), "crane_lock_off_before_left_limit_60": gap(after(release, "coil", 4, 0), left), "motor_off_after_left_limit_60": gap(left, stop),
			"crane_lock_4_on_again_after_motor_stops": gap(stop, drop), "crane_lock_on_again_for": gap(drop, after(drop, "coil", 4, 0))},
	}


def levels(run: dict, kind: str, number: int, state: int) -> list[float]:
	return [e["time_s"] for e in run["events"] if e["event"] == kind and e["number"] == number and e["state"] == state]


def coil_run(run: dict) -> dict:
	"""Seconds from each switch a ball in play closes to the coil the ROM answers with."""
	out = {}
	for name, switch, coil in (("left_bumper", 33, 17), ("bottom_bumper", 34, 18), ("right_bumper", 35, 19), ("left_slingshot", 36, 20), ("right_slingshot", 37, 21), ("bar_behind_drop_targets", 54, 13), ("left_ramp_high_switch", 45, 12)):
		(closed,) = levels(run, "switch", switch, 1)
		on = [t for t in levels(run, "solenoid", coil, 1) if t >= closed]
		if not on or min(levels(run, "solenoid", coil, 1)[-len(on):]) != on[0]:
			raise SystemExit(f"{name}: coil {coil} does not answer switch {switch}")
		off = next(t for t in levels(run, "solenoid", coil, 0) if t > on[0])
		out[name] = {"switch": switch, "coil": coil, "answers_after": round(on[0] - closed, 2), "on_for": round(off - on[0], 2), "times": len(on)}
	(low,) = levels(run, "switch", 46, 1)
	out["left_ramp_low_switch_46_fires_the_diverter"] = any(low <= t < levels(run, "switch", 45, 1)[0] for t in levels(run, "solenoid", 12, 1))
	return out


def magnet_run(run: dict) -> dict:
	"""When the magnets come on once M-BALL runs, and in what order and rhythm."""
	scoop = levels(run, "solenoid", 15, 1)[0]
	rises = sorted((t, n) for n in (37, 38, 39) for t in levels(run, "solenoid", n, 1))
	falls = sorted((t, n) for n in (37, 38, 39) for t in levels(run, "solenoid", n, 0))
	order = [n for _, n in rises]
	if rises[0][0] < scoop or order != [(38, 37, 39)[i % 3] for i in range(len(order))]:
		raise SystemExit("the magnets do not take turns after the scoop")
	on = [next(off for off, m in falls if m == n and off > t) - t for t, n in rises]
	return {"first_after_scoop_15": round(rises[0][0] - scoop, 2), "order": order[:3], "turns": len(order), "for": round(falls[-1][0] - rises[0][0], 2),
		"each_on_for": [round(min(on), 2), round(max(on), 2)], "step": round((rises[-1][0] - rises[0][0]) / (len(rises) - 1), 2)}


def drive_nine(runs: dict[str, dict]) -> dict:
	"""How often flash drive 9 comes on, and how long relay 10 has then been on."""
	leads, without = [], 0
	for run in runs.values():
		since = None
		for event in run["events"]:
			if event["event"] != "solenoid":
				continue
			if event["number"] == 10:
				since = event["time_s"] if event["state"] else None
			elif event["number"] == 9 and event["state"]:
				if since is None:
					without += 1
				else:
					leads.append(event["time_s"] - since)
	return {"runs": sorted(runs), "drive_9_on": len(leads) + without, "with_relay_10_off": without, "shortest_lead_of_relay_10": round(min(leads), 2)}


def build(rom_root: Path, review_root: Path) -> dict:
	base, old = review_root / SESSION, review_root / service.SESSION
	runs = {f"coins-{game}": load(base, f"coins-{game}", game, name) for game, name in COIN_RUNS.items()}
	runs |= {f"green-{level}": load(base, f"green-{level}", "lah_112", name) for level, name in GREEN_RUNS.items()}
	runs["crane-delivery"] = load(base, "crane-delivery", "lah_112", CRANE_RUN)
	runs["playfield-coils"] = load(base, "playfield-coils", "lah_112", COIL_RUN)
	runs["multiball"] = load(base, "multiball", "lah_112", MAGNET_RUN)
	return {
		"machine_id": "data-east.last-action-hero.1993",
		"generator": "tools/build_lah_port_b_evidence.py",
		"retained": {"directory": SESSION, "manifest_sha256": manifest.check_manifest(base, "lah_112")},
		"library_sha256": LIBRARY_SHA256,
		"port_b_access": {driver: port_b_access(rom_root, driver) for driver in CPU_ROMS},
		"coin_runs": {game: {"scenario": f"{SCENARIOS}/{name}.json", **coin_run(runs[f"coins-{game}"])} for game, name in COIN_RUNS.items()},
		"green_runs": {str(level): {"scenario": f"{SCENARIOS}/{name}.json", "screens": green_run(runs[f"green-{level}"], base / f"green-{level}", level)} for level, name in GREEN_RUNS.items()},
		"crane_run_s": {"scenario": f"{SCENARIOS}/{CRANE_RUN}.json", **crane_run(runs["crane-delivery"])},
		"playfield_coil_run_s": {"scenario": f"{SCENARIOS}/{COIL_RUN}.json", **coil_run(runs["playfield-coils"])},
		"multiball_run_s": {"scenario": f"{SCENARIOS}/{MAGNET_RUN}.json", "magnets": magnet_run(runs["multiball"])},
		"flash_drive_9": drive_nine(runs | {f"session-20261120/{name}": service.load_run(old, name) for name in service.RUNS}),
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
			raise SystemExit("tools/lah_port_b.json drift")
	else:
		OUTPUT.write_bytes(payload)


if __name__ == "__main__":
	main()
