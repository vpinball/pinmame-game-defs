from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from pinmame_game_defs.workspace import resolve_working_root

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
TOOLS = ROOT / "tools"
WORKING_ROOT = resolve_working_root(ROOT)
PINMAME_CHECKOUT = WORKING_ROOT / "source-checkouts" / "pinmame"
OPDB_SNAPSHOT = WORKING_ROOT / "review-artifacts" / "opdb-import" / "latest-opdb.json"


def run_tool_process(script: str, *args: str, environment_overrides: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
	import sys

	import os

	environment = dict(os.environ)
	environment["PYTHONPATH"] = os.pathsep.join([str(SRC), environment.get("PYTHONPATH", "")])
	if environment_overrides:
		environment.update(environment_overrides)
	return subprocess.run(
		[sys.executable, "-B", str(TOOLS / script), *args],
		cwd=ROOT,
		capture_output=True,
		text=True,
		env=environment,
	)


def run_tool(script: str, *args: str) -> str:
	completed = run_tool_process(script, *args)
	if completed.returncode != 0:
		raise AssertionError(f"{script} {args} failed:\n{completed.stdout}\n{completed.stderr}")
	return completed.stdout.strip()


class DeterministicCuratorCheckTests(unittest.TestCase):
	def test_promotion_template_preserves_order_and_requires_a_controller_for_omission(self) -> None:
		import sys

		sys.path.insert(0, str(TOOLS))
		import promote_catalog_stubs as tool

		expected = tool.expected_missing(True)
		without_platform = [requirement for requirement in expected if requirement != "controller_platform"]
		self.assertTrue(tool.coverage_missing_matches(expected, resolved=True, has_controller=False))
		self.assertTrue(tool.coverage_missing_matches(without_platform, resolved=True, has_controller=True))
		self.assertFalse(tool.coverage_missing_matches(without_platform, resolved=True, has_controller=False))
		self.assertFalse(tool.coverage_missing_matches(list(reversed(expected)), resolved=True, has_controller=False))

	def test_override_aware_identity_note_does_not_claim_plain_agreement(self) -> None:
		import sys

		sys.path.insert(0, str(TOOLS))
		import promote_catalog_stubs as tool

		record = {"commonName": None, "ipdbId": 1, "manufactureDate": "1980-01-01", "manufacturer": {"name": "Other"}, "name": "Game"}
		note = tool.note_identity_line(True, None, "GGAME-MGAME", record, "Reviewed manufacturer exception.")
		self.assertIn("machine-specific exception", note)
		self.assertIn("Reviewed manufacturer exception.", note)
		self.assertNotIn("agreement of the PinMAME catalog", note)
		self.assertTrue(tool.has_exactly_one_identity_basis(note))
		self.assertFalse(tool.has_exactly_one_identity_basis(note + "\n  agreement of the PinMAME catalog and this reviewed mapping."))
		self.assertTrue(tool.has_exactly_one_identity_basis("catalog do not agree on identity, so identity is unresolved"))
		self.assertTrue(tool.has_exactly_one_identity_basis("identity is unresolved: OPDB record shared with another machine"))
		shared_note = tool.note_shared_identity_line("GGAME-MGAME", record, "maker.game.1980")
		self.assertIn("OPDB record shared with maker.game.1980", shared_note)
		self.assertTrue(tool.has_exactly_one_identity_basis(shared_note))

	def test_promotion_structural_check_passes_without_external_evidence(self) -> None:
		with tempfile.TemporaryDirectory() as temporary_directory:
			completed = run_tool_process(
				"promote_catalog_stubs.py",
				"--check-structure",
				environment_overrides={"PINMAME_WORKING_ROOT": temporary_directory},
			)
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
		output = completed.stdout.strip()
		self.assertIn("structural check OK:", output)
		# Kingpin and Elvira and the Party Monsters left the bulk-promoted set when they were curated on 2026-09-25, and Firepower took four records out of it
		# (its own partial and the three Oliver residuals). The Shadow left it on 2026-09-26,
		# and Champion Pub, World Poker Tour and WHO dunnit replaced their promotion markers on 2026-09-30.
		# Family Guy replaced its promotion marker on 2026-10-02.
		# Pin-Bot and Demolition Man replaced their promotion markers on 2026-10-09, and Black Hole folded its
		# blkholea residual into its curated record the same day, taking both of its records out of the set, and Black Knight left it too;
		# Jack*Bot replaced its promotion marker on the same day, and Safe Cracker left the set too.
		# Swords of Fury now has a reviewed machine seed instead of the bulk-promotion marker.
		# Seawitch now has its own reviewed source basis instead of a promotion marker, and so do Corvette, Paragon and Sorcerer.
		# Viking now has its own reviewed seed and evidence instead of a promotion marker.
		# SlugFest now has a game-specific factory/source/runtime basis instead of the bulk-promotion marker.
		# Dirty Harry now has a reviewed game-specific evidence seed.
		# Joker Poker now has a game-specific retained-table and source basis.
		# Baywatch now has a reviewed machine seed instead of the bulk-promotion marker.
		# Mystery Castle's curation replaces its bulk-promotion identity marker.
		# Batman Forever now has a reviewed machine seed instead of the bulk-promotion marker.
		# Stars now has its own reviewed factory/source/runtime basis.
		# Medusa now has its own factory/source/runtime basis instead of the bulk-promotion marker.
		# TX-Sector now has a game-specific manual, table and runtime evidence seed.
		# Dr. Dude now has reviewed production/WPC seeds instead of the bulk-promotion marker.
		# Gold now has its own complete source basis instead of the bulk marker.
		# Firepower II now has a game-specific manual/source/runtime seed.
		# Gladiators now has a game-specific runtime/script seed.
		# South Park now has a game-specific manual/source/runtime seed.
		# RoboCop now has a game-specific manual/source/runtime seed.
		# Space Shuttle now has a game-specific manual/source/runtime seed.
		# NBA now has a game-specific manual/source/runtime seed.
		# Harley-Davidson (Stern) now has a game-specific manual/source/runtime seed.
		# Harley-Davidson (Sega) now has a game-specific source/runtime seed.
		# The Flintstones now has a game-specific manual/ROM/source seed.
		# Elvis now has a game-specific manual/ROM/source seed.
		# Terminator 3 now has a game-specific manual/source/runtime seed.
		# The Adventures of Rocky and Bullwinkle now has a game-specific manual/source/runtime seed.
		# Cyclone now has a game-specific manual/ROM/source/runtime seed.
		# Barracora now has a game-specific manual/source/runtime seed.
		# Mousin' Around now has a game-specific manual/source/runtime seed.
		# Nine Ball now has a game-specific manual/source/runtime seed.
		# Frontier now has a game-specific manual/source/runtime seed.
		# Blackout now has a game-specific manual/source/runtime seed.
		# Alien Poker now has a game-specific factory/source/runtime seed.
		# Catacomb's curated partial is no longer counted by the stub promotion pass.
		# WWF Royal Rumble now has a production manual/table/source/runtime seed.
		# Xenon now has a game-specific factory/source/runtime seed.
		# Phantom of the Opera now has a game-specific manual/table/source/runtime seed.
		# Grand Lizard now has a reviewed game-specific manual/table/source/runtime seed.
		# Embryon now has a reviewed game-specific factory/table/runtime source basis.
		# Mary Shelley's Frankenstein now has a game-specific manual/table/source/runtime seed.
		# Robo-War now has a reviewed game-specific manual/table/source/runtime seed.
		# Data East Star Trek replaces its bulk-promotion identity marker.
		# Gorgar now has a reviewed factory, VPX and L-1 runtime definition.
		# Mata Hari now has a game-specific manual/table/source/runtime seed.
		# Flight 2000 now has a game-specific definition.
		# Class of 1812 now has a game-specific runtime/script/table seed.
		# Meteor now has a game-specific manual/table/source/runtime seed, and its meteora residual record is folded into it.
		# Rollergames now has a game-specific manual/table/source/runtime seed.
		# Shrek now has a game-specific manual/table/source/runtime seed.
		# Apollo 13 now has a game-specific manual/table/source/runtime seed.
		# Playboy now has a game-specific manual/source/runtime seed.
		# Elektra now has a game-specific manual/table/source/runtime seed.
		# Pharaoh now has a game-specific manual/table/source/runtime seed.
		# NASCAR now has a game-specific manual/table/source/runtime seed.
		# The Party Zone now has a game-specific manual/table/source/runtime seed.
		# Galaxy now has a game-specific manual/runtime/table seed.
		# Genesis now has a game-specific table/source/runtime seed.
		# Stern Indiana Jones now has a game-specific manual/table/source/runtime seed.
		# Star Wars Trilogy now has a game-specific manual/table/source/runtime seed.
		# Atlantis now has a game-specific manual/runtime/drawing seed.
		# Fire! now has a game-specific manual/runtime/table seed.
		# Sharkey's Shootout now has a game-specific manual/table/source/runtime seed.
		# Spirit now has a game-specific table/source/runtime seed.
		# Laser Cue now has a game-specific manual/table/source/runtime seed.
		# Devil's Dare now has a game-specific manual/table/source/runtime seed.
		# Comet now has a game-specific manual/table/source/runtime seed.
		# Eight Ball now has a game-specific manual/ROM/table seed.
		# Strikes and Spares now has a game-specific manual/table/photo/runtime seed.
		# Evel Knievel now has a game-specific manual/table/photo/runtime seed.
		# Sinbad now has a game-specific chart/ROM/table/photo seed.
		# Frank Thomas' Big Hurt now has a game-specific runtime/table/scan seed.
		# Monopoly now has a game-specific manual/table/source/runtime seed.
		# Dungeons & Dragons now has a game-specific manual/table/photo/runtime seed.
		# Surf 'n Safari now has a game-specific runtime/photo/table seed.
		# Jungle Lord now has a game-specific manual/table/photo/runtime seed.
		# Star Wars Episode I now has a game-specific manual/photo/runtime seed.
		# Silverball Mania now has a game-specific manual/table/photo/runtime seed.
		# Future Spa now has a game-specific manual/table/photo/runtime seed.
		# Flash now has a game-specific manual/table/photo/runtime seed.
		# Bobby Orr's Power Play now has a game-specific manual/table/photo/runtime seed.
		# Dolly Parton now has a game-specific manual/table/photo/runtime seed.
		# Genie now has a game-specific chart/sheet/table/photo/runtime seed.
		# Wipe Out now has a game-specific table/photo/runtime seed.
		# Star Trek (Bally) now has a game-specific manual/table/photo/runtime seed.
		# Lost World now has a game-specific manual/table/photo/runtime seed.
		# Vector now has a game-specific manual/table/photo/runtime seed.
		# Airborne now has a game-specific manual/table/photo/runtime seed.
		# Space Invaders now has a game-specific manual/table/photo/runtime seed.
		# The Amazing Spider-Man now has a game-specific manual/table/photo/runtime seed.
		# Super Mario Bros. now has a game-specific table/photo/runtime seed.
		# Six Million Dollar Man now has a game-specific manual/table/photo/runtime seed.
		# The Simpsons (Data East 1990) now has a game-specific manual/table/photo/runtime seed.
		# The X Files now has a game-specific manual/table/photo/runtime seed.
		# Pinball Magic now has a game-specific manual/table/photo/runtime seed.
		# Banzai Run now has a game-specific manual/table/photo/runtime seed.
		# Hollywood Heat now has a game-specific manual/table/photo/runtime seed.
		# Mr. & Mrs. Pac-Man now has a game-specific manual/table/photo/runtime seed.
		# Spy Hunter now has a game-specific manual/table/photo/runtime seed.
		# Big Guns now has a game-specific manual/table/photo/runtime seed.
		# Independence Day now has a game-specific manual/table/photo/runtime seed.
		# Hurricane now has a game-specific manual/table/photo/runtime seed.
		# Bugs Bunny's Birthday Ball now has a game-specific manual/table/photo/runtime seed.
		# The Bally Game Show now has a game-specific manual/table/photo/runtime seed.
		# Raven now has a game-specific manual/table/photo/runtime seed.
		# Bone Busters Inc. now has a game-specific manual/table/photo/runtime seed.
		# Back to the Future (Data East 1990) now has a game-specific manual/table/photo/runtime seed.
		# High Roller Casino now has a game-specific manual/table/photo/runtime seed.
		# Teenage Mutant Ninja Turtles now has a game-specific manual/table/photo/runtime seed.
		# Riverboat Gambler now has a game-specific manual/table/photo/runtime seed.
		# Pool Sharks now has a game-specific manual/table/photo/runtime seed.
		# Gold Wings now has a game-specific manual/table/photo/runtime seed.
		# Baby Pac-Man now has a game-specific manual/table/photo/runtime seed.
		# Twister now has a game-specific manual/table/photo/runtime seed.
		# Gilligan's Island now has a game-specific manual/table/photo/runtime seed.
		# Strange Science now has a game-specific manual/table/photo/runtime seed.
		# The Lost World: Jurassic Park now has a game-specific manual/table/photo/runtime seed.
		# Tee'd Off now has a game-specific manual/table/photo/runtime seed.
		# Freddy now has a game-specific table/photo/runtime seed.
		self.assertEqual(517, int(output.split("structural check OK: ")[1].split(" ")[0]))

	def test_promotion_identity_check_passes_with_the_retained_snapshot(self) -> None:
		if not OPDB_SNAPSHOT.is_file():
			self.skipTest("retained OPDB snapshot is not available")
		output = run_tool("promote_catalog_stubs.py", "--check")
		self.assertIn("check OK:", output)
		# Catacomb is no longer in the promotion identity-only stub subset.
		# WWF and Xenon are also independently curated.
		# Phantom of the Opera likewise replaces its promotion marker.
		# Grand Lizard is no longer in the promotion identity-only stub subset.
		# Embryon likewise replaces its promotion identity-only marker.
		# Mary Shelley's Frankenstein likewise replaces its promotion marker.
		# Robo-War likewise replaces its promotion identity-only marker.
		# Data East Star Trek likewise replaces its promotion identity-only marker.
		# Gorgar likewise replaces its promotion identity-only marker.
		# Mata Hari likewise replaces its promotion identity-only marker.
		# Flight 2000 likewise replaces its promotion identity marker.
		# Class of 1812 likewise replaces its promotion identity-only marker.
		# Meteor likewise replaces its marker, and its folded meteora residual record no longer exists.
		# Rollergames likewise replaces its promotion identity-only marker.
		# Shrek likewise replaces its promotion identity-only marker.
		# Apollo 13 likewise replaces its promotion identity-only marker.
		# Playboy likewise replaces its promotion identity-only marker.
		# Elektra likewise replaces its promotion identity-only marker.
		# Pharaoh likewise replaces its promotion identity-only marker.
		# NASCAR likewise replaces its promotion identity-only marker.
		# The Party Zone likewise replaces its promotion identity-only marker.
		# Galaxy likewise replaces its promotion identity-only marker.
		# Genesis likewise replaces its promotion identity-only marker.
		# Stern Indiana Jones likewise replaces its promotion identity-only marker.
		# Star Wars Trilogy likewise replaces its promotion identity-only marker.
		# Atlantis likewise replaces its promotion identity-only marker.
		# Fire! likewise replaces its promotion identity-only marker.
		# Sharkey's Shootout likewise replaces its promotion identity-only marker.
		# Spirit likewise replaces its promotion identity-only marker.
		# Laser Cue likewise replaces its promotion identity-only marker.
		# Devil's Dare likewise replaces its promotion identity-only marker.
		# Comet likewise replaces its promotion identity-only marker.
		# Eight Ball likewise replaces its promotion identity-only marker.
		# Strikes and Spares likewise replaces its promotion identity-only marker.
		# Evel Knievel likewise replaces its promotion identity-only marker.
		# Sinbad likewise replaces its promotion identity-only marker.
		# Frank Thomas' Big Hurt likewise replaces its promotion identity-only marker.
		# Monopoly likewise replaces its promotion identity-only marker.
		# Surf 'n Safari likewise replaces its promotion identity-only marker.
		# Jungle Lord likewise replaces its promotion identity-only marker.
		# Star Wars Episode I likewise replaces its promotion identity-only marker.
		# Silverball Mania likewise replaces its promotion identity-only marker.
		# Future Spa likewise replaces its promotion identity-only marker.
		# Flash likewise replaces its promotion identity-only marker.
		# Bobby Orr's Power Play likewise replaces its promotion identity-only marker.
		# Dolly Parton likewise replaces its promotion identity-only marker.
		# Genie likewise replaces its promotion identity-only marker.
		# Wipe Out likewise replaces its promotion identity-only marker.
		# Star Trek (Bally) likewise replaces its promotion identity-only marker.
		# Lost World likewise replaces its promotion identity-only marker.
		# Vector now has a game-specific manual/table/photo/runtime seed.
		# Airborne likewise replaces its promotion identity-only marker.
		# Space Invaders likewise replaces its promotion identity-only marker.
		# The Amazing Spider-Man likewise replaces its promotion identity-only marker.
		# Super Mario Bros. likewise replaces its promotion identity-only marker.
		# Six Million Dollar Man likewise replaces its promotion identity-only marker.
		# The Simpsons (Data East 1990) likewise replaces its promotion identity-only marker.
		# The X Files likewise replaces its promotion identity-only marker.
		# Pinball Magic likewise replaces its promotion identity-only marker.
		# Banzai Run likewise replaces its promotion identity-only marker.
		# Hollywood Heat likewise replaces its promotion identity-only marker.
		# Mr. & Mrs. Pac-Man now has a game-specific manual/table/photo/runtime seed.
		# Spy Hunter now has a game-specific manual/table/photo/runtime seed.
		# Big Guns likewise replaces its promotion identity-only marker.
		# Independence Day likewise replaces its promotion identity-only marker.
		# Hurricane now has a game-specific manual/table/photo/runtime seed.
		# Bugs Bunny's Birthday Ball likewise replaces its promotion identity-only marker.
		# The Bally Game Show likewise replaces its promotion identity-only marker.
		# Raven likewise replaces its promotion identity-only marker.
		# Bone Busters Inc. likewise replaces its promotion identity-only marker.
		# Back to the Future (Data East 1990) likewise replaces its promotion identity-only marker.
		# High Roller Casino likewise replaces its promotion identity-only marker.
		# Teenage Mutant Ninja Turtles now has a game-specific manual/table/photo/runtime seed.
		# Riverboat Gambler likewise replaces its promotion identity-only marker.
		# Pool Sharks likewise replaces its promotion identity-only marker.
		# Gold Wings now has a game-specific manual/table/photo/runtime seed.
		# Baby Pac-Man now has a game-specific manual/table/photo/runtime seed.
		# Twister likewise replaces its promotion identity-only marker.
		# Gilligan's Island now has a game-specific manual/table/photo/runtime seed.
		# Strange Science now has a game-specific manual/table/photo/runtime seed.
		# The Lost World: Jurassic Park likewise replaces its promotion identity-only marker.
		# Tee'd Off now has a game-specific manual/table/photo/runtime seed.
		# Freddy likewise replaces its promotion identity-only marker.
		self.assertEqual(517, int(output.split("check OK: ")[1].split(" ")[0]))

	def test_promotion_check_fails_closed_without_the_retained_snapshot(self) -> None:
		with tempfile.TemporaryDirectory() as temporary_directory:
			completed = run_tool_process("promote_catalog_stubs.py", "--check", environment_overrides={"PINMAME_WORKING_ROOT": temporary_directory})
		self.assertNotEqual(0, completed.returncode)
		self.assertIn("Retained OPDB snapshot is missing", completed.stdout + completed.stderr)

	def test_pinmame_attachment_check_passes_on_the_committed_tree(self) -> None:
		if not (PINMAME_CHECKOUT / "src" / "wpc").is_dir():
			self.skipTest("pinned PinMAME checkout is not available")
		output = run_tool("attach_pinmame_io.py", "--check")
		self.assertIn("check OK:", output)
		# Each game-specific curation replaces a bulk attachment; Fire! took the count below 90, Vector below 80 and Big Guns below 70.
		self.assertGreaterEqual(int(output.split("check OK: ")[1].split(" ")[0]), 60)

	def test_pinmame_attachment_dry_runs_execute(self) -> None:
		# Round-5 blocker: the tool's write path crashed on an unpack error that
		# --check never exercised. Both dry-run modes must execute cleanly.
		if not (PINMAME_CHECKOUT / "src" / "wpc").is_dir():
			self.skipTest("pinned PinMAME checkout is not available")
		attach = run_tool("attach_pinmame_io.py", "--dry-run")
		self.assertIn("attached:", attach)
		sanitized = run_tool("attach_pinmame_io.py", "--sanitize-defines", "--dry-run")
		self.assertIn("sanitized:", sanitized)

	def test_vpx_attachment_dry_run_executes(self) -> None:
		output = run_tool("attach_vpx_script_io.py", "--dry-run")
		self.assertIn("attached:", output)

	def test_vpx_attachment_sanitize_dry_run_reproduces_the_committed_counts(self) -> None:
		# The --sanitize mode produces the committed data; its dry run must
		# report exactly the totals recorded in the attachment tests.
		from test_vpx_script_io_attachment import EXPECTED_ATTACHED_DEVICES, EXPECTED_ATTACHED_MACHINES, EXPECTED_ATTACHED_SCRIPTS

		output = run_tool("attach_vpx_script_io.py", "--sanitize", "--dry-run")
		self.assertIn(f"{EXPECTED_ATTACHED_MACHINES} machines with devices", output)
		self.assertIn(f"{EXPECTED_ATTACHED_DEVICES} devices from {EXPECTED_ATTACHED_SCRIPTS} scripts", output)


if __name__ == "__main__":
	unittest.main()
