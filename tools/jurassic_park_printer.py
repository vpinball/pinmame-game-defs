"""What drives public solenoids 37-44 on Jurassic Park: the ROM's audit printout behind a printer handshake.

The compact record joins the retained harness run of Adjustment 53 PRINTER INTERFACE with the places in the CPU ROM
that touch PIA 2 port B, the port S11_PRINTERLINE publishes at 37-44. Only addresses are recorded, never ROM bytes.

    python tools/jurassic_park_printer.py <session-20261224 runtime dir> <PinMAME ROM directory> --write
    python tools/jurassic_park_printer.py <session-20261224 runtime dir> <PinMAME ROM directory> --check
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
OUTPUT = ROOT / "tools" / "jurassic_park_printer.json"
SCENARIO = "tools/harness-scenarios/data-east/jupk-513-printer-interface.json"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PRESS = "Adjustment 53: press Start to print"
LINES = list(range(37, 45))
PORT_DATA, PORT_CONTROL = 0x2802, 0x2801
# 6800-family opcodes that store to, or modify, an extended address.
STORES = {0xB7: "STAA", 0xF7: "STAB", 0xFF: "STX", 0xBF: "STS", 0xFD: "STD", 0x7F: "CLR", 0x73: "COM", 0x7C: "INC",
          0x7A: "DEC", 0x70: "NEG", 0x74: "LSR", 0x76: "ROR", 0x77: "ASR", 0x78: "ASL", 0x79: "ROL"}
# CPU ROMs held in the user's library: archive -> member and CRC32 as degames.c declares them.
CPU_ROMS = {"jupk_513": ("jpcpua.513", "9f70a937"), "jupk_501": ("jpcpua.501", "d25f09c4"),
            "jupk_g51": ("jpcpua.501", "d25f09c4"), "jupk_600": ("jpcpua.600", "b1cfc259")}
NOT_HELD = ["jupk_305", "jupk_307"]
# Fourth line of the page, read by eye from the retained frames, keyed by the frame's pixel digest.
FRAME_TEXT = {
    "7ae7a0afa874bf4b0cba30f4df0cee655db9a946181c9b4bd07ba7b3fc4f2621": "PRESS START TO PRINT",
    "3816d9d876224fee0709b336e392233ee139058986989f3bb8b82268510e57e4": "TRANSMITTING DATA",
    "976a29370e2fcbf6d73cdf0d12915078c336892be71cc51360f5dd693ef8677c": "CHECK CONNECTIONS",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rom_record(archive: Path, member: str, crc: str) -> dict:
    with zipfile.ZipFile(archive) as bundle:
        name = next(n for n in bundle.namelist() if n.lower() == member)
        data = bundle.read(name)
    if f"{zlib.crc32(data):08x}" != crc or len(data) != 0x10000:
        raise ValueError(f"{archive.name}: {member} is not the image degames.c declares")
    stores = {f"{address:04x}": [f"{STORES[op]} at {at:04X}" for at in range(len(data) - 2)
                                 if (op := data[at]) in STORES and data[at + 1:at + 3] == address.to_bytes(2, "big")]
              for address in (PORT_CONTROL, PORT_DATA)}
    pointers = [f"{at:04X}" for at in range(len(data) - 2)
                if data[at] == 0xCE and PORT_DATA - 0xFF <= int.from_bytes(data[at + 1:at + 3], "big") <= PORT_DATA]
    return {"member": member, "crc32": crc, "port_b_stores": stores["2802"], "control_a_stores": stores["2801"],
            "index_loads_reaching_port_b": pointers}


def build(runtime: Path, roms: Path) -> dict:
    run_dir = runtime / "printer-interface"
    raw_bytes = (run_dir / "run.json").read_bytes()
    raw = json.loads(raw_bytes)
    scenario = (ROOT / SCENARIO).read_bytes()
    if raw.get("failure") or raw["game"] != "jupk_513" or raw["library_sha256"] != LIBRARY_SHA256:
        raise ValueError("failed run, wrong game or wrong library")
    if raw["scenario"]["sha256"] != sha256(scenario):
        raise ValueError("the retained run did not execute the committed scenario")
    after, seen = [], False
    for snapshot in raw["snapshots"]:
        seen = seen or snapshot["label"].startswith(PRESS)
        if seen:
            after.append(snapshot)
    texts = []
    for snapshot in after:
        text = FRAME_TEXT[snapshot["displays"][0]["pixel_sha256"]]
        if not texts or texts[-1]["fourth_line"] != text:
            texts.append({"fourth_line": text, "first_snapshot": snapshot["label"],
                          "pixel_sha256": snapshot["displays"][0]["pixel_sha256"]})
    moved = sorted({e["number"] for e in raw["events"] if e["event"] == "solenoid"})
    return {
        "format": "jurassic-park-printer-port", "version": 1, "game": "jupk_513",
        "pinmame_revision": PINMAME_REVISION, "library_sha256": LIBRARY_SHA256,
        "run": {"raw_sha256": sha256(raw_bytes), "scenario": SCENARIO, "scenario_sha256": sha256(scenario),
                "manifest_sha256": sha256((runtime / "manifest.json").read_bytes()),
                "page": ["-ADJUSTMENT-", "53", "PRINTER INTERFACE"], "fourth_line_after_start": texts,
                "start_presses": 2, "solenoids_that_moved_in_the_run": moved,
                "printer_lines_that_moved": [n for n in moved if n in LINES]},
        "cpu_roms": {driver: rom_record(roms / f"{driver}.zip", *CPU_ROMS[driver]) for driver in sorted(CPU_ROMS)},
        "cpu_roms_not_held": NOT_HELD,
        "print_routine": {
            "driver": "jupk_513", "entry": "B280", "character_loop": "B297",
            "reading": ("The routine empties a text buffer at 1200 one character at a time. Before each character it polls bit 6 of "
                        "PIA 2's control register A (2801), the flag a transition on the CA2 input sets, for up to 65536 passes. Only when "
                        "the flag is up does B2B8 write the character to port B. When it never comes, the routine leaves through B2CD, which "
                        "puts another message on the display, without writing the port. The other store to the port's address, at 4548, "
                        "is the power-up set-up of the PIA: control register B still selects the direction register there, so FF makes "
                        "all eight lines outputs and leaves their data at 00.")},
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
