#!/usr/bin/env python3
"""Run ``run_pinmame_harness.py`` with chosen option-switch banks.

The harness leaves the option switches at the driver's defaults. Frontier's ROM reads the four banks once, some
seconds after power-on, so this sets them through PinmameSetDIP as soon as the emulation is ready and records
what PinmameGetDIP then returns.

    python tools/frontier_dip_harness.py --dip-bank 0=0x00 --dip-bank 2=0x18 <run_pinmame_harness options>
"""

from __future__ import annotations

import ctypes
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_pinmame_harness as harness  # noqa: E402


def main() -> int:
	parser = harness.build_parser()
	parser.add_argument("--dip-bank", action="append", default=[], metavar="BANK=VALUE", help="set one bank of eight, S1-S8 being bank 0")
	args = parser.parse_args()
	banks = dict((int(bank), int(value, 0)) for bank, value in (item.split("=") for item in args.dip_bank))
	if not banks or not set(banks) <= set(range(4)) or not all(0 <= value <= 0xFF for value in banks.values()):
		raise SystemExit("give --dip-bank with a bank 0-3 and a value 0-255")
	seen: dict[str, dict[str, int]] = {}
	wait = harness._wait_with_poll

	def first_wait(library, recorder, seconds: float) -> None:
		if not seen:
			library.PinmameSetDIP.argtypes, library.PinmameSetDIP.restype = [ctypes.c_int, ctypes.c_int], None
			library.PinmameGetDIP.argtypes, library.PinmameGetDIP.restype = [ctypes.c_int], ctypes.c_int
			seen["default"] = {str(bank): library.PinmameGetDIP(bank) for bank in range(4)}
			for bank, value in banks.items():
				library.PinmameSetDIP(bank, value)
			seen["set"] = {str(bank): library.PinmameGetDIP(bank) for bank in range(4)}
		wait(library, recorder, seconds)

	harness._wait_with_poll = first_wait
	result = harness.run(args)
	result["option_switch_banks"] = seen
	args.output.parent.mkdir(parents=True, exist_ok=True)
	args.output.write_bytes((json.dumps(result, indent=2, sort_keys=True) + "\n").encode("utf-8"))
	return 1 if result["failure"] else 0


if __name__ == "__main__":
	raise SystemExit(main())
