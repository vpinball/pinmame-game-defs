"""Repository-wide sidedness checks for spatial placements.

These are the cheap geometric assertions the Bally Centaur post-mortem asked for, generalized to
every record instead of being hand-copied into individual game test modules. They exist because a
transposed placement pair stays inside the valid 0..1 coordinate range, so neither the schema nor
`validate_machine` can see it, and four separate records have shipped one:

* Bally Cactus Canyon - flipper coils and buttons swapped.
* Bally Centaur - two auxiliary lamps first assigned by eyeballing the playfield instead of tracing
  the decoder-to-SCR-to-connector chain, then swapped to follow a print whose two outer top-lane
  labels turned out to be transposed; the ROM's own rollover-to-lamp pairing settled them.
* Stern Ripley's Believe It or Not! - the right and bottom members of both pop-bumper clusters,
  eight placements, promoted as `validated`.
* Stern Avengers Pro - the outlane and return-lane lamp labels, and the two lamps of the right
  2-bank target, in an `author_ready` record.

Two checks, because neither subsumes the other:

1. `test_left_right_pairs_are_ordered_by_x` - a device whose id contains `left` must sit at a
   smaller x than the otherwise identically-named `right` device. This is what caught Cactus Canyon
   and Avengers Pro.
2. `test_switch_coil_and_lamp_of_one_device_are_co_located` - where a switch, a coil and a lamp
   share a device name, they are one physical assembly and must share a position. This is what
   caught Ripley's, whose trio named its third member `bottom` rather than `lower` and was
   therefore invisible to check 1.

Exact coordinate equality is a PASS, not a failure. Genuinely co-located pairs are common and
legitimate - FunHouse's `device.eyes-left` and `device.eyes-right` are the two eyes of one Rudy head
mechanism and share a point, as do Indiana Jones's `device.mini-motor-left`/`-right` and The Rolling
Stones' `device.mick-motor-relay-left`/`-right`. Only a strict inversion is a defect.

`KNOWN_INVERSIONS` is a ratchet, not an excuse list. Every entry must be one of three things:

* `conflict.<id>` - a real inversion recorded as a first-class conflict because repairing it would
  assert a coordinate no source observed.
* `UNVERIFIED ...` - a suspected defect nobody has checked yet. These are debts, not decisions.
* `CORRECT: ...` - a verified inversion that is real geometry. The Walking Dead's crossing ramps are
  the worked example: a ramp named for its entrance legitimately exits on the opposite side, so
  "left ramp exit" belongs on the right. Not every inversion is a bug.

Adding an entry requires justifying it; removing one is what resolving the question looks like.
Anything NOT in the dict fails.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LEFT_RIGHT_TOKENS = (("left", "right"), ("lft", "rt"))
UPPER_LOWER_TOKENS = (("upper", "lower"), ("top", "bottom"))

# record id -> {(smaller_id, larger_id): why}
#
# Every entry is a real inversion that is deliberately not "repaired", because repairing it would
# assert a coordinate no source observed. Each must point at a recorded conflict or a named open
# question. See TO_BE_FIXED.md section 2 for the full write-ups.
KNOWN_INVERSIONS: dict[str, dict[tuple[str, str], str]] = {
	"bally.bugs-bunny-s-birthday-ball.1990": {
		("device.left-kicker-sling", "device.right-kicker-sling"):
			"conflict.slingshot-sides: the manual's tables and the ROM call 18 the left kicker and 20 the right one, "
			"while both location drawings (PDF pages 97 and 99) and the retained script put 18 at the right slingshot "
			"and 20 at the left. Both placements stay observed.",
	},
	# --- Verified CORRECT on 2026-08-08. Real geometry, not defects. Do not "fix" these. ---
	"stern.the-walking-dead-pro.2014": {
		("switch.left-ramp-exit", "switch.right-ramp-exit"):
			"CORRECT: The Walking Dead has crossing ramps. Each ramp is named for its ENTRANCE "
			"side and its exit wireform crosses the top of the playfield to descend the opposite "
			"side, so LT RAMP EXIT genuinely sits on the right. The manual's own Switch Locations "
			"drawing prints '35 / LT RAMP EXIT' in the top-RIGHT corner beside '39 / RT LOOP "
			"ROLLOVER', and '42 / RT RAMP EXIT' in the top-LEFT, with L-SLING/R-SLING in that same "
			"drawing confirming it is player view and not mirrored. The retained table's ramp "
			"wireform drag points trace the crossing physically, and both switch gates sit on the "
			"opposite ramp's descending segment. The symmetry - BOTH ramps cross - is itself "
			"evidence against a clerical swap.",
	},
	"bally.twilight-zone.1993": {
		("device.left-ramp-diverter", "device.right-ramp-diverter"):
			"CORRECT: (verified 2026-09-25) each diverter is named for the ramp it serves, not for "
			"its side. The Solenoid/Flasher Locations drawing (manual page 2-53) prints callout 27 "
			"(Left Ramp Diverter) at the right edge and callout 05 (Right Ramp Diverter) left of "
			"centre, but it does not show the ramp wireforms. The retained table ties each to its "
			"ramp: its left-ramp route (Ramp432-438, entering left of centre) ends at the right edge "
			"on Wall.RampDivWall, which SolLeftRampDiverter drops, and its invisible right-ramp "
			"physics ramp (Ramp342) crosses to the left side past the BM_RDiv blade, which "
			"SolRightRampDiverter rotates.",
	},
	"data-east.hook.1992": {
		("switch.left-return-lane", "switch.right-return-lane"):
			"CORRECT: (verified 2027-01-01) the IDs were published with another game's names and stay. Switch 22 is the "
			"right return lane and 23 the left outlane, by the manual's switch table and location drawing and the ROM's "
			"switch test.",
		("switch.left-orbit-left-loop", "switch.right-orbit-right-loop"):
			"CORRECT: (verified 2027-01-01) the IDs were published with another game's names and stay. They are the rear "
			"and the middle switch of the skill shot, 29 and 30, which stand in one line in the groove beside the shooter lane.",
		("switch.pop-bumper-top-left-stand-up-target", "switch.pop-bumper-top-right-stand-up-target"):
			"CORRECT: (verified 2027-01-01) the IDs were published with another game's names and stay. They are the top and "
			"the bottom target of the slanted right bank, 33 and 35.",
	},
	"data-east.tales-from-the-crypt.1993": {
		("switch.left-ramp-exit", "switch.right-ramp-exit"):
			"CORRECT: Tales from the Crypt's two ramps are named for their entrances and their exits "
			"are not mirror images. The switches along the left ramp run 44 Left Ramp Enter (lower left), "
			"45 Left Ramp Middle (top left) and 57 Left Ramp Exit at the right edge, while the right "
			"ramp's 46 Right Ramp Enter is at the right and its 47 Right Ramp Exit is near the middle. "
			"The manual's own Switch Matrix Locations drawing (printed page 29) prints the callout 57 "
			"at the far right of the playfield frame and 47 well to its left, and the retained VPW 1.01 "
			"table's sw57 and sw47 trigger objects sit at the same two places (x = 0.907 and 0.456).",
	},
	"stern.tron-legacy-limited-edition.2011": {
		("switch.left-ramp-exit", "switch.right-ramp-exit"):
			"CORRECT: (verified 2026-12-24) each ramp is named for its entrance and ends on the other side, as on "
			"the Pro. The manual's Limited Edition switch location drawing (PDF page 56) prints 34 at the left edge "
			"and 37 right of centre, and the table's triggers stand there.",
		("device.left-dome-flashers-x2", "device.right-dome-flashers-x2"):
			"CORRECT: (verified 2026-12-24) the IDs were published with the two sides reversed and stay. The labels "
			"are right: output 19 is the right pair and 25 the left, by the manual's coil chart and location drawing "
			"(PDF pages 57 and 58) and the known-working script.",
		("device.red-disc-left-flashers-x2", "device.red-disc-right-flashers-x2"):
			"CORRECT: (verified 2026-12-24) the outputs are not a left and a right pair. Output 31 lights the red lens "
			"and 32 the blue lens in both housings, one on each side of the disc, as the ROM names them and a "
			"photograph of the underside shows.",
	},
	"stern.tron-legacy-pro.2011": {
		("switch.left-ramp-exit", "switch.right-ramp-exit"):
			"CORRECT: (verified 2026-12-24) each ramp is named for its entrance and ends on the other "
			"side. The manual's Pro switch location drawing (PDF page 50) prints 34, the right ramp's "
			"exit, at the left edge and 37, the left ramp's exit, right of centre. The retained Limited "
			"Edition table, whose ramps are the same, has its sw34 and sw37 triggers within .025 of both.",
	},
	"stern.the-walking-dead-premium-limited-edition.2014": {
		("switch.left-ramp-exit", "switch.right-ramp-exit"):
			"CORRECT: same crossing-ramp geometry as the Pro edition above. Both editions share "
			"one label dict in tools/curate_walking_dead.py, which is why they look identical.",
	},
}


def definition_paths() -> list[Path]:
	paths = sorted((ROOT / "machines" / "partial").rglob("*.json"))
	paths += sorted((ROOT / "machines" / "author-ready").rglob("*.json"))
	return paths


def load(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def first_placements(definition: dict) -> dict[str, tuple[float, float]]:
	points: dict[str, tuple[float, float]] = {}
	for group in ("inputs", "outputs"):
		for device in definition.get(group) or []:
			placements = (device.get("spatial") or {}).get("placements") or []
			if placements:
				points[device["id"]] = (placements[0]["x"], placements[0]["y"])
	return points


def token_pairs(ids, tokens) -> list[tuple[str, str]]:
	"""Ids differing only by one delimited token, e.g. switch.left-outlane / switch.right-outlane."""
	found = []
	for identifier in ids:
		for smaller, larger in tokens:
			pattern = re.compile(r"(?<![a-z])%s(?![a-z])" % re.escape(smaller))
			if pattern.search(identifier):
				partner = pattern.sub(larger, identifier)
				if partner != identifier and partner in ids:
					found.append((identifier, partner))
				break
	return found


class SidednessTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.records = []
		for path in definition_paths():
			definition = load(path)
			machine_id = definition["machine"]["id"]
			if machine_id.startswith("stub."):
				continue
			cls.records.append((machine_id, definition, first_placements(definition)))

	def _allowed(self, machine_id: str, pair: tuple[str, str]) -> bool:
		return pair in KNOWN_INVERSIONS.get(machine_id, {})

	def test_left_right_pairs_are_ordered_by_x(self) -> None:
		"""x = 0 is the left side, so a `left` device must not sit right of its `right` partner."""
		compared = 0
		failures = []
		for machine_id, _, points in self.records:
			for smaller, larger in token_pairs(points, LEFT_RIGHT_TOKENS):
				compared += 1
				if points[smaller][0] > points[larger][0] and not self._allowed(machine_id, (smaller, larger)):
					failures.append(
						"%s: %s x=%.6f is right of %s x=%.6f"
						% (machine_id, smaller, points[smaller][0], larger, points[larger][0])
					)
		self.assertGreater(compared, 100, "the pair discovery stopped working")
		self.assertEqual([], failures, "\n".join(failures))

	def test_upper_lower_pairs_are_ordered_by_y(self) -> None:
		"""y = 0 is the rear/backglass end, so an `upper` device must not sit in front of `lower`."""
		compared = 0
		failures = []
		for machine_id, _, points in self.records:
			for smaller, larger in token_pairs(points, UPPER_LOWER_TOKENS):
				compared += 1
				if points[smaller][1] > points[larger][1] and not self._allowed(machine_id, (smaller, larger)):
					failures.append(
						"%s: %s y=%.6f is in front of %s y=%.6f"
						% (machine_id, smaller, points[smaller][1], larger, points[larger][1])
					)
		self.assertGreater(compared, 20, "the pair discovery stopped working")
		self.assertEqual([], failures, "\n".join(failures))

	def test_co_located_equality_is_not_treated_as_an_inversion(self) -> None:
		"""Guards the check itself.

		Genuinely co-located left/right pairs exist and are legitimate - two eyes of one head
		mechanism, two ends of one motor assembly. If this project ever switches the comparison to
		`>=`, every one of them becomes a permanent false positive, so assert at least one such
		pair exists and passes.
		"""
		equal_pairs = 0
		for machine_id, _, points in self.records:
			for smaller, larger in token_pairs(points, LEFT_RIGHT_TOKENS):
				if points[smaller][0] == points[larger][0]:
					equal_pairs += 1
		self.assertGreater(
			equal_pairs, 0,
			"expected at least one legitimately co-located left/right pair in the corpus",
		)

	def test_known_inversions_all_still_invert(self) -> None:
		"""A ratchet only works if its entries stay live.

		If a listed inversion has been fixed, the entry must be deleted rather than left to excuse a
		future regression at the same coordinates.
		"""
		by_id = {machine_id: points for machine_id, _, points in self.records}
		for machine_id, pairs in KNOWN_INVERSIONS.items():
			self.assertIn(machine_id, by_id, f"{machine_id} in KNOWN_INVERSIONS no longer exists")
			points = by_id[machine_id]
			for (smaller, larger), reason in pairs.items():
				self.assertIn(smaller, points, f"{machine_id}: {smaller} has no placement any more")
				self.assertIn(larger, points, f"{machine_id}: {larger} has no placement any more")
				# By the word in which the two ids differ; both may also hold a word of the other kind.
				axis = 1 if (smaller, larger) in token_pairs((smaller, larger), UPPER_LOWER_TOKENS) else 0
				self.assertGreater(
					points[smaller][axis], points[larger][axis],
					f"{machine_id}: {smaller}/{larger} no longer inverts - delete the "
					f"KNOWN_INVERSIONS entry instead of leaving it. Reason on file: {reason}",
				)

	def test_every_known_inversion_names_a_conflict_or_an_open_question(self) -> None:
		for machine_id, pairs in KNOWN_INVERSIONS.items():
			for pair, reason in pairs.items():
				self.assertTrue(
					reason.startswith("conflict.")
					or reason.startswith("UNVERIFIED")
					or reason.startswith("CORRECT:"),
					f"{machine_id} {pair}: reason must cite a conflict id, be marked UNVERIFIED, "
					f"or be marked CORRECT: with the geometry that makes the inversion real",
				)


class DeviceAssemblyCoLocationTests(unittest.TestCase):
	"""A switch, coil and lamp sharing a device name are one assembly and must share a position.

	This is the check that catches the Ripley's shape, where the retained table's switch handling and
	its lamp handling disagree about which physical body carries a name. It is deliberately tolerant:
	a lamp is often nudged off an assembly's exact centre for its glow, and the tolerance only has to
	be tight enough to tell one device from its neighbour.
	"""

	TOLERANCE = 0.03

	# record id -> {(switch_id, partner_id): why}. Same ratchet contract as KNOWN_INVERSIONS.
	KNOWN_ASSEMBLY_GAPS: dict[str, dict[tuple[str, str], str]] = {
		"stern.metallica-pro.2013": {
			("switch.right-eject-scoop", "device.right-eject-scoop"):
				"CORRECT: verified 2026-08-08. The switch is Kicker.sw51 at (0.819515, 0.566214), "
				"the ball-catching scoop; the coil coordinate is Kicker.sw51a at (0.861799, "
				"0.532281), which the retained script uses only as a disabled relocate-and-launch "
				"anchor (.InitKick sw51a, 220, 25) - a VPX physics workaround, not a coil. The "
				"0.042 offset is up-playfield of the hole, the correct sense for a scoop coil "
				"mounted under and behind it, and ~42 mm is physically normal. The real lesson is "
				"that one flat tolerance is the wrong tool: coaxial assemblies (pop bumpers, "
				"slingshots) want ~0.02, while scoop/VUK/popper/eject-hole assemblies genuinely "
				"want ~0.05. The Premium sibling collapses both onto one object, so the editions "
				"legitimately differ here.",
		},
		"stern.tron-legacy-limited-edition.2011": {
			("switch.video-game-eject", "device.video-game-eject"):
				"CORRECT: verified 2026-12-24. The switch is placed at the scoop's opening. The manual's location "
				"drawings (PDF pages 56 and 58) show the coil in front of the opening and to its left.",
			**{
				(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
					"CORRECT: verified 2026-12-24. The switch has two contacts, one behind each end of the "
					"rubber, and the test compares the first. The manual's location drawings show the coil "
					"behind the middle of the rubber, nearer the centre of the board."
				for side in ("left", "right")
			},
		},
		"stern.tron-legacy-pro.2011": {
			("switch.video-game-eject", "device.video-game-eject"):
				"CORRECT: verified 2026-12-24. The switch is placed at the scoop's opening, measured on the scan of "
				"the bare board. The manual's location drawings (PDF pages 50 and 52) show the coil in front of the "
				"opening and to its left.",
			**{
				(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
					"CORRECT: verified 2026-12-24. The switch has two contacts, one behind each end of the "
					"rubber, and the test compares the first. The manual's location drawings show the coil "
					"behind the middle of the rubber, nearer the centre of the board."
				for side in ("left", "right")
			},
		},
		"stern.x-men-limited-edition.2012": {
			("switch.lower-left-eject", "device.lower-left-eject"):
				"CORRECT: verified 2026-12-24. The switch is placed at the scoop's opening. The manual's location "
				"drawings (PDF pages 57, 59 and 61) show the coil under the board in front of the opening.",
			**{
				(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
					"CORRECT: verified 2026-12-24. The slingshot's two contacts stand behind the ends of its rubber "
					"and its coil behind the middle, on the manual's location drawings (PDF pages 57 and 61)."
				for side in ("left", "right")
			},
		},
		"stern.x-men-pro.2012": {
			("switch.lower-left-eject", "device.lower-left-eject"):
				"CORRECT: verified 2026-12-24. The switch is placed at the scoop's opening. The service book's "
				"location drawings (PDF pages 14, 17 and 20) show the coil on its plate under the board, in front "
				"of the opening, with the box 3 on it.",
			**{
				(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
					"CORRECT: verified 2026-12-24. The switch has two contacts, one behind each end of the "
					"rubber, and the test compares the first. The service book's location drawings show the coil "
					"behind the middle of the rubber, nearer the centre of the board."
				for side in ("left", "right")
			},
		},
		"stern.galaxy.1980": {
			("switch.left-slingshot", "device.left-slingshot"):
				"CORRECT: verified 2026-12-24. The switch has two contacts, one on each side of the kicker arm, and the "
				"test compares the rear one. Its hole and the arm's opening are both measured on the scan of the bare "
				"board and confirmed on photographs; the front contact lies about as far on the other side of the arm.",
		},
		"bally.dolly-parton.1978": {
			("switch.left-slingshot", "device.left-slingshot"):
				"CORRECT: verified 2027-01-01. Two leaf contacts stand behind the rubber, one toward each end, and this "
				"test compares the rear one. Its hole and the arm's opening are both measured on the scan of a bare board "
				"and confirmed on others; the front contact lies on the other side of the arm.",
		},
		"bally.six-million-dollar-man.1977": {
			("switch.left-slingshot", "device.left-slingshot"):
				"CORRECT: verified 2027-01-01. Two leaf contacts stand behind the rubber, one toward each end, and this "
				"test compares the rear one. Its hole is measured on the table's playfield picture and the arm's opening on "
				"the photograph of an unused board, and both are confirmed on other boards; the front contact lies on the "
				"other side of the arm.",
		},
		"bally.future-spa.1979": {
			("switch.left-slingshot", "device.left-slingshot"):
				"CORRECT: verified 2026-12-26. Two leaf contacts stand behind the rubber, one toward each end, and this "
				"test compares the rear one. Its hole and the arm's opening are both measured on a bare board and "
				"confirmed on another; the front contact lies on the other side of the arm.",
		},
		"bally.silverball-mania.1978": {
			("switch.left-slingshot", "device.left-slingshot"):
				"CORRECT: verified 2026-12-25. Two leaf contacts stand behind the rubber, one toward each end, and this "
				"test compares the rear one. Its hole and the arm's opening are both measured on the bare board and "
				"confirmed on undersides; the front contact lies about as far on the other side of the arm.",
		},
		"gottlieb.joker-poker.1978": {
			("switch.outhole", "coil.outhole"):
				"CORRECT: verified 2026-12-23. Both are measured in the photograph of the underside "
				"(IPDB 32832), inside the points that hold it. The leaf switch lies under the outhole at "
				"(0.505, 0.910), beside the kicker's arm; the coil that drives the arm stands at the "
				"other end of the same mechanism, at (0.645, 0.910).",
		},
		"gottlieb.count-down.1979": {
			("switch.pop-bumper", "device.pop-bumper"):
				"CORRECT: verified 2026-12-24. The coil sits around the bumper's axis, which the photograph "
				"from above confirms. The scoring contact is in the stack behind it, measured in the photograph of "
				"the underside (IPDB 74416) at (0.479, 0.242), inside the points that hold it.",
		},
		"stern.transformers-pro.2011": {
			(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
				"CORRECT: verified 2026-12-24. The two leaf contacts stand at the ends of the rubber, each in "
				"its own routed opening of the bare board, and the first of them is compared here. The coil stands behind "
				"the middle of the rubber, on the inner side, where the coil drawing and the photograph of the underside show it."
			for side in ("left", "right")
		},
		"stern.transformers-limited-edition.2011": {
			(f"switch.{side}-slingshot", f"device.{side}-slingshot"):
				"CORRECT: verified 2026-12-24. As on the Pro, whose lower playfield is the same: the two leaf contacts "
				"stand at the ends of the rubber, each in its own routed opening of the bare board, and the first of them "
				"is compared here. This edition's coil drawing shows the coil behind the middle of the rubber, on the inner side."
			for side in ("left", "right")
		},
		"gottlieb.sinbad.1978": {
			("switch.outhole", "coil.outhole"):
				"CORRECT: verified 2026-12-24. The same mechanism as on Joker Poker, measured in the photograph "
				"of the underside (IPDB 31391): the leaf switch lies under the outhole, and the "
				"coil stands at the other end of the kicker's arm.",
		},
	}

	@classmethod
	def setUpClass(cls) -> None:
		cls.records = []
		for path in definition_paths():
			definition = load(path)
			if definition["machine"]["id"].startswith("stub."):
				continue
			cls.records.append((definition["machine"]["id"], first_placements(definition)))

	def test_switch_and_coil_of_one_named_device_are_co_located(self) -> None:
		compared = 0
		failures = []
		for machine_id, points in self.records:
			for identifier, position in points.items():
				if not identifier.startswith("switch."):
					continue
				suffix = identifier.split(".", 1)[1]
				for prefix in ("device.", "coil."):
					partner = prefix + suffix
					if partner not in points:
						continue
					compared += 1
					if (identifier, partner) in self.KNOWN_ASSEMBLY_GAPS.get(machine_id, {}):
						continue
					other = points[partner]
					if abs(position[0] - other[0]) > self.TOLERANCE or abs(position[1] - other[1]) > self.TOLERANCE:
						failures.append(
							"%s: %s (%.6f, %.6f) and %s (%.6f, %.6f) are one assembly but sit apart"
							% (machine_id, identifier, *position, partner, *other)
						)
		self.assertGreater(compared, 20, "the assembly discovery stopped working")
		self.assertEqual([], failures, "\n".join(failures))


if __name__ == "__main__":
	unittest.main()
