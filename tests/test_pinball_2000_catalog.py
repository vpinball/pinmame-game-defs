from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"
PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
RFM_PATH = ROOT / "machines" / "partial" / "bally" / "revenge-from-mars-1999.json"
SWEP1_PATH = ROOT / "machines" / "partial" / "midway" / "pinball-2000-star-wars-episode-i-1-50-2003.json"
TAF_PATH = ROOT / "machines" / "author-ready" / "bally" / "the-addams-family-1992.json"

RFM_DRIVERS = {
	"rfm_010", "rfm_070", "rfm_071", "rfm_080", "rfm_084", "rfm_085", "rfm_086", "rfm_087",
	"rfm_120", "rfm_121", "rfm_130", "rfm_140", "rfm_150", "rfm_160", "rfm_170", "rfm_180",
	"rfm_190r1", "rfm_190r2", "rfm_190r3", "rfm_191", "rfm_195r1", "rfm_195r2", "rfm_200",
	"rfm_210r1", "rfm_210r2", "rfm_210r3", "rfm_210r4", "rfm_220", "rfm_221", "rfm_222",
	"rfm_223", "rfm_224r1", "rfm_224r2", "rfm_224r3", "rfm_250", "rfm_260",
}
SWEP1_DRIVERS = {
	"swep1_040", "swep1_100", "swep1_110", "swep1_120", "swep1_130", "swep1_140", "swep1_150",
	"swep1_160", "swep1_165r1", "swep1_165r2", "swep1_166r1", "swep1_166r2", "swep1_200h",
	"swep1_200m", "swep1_201", "swep1_210",
}
IDENTITY_PARTIAL_MISSING = [
	"identity",
	"driver_mapping",
	"controller_platform",
	"input_enumeration",
	"input_semantics",
	"output_enumeration",
	"output_semantics",
	"display_inventory",
	"mechanism_inventory",
	"mechanism_behavior",
	"polarity",
	"variant_differences",
	"recreation_notes",
	"provenance",
	"spatial_placement",
]
# The 2026-08-29 PinMAME I/O attachment declares the Pinball 2000 controller
# platform from the driver's own CORE_GAMEDEF module, so controller_platform
# leaves the missing list for Episode I.
SWEP1_PARTIAL_MISSING = [item for item in IDENTITY_PARTIAL_MISSING if item != "controller_platform"]


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


