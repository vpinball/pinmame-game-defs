from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"
PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
RFM_PATH = ROOT / "machines" / "partial" / "bally" / "revenge-from-mars-1999.json"
TAF_PATH = ROOT / "machines" / "author-ready" / "bally" / "the-addams-family-1992.json"

RFM_DRIVERS = {
	"rfm_010", "rfm_070", "rfm_071", "rfm_080", "rfm_084", "rfm_085", "rfm_086", "rfm_087",
	"rfm_120", "rfm_121", "rfm_130", "rfm_140", "rfm_150", "rfm_160", "rfm_170", "rfm_180",
	"rfm_190r1", "rfm_190r2", "rfm_190r3", "rfm_191", "rfm_195r1", "rfm_195r2", "rfm_200",
	"rfm_210r1", "rfm_210r2", "rfm_210r3", "rfm_210r4", "rfm_220", "rfm_221", "rfm_222",
	"rfm_223", "rfm_224r1", "rfm_224r2", "rfm_224r3", "rfm_250", "rfm_260",
}
SWEP1_DRIVERS = {
	"swep1_100", "swep1_110", "swep1_120", "swep1_130", "swep1_140", "swep1_150",
	"swep1_160", "swep1_165r1", "swep1_165r2", "swep1_166r1", "swep1_166r2", "swep1_200h",
	"swep1_200m", "swep1_201", "swep1_210",
}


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
		# Breakshot's lighting moves one more partial to author_ready.
		# The positions of the Transformers Pro move another.
		# Star Wars Episode I's curation splits the 0.40 prototype code into a partial record of its own.
		# Paragon's too.
		# Harlem Globetrotters On Tour's too.
		# TRON: Legacy Pro's too.
		# Eight Ball Deluxe's too.
		# X-Men Pro's likewise.
		# Flash Gordon's moves one more, and splits the prototype on the 6801-family board into a partial record of its own.
		# Frontier's too.
		# The Transformers Limited Edition's follow.
		# Johnny Mnemonic's too.
		# Batman: The Dark Knight Pro's too.
		# The Avengers Pro moved back from author_ready to partial.
		# Fathom's too.
		# Stargate's too.
		# Cyclone's too.
		# No Good Gofers' too.
		# X-Men Limited Edition moved back from author_ready to partial.
		# Starship Troopers' too.
		# Star Wars Trilogy's too.
		# Comet's too.
		# The Party Zone's too, and it splits the machines with conventional flippers into a partial record of their own.
		# Space Shuttle's too.
		# Viking's likewise.
		# Gorgar's too.
		# Galaxy's too.
		# F-14 Tomcat went back to partial.
		# South Park's too.
		# Grand Lizard's too.
		# White Water's likewise.
		# Meteor's too; Cactus Canyon went back to partial.
		# Nine Ball's too.
		# Pharaoh's likewise.
		# Embryon's too.
		# Catacomb's likewise.
		# Stars's too.
		# Shrek's promotion moves one more to author_ready.
		# Apollo 13's likewise, until it moved back to partial.
		# Xenon went back to partial.
		# Judge Dredd's prototype record adds one partial.
		# The Simpsons Pinball Party did too.
		# Shrek did as well.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial.
		# Future Spa moved from partial to author_ready.
		# Metallica Premium / Limited Edition went back to partial: its three G.I. reflectors are observed only.
		# Metallica Pro did too, for its two reflectors.
		# Both Iron Man records did too, for their two reflectors.
		# No Good Gofers did too, for its five spotlights.
		# Star Wars Trilogy did too, for its three spotlights.
		# Starship Troopers did too, for its two light reflectors.
		# FunHouse did too, for Rudy's spotlight.
		# Scared Stiff did too, for its Coffin Spotlight.
		# Flash moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Metallica Premium / Limited Edition returned to author_ready: its three G.I. reflectors are placed at their fixed mountings.
		# Metallica Pro did too, with its two reflectors at theirs.
		# Both Iron Man records did too: one reflector at its bulb, one at its mounting.
		# FunHouse returned too: its spotlight stands alike on the machines that hold it on the factory's post.
		# Shrek returned too: its left spot light is placed at the screw that holds it.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready, and Saturn 2 was split from it as a partial record of its own.
		# Hurricane moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		self.assertEqual(
			{
				# World Poker Tour's promotion moves one more.
				# Bobby Orr's Power Play moved from partial to author_ready.
				# Star Trek (Bally) moved from partial to author_ready.
				# Airborne moved from partial to author_ready.
				# Six Million Dollar Man moved from partial to author_ready.
				# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
				# Genesis moved from partial to author_ready.
				# Banzai Run moved from partial to author_ready.
				# Teenage Mutant Ninja Turtles moved from partial to author_ready.
				# Riverboat Gambler moved from partial to author_ready.
				# Gilligan's Island moved from partial to author_ready.
				# Strange Science moved from partial to author_ready.
				"author_ready_count": 138,
				"driver_count": 2981,
				# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
				"game_count": 824,
				# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
				"machine_count": 847,
				"non_game_count": 23,
				# World Poker Tour's likewise.
				# Genesis moved from partial to author_ready.
				# Banzai Run moved from partial to author_ready.
				# Riverboat Gambler moved from partial to author_ready.
				"partial_count": 683,
				"root_driver_count": 819,
				"stub_count": 26,
			},
			self.catalog["summary"],
		)

	def test_pinball_2000_families_are_complete_and_grouped(self) -> None:
		prototype = self.catalog_drivers["swep1_040"]
		self.assertEqual(("williams.star-wars-episode-i-prototype.1999", "partial"), (prototype["machine_id"], prototype["coverage_status"]))
		for driver_ids, root_driver, definition, machine_id, coverage in (
			(RFM_DRIVERS, "rfm_160", "machines/partial/bally/revenge-from-mars-1999.json", "bally.revenge-from-mars.1999", "partial"),
			(SWEP1_DRIVERS, "swep1_150", "machines/partial/williams/star-wars-episode-i-1999.json", "williams.star-wars-episode-i.1999", "partial"),
		):
			catalog_family = {driver_id for driver_id in self.catalog_drivers if driver_id.startswith(root_driver.split("_")[0] + "_")} - {"swep1_040"}
			self.assertEqual(driver_ids, catalog_family)
			for driver_id in driver_ids:
				row = self.catalog_drivers[driver_id]
				self.assertEqual(root_driver, row["root_driver"])
				self.assertEqual(definition, row["definition"])
				self.assertEqual(machine_id, row["machine_id"])
				self.assertEqual(coverage, row["coverage_status"])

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
