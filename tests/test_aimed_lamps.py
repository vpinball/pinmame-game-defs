"""The comparison of lamps that can be turned, and every record that uses it."""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import aimed_lamps  # noqa: E402

SEEDS = sorted(path.relative_to(ROOT).as_posix() for path in (ROOT / "tools" / "seeds").glob("*/*-aimed-lamps.json"))
PREMIUM = "tools/seeds/stern/metallica-premium-limited-edition-2013-aimed-lamps.json"


def load(path: str | Path) -> dict:
	return json.loads((ROOT / path).read_text(encoding="utf-8"))


class AimedLampTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definitions = {}
		for path in (ROOT / "machines").glob("*/*/*.json"):
			definition = load(path)
			cls.definitions[definition["machine"]["id"]] = definition

	def test_every_record_says_what_the_photographs_measure(self) -> None:
		self.assertIn(PREMIUM, SEEDS)
		for path in SEEDS:
			seed = load(path)
			for machine_id in seed["machine_ids"]:
				with self.subTest(seed=path, machine=machine_id):
					definition = self.definitions[machine_id]
					settled = all("settled" in lamp for lamp in seed["lamps"].values())
					if not settled:
						self.assertEqual(("partial", True), (definition["coverage"]["status"], "spatial_placement" in definition["coverage"]["missing"]))
					self.assertIn(aimed_lamps.source(path), definition["sources"])
					knowledge = (ROOT / definition["knowledge"]["path"]).read_text(encoding="utf-8")
					found = {place["id"]: (device, place) for device in definition["outputs"] for place in (device.get("spatial") or {}).get("placements", [])}
					for identifier, wanted in aimed_lamps.places(path).items():
						device, place = found[identifier]
						self.assertEqual((wanted["x"], wanted["y"], wanted["status"]), (place["x"], place["y"], place["provenance"]["status"]))
						self.assertIn(seed["source"]["id"], place["provenance"]["source_refs"])
						self.assertIn(wanted["text"], device["physical"]["notes"])
						self.assertIn(wanted["text"], knowledge)

	def test_only_a_settled_lamp_is_validated(self) -> None:
		for path in SEEDS:
			seed, measured, places = load(path), aimed_lamps.measure(path), aimed_lamps.places(path)
			for name, lamp in seed["lamps"].items():
				with self.subTest(seed=path, lamp=name):
					place, by = places[lamp["placement"]], lamp.get("settled")
					self.assertEqual("validated" if by else "observed", place["status"])
					self.assertEqual(not by, "Its place is therefore observed only." in place["text"])
					self.assertEqual(not by, lamp["placement"] in {item["id"] for item in aimed_lamps.unresolved(path)})
					if not by:
						continue
					held = measured["lamps"][name] if by == "bulb" else measured["mounts"][by]
					self.assertEqual(lamp["place"] if by == "bulb" else held["middle"], [place["x"], place["y"]])
					self.assertGreaterEqual(len(held["machines"]), 2)
					self.assertLessEqual(max(held["farthest_apart"], held["play"]["mixed"], held["play"]["apart"]), seed["limit"])
					self.assertLessEqual(held["play"]["mixed"], held["play"]["worst"])
					self.assertIn(f"up to {held['play']['mixed']:.3f} from the placement with the two readers' own points, which decides, and up to {held['play']['worst']:.3f} with all reads", place["text"])
					self.assertEqual(held["play"]["worst"] > seed["limit"], "which is beyond the limit" in place["text"])
					if by != "bulb":
						self.assertIn("a projection of the emitter", place["text"])
						for machine, spot in measured["lamps"][name]["machines"].items():
							self.assertIn(f"{math.dist((spot['x'], spot['y']), held['middle']):.3f} (machine {machine})", place["text"].rpartition(" The bulb lies ")[2])

	def test_a_mounting_that_does_not_meet_the_rule_stops_the_build(self) -> None:
		def once(seed: dict) -> None:
			del seed["mounts"]["left-post"]["second_reads"]["226195-1"]

		def alone(seed: dict) -> None:
			post = seed["mounts"]["left-post"]
			for reads in (post["reads"], post["second_reads"]):
				del reads["226195-1"], reads["221638-1"]

		def second_reader(seed: dict) -> None:
			seed["mounts"]["left-post"]["second_reads"]["226195-1"][0] += 60

		def other(seed: dict) -> None:
			seed["lamps"]["left"]["settled"] = "right-post"

		def height(seed: dict) -> None:
			seed["mounts"]["left-post"]["height_range"] = [60, 220]

		def bulb(seed: dict) -> None:
			seed["lamps"]["left"]["settled"] = "bulb"

		def steady(seed: dict) -> None:
			seed["lamps"]["left"].update({key: copy.deepcopy(seed["mounts"]["left-post"][key]) for key in ("reads", "second_reads", "height")})
			seed["lamps"]["left"].update({"from": "record", "place": [0.241, 0.741]})
			seed["differ"].remove("left")

		for change, message in (
			(once, "a second reader has not read it"), (alone, "one machine alone"), (second_reader, "does not stay within the limit of"), (other, "holds another lamp"),
			(height, "within the limit over its heights"), (bulb, "does not stay within the limit of"), (steady, "it needs no mount"),
		):
			seed = copy.deepcopy(load(PREMIUM))
			change(seed)
			with self.subTest(change=change.__name__), mock.patch.object(aimed_lamps, "load_json", return_value=seed), self.assertRaisesRegex(ValueError, message):
				aimed_lamps.measure(PREMIUM)

	def test_the_words_name_the_reader_of_every_figure(self) -> None:
		for path in SEEDS:
			seed, measured = load(path), aimed_lamps.measure(path)
			for name, item in measured["lamps"].items():
				words, second = aimed_lamps.text(seed, measured, name), item.get("second_reader")
				with self.subTest(seed=path, lamp=name):
					self.assertEqual(not second, "It was read once on each photograph." in words)
					if len(item["machines"]) > 1:
						wanted = f"up to {item['apart']:.3f} apart;"
						if second and second["apart"] > item["apart"]:
							wanted = f"up to {second['apart']:.3f} apart by the second reader and {item['apart']:.3f} by the first;"
						self.assertIn(wanted, words)

	def test_the_second_reader_counts_for_the_distance_from_the_place(self) -> None:
		seed = copy.deepcopy(load(PREMIUM))
		lamp = seed["lamps"]["right"]
		for pixel in lamp["second_reads"].values():
			pixel[0] += 60
		lamp["from"], seed["differ"] = "record", sorted({*seed["differ"], "right"})
		before = aimed_lamps.measure(PREMIUM)["lamps"]["right"]
		with mock.patch.object(aimed_lamps, "load_json", return_value=seed):
			after = aimed_lamps.measure(PREMIUM)["lamps"]["right"]
		self.assertEqual(before["machines"], after["machines"])
		self.assertGreater(after["from_place"], before["from_place"])

	def test_half_of_the_controls_gives_the_same_places(self) -> None:
		for path in SEEDS:
			seed, whole = load(path), aimed_lamps.measure(path)
			for start in (0, 1):
				half = copy.deepcopy(seed)
				for key, photo in half["photos"].items():
					self.assertGreaterEqual(len(photo["controls"]), 30, key)
					self.assertTrue(any(key in part["reads"] for group in ("lamps", "mounts") for part in seed[group].values()), key)
					artwork = [control for control in photo["controls"] if not control[4]]
					photo.update(controls=[*artwork[start::2], *(control for control in photo["controls"] if control[4])], pixel_limit=100)
				for part in half["lamps"].values():
					part.update({"from": "record"})
					part.pop("settled", None)
				with self.subTest(seed=path, start=start), mock.patch.object(aimed_lamps, "load_json", return_value=half):
					again = aimed_lamps.measure(path)
					mounts = {lamp.get("settled") for lamp in seed["lamps"].values()}
					for group, name in [*(("lamps", name) for name in whole["lamps"]), *(("mounts", name) for name in whole["mounts"] if name in mounts)]:
						for machine, spot in whole[group][name]["machines"].items():
							other = again[group][name]["machines"][machine]
							self.assertLess(math.dist((spot["x"], spot["y"]), (other["x"], other["y"])), 0.02, (name, machine))

	def test_a_changed_seed_stops_the_build(self) -> None:
		def differ(seed: dict) -> None:
			seed["differ"].remove("left")

		def control(seed: dict) -> None:
			seed["photos"]["212113-8"]["controls"][0][0] += 40

		def read(seed: dict) -> None:
			seed["lamps"]["left"]["reads"]["212113-8"][0] += 40

		for change, message in ((differ, "the machines differ on"), (control, "a control lies"), (read, "the middle of the machines is")):
			seed = copy.deepcopy(load(PREMIUM))
			change(seed)
			with self.subTest(change=change.__name__), mock.patch.object(aimed_lamps, "load_json", return_value=seed), self.assertRaisesRegex(ValueError, message):
				aimed_lamps.measure(PREMIUM)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "needs the retained photographs")
	def test_the_photographs_are_the_retained_ones(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		for path in SEEDS:
			for key, photo in load(path)["photos"].items():
				with self.subTest(seed=path, photograph=key):
					self.assertEqual(photo["image"]["sha256"], hashlib.sha256((root / photo["image"]["path"]).read_bytes()).hexdigest())


if __name__ == "__main__":
	unittest.main()