class Pinball2000CatalogTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.catalog = load_json(CATALOG_PATH)
		cls.catalog_drivers = {driver["id"]: driver for driver in cls.catalog["drivers"]}

	def test_catalog_baseline_counts(self) -> None:
		# The 2026-08-29 catalog-wide identity promotion converted every residual
		# stub into an identity-resolved partial. The 2026-10-05 b7a60eb0 baseline
		# adds a non-game System III record and honest stubs for its new roots; the four Spooky
		# pinHeck games among them were curated the same day. The 97aa922b baseline renames those four
		# sets and adds America's Most Haunted V22 as a second root of that record. The 2026-10-09 Black Hole
		# curation folds its blkholea residual record into the main one, the 2026-10-22 Centaur
		# promotion moves one partial to author_ready, the 2026-10-22 Lord of the Rings promotion
		# does the same and splits the 2009 Limited Edition's lotr_le into a record of its own, and
		# the Terminator 2, 2026-10-23 World Cup Soccer and Lord of the Rings Limited Edition promotions each
		# move one more partial to author_ready.
		# The current SPIKE baseline adds thirteen partial definitions and nine system parents;
		# the unrelated new roots and unclaimed conversion variants remain explicit residual stubs.
		# Dr. Dude's factory WPC hardware batch is a separate partial physical-machine record.
		# Wild Texas is a separate physical conversion rather than Firepower II firmware.
		# The Scared Stiff promotion moves one partial to author_ready and splits the D.01R
		# prototype drivers into a partial record of their own.
		# Congo's and Whirlwind's promotions each move one more partial to author_ready.
		# Alien Poker's hardware-changing multiball conversion adds a partial physical record.
		# Radical's physically different P-3 prototype adds one partial record.
		# Breakshot's curation splits Illinois Pinball's Pool Player into a partial record of its own.
		# Meteor's curation folds its meteora residual record into the main one, removing one partial.
		# Rollergames' drop-target edition is split from the production machine as a partial of its own.
		# Sharkey's Shootout's curation moves one more partial to author_ready.
		# So does Count-Down's.
		# Eight Ball's too.
		# And Strikes and Spares'.
		# Joker Poker's curation moves one more partial to author_ready.
		# Evel Knievel's too.
		# Sinbad's likewise.
		self.assertEqual(
			{
				"author_ready_count": 52,
				"driver_count": 2981,
				"game_count": 817,
				"machine_count": 840,
				"non_game_count": 23,
				"partial_count": 762,
				"root_driver_count": 819,
				"stub_count": 26,
			},
			self.catalog["summary"],
		)

	def test_pinball_2000_families_are_complete_and_grouped(self) -> None:
		for driver_ids, root_driver, definition, machine_id, coverage in (
			(RFM_DRIVERS, "rfm_160", "machines/partial/bally/revenge-from-mars-1999.json", "bally.revenge-from-mars.1999", "partial"),
			(SWEP1_DRIVERS, "swep1_150", "machines/partial/midway/pinball-2000-star-wars-episode-i-1-50-2003.json", "midway.pinball-2000-star-wars-episode-i-1-50.2003", "partial"),
		):
			catalog_family = {driver_id for driver_id in self.catalog_drivers if driver_id.startswith(root_driver.split("_")[0] + "_")}
			self.assertEqual(driver_ids, catalog_family)
			for driver_id in driver_ids:
				row = self.catalog_drivers[driver_id]
				self.assertEqual(root_driver, row["root_driver"])
				self.assertEqual(definition, row["definition"])
				self.assertEqual(machine_id, row["machine_id"])
				self.assertEqual(coverage, row["coverage_status"])

	def test_swep1_is_an_identity_only_partial(self) -> None:
		definition = load_json(SWEP1_PATH)
		self.assertEqual("midway.pinball-2000-star-wars-episode-i-1-50.2003", definition["machine"]["id"])
		self.assertEqual({"inversion_applied_by_emulator": True, "platform": "pinmame.p2k"}, definition["controller"])
		self.assertNotIn("kind", definition["machine"])
		self.assertNotIn("ipdb_id", definition["machine"])
		self.assertNotIn("opdb_id", definition["machine"])
		self.assertEqual(SWEP1_DRIVERS, {driver["id"] for driver in definition["drivers"]})
		self.assertEqual("partial", definition["coverage"]["status"])
		self.assertEqual(SWEP1_PARTIAL_MISSING, definition["coverage"]["missing"])
		for collection in ("inputs", "outputs", "displays", "mechanisms", "relationships", "conflicts"):
			self.assertEqual([], definition[collection])
		self.assertEqual({PINMAME_REVISION}, {source["revision"] for source in definition["sources"]})
		core_sources = [source for source in definition["sources"] if source["id"].startswith("pinmame.core.")]
		self.assertEqual(1, len(core_sources))
		self.assertIn("machine module p2k", core_sources[0]["locator"])
		self.assertEqual("knowledge/midway/pinball-2000-star-wars-episode-i-1-50-2003.md", definition["knowledge"]["path"])
		self.assertTrue((ROOT / definition["knowledge"]["path"]).is_file())

	def test_rfm_keeps_only_the_authenticated_factory_variant_blocker(self) -> None:
		definition = load_json(RFM_PATH)
		self.assertEqual("bally.revenge-from-mars.1999", definition["machine"]["id"])
		self.assertEqual(RFM_DRIVERS, {driver["id"] for driver in definition["drivers"]})
		self.assertEqual("partial", definition["coverage"]["status"])
		self.assertEqual(["variant_differences"], definition["coverage"]["missing"])
		self.assertEqual("validated", definition["coverage"]["dimensions"]["mechanisms"])
		self.assertEqual("validated", definition["coverage"]["dimensions"]["spatial_placement"])
		self.assertFalse((ROOT / "machines/stubs/rfm_160.json").exists())
		self.assertFalse((ROOT / "knowledge/stubs/rfm_160.md").exists())

	def test_new_addams_family_variant_does_not_create_a_residual_stub(self) -> None:
		definition = load_json(TAF_PATH)
		taf_i4bs = next(driver for driver in definition["drivers"] if driver["id"] == "taf_i4bs")
		self.assertEqual("taf_l5", taf_i4bs["clone_of"])
		self.assertEqual("compatible", taf_i4bs["physical_compatibility"])
		self.assertIn("ball-saver", taf_i4bs["variant_notes"])
		catalog_row = self.catalog_drivers["taf_i4bs"]
		self.assertEqual("bally.the-addams-family.1992", catalog_row["machine_id"])
		self.assertEqual("author_ready", catalog_row["coverage_status"])
		self.assertFalse((ROOT / "machines" / "stubs" / "taf_l5.json").exists())


if __name__ == "__main__":
	unittest.main()
