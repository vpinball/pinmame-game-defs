from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
CORE_SOURCE_ID = f"pinmame.core.{PINMAME_REVISION[:12]}"

EXPECTED_PLATFORM_COUNTS = {
	"pinmame.by35": 24,  # Spy Hunter, Mr. & Mrs. Pac-Man, Six Million Dollar Man, Space Invaders, Vector, Lost World, Star Trek, Dolly Parton, Future Spa, Silverball Mania, Viking, Medusa, Frontier, Xenon, Embryon, Playboy and Elektra now cite game-specific pinned sources rather than the attachment pass.
	# Kingpin (curated 2026-09-25) now declares its platform from the curated definition.
	"pinmame.capcom": 1,  # Airborne and Pinball Magic now declare their platform through their curators.
	"pinmame.dataeast": 5,  # Back to the Future, Teenage Mutant Ninja Turtles, The Simpsons and Star Trek also replace the bulk attachment with their own pinned sources.
	# NBA now declares SAM through its game-specific curator.
	"pinmame.sam": 1,  # World Poker Tour, Family Guy, Shrek, Wheel of Fortune, CSI and Indiana Jones now declare SAM through their game-specific curators.
	# Seawitch, Nine Ball and Galaxy now declare their platform through their game-specific curators.
	# Meteor now declares its platform through its curator, and its folded meteora residual record is gone.
	"pinmame.stern-mpu200": 13,  # Catacomb, Flight 2000 and Orbitor 1 use game-specific core sources.
	# Black Knight 2000 (curated 2026-10-01) and Pin-Bot (curated 2026-10-09) now declare their platform from the curated definition.
	# Space Shuttle now cites its pinned game-specific core source.
	"pinmame.system-11": 10,  # Riverboat Gambler, Big Guns, Banzai Run, Road Kings, Comet, Swords of Fury, Sorcerer, Grand Lizard and Fire! now cite their pinned game-specific core sources.
	# Rollergames now cites its dedicated curator's pinned core source.
	# Cyclone now cites its dedicated curator's pinned core source.
	# The Champion Pub and WHO dunnit now cite their dedicated curators' core sources, and Jack*Bot and Safe Cracker (both curated
	# 2026-10-09) declare their platform from the curated definition.
	"pinmame.wpc-95": 2,
	# Demolition Man (curated 2026-10-09) now declares its platform from the curated definition.
	"pinmame.wpc-dcs": 1,  # Popeye Saves the Earth now declares its platform through its curator.
	"pinmame.wpc-fliptronic": 3,  # Gold, The Party Zone and Hurricane now cite their dedicated pinned core sources.
	# The Shadow (curated 2026-09-26) and Corvette (curated 2026-10-16) now declare their platform from the curated definition.
	# Dirty Harry now cites its dedicated curator's pinned core source, and The Flintstones now declares its platform from the
	# curated definition.
}
# Modules whose generation the reviewed profiles do not cover (or which belong
# to a different generation than the profile name suggests) must never claim.
UNMAPPED_MODULES = {"by35_mBY17", "by35_mST100", "by35_mST100s", "by35_GP"}


def partial_definitions() -> list[dict[str, object]]:
	return [load_json(path) for path in sorted((ROOT / "machines" / "partial").rglob("*.json"))]


def attached_definitions() -> list[dict[str, object]]:
	"""Definitions whose controller platform was declared by the attachment pass.

	The pass is the only writer that cites its CORE_GAMEDEF with an explicit
	"machine module" locator, which separates it from every earlier platform
	declaration.
	"""
	result = []
	for definition in partial_definitions():
		if not definition.get("controller", {}).get("platform"):
			continue
		if any("machine module " in source.get("locator", "") for source in definition["sources"] if source["id"].startswith("pinmame.core.")):
			result.append(definition)
	return result


