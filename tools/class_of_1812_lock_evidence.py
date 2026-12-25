"""Summarize the retained Class of 1812 ball-lock runs into compact runtime evidence.

Reads the two scripted games under ``review-artifacts/gottlieb.class-of-1812.1991/runtime-lock-2026-12/``. Each starts from a
new state directory with the factory-settings NVRAM of the service-test runs, whose reader ``class_of_1812_runtime_evidence``
serves these too. ``lock`` drives the right ramp switch 50 and the top kicker 53 with the lock not lit, completes the left
bank, waits for its countdown to end and drives both again with the lock lit, then sends the second ball over the rollover 55
and drives the ramp once more. ``lock-other-switch`` closes another playfield switch instead of 55. Every claim of the notes
is checked against the events here, and one that no longer holds stops the build.

``light_steps`` counts, for the two lamps that the ROM calls NOT USED and still drives, the other lamps that rise around each
of their rises in all five games.

    python tools/class_of_1812_lock_evidence.py            # write
    python tools/class_of_1812_lock_evidence.py --check    # re-derive and compare, write nothing
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import class_of_1812_runtime_evidence as service
from pinmame_game_defs.jsonio import canonical_bytes

RUNTIME_RELATIVE = Path("gottlieb.class-of-1812.1991/runtime-lock-2026-12")
EVIDENCE_PATH = service.ROOT / "evidence/runtime/gts3/class-of-1812-clas1812-lock.json"
RUNS = ("lock", "lock-other-switch")
GAMES = ("gameplay", "tilt-trough-closed", "tilt-trough-open")
SWEPT_LAMPS = (24, 87)
SWEEP_SECONDS = 0.35
GATE, TOP_KICKER, RELEASE = 10, 7, 28
COMMAND_TEMPLATE = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game clas1812 --rom-path <vpinmame-roms> --work-dir <state-directory> "
	"--scenario tools/harness-scenarios/gts3/class-of-1812-<name>.json --output <external-run.json>. The state directory starts as a copy of the service-test runs' state-init-clas1812."
)


def require(condition: bool, message: str) -> None:
	if not condition:
		raise RuntimeError(f"the lock runs no longer show that {message}")


def edges(run: service.Run, kind: str, number: int, state: int = 1) -> list[float]:
	return [event["time_s"] for event in run.data["events"] if event["event"] == kind and event["number"] == number and event["state"] == state]


def between(times: list[float], start: float, end: float) -> list[float]:
	return [time for time in times if start <= time < end]


def lit_lock(run: service.Run) -> dict[str, float]:
	"""The common part of both runs: with the lock lit neither the gate nor the kicker answers, and ball 2 is served."""
	ramps, kicker, bank = edges(run, "switch", 50), edges(run, "switch", 53), edges(run, "switch", 46)[0]
	ramp, held = [time for time in ramps if time > bank][0], [time for time in kicker if time > bank][0]
	plunged = [time for time in edges(run, "switch", 43, 0) if time > held][0]
	flashes = between(edges(run, "lamp", 47), bank + 20, ramp)
	require(len(flashes) >= 5, "R BB LOCK (47) flashes before the ramp shot")
	require(not between(edges(run, "solenoid", GATE), bank, plunged), "the gate stays off with the lock lit")
	require(not between(edges(run, "solenoid", TOP_KICKER), bank, plunged), "the top kicker holds the ball")
	[served] = between(edges(run, "solenoid", RELEASE), held, plunged)
	return {"bank": bank, "ramp": ramp, "held": held, "served": round(served - held, 1), "plunged": plunged}


def lock(run: service.Run) -> dict[str, Any]:
	lit = lit_lock(run)
	first, last = edges(run, "switch", 50)[0], edges(run, "switch", 50)[-1]
	on, off = edges(run, "solenoid", GATE), edges(run, "solenoid", GATE, 0)
	require(len(on) == len(off) == 2 and on[0] - first < 0.1 and 0 < on[1] - last < 0.1, "the gate rises with the ramp switch before the lock and in multiball, and only then")
	kicked = edges(run, "solenoid", TOP_KICKER)
	at, away = edges(run, "switch", 53)[0], edges(run, "switch", 53, 0)[0]
	require(len(between(kicked, at, away)) == 2, "the top kicker kicks an unlocked ball out")
	[rollover] = edges(run, "switch", 55)
	freed = [time for time in kicked if time > lit["held"]][0]
	require(0 < freed - rollover < 0.3, "the rollover 55 frees the locked ball")
	return {"limitation": service.STATIC_LIMITATION, "solenoid_addresses_seen": sorted({n for step in run.data["steps"] for n in service.solenoids_on(step)}), "note": (
		f"With the lock not lit, the right ramp switch 50 raised the gate 10 after {on[0] - first:.2f} s for {off[0] - on[0]:.1f} s, and the ball held at 53 was kicked by 7 after {between(kicked, at, away)[0] - at:.1f} s and again. "
		f"The left bank began a COUNTDOWN. {lit['ramp'] - lit['bank']:.0f} s later, with R BB LOCK (47) flashing, 50 raised no gate, and the ball at 53 was not kicked: the ROM served ball 2 (28) after {lit['served']} s, and 7 stayed off for the "
		f"{rollover - lit['held']:.1f} s until ball 2 passed the rollover 55. 7 then freed ball 1 after {freed - rollover:.2f} s. In the multiball 50 raised 10 again for {off[1] - on[1]:.1f} s. Steps: " + "; ".join(service.step_notes(run)) + ".")}


def other_switch(run: service.Run) -> dict[str, Any]:
	lit = lit_lock(run)
	hit = edges(run, "switch", 14)[-1]
	freed = [time for time in edges(run, "solenoid", TOP_KICKER) if time > lit["held"]][0]
	require(0 < freed - hit < 0.5, "another playfield switch frees the locked ball")
	return {"limitation": service.STATIC_LIMITATION, "solenoid_addresses_seen": sorted({n for step in run.data["steps"] for n in service.solenoids_on(step)}), "note": (
		f"Ball 1 is locked at 53 as in the run lock, and ball 2 is served {lit['served']} s later. The right kicking rubber (14) closes instead of the rollover 55, and 7 frees ball 1 after {freed - hit:.2f} s. Steps: " + "; ".join(service.step_notes(run)) + ".")}


def light_steps(runs: list[service.Run]) -> dict[int, tuple[int, int]]:
	"""For each swept lamp its rises in the games and the fewest other lamps that rise within ``SWEEP_SECONDS`` of one."""
	result = {}
	for lamp in SWEPT_LAMPS:
		counts = []
		for run in runs:
			rises = [(event["time_s"], event["number"]) for event in run.data["events"] if event["event"] == "lamp" and event["state"]]
			counts += [len({number for time, number in rises if number != lamp and abs(time - at) <= SWEEP_SECONDS}) for at, number in rises if number == lamp]
		result[lamp] = (len(counts), min(counts))
	return result


def build(root: Path) -> dict[str, Any]:
	runtime, before = root / RUNTIME_RELATIVE, root / service.RUNTIME_RELATIVE
	manifest = service.manifests.check_manifest(runtime, service.GAME)
	service.manifests.check_manifest(before, service.GAME)
	runs = {name: service.Run(runtime, name) for name in RUNS}
	initial = service.sha256(before / f"state-init-{service.GAME}" / "nvram" / f"{service.GAME}.nv")
	note = f"Fresh state directory copied from state-init-{service.GAME} of the service-test runs (nvram/{service.GAME}.nv SHA-256 {initial})."
	observations = {"lock": lock(runs["lock"]), "lock-other-switch": other_switch(runs["lock-other-switch"])}
	steps = light_steps([*(service.Run(before, name) for name in GAMES), *runs.values()])
	observations["lock"]["note"] += " Light sequences, over these two games and the three of the service-test runs: " + "; ".join(
		f"lamp {lamp} rose {count} times, every time with at least {fewest} other lamps rising within {SWEEP_SECONDS} s of it" for lamp, (count, fewest) in steps.items()) + "."
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "class-of-1812-lock-runs", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": service.REVISION, "path": f"external:pinmame-review-artifacts/{RUNTIME_RELATIVE.as_posix()}",
			"sha256": manifest, "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes and NVRAM remain external.",
			"quality": "observed", "manifest_algorithm": service.MANIFEST_ALGORITHM,
		},
		"driver_ids": [service.GAME], "machine_ids": [service.MACHINE_ID],
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": service.GAME, "rom_archive_sha256": service.ROM_ARCHIVE_SHA256,
			"emulator": {"binary": "pinmame64.dll", "sha256": service.LIBRARY_SHA256, "built_from_revision": service.REVISION},
			"raw_runs": [run.raw_record(note) for run in runs.values()], "command_template": COMMAND_TEMPLATE,
			"observations": {"service_language": "English", "runs": observations},
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="re-derive the bundle and refuse drift, writing nothing")
	args = parser.parse_args()
	expected = canonical_bytes(build(service.working_root()))
	if args.check:
		if not EVIDENCE_PATH.is_file() or EVIDENCE_PATH.read_bytes() != expected:
			print("drift: " + EVIDENCE_PATH.relative_to(service.ROOT).as_posix())
			return 1
		print("Class of 1812 lock evidence matches the retained runs.")
		return 0
	EVIDENCE_PATH.write_bytes(expected)
	print(f"wrote {EVIDENCE_PATH.relative_to(service.ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
