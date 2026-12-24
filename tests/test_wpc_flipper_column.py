from __future__ import annotations

import json
import os
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FLIPPER_COLUMN = range(111, 119)
# Generations whose WPC_FLIPPERS or WPC_FLIPPERSW95 read returns ~swMatrix[CORE_FLIPPERSWCOL].
# WPC Alpha boards have no such register: their flippers are cabinet-wired.
COMPLEMENTED_PLATFORMS = {
	"pinmame.wpc-fliptronic", "pinmame.wpc-dcs", "pinmame.wpc-security", "pinmame.wpc-95",
}
PINNED_SOURCE = "source-checkouts/pinmame-46e1a01a/src/wpc/sims/wpc"
# Every nonzero invSw byte at index CORE_FLIPPERSWCOL (11) in the pinned driver files.
DRIVER_FILE_MASKS = {"gi.c": 0x70, "ij.c": 0x70, "nbaf.c": 0x10, "pz.c": 0x05}
# The same bytes by physical machine, bit 0 being public 111. Gilligan's Island (gi.c) is absent
# because its GEN_WPCDMD board has no complemented flipper register.
FLIPPER_COLUMN_MASKS = {
	"bally.nba-fastbreak.1997": 0x10,
	"bally.the-party-zone.1991": 0x05,
	"bally.the-party-zone-conventional-flippers.1991": 0x05,
	"williams.indiana-jones-the-pinball-adventure.1993": 0x70,
}
# Records whose buttons still state the wrong rest. Empty this as each is corrected.
CORRECTION_PENDING: set[str] = set()


class WpcFlipperColumnTest(unittest.TestCase):
	"""The matrix contact of a flipper-column switch follows the read path, not the opto beam.

	The complemented read hands the ROM a closed contact for public 1, so a position outside the
	driver's inverted-switch mask rests open and a masked one rests closed.
	"""

	@classmethod
	def setUpClass(cls) -> None:
		cls.columns = {}
		for path in sorted((ROOT / "machines").glob("*/*/*.json")):
			record = json.loads(path.read_text(encoding="utf-8"))
			if record.get("controller", {}).get("platform") not in COMPLEMENTED_PLATFORMS:
				continue
			column = {
				item["binding"]["device"]: item
				for item in record.get("inputs", [])
				if item["binding"].get("group") == "pinmame.input.switch"
				and item["binding"].get("device") in FLIPPER_COLUMN
			}
			if column:
				cls.columns[record["machine"]["id"]] = column

	def test_rest_state_follows_the_complemented_read_and_the_mask(self) -> None:
		self.assertGreater(len(self.columns), 30)
		for machine_id, column in self.columns.items():
			if machine_id in CORRECTION_PENDING:
				continue
			mask = FLIPPER_COLUMN_MASKS.get(machine_id, 0)
			for address, item in column.items():
				if "normally_closed" in item:
					masked = bool(mask & (1 << (address - 111)))
					self.assertIs(masked, item["normally_closed"], f"{machine_id} {address}")

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained evidence not configured")
	def test_masks_match_the_pinned_driver_files(self) -> None:
		source = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]).parent / PINNED_SOURCE
		found = {}
		for path in sorted(source.glob("*/*.c")):
			text = re.sub(r"/\*.*?\*/|//[^\n]*", "", path.read_text(encoding="latin-1"), flags=re.DOTALL)
			for match in re.finditer(r"\{\s*(0x00\s*,\s*(?:0x[0-9a-fA-F]{2}\s*,\s*){10,}0x[0-9a-fA-F]{2})\s*,?\s*\}", text):
				value = int(match[1].split(",")[11], 16)
				if value:
					found[path.name] = value
		self.assertEqual(DRIVER_FILE_MASKS, found)


if __name__ == "__main__":
	unittest.main()
