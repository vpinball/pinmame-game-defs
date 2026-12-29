"""Recompute the facts of Maverick's coin, bank reset and ramp gate runs and of the CPU ROMs' printer port.

The raw runs, their frames and the ROMs stay external; the seed holds the facts and the digests they rest on.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from build_external_evidence_manifest import check_manifest

ROOT = Path(__file__).resolve().parents[1]
KEY = "data-east.maverick.1994"
SEED = ROOT / "tools/seeds/data-east/maverick-1994-play-runs.json"
EXCERPT = ROOT / "evidence/excerpts" / KEY / "play-runs.md"
SCENARIOS = ROOT / "tools/harness-scenarios/data-east"
DIRECTORY = "play-2026-12-29"
MANIFEST_SHA = "44a05f8b427f5faa46ea353e6abc64cef3bef55cf1dcf83533ca877377998997"
LIBRARY_PREFIX = "8044e4dfbcd6"
GAMES = ("mav_100", "mav_400", "mav_401", "mav_402", "mav_404g")
COIN_RUNS = {game: f"{game.replace('_', '-')}-coins" for game in GAMES}
RESETS, GATE = "mav-402-bank-resets", "mav-402-ramp-gate"
PRINTER_LINES = set(range(37, 45))
BANKS = {5: range(25, 30), 6: range(22, 25), 7: range(33, 37), 13: range(17, 22)}
# Extended-addressing opcodes: the two stores and CLR write the port, the loads read it.
WRITES, READS = {0xB7: "STAA", 0xF7: "STAB", 0x7F: "CLR"}, {0xB6: "LDAA", 0xF6: "LDAB"}
OTHER_ACCESS = {*range(0xB0, 0xC0), *range(0xF0, 0x100), *range(0x70, 0x80)} - {*WRITES, *READS, 0xBD, 0x7E}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def outputs(run, numbers):
    """Every change of the named outputs in event order, as (time, number, state)."""
    return [(round(e["time_s"], 3), e["number"], e["state"]) for e in run["events"] if e["event"] == "solenoid" and e["number"] in numbers]


def closures(run, number):
    return [round(e["time_s"], 3) for e in run["events"] if e["event"] == "switch" and e["number"] == number and e["state"] == 1]


def last_down(run, bank, before):
    """When the last target of a bank closed before ``before``, or None while one of them was up."""
    level, last = {}, None
    for event in run["events"]:
        if event["event"] == "switch" and event["number"] in BANKS[bank] and event["time_s"] <= before:
            level[event["number"]] = event["state"]
            last = event["time_s"] if event["state"] else last
    return round(last, 3) if sum(level.values()) == len(BANKS[bank]) else None


def coin_facts(run):
    changed = sorted({e["number"] for e in run["events"] if e["event"] == "solenoid"})
    if PRINTER_LINES & set(changed):
        raise ValueError(f"a printer line moved in {run['game']}: {changed}")
    coins = [s["switch"] for s in run["steps"] if s.get("switch") in (4, 5, 6)]
    if coins != [4, 4, 4, 5, 6] or 3 not in [s.get("switch") for s in run["steps"]]:
        raise ValueError(f"the coin run of {run['game']} no longer holds three chutes and a start: {coins}")
    return {"coin_switches": coins, "changed_outputs": changed}


def first_pulses(run, start, end):
    """Each reset coil's first pulse in a window, in firing order."""
    found = {}
    for time, number, state in outputs(run, BANKS):
        if start <= time < end and state:
            found.setdefault(number, time)
    return dict(sorted(found.items(), key=lambda item: item[1]))


def reset_facts(run):
    lower, right, center = (last_down(run, bank, limit) for bank, limit in ((13, 23), (7, 31), (6, 35)))
    together = first_pulses(run, 0, 45)
    drained = closures(run, 14)[-1]
    next_ball = first_pulses(run, 45, 99)
    served = next(t for t, n, s in outputs(run, {1}) if s and t > drained)
    if None in (lower, right, center) or set(together) != {13, 6, 7} or min(together.values()) < center or set(next_ball) != {13, 7} or min(next_ball.values()) < drained:
        raise ValueError("the bank resets in play no longer follow the center bank and the end of the ball")
    return {"last_target_down": {"13": lower, "7": right, "6": center},
            "first_reset_pulse": {str(n): t for n, t in together.items()},
            "one_target_down": {"17": closures(run, 17)[-1], "33": closures(run, 33)[-1]},
            "ball_home_14": drained,
            "first_reset_pulse_after_ball": {str(n): t for n, t in next_ball.items()},
            "next_ball_lockout_1": served}


