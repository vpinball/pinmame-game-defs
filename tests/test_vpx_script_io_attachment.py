from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.workspace import resolve_working_root

sys.path.insert(0, str(ROOT / "tools"))
from attach_vpx_script_io import label_well_formed as tool_label_ok

CORPUS_REPOSITORIES = (
	"https://github.com/sverrewl/vpxtable_scripts",
	"https://github.com/jsm174/vpx-standalone-scripts",
)
# Kingpin and Firepower were curated on 2026-09-25, Black Knight 2000 on 2026-10-01 and Pin-Bot on 2026-10-09, so none carries this pass's candidates any more.
# Swords of Fury's 59 candidate devices from two scripts were replaced by its curated seed.
# Seawitch's curator replaces one corpus attachment containing 66 candidate devices.
# Paragon's curator replaces one corpus attachment containing 23 candidate devices.
# Sorcerer's curator replaces its corpus attachments (93 candidate devices from three scripts).
# Joker Poker and Baywatch replace their reviewed corpus attachments.
# Mystery Castle's complete curation replaces its 41 imported candidate devices.
# Batman Forever's curation replaces its 61 candidate devices from two scripts.
# Stars replaces its 54 candidate devices from two corpus scripts with a
# game-specific factory/source/runtime seed; its corpus citations use file URLs.
# Medusa's factory/source/runtime curation replaces 111 candidate devices from three scripts.
# TX-Sector replaces its 30 imported candidate devices from two scripts.
# Gold replaces 57 candidates from one script with its own complete definition.
# Firepower II replaces its 87 imported candidate devices from one script.
# Gladiators replaces its 111 imported candidate devices from two scripts.
# South Park replaces its 48 candidate devices from one script with its own curated definition.
# RoboCop replaces its 31 imported candidate devices from one script.
# Space Shuttle replaces its 101 imported candidate devices from three scripts.
# Harley-Davidson (Stern) replaces its 44 candidate devices from two scripts with its own curated definition.
# The Adventures of Rocky and Bullwinkle replaces its 95 candidate devices from one script with its own curated definition.
# Cyclone replaces its 52 candidate devices from two scripts.
# Barracora replaces its 53 imported candidate devices from two scripts.
# Mousin' Around replaces its 45 candidate devices from one script with its own curated definition.
# Nine Ball replaces its 75 imported candidate devices from one script.
# Frontier replaces its 27 candidate devices from two scripts with its own curated definition.
# Blackout replaces its 30 imported candidate devices from one script.
# Alien Poker replaces its 85 candidate devices from two corpus scripts.
# Catacomb replaces its 44 imported candidate devices from two scripts with its curated definition.
# WWF Royal Rumble replaces 81 imported devices from one corpus script.
# Xenon replaces its 31 imported candidate devices from three scripts.
# Phantom of the Opera replaces its 91 imported candidate devices from one script.
# Grand Lizard replaces its 18 candidate devices from one corpus script with reviewed game-specific evidence.
# Embryon's reviewed curation replaces its 27 imported devices from one corpus script.
# Mary Shelley's Frankenstein replaces its 37 candidate devices from one script with its curated definition.
# Robo-War's reviewed curation replaces its 26 imported devices from one corpus script.
# Data East Star Trek replaces 69 imported candidates from one corpus script.
# Gorgar's factory and runtime curation replaces its 38 imported candidate devices from one corpus script.
# Flight 2000 replaces 26 candidate devices from one corpus script.
# Class of 1812's reviewed curation replaces its 55 imported devices from two corpus scripts.
# Meteor's curation replaces its 74 imported candidate devices from one corpus script.
# Playboy's curation replaces its 28 imported candidate devices from two corpus scripts.
# Rollergames' curation replaces its 106 imported candidate devices from two corpus scripts.
# Apollo 13's curation replaces its 77 imported candidate devices from two corpus scripts.
# Elektra's curation replaces its 25 imported candidate devices from one corpus script.
# Pharaoh's curation replaces its 30 imported candidate devices from one corpus script.
# NASCAR's curation replaces its 119 imported candidate devices from two corpus scripts.
# Galaxy replaces its 37 imported candidate devices from one script.
# Genesis's curation replaces its 43 imported candidate devices from two corpus scripts.
# Star Wars Trilogy's curation replaces its 34 imported candidate devices from one corpus script.
# Atlantis replaces its 35 imported candidate devices from one script.
# Fire! replaces its 93 imported candidate devices from one script.
# Spirit's curation replaces its 68 imported candidate devices from one corpus script.
# Laser Cue's curation replaces its 24 imported candidate devices from one corpus script.
# Comet replaces its 107 imported candidate devices from two scripts.
# Eight Ball's curation replaces its 83 imported candidate devices from two corpus scripts.
# Strikes and Spares' curation replaces its 74 imported candidate devices from two corpus scripts.
# Evel Knievel's curation replaces its 19 imported candidate devices from two corpus scripts.
# Sinbad replaces its 35 imported candidate devices from one corpus script.
# Dungeons & Dragons' curation replaces its 46 imported candidate devices from two corpus scripts.
# Surf 'n Safari's curation replaces its 110 imported candidate devices from two corpus scripts.
# Jungle Lord's curation replaces its 44 imported candidate devices from two corpus scripts.
# Silverball Mania's curation replaces its 29 imported candidate devices from one corpus script.
# Future Spa's curation replaces its 67 imported candidate devices from two corpus scripts.
# Flash's curation replaces its 38 imported candidate devices from two corpus scripts.
# Dolly Parton's curation replaces its 52 imported candidate devices from one corpus script.
# Genie's curation replaces its 25 imported candidate devices from two corpus scripts.
# Wipe Out's curation replaces its 107 imported candidate devices from one corpus script.
# Star Trek's (Bally 1979) curation replaces its 28 imported candidate devices from two corpus scripts.
# Lost World's curation replaces its 61 imported candidate devices from one corpus script.
# Space Invaders's curation replaces its 24 imported candidate devices from one corpus script.
# The Amazing Spider-Man's curation replaces its 62 imported candidate devices from two corpus scripts.
# Super Mario Bros.' curation replaces its 113 imported candidate devices from one corpus script.
# The Simpsons' (Data East 1990) curation replaces its 69 imported candidate devices from one corpus script.
# The X Files' curation replaces its 50 imported candidate devices from one corpus script.
# Pinball Magic's curation replaces its 115 imported candidate devices from two corpus scripts.
# Banzai Run's curation replaces its 56 imported candidate devices from two corpus scripts.
# Hollywood Heat's curation replaces its 35 imported candidate devices from 2 corpus scripts.
# Mr. & Mrs. Pac-Man's curation replaces its 32 imported candidate devices from two corpus scripts.
# Independence Day's curation replaces its 115 imported candidate devices from one corpus script.
# The Bally Game Show's curation replaces its 80 imported candidate devices from one corpus script.
# Bone Busters Inc.'s curation replaces its 82 imported candidate devices from 2 corpus scripts.
# Back to the Future's (Data East 1990) curation replaces its 90 imported candidate devices from two corpus scripts.
# High Roller Casino's curation replaces its 45 imported candidate devices from one corpus script.
# Teenage Mutant Ninja Turtles' curation replaces its 79 imported candidate devices from one corpus script.
# Riverboat Gambler's curation replaces its 88 imported candidate devices from one corpus script.
# Pool Sharks' curation replaces its 26 imported candidate devices from one corpus script.
# Twister's curation replaces its 59 imported candidate devices from one corpus script.
# Strange Science's curation replaces its 51 imported candidate devices from one corpus script.
# Tee'd Off's curation replaces its 56 imported candidate devices from two corpus scripts.
# Freddy replaces its 51 candidate devices from one script with its own curated definition.
EXPECTED_ATTACHED_MACHINES = 184
EXPECTED_ATTACHED_DEVICES = 7501
EXPECTED_ATTACHED_SCRIPTS = 209


