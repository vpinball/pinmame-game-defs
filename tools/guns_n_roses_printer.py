"""What drives public solenoids 37-44 on Guns N' Roses: the magnet routine on three lines, and an audit printout nobody answers.

The compact record joins four retained harness runs with the places in every held CPU ROM that touch PIA 2 port B, the port
S11_PRINTERLINE publishes at 37-44. Only addresses and the magnet table's values are recorded, never ROM code.

    python tools/guns_n_roses_printer.py <session-20261225 runtime dir> <PinMAME ROM directory> --write
    python tools/guns_n_roses_printer.py <session-20261225 runtime dir> <PinMAME ROM directory> --check
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tools" / "guns_n_roses_printer.json"
SCENARIOS = "tools/harness-scenarios/data-east"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LINES = list(range(37, 45))
PORT_DATA, PORT_CONTROL = 0x2802, 0x2801
# 6800-family opcodes that store to, or modify, an extended address.
STORES = {0xB7: "STAA", 0xF7: "STAB", 0xFF: "STX", 0xBF: "STS", 0xFD: "STD", 0x7F: "CLR", 0x73: "COM", 0x7C: "INC",
          0x7A: "DEC", 0x70: "NEG", 0x74: "LSR", 0x76: "ROR", 0x77: "ASR", 0x78: "ASL", 0x79: "ROL"}
MAGNET_TABLE, MAGNET_STEPS = 0x4090, 8
# CPU ROMs held in the user's library: archive -> member and CRC32 as degames.c declares them.
CPU_ROMS = {"gnr_300": ("gnrcpua.300", "faf0cc8c"), "gnr_300d": ("gnrcpud.300", "ae35f830"), "gnr_300f": ("gnrcpuf.300", "7f9006b2")}
# Retained run -> (driver, committed scenario, whether coins went in).
RUNS = {"gnr_300": ("gnr_300", "gnr-300-coins.json", True), "gnr_300d": ("gnr_300d", "gnr-300d-coins.json", True),
        "gnr_300f": ("gnr_300f", "gnr-300f-coins.json", True), "gnr_300-nocoin": ("gnr_300", "gnr-300-no-coin.json", False)}
# What each store does, read from the disassembly. The addresses are the same in all three CPU ROMs.
STORE_READINGS = {
    "44D6": "clears the port in the power-up set-up",
    "4599": "stores FF while control register B selects the direction register, which makes all eight lines outputs",
    "6288": "clears the port when the tilt or fault flags are set, which drops the magnets",
    "65E8": "the magnet routine: while its counter at 0141 runs, it steps through the table at 4090 and writes one value at a time",
    "CDD7": "writes 00 when it is called to switch the magnets off",
    "D7E9": "the audit printout: it writes the next character of the buffer at 0A00, but only after bit 6 of control register A at 2801 "
            "came up, the flag that a transition on the CA2 input sets. PinMAME raises none, so the wait times out before the store",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rom_record(archive: Path, member: str, crc: str) -> dict:
    with zipfile.ZipFile(archive) as bundle:
        name = next(n for n in bundle.namelist() if n.lower() == member)
        data = bundle.read(name)
    if f"{zlib.crc32(data):08x}" != crc or len(data) != 0x10000:
        raise ValueError(f"{archive.name}: {member} is not the image degames.c declares")
    stores = [f"{STORES[op]} at {at:04X}" for at in range(len(data) - 2)
              if (op := data[at]) in STORES and data[at + 1:at + 3] == PORT_DATA.to_bytes(2, "big")]
    if [entry.split()[-1] for entry in stores] != sorted(STORE_READINGS):
        raise ValueError(f"{archive.name}: the stores to the port are {stores}")
    pointers = [f"{at:04X}" for at in range(len(data) - 2)
                if data[at] == 0xCE and PORT_DATA - 0xFF <= int.from_bytes(data[at + 1:at + 3], "big") <= PORT_DATA]
    values = sorted({data[MAGNET_TABLE + 2 * step] for step in range(MAGNET_STEPS)})
    if max(values) > 7:
        raise ValueError(f"{archive.name}: the magnet table drives more than the three magnet lines")
    return {"member": member, "crc32": crc, "port_b_stores": stores, "index_loads_reaching_port_b": pointers, "magnet_table_values": values}


def run_record(directory: Path, name: str) -> dict:
    driver, scenario_name, coins = RUNS[name]
    raw_bytes = (directory / name / "run.json").read_bytes()
    raw, scenario = json.loads(raw_bytes), (ROOT / SCENARIOS / scenario_name).read_bytes()
    if raw.get("failure") or raw["game"] != driver or raw["library_sha256"] != LIBRARY_SHA256:
        raise ValueError(f"{name}: failed run, wrong game or wrong library")
    if raw["scenario"]["sha256"] != sha256(scenario):
        raise ValueError(f"{name}: the retained run did not execute the committed scenario")
    moved = sorted({e["number"] for e in raw["events"] if e["event"] == "solenoid"})
    # Start serves a ball (driver 3, the launcher) only when a coin was counted.
    if (3 in moved) is not coins:
        raise ValueError(f"{name}: the game start does not follow from the coins")
    return {"driver": driver, "raw_sha256": sha256(raw_bytes), "scenario": f"{SCENARIOS}/{scenario_name}", "scenario_sha256": sha256(scenario),
            "coins": 5 if coins else 0, "game_started": 3 in moved, "solenoids_that_moved": moved, "printer_lines_that_moved": [n for n in moved if n in LINES]}


def build(runtime: Path, roms: Path) -> dict:
    return {
        "format": "guns-n-roses-printer-port", "version": 1, "pinmame_revision": PINMAME_REVISION, "library_sha256": LIBRARY_SHA256,
        "runs": {name: run_record(runtime, name) for name in RUNS}, "manifest_sha256": sha256((runtime / "manifest.json").read_bytes()),
        "cpu_roms": {driver: rom_record(roms / f"{driver}.zip", *CPU_ROMS[driver]) for driver in sorted(CPU_ROMS)},
        "stores": STORE_READINGS,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runtime", type=Path)
    parser.add_argument("roms", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = (json.dumps(build(args.runtime, args.roms), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
    if args.check:
        if OUTPUT.read_bytes() != payload:
            raise SystemExit("printer record drift")
        print("printer record matches")
    else:
        OUTPUT.write_bytes(payload)
        print(f"wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