def gate_facts(run):
    release = next(t for t, n, s in outputs(run, {12}) if s)
    entrances = closures(run, 44)
    changes = outputs(run, {9})
    pairs = [(on, off) for (on, _, a), (off, _, b) in zip(changes[::2], changes[1::2]) if (a, b) == (1, 0)]
    after = [t for t in entrances if t > release]
    if len(changes) != 4 or len(pairs) != 2 or len(after) != 2 or any(not 0 <= on - entrance < 0.1 for (on, _), entrance in zip(pairs, after)):
        raise ValueError("the ramp gate no longer opens once for each multiball ramp entrance")
    first, second = entrances[:2]
    lock = [round(e["time_s"], 3) for e in run["events"] if e["event"] == "lamp" and e["number"] == 28 and e["state"] and first - 1 < e["time_s"] < second]
    if not lock or lock[0] < first:
        raise ValueError("lock lamp 28 no longer starts flashing with the first ramp shot")
    resets = {}
    for bank in (13, 7, 6):
        pulse = next(t for t, n, s in outputs(run, {bank}) if s)
        resets[str(bank)] = {"last_target_down": last_down(run, bank, pulse), "first_reset_pulse": pulse}
        if resets[str(bank)]["last_target_down"] is None or not 0 <= pulse - resets[str(bank)]["last_target_down"] < 0.3:
            raise ValueError(f"the multiball reset {bank} no longer follows its last target at once")
    return {"entrances_before_multiball": [t for t in entrances if t < release], "post_release_12": release,
            "lock_lamp_28_first_lit": lock[0],
            "gate": [{"entrance_44": entrance, "on": on, "off": off} for entrance, (on, off) in zip(after, pairs)],
            "bank_resets": resets}


def port_facts(image: bytes):
    """The instructions that address the printer PIA's port registers directly, found by opcode and address."""
    result = {}
    for register in (0x2800, 0x2802):
        sites = {"writes": [], "reads": []}
        for i in range(0x4000, len(image) - 2):
            if image[i + 1] << 8 | image[i + 2] != register:
                continue
            for kind, table in (("writes", WRITES), ("reads", READS)):
                if image[i] in table:
                    sites[kind].append(f"{table[image[i]]} at {i:04X}")
            if image[i] in OTHER_ACCESS:
                raise ValueError(f"unexpected access to {register:04X} at {i:04X}")
        result[f"{register:04X}"] = sites
    return result


def rom_facts(rom_root: Path, seed):
    for item in seed["cpu_roms"]:
        for game in item["drivers"]:
            with zipfile.ZipFile(rom_root / f"{game}.zip") as archive:
                images = [data for data in map(archive.read, archive.namelist()) if digest(data) == item["sha256"]]
            if len(images) != 1 or port_facts(images[0]) != item["port_access"]:
                raise ValueError(f"the CPU ROM of {game} differs from the seed")


def build(review_root: Path):
    base = review_root / KEY / DIRECTORY
    if check_manifest(base, KEY) != MANIFEST_SHA:
        raise ValueError("Maverick's play run manifest changed")
    runs, pins = {}, {}
    for name in (*COIN_RUNS.values(), RESETS, GATE):
        folder = base / name
        run = json.loads((folder / "run.json").read_text(encoding="utf-8"))
        scenario = (folder / f"{name}.json").read_bytes()
        if (run["failure"] or run["handle_mechanics"] != 0 or not run["library_sha256"].startswith(LIBRARY_PREFIX)
                or run["scenario"]["sha256"] != digest(scenario) or (SCENARIOS / f"{name}.json").read_bytes().replace(b"\r\n", b"\n") != scenario):
            raise ValueError(f"not a successful, pinned Maverick run: {name}")
        runs[name] = run
        pins[name] = {"game": run["game"], "run_sha256": digest((folder / "run.json").read_bytes()), "scenario_sha256": digest(scenario)}
    if {game: runs[name]["game"] for game, name in COIN_RUNS.items()} != {game: game for game in GAMES} or {runs[RESETS]["game"], runs[GATE]["game"]} != {"mav_402"}:
        raise ValueError("a Maverick run used another ROM set")
    return {"library_sha256": runs[GATE]["library_sha256"], "manifest_sha256": MANIFEST_SHA, "runs": pins,
            "coins": {game: coin_facts(runs[name]) for game, name in COIN_RUNS.items()},
            "bank_resets": reset_facts(runs[RESETS]), "ramp_gate": gate_facts(runs[GATE])}