def corpus_source_records(definition: dict[str, object]) -> list[dict[str, object]]:
	# The attachment pass always records the script's SHA-256. Centaur's earlier
	# curated corpus citation predates this pass and carries no hash, so it is
	# deliberately excluded from the attachment invariants.
	return [
		source
		for source in definition.get("sources", [])
		if source.get("kind") == "vpx_script"
		and source.get("uri") in CORPUS_REPOSITORIES
		and "/blob/" not in source.get("uri", "")
		and len(source.get("sha256", "")) == 64
	]


class VpxScriptIoAttachmentTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definitions = [load_json(path) for path in sorted((ROOT / "machines" / "partial").rglob("*.json"))]
		cls.attached = [definition for definition in cls.definitions if corpus_source_records(definition)]

	def test_attachment_scale_matches_the_reported_pass(self) -> None:
		self.assertNotIn("bally.embryon.1981", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("gottlieb.robo-war.1988", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("gottlieb.class-of-1812.1991", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("williams.grand-lizard.1986", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("data-east.star-trek.1991", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("williams.gorgar.1979", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("williams.rollergames.1990", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("sega.apollo-13.1995", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.playboy.1978", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.atlantis.1989", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.elektra.1981", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("stern.nascar.2005", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("gottlieb.spirit.1982", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.eight-ball.1977", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.evel-knievel.1977", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.strikes-and-spares.1978", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("gottlieb.genesis.1986", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("bally.dungeons-dragons.1987", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("gottlieb.surf-n-safari.1991", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("data-east.the-simpsons.1990", {definition["machine"]["id"] for definition in self.attached})
		self.assertNotIn("data-east.back-to-the-future.1990", {definition["machine"]["id"] for definition in self.attached})
		self.assertEqual(EXPECTED_ATTACHED_MACHINES, len(self.attached))
		device_count = sum(len(definition["inputs"]) + len(definition["outputs"]) for definition in self.attached)
		self.assertEqual(EXPECTED_ATTACHED_DEVICES, device_count)
		script_count = sum(len(corpus_source_records(definition)) for definition in self.attached)
		self.assertEqual(EXPECTED_ATTACHED_SCRIPTS, script_count)

	def test_every_cited_script_is_licensed_and_hashed(self) -> None:
		for definition in self.attached:
			for source in corpus_source_records(definition):
				self.assertTrue(source["license"], definition["machine"]["id"])
				self.assertTrue(source["attribution"], definition["machine"]["id"])
				self.assertEqual(64, len(source["sha256"]), definition["machine"]["id"])
				self.assertNotIn("/blob/", source["uri"])

	def test_lamp_candidates_come_from_the_script(self) -> None:
		definition = load_json(ROOT / "machines/partial/sega/golden-cue-1998.json")
		lamp = next(device for device in definition["outputs"] if device["binding"] == {"device": 5, "group": "pinmame.output.lamp"})
		self.assertEqual("candidate", lamp["provenance"]["status"])
		self.assertEqual("lamp", lamp["kind"])
		self.assertEqual(84, sum(1 for device in definition["outputs"] if device["kind"] == "lamp"))
		self.assertEqual(118, len(definition["inputs"]) + len(definition["outputs"]))

	def test_note_device_counts_name_only_define_derived_devices(self) -> None:
		# Round-6 blocker: the PinMAME source-contract section must not attribute
		# VPX-script or synthetic devices to the driver source.
		import re as _re

		for path in sorted((ROOT / "machines" / "partial").rglob("*.json")):
			definition = load_json(path)
			text = (ROOT / definition["knowledge"]["path"]).read_text(encoding="utf-8")
			claim = _re.search(r"named switch/solenoid symbols are carried as (\d+) candidate devices", text)
			if claim is None:
				continue
			define_ids = {source["id"] for source in definition["sources"] if source.get("id", "").startswith("pinmame.driver.")}
			actual = sum(
				1
				for device in definition["inputs"] + definition["outputs"]
				if device.get("provenance", {}).get("source_refs")
				and all(ref in define_ids for ref in device["provenance"]["source_refs"])
			)
			self.assertEqual(int(claim.group(1)), actual, definition["machine"]["id"])
			self.assertGreater(actual, 0, definition["machine"]["id"])

	def test_extraction_report_agrees_with_its_evidence_files(self) -> None:
		# Round-7 blocker: the extraction was regenerated without committing the
		# evidence, leaving report and evidence contradicting each other. This
		# always-on check needs no external evidence root. Identical-content
		# scripts share one evidence file, so paths may differ between an entry
		# and its evidence; the content hash stem and the counts must not.
		report = load_json(ROOT / "reports" / "vpx-script-extraction.json")
		switch_total = 0
		output_total = 0
		for entry in report["entries"]:
			evidence = load_json(ROOT / entry["evidence"])
			stem = Path(entry["evidence"]).stem
			self.assertTrue(evidence["source"]["sha256"].startswith(stem), entry["evidence"])
			self.assertEqual(entry["switch_candidate_count"], len(evidence["switches"]), entry["evidence"])
			self.assertEqual(entry["output_candidate_count"], len(evidence["outputs"]), entry["evidence"])
			switch_total += len(evidence["switches"])
			output_total += len(evidence["outputs"])
		self.assertEqual(report["switch_candidate_count"], switch_total)
		self.assertEqual(report["output_candidate_count"], output_total)

	def test_the_vpx_labeler_does_not_mangle_plain_symbols(self) -> None:
		import sys

		sys.path.insert(0, str(ROOT / "tools"))
		import attach_vpx_script_io as tool

		self.assertEqual("startgate", tool.vpx_symbol_label("startgate"))
		# clean_label capitalizes the first letter at device-build time.
		self.assertEqual("sol Game On", tool.vpx_symbol_label("solGameOn"))
		self.assertEqual("Sol Kickback", tool.vpx_symbol_label("SolKickback"))
		self.assertEqual("Trough", tool.vpx_symbol_label("swTrough"))
		self.assertEqual("BJet", tool.vpx_symbol_label("sBJet"))

	def test_stored_labels_pass_the_well_formedness_rule(self) -> None:
		for definition in self.attached:
			for device in definition["inputs"] + definition["outputs"]:
				self.assertTrue(tool_label_ok(device["label"]), (definition["machine"]["id"], device["id"], device["label"]))

	def test_script_citations_hash_the_pinned_corpora(self) -> None:
		# Evidence-gated: recompute every cited script's SHA-256 against the
		# pinned corpora checkouts and skip cleanly when they are absent.
		corpora_root = resolve_working_root(ROOT) / "source-checkouts"
		vpxtable = corpora_root / "vpxtable_scripts"
		standalone = corpora_root / "vpx-standalone-scripts"
		if not vpxtable.is_dir() or not standalone.is_dir():
			self.skipTest("pinned VPX script corpora are not available")
		checked = 0
		for definition in self.attached:
			for source in corpus_source_records(definition):
				corpus_root = vpxtable if "vpxtable-scripts" in source["locator"] else standalone
				script_path = source["locator"].split(": ", 1)[1]
				import hashlib

				digest = hashlib.sha256((corpus_root / script_path).read_bytes()).hexdigest()
				self.assertEqual(digest, source["sha256"], (definition["machine"]["id"], source["id"]))
				checked += 1
		self.assertEqual(EXPECTED_ATTACHED_SCRIPTS, checked)

	def test_handler_symbols_and_out_of_range_addresses_are_never_attached(self) -> None:
		# VBScript keyboard/form handlers (Table1_KeyDown and friends) and script
		# keyboard-alias references outside the public address ranges must not
		# become devices. Nemesis's script reads Controller.Switch(-3); the
		# definition must carry no such device.
		definition = load_json(ROOT / "machines/partial/peyper-spain/nemesis-1986.json")
		self.assertEqual([], [device for device in definition["inputs"] if device["binding"]["device"] < 1])
		for definition in self.attached:
			for device in definition["inputs"] + definition["outputs"]:
				# Case-sensitive: handler labels carry title-case "Key Down"/"Key
				# Up" from symbol splitting, while legitimate labels such as
				# South Park's "Mr Hankey Up" only collide case-insensitively.
				self.assertIsNone(
					re.search(r"Key (Down|Up)$|(Init|Timer)$", device["label"]),
					(definition["machine"]["id"], device["id"], device["label"]),
				)
				group = device["binding"]["group"]
				address = device["binding"]["device"]
				bounds = {"pinmame.input.switch": (1, 128), "pinmame.output.solenoid": (1, 128), "pinmame.output.lamp": (1, 128), "pinmame.output.gi": (0, 16)}[group]
				self.assertTrue(bounds[0] <= address <= bounds[1], (definition["machine"]["id"], device["id"], address))

	def test_the_candidate_filter_rejects_handlers_and_fragments_directly(self) -> None:
		# Unit-level regression for the guardrails: the persisted ids cannot carry
		# underscores (slug destroys them), so the filter itself is tested here.
		sys.path.insert(0, str(ROOT / "tools"))
		import attach_vpx_script_io as tool

		def switch(symbol: str, address: int) -> dict[str, object]:
			return {"group": "pinmame.input.switch", "symbol": symbol, "address": address, "label": symbol}

		self.assertFalse(tool.candidate_allowed(switch("Table1_KeyDown", 14)))
		self.assertFalse(tool.candidate_allowed(switch("Table1_KeyUp", 16)))
		self.assertFalse(tool.candidate_allowed(switch("Table1_Init", -5)))
		self.assertFalse(tool.candidate_allowed(switch("RampLiftTimer_Timer", 25)))
		self.assertFalse(tool.candidate_allowed(switch("swKey", -3)))
		self.assertFalse(tool.candidate_allowed(switch("swZero", 0)))
		self.assertTrue(tool.candidate_allowed(switch("swCoin1", 13)))
		# Raw VBScript fragments never become labels either.
		self.assertFalse(tool.label_well_formed("Vpm Sol Sound Sound FX("))
		self.assertFalse(tool.label_well_formed("Set Lamp 117,"))
		self.assertFalse(tool.label_well_formed("Dt Drop.Sol Unhit 1,"))
		self.assertFalse(tool.label_well_formed("L2"))
		self.assertTrue(tool.label_well_formed("Saucers On"))

	def test_headline_matches_the_attachments(self) -> None:
		# Round-5 major: notes must not headline "identity only" over definitions
		# that carry a declared platform or candidate devices.
		for definition in self.attached:
			note_path = ROOT / definition["knowledge"]["path"]
			text = note_path.read_text(encoding="utf-8")
			has_attachments = bool(definition.get("controller")) or bool(definition["inputs"] or definition["outputs"])
			if has_attachments:
				self.assertNotIn("machine identity only", text, definition["machine"]["id"])
			else:
				self.assertIn("machine identity only", text, definition["machine"]["id"])

	def test_helper_call_symbols_are_never_attached(self) -> None:
		# Round-5 major: vpmSolSound/SetLamp123-style library helpers are not
		# devices; no pass-attached label may come from one.
		import sys

		sys.path.insert(0, str(ROOT / "tools"))
		import attach_vpx_script_io as tool

		self.assertFalse(tool.candidate_allowed({"group": "pinmame.output.solenoid", "symbol": "vpmSolSound", "address": 1, "label": "Vpm Sol Sound"}))
		self.assertFalse(tool.candidate_allowed({"group": "pinmame.output.solenoid", "symbol": "SetLamp123", "address": 17, "label": "Set Lamp123"}))
		self.assertFalse(tool.candidate_allowed({"group": "pinmame.output.lamp", "symbol": "UpdateMultipleLamps", "address": 5, "label": "Update Multiple Lamps"}))
		self.assertTrue(tool.candidate_allowed({"group": "pinmame.output.solenoid", "symbol": "sTrough", "address": 1, "label": "Trough"}))
		for definition in self.attached:
			for device in definition["inputs"] + definition["outputs"]:
				self.assertNotIn("vpm sol sound", device["label"].casefold(), (definition["machine"]["id"], device["id"]))
				self.assertFalse(re.match(r"^(?:set|update) ", device["label"].casefold()), (definition["machine"]["id"], device["id"]))

	def test_multi_address_switch_routine_uses_address_labels(self) -> None:
		import attach_vpx_script_io as tool

		evidence = {
			"outputs": [],
			"switches": [
				{"address": 10, "group": "pinmame.input.switch", "symbol": "VTSwitch"},
				{"address": 20, "group": "pinmame.input.switch", "symbol": "VTSwitch"},
				{"address": 30, "group": "pinmame.input.switch", "symbol": "PhysicalSwitch"},
			],
		}
		self.assertEqual({("pinmame.input.switch", "vtswitch")}, tool.multi_address_switch_helpers(evidence))
		self.assertEqual("Switch 10", tool.address_label("pinmame.input.switch", 10))
		buck = load_json(ROOT / "machines/partial/gottlieb/buck-rogers-1980.json")
		labels = {device["binding"]["device"]: device["label"] for device in buck["inputs"]}
		for address in (10, 20, 30, 40, 50, 60):
			self.assertEqual(f"Switch {address}", labels[address])

	def test_sanitize_removal_is_provenance_scoped(self) -> None:
		import attach_vpx_script_io as tool

		corpus_source = {"id": "vpx-script.corpus", "kind": "vpx_script"}
		other_source = {"id": "pinmame.driver.game", "kind": "source_code"}
		definition = {
			"inputs": [
				{"id": "pass-only", "provenance": {"source_refs": ["vpx-script.corpus"]}},
				{"id": "mixed", "provenance": {"source_refs": ["vpx-script.corpus", "pinmame.driver.game"]}},
			],
			"outputs": [{"id": "other", "provenance": {"source_refs": ["pinmame.driver.game"]}}],
			"sources": [corpus_source, other_source],
		}
		tool.remove_script_attachments(definition, [corpus_source])
		self.assertEqual(["mixed"], [device["id"] for device in definition["inputs"]])
		self.assertEqual(["other"], [device["id"] for device in definition["outputs"]])
		self.assertEqual([corpus_source, other_source], definition["sources"])
		definition["inputs"] = []
		tool.remove_script_attachments(definition, [corpus_source])
		self.assertEqual([other_source], definition["sources"])

	def test_prototype_title_token_is_required(self) -> None:
		import attach_vpx_script_io as tool

		self.assertTrue(tool.title_matches("Flicker Prototype", 1974, "Flicker Prototype (Nutting 1974).vbs"))
		self.assertFalse(tool.title_matches("Flicker Prototype", 1974, "Flicker (Nutting 1974).vbs"))

	def test_knowledge_headline_rewrites_in_both_directions(self) -> None:
		import attach_vpx_script_io as tool

		with tempfile.TemporaryDirectory() as directory:
			path = Path(directory) / "note.md"
			path.write_text(f"# Example\n\n{tool.IDENTITY_ONLY_HEADLINE}\n\n## What a curator must establish next\n", encoding="utf-8")
			tool.update_knowledge_note(path, 1, 2, True)
			self.assertIn(tool.ATTACHMENT_HEADLINE, path.read_text(encoding="utf-8"))
			tool.update_knowledge_note(path, 0, 0, False)
			text = path.read_text(encoding="utf-8")
			self.assertIn(tool.IDENTITY_ONLY_HEADLINE, text)
			self.assertNotIn("## VPX script candidates", text)

	def test_retheme_scripts_do_not_supply_machine_labels(self) -> None:
		# Gremlins re-themes Victory's ROM but not Victory's playfield; the title
		# match must cite only scripts whose path names the machine.
		definition = load_json(ROOT / "machines/partial/gottlieb/victory-1987.json")
		locations = [source["locator"] for source in definition["sources"] if source.get("kind") == "vpx_script" and len(source.get("sha256", "")) == 64]
		self.assertTrue(locations)
		self.assertTrue(all("victory" in locator.casefold() for locator in locations))
		self.assertFalse(any("gremlins" in locator.casefold() for locator in locations))

	def test_attachment_never_touches_machines_that_already_had_devices(self) -> None:
		# The PinMAME define-attachment machines (e.g. Popeye Saves the Earth) kept their
		# original device set; no corpus script sources were blended into them.
		definition = load_json(ROOT / "machines/partial/bally/popeye-saves-the-earth-1994.json")
		self.assertEqual([], corpus_source_records(definition))


if __name__ == "__main__":
	unittest.main()