class PinmameIoAttachmentTests(unittest.TestCase):
	def test_platform_attachments_match_the_reviewed_module_mapping(self) -> None:
		self.assertNotIn("bally.embryon.1981", {d["machine"]["id"] for d in attached_definitions()})
		counts: dict[str, int] = {}
		attached = attached_definitions()
		self.assertNotIn("williams.grand-lizard.1986", {definition["machine"]["id"] for definition in attached})
		self.assertNotIn("data-east.star-trek.1991", {definition["machine"]["id"] for definition in attached})
		self.assertNotIn("williams.rollergames.1990", {definition["machine"]["id"] for definition in attached})
		for definition in attached:
			platform = definition["controller"]["platform"]
			counts[platform] = counts.get(platform, 0) + 1
		self.assertEqual(EXPECTED_PLATFORM_COUNTS, counts)

	def test_every_declared_platform_cites_its_core_game_def(self) -> None:
		for definition in attached_definitions():
			core_sources = [source for source in definition["sources"] if source["id"] == CORE_SOURCE_ID and "machine module " in source["locator"]]
			self.assertEqual(1, len(core_sources), definition["machine"]["id"])
			self.assertEqual(PINMAME_REVISION, core_sources[0]["revision"])
			self.assertNotIn("controller_platform", definition["coverage"]["missing"], definition["machine"]["id"])

	def test_notes_never_claim_a_platform_the_definition_does_not_declare(self) -> None:
		# Round-3 blocker: the platform revert fixed the definitions but left the
		# prose asserting the removed claims. The invariant is repository-wide.
		for definition in partial_definitions():
			declared = definition.get("controller", {}).get("platform")
			note_path = ROOT / definition["knowledge"]["path"]
			if not note_path.is_file():
				continue
			text = note_path.read_text(encoding="utf-8")
			claimed = re.findall(r"the definition declares controller platform `([^`]+)` from it\.", text)
			for platform in claimed:
				self.assertEqual(declared, platform, definition["machine"]["id"])

	def test_demoted_identity_records_stay_honest(self) -> None:
		# Round-3 blocker: shared OPDB records may be claimed as resolved by at
		# most one record, and name disagreements keep identity unresolved.
		owners: dict[str, list[str]] = {}
		ipdb_owners: dict[str, list[str]] = {}
		for definition in partial_definitions():
			if "identity" in definition["coverage"]["missing"]:
				continue
			opdb_id = definition["machine"].get("opdb_id")
			ipdb_id = definition["machine"].get("ipdb_id")
			if opdb_id:
				owners.setdefault(opdb_id, []).append(definition["machine"]["id"])
			if ipdb_id:
				ipdb_owners.setdefault(ipdb_id, []).append(definition["machine"]["id"])
		for label, table in (("opdb", owners), ("ipdb", ipdb_owners)):
			for value, sharers in table.items():
				self.assertEqual(1, len(sharers), (label, value, sorted(sharers)))

	def test_the_module_mapping_rule_holds_for_every_attachment(self) -> None:
		# The declared platform must equal the reviewed module mapping applied to
		# the locator's module, and unmapped modules must never claim.
		sys.path.insert(0, str(ROOT / "tools"))
		import attach_pinmame_io

		for definition in attached_definitions():
			locator = next(source["locator"] for source in definition["sources"] if "machine module " in source["locator"])
			module = locator.split("machine module ", 1)[1].split(")", 1)[0].strip()
			if module.startswith("by35_mBY35_"):
				expected = "pinmame.by35"
			elif module.startswith("de_m"):
				expected = "pinmame.dataeast"
			else:
				expected = attach_pinmame_io.MODULE_PLATFORMS.get(module)
			self.assertIsNotNone(expected, (definition["machine"]["id"], module))
			self.assertEqual(expected, definition["controller"]["platform"], (definition["machine"]["id"], module))
			self.assertFalse(module in UNMAPPED_MODULES, (definition["machine"]["id"], module))

	def test_candidate_devices_carry_candidate_provenance(self) -> None:
		definition = load_json(ROOT / "machines/partial/williams/millionaire-1987.json")
		self.assertEqual("pinmame.system-11", definition["controller"]["platform"])
		labels = {device["id"]: device for device in definition["inputs"]}
		self.assertIn("switch.start", labels)
		self.assertEqual({"device": 3, "group": "pinmame.input.switch"}, labels["switch.start"]["binding"])
		self.assertEqual("candidate", labels["switch.start"]["provenance"]["status"])
		self.assertTrue(any(source["id"].startswith("pinmame.driver.") for source in definition["sources"]))
		# The attachment deliberately does not model WPC channel 32; it must not
		# appear as a physical coil either.
		wpc = [attached for attached in attached_definitions() if attached["controller"]["platform"].startswith("pinmame.wpc")]
		self.assertTrue(wpc)
		self.assertEqual(
			[],
			[output for attached in wpc for output in attached["outputs"] if output["binding"] == {"device": 32, "group": "pinmame.output.solenoid"}],
		)

	def test_sam_partials_introduced_by_the_attachment_model_game_on(self) -> None:
		# Shrek, the original example, now declares SAM through its own curator; Kooky Carnival is still an attachment partial.
		definition = load_json(ROOT / "machines/partial/stern/simpsons-kooky-carnival-the-redemption-v2-0-2008.json")
		self.assertIn(definition["machine"]["id"], {d["machine"]["id"] for d in attached_definitions()})
		self.assertEqual("pinmame.sam", definition["controller"]["platform"])
		matches = [output for output in definition["outputs"] if output["binding"] == {"device": 33, "group": "pinmame.output.solenoid"}]
		self.assertEqual(1, len(matches))
		self.assertEqual("virtual", matches[0]["kind"])
		self.assertNotIn("wiring", matches[0])

	def test_unmapped_modules_stay_unclaimed(self) -> None:
		# Sega Whitestar machines carry de_m modules but no reviewed profile, and
		# System 3-7 has no profile either; their controller_platform must stay
		# honestly missing.
		definition = load_json(ROOT / "machines/partial/stern/grand-prix-2005.json")
		self.assertNotIn("controller", definition)
		self.assertIn("controller_platform", definition["coverage"]["missing"])
		self.assertTrue(any(device["binding"]["group"] == "pinmame.input.switch" for device in definition["inputs"]))

	def test_mpu100_machines_are_not_claimed_as_mpu200(self) -> None:
		# GEN_STMPU100 is a distinct generation with a different cabinet-switch
		# matrix column; the reviewed module mapping must not hand those machines
		# the MPU-200 profile.
		definition = load_json(ROOT / "machines/partial/stern/nugent-1978.json")
		self.assertNotIn("controller", definition)
		self.assertIn("controller_platform", definition["coverage"]["missing"])


if __name__ == "__main__":
	unittest.main()