def excerpt(seed) -> bytes:
    return ("# Maverick: coins, drop bank resets, ramp gate and the printer port\n\n"
            "Times are seconds from the start of a run. A pulse is the first of up to three: the host kept the targets down, so the ROM tried again.\n"
            "The ROM places are addresses only. Release 2.00 was not at hand, so neither its ROM nor its coins were checked.\n\n"
            "```json\n" + json.dumps(seed, indent=1, sort_keys=True) + "\n```\n\n" + READING).encode()


READING = """## What the program does at those places

Read from the CPU ROMs of releases 1.00, 4.00, 4.04 and German 4.04; addresses are those of 4.04.

- Printer port. The setup routine at 4587 makes all eight lines of port A (2800) and port B (2802) outputs. Port B is written in three
  places: the direction value at 459B, a clear at 44D8 and one character at D94D. The routine around D94D first waits for the printer's
  ready signal, bit 6 of 2801, and gives up when it does not come. The coin meter is driven through 2803 and not through port B.
- Jumper J8 is on bit 7 of port A. The four reads of port A are an acknowledgement whose value is overwritten at once (631D), the blinking
  lamp of the fatal error loop, which changes bit 4 (60A8), and two in the printer routine whose values are not used (D93B, D95C). None tests bit 7.
- Ramp gate, output 9 (routine 8FC9, called for the entrance gate 44 and the exit gate 32). It does nothing while one of the lock lamps 28,
  19 and 10 is lit. Otherwise it pulses the gate for 96 ticks when a multiball is running, when all lock qualifications are used up, or when
  the next ramp shot will not complete a lock qualification. In the run the first ramp shot already set lock lamp 28 flashing, so each shot
  before the multiball completed a lock or met a lit lock lamp, and the gate stayed shut.
- Bank resets: B484 lower left 5-bank (13), B5A2 center 3-bank (6), B366 upper 5-bank (5), B6D2 right 4-bank (7). Each fires only while a
  target of its bank is down and tries up to three times. B333 calls all four, when a new poker hand is dealt and when a ball starts. In
  multiball a completed bank is reset at once. Otherwise a completed bank that does not finish the hand stays down.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-root", type=Path, required=True)
    parser.add_argument("--rom-root", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        seed = json.loads(SEED.read_text(encoding="utf-8"))
        if build(args.review_root) != {k: v for k, v in seed.items() if k != "cpu_roms"} or EXCERPT.read_bytes().replace(b"\r\n", b"\n") != excerpt(seed):
            raise ValueError("Maverick's play run facts drifted")
        if args.rom_root:
            rom_facts(args.rom_root, seed)
        return
    if not args.rom_root:
        parser.error("--rom-root is needed to write the seed")
    seed = build(args.review_root)
    groups = {}
    for game in GAMES:
        with zipfile.ZipFile(args.rom_root / f"{game}.zip") as archive:
            image, = [data for data in map(archive.read, archive.namelist()) if len(data) == 0x10000 and port_facts(data)["2802"]["writes"]]
        groups.setdefault(digest(image), {"drivers": [], "sha256": digest(image), "port_access": port_facts(image)})["drivers"].append(game)
    seed["cpu_roms"] = list(groups.values())
    SEED.write_bytes((json.dumps(seed, indent=2, sort_keys=True) + "\n").encode())
    EXCERPT.write_bytes(excerpt(seed))


if __name__ == "__main__":
    main()
