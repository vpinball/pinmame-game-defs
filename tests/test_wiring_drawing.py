from __future__ import annotations

import copy
import math
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import playfield_register as register  # noqa: E402
import wiring_drawing as wiring  # noqa: E402

try:
	import pymupdf
except ImportError:
	pymupdf = None

BLUE, BLACK = (0.18, 0.19, 0.57), (0.0, 0.0, 0.0)
GRID = [(x / 10, y / 10) for x in (1, 3, 5, 7, 9) for y in range(2, 10)]


def label(name: str, x: float, y: float, *symbols: str) -> dict:
	return {"name": name, "box": (x, y, x + 8, y + 4), "symbols": list(symbols) or ["bulb"]}


def symbol(x: float, y: float, kind: str = "bulb") -> dict:
	return {"kind": kind, "point": (x, y), "radius": 3.0}


class PairTests(unittest.TestCase):
	def test_a_label_takes_the_symbol_beside_it_and_leaves_the_rest(self):
		pairs, free = wiring.pair([label("L1", 10, 10), label("L2", 60, 10)], [symbol(24, 12), symbol(74, 12), symbol(200, 200)])
		self.assertEqual(({"L1": 0, "L2": 1}, [2]), (pairs, free))

	def test_a_symbol_midway_between_two_labels_is_ambiguous(self):
		labels = [label("L1", 10, 10), label("L2", 34, 10)]
		with self.assertRaisesRegex(ValueError, "ambiguous labels"):
			wiring.pair(labels, [symbol(26, 12), symbol(3, 12)])
		pairs, _ = wiring.pair(labels, [symbol(26, 12), symbol(3, 12)], {"L2": (26, 12)})
		self.assertEqual({"L1": 1, "L2": 0}, pairs)

	def test_a_label_between_two_symbols_is_ambiguous(self):
		with self.assertRaisesRegex(ValueError, "ambiguous labels"):
			wiring.pair([label("L1", 20, 10)], [symbol(12, 12), symbol(36, 12)])

	def test_two_labels_that_touch_one_symbol_are_ambiguous(self):
		with self.assertRaisesRegex(ValueError, "ambiguous labels"):
			wiring.pair([label("L1", 10, 10), label("L2", 24.1, 10)], [symbol(21, 12), symbol(43, 12)])

	def test_a_label_without_a_symbol_in_reach_is_refused(self):
		with self.assertRaisesRegex(ValueError, "no free symbol"):
			wiring.pair([label("L1", 10, 10)], [symbol(60, 12)])

	def test_a_label_never_takes_a_symbol_of_another_kind(self):
		pairs, free = wiring.pair([label("L1", 10, 10, "wedge")], [symbol(23, 12), symbol(30, 12, "wedge")])
		self.assertEqual(({"L1": 1}, [0]), (pairs, free))

	def test_a_pair_settled_by_hand_has_to_name_a_symbol_and_a_label_of_the_drawing(self):
		with self.assertRaisesRegex(ValueError, "no free symbol of its kind at the settled point"):
			wiring.pair([label("L1", 10, 10)], [symbol(24, 12)], {"L1": (30, 12)})
		with self.assertRaisesRegex(ValueError, "the drawing does not print"):
			wiring.pair([label("L1", 10, 10)], [symbol(24, 12)], {"L9": (24, 12)})


class DeriveTests(unittest.TestCase):
	def setUp(self):
		self.drawing = {"page": 1, "area": [0, 0, 100, 100], "symbols": {"bulb": {"colour": list(BLUE), "radius": [2.5, 3.5]}}, "labels": [{"pattern": "L[0-9]+|GI", "symbols": ["bulb"]}],
			"parts": {"slot": {"stroke": list(BLACK), "box": [40, 40, 60, 60]}}}
		self.found = [{"colour": BLUE, "point": (24.0, 12.0), "radius": 3.0, "sweep": 360}, {"colour": BLUE, "point": (74.0, 12.0), "radius": 3.0, "sweep": 360}, {"colour": BLACK, "point": (30.0, 80.0), "radius": 3.0, "sweep": 360}]
		self.paths = [{"stroke": BLACK, "fill": None, "box": (45, 45, 47, 55)}, {"stroke": BLACK, "fill": None, "box": (47, 45, 53, 55)}, {"stroke": BLUE, "fill": None, "box": (41, 41, 59, 59)}, {"stroke": BLACK, "fill": None, "box": (50, 50, 70, 70)}]
		self.words = [("GI", (10, 10, 18, 14)), ("GI", (60, 10, 68, 14)), ("GI", (110, 10, 118, 14)), ("Fuse", (30, 10, 40, 14))]

	def derive(self) -> dict:
		return wiring.derive(self.drawing, self.found, self.paths, self.words)

	def test_labels_and_parts_get_the_centres_of_what_is_drawn(self):
		reads = self.derive()
		self.assertEqual({"GI": [24.0, 12.0], "GI-2": [74.0, 12.0], "slot": [49.0, 50.0]}, {name: read["pixel"] for name, read in reads.items()})

	def test_a_symbol_without_a_label_has_to_be_explained(self):
		self.found.append({"colour": BLUE, "point": (50.0, 90.0), "radius": 3.0, "sweep": 360})
		with self.assertRaisesRegex(ValueError, "has no label"):
			self.derive()
		self.drawing["unlabelled"] = [{"symbol": [50, 90]}]
		with self.assertRaisesRegex(ValueError, "needs a reason"):
			self.derive()
		self.drawing["unlabelled"][0]["reason"] = "a socket in a side view"
		self.assertEqual(3, len(self.derive()))
		self.drawing["unlabelled"].append({"symbol": [10, 90], "reason": "nothing is there"})
		with self.assertRaisesRegex(ValueError, "no unlabelled symbol lies at"):
			self.derive()

	def test_a_part_without_a_path_or_a_circle_is_refused(self):
		self.drawing["parts"] = {"hole": {"circle": [30, 80], "radius": [2, 4]}}
		self.assertEqual([30.0, 80.0], self.derive()["hole"]["pixel"])
		for part, message in (({"circle": [31, 80], "radius": [2, 4]}, "no circle"), ({"circle": [30, 80], "radius": [4, 5]}, "no circle"), ({"stroke": list(BLACK), "box": [0, 0, 5, 5]}, "no path"), ({"box": [0, 0, 5, 5]}, "needs a stroke")):
			self.drawing["parts"] = {"hole": part}
			with self.assertRaisesRegex(ValueError, message):
				self.derive()


class CircleTests(unittest.TestCase):
	def arcs(self, x: float, y: float, radius: float, parts: int = 4) -> list:
		k = 0.5522847498 * radius
		turn = lambda points, times: [((-(b - y) + x, a - x + y) if times else (a, b)) for a, b in points]
		quarter = [(x + radius, y), (x + radius, y + k), (x + k, y + radius), (x, y + radius)]
		result = []
		for _ in range(parts):
			result.append((BLUE, tuple(quarter)))
			quarter = turn(quarter, 1)
		return result

	def test_four_arcs_make_one_circle_and_a_second_stroke_adds_nothing(self):
		found = wiring.circles(self.arcs(50, 60, 4) * 2)
		self.assertEqual(1, len(found))
		self.assertLess(math.dist(found[0]["point"], (50, 60)), 0.02)
		self.assertAlmostEqual(360, found[0]["sweep"], delta=1)

	def test_a_quarter_arc_is_no_symbol(self):
		drawing = {"area": [0, 0, 100, 100], "symbols": {"bulb": {"colour": list(BLUE), "radius": [3.5, 4.5]}}}
		self.assertEqual([], wiring.symbols_of(drawing, wiring.circles(self.arcs(50, 60, 4, 1))))
		self.assertEqual(1, len(wiring.symbols_of(drawing, wiring.circles(self.arcs(50, 60, 4, 3)))))


def view(tilt: float, mirrored: bool = False):
	def pixel(point: tuple[float, float]) -> list[float]:
		w = 1 + tilt * point[1]
		return [1000 * ((1 - point[0] if mirrored else point[0]) + 0.1 * point[1]) / w, 2000 * point[1] / w]
	return pixel


class CheckTests(unittest.TestCase):
	"""Two drawings of one board, one of them from below, with a grid of table objects as controls."""

	def setUp(self):
		self.objects = {f"c{i}": point for i, point in enumerate(GRID)} | {"gate": (0.42, 0.46), "neighbour": (0.46, 0.46)}
		self.views = {"below": view(0, True), "above": view(0.2)}
		self.seed = {"format": register.FORMAT, "limit": 0.025, "positions": {}, "pages": {
			key: {"image": {"sha256": digit * 64, "width": 1200, "height": 2200}, "pdf_page": number, "reads": {}, "controls": [{"object": f"c{i}", "pixel": self.views[key](point)} for i, point in enumerate(GRID)]}
			for key, digit, number in (("below", "a", 1), ("above", "b", 2))}}

	def read(self, page: str, name: str, point: tuple[float, float]) -> None:
		self.seed["pages"][page]["reads"][name] = {"pixel": self.views[page](point)}

	def refused(self, function, message: str, *arguments) -> None:
		with self.assertRaisesRegex(ValueError, message):
			function(self.seed, self.objects, *arguments)

	def settled(self, check: dict) -> bool:
		self.read("below", "part", (0.44, 0.5))
		self.read("above", "part", (0.445, 0.5))
		self.seed["positions"] = {"part": {"page": "below", "read": "part", "checks": [{"page": "above", "read": "part"}, *check]}}
		return wiring.settled(self.seed, self.objects, register.evaluate(self.seed, self.objects)["positions"])["part"]

	def test_two_drawings_settle_nothing_whatever_the_seed_calls_them(self):
		self.assertFalse(self.settled([]))
		self.seed["pages"]["below"].update(art="wiring drawing", document="manual.a", locator="one manual")
		self.seed["pages"]["above"].update(art="assembly view", document="manual.b", locator="another manual")
		self.assertFalse(self.settled([]))
		self.seed["pages"]["above"]["photograph"] = True
		with self.assertRaisesRegex(ValueError, "above: a page of a manual is no photograph"):
			self.settled([])

	def test_a_photograph_the_board_or_a_table_object_settles_a_part(self):
		self.objects["part"] = (0.45, 0.5)
		self.assertTrue(self.settled([{"object": "part"}]))
		del self.seed["pages"]["above"]["pdf_page"]
		self.assertFalse(self.settled([]))
		self.seed["pages"]["above"]["photograph"] = True
		self.assertTrue(self.settled([]))
		self.seed["pages"]["board"] = {"image": {"sha256": "c" * 64, "width": 1000, "height": 2000}, "frame": "table", "reads": {"hole": {"pixel": [445, 1000]}}}
		del self.seed["pages"]["above"]["photograph"]
		self.assertTrue(self.settled([{"page": "board", "read": "hole"}]))
		self.seed["pages"]["above"].update(photograph=True, image=self.seed["pages"]["below"]["image"])
		self.assertFalse(wiring.other_art(self.seed, self.objects, "below", "above"))

	def one_drawing(self, table: tuple[str, ...] = (), check: tuple[dict, ...] = (), **changes) -> dict[str, str]:
		self.settled(list(check))
		self.seed["one_drawing"] = {"part": {"part": "the body of the switch", "read": "outline", "reason": "nothing else shows it", **changes}}
		return wiring.one_drawing(self.seed, self.objects, register.evaluate(self.seed, self.objects), {"part": list(table)})

	def test_one_drawing_validates_only_the_parts_the_seed_names(self):
		self.assertEqual({"part": "nothing else shows it"}, self.one_drawing())
		self.assertFalse(self.settled([]))
		del self.seed["one_drawing"]
		self.assertEqual({}, wiring.one_drawing(self.seed, self.objects, register.evaluate(self.seed, self.objects), {}))
		self.seed["one_drawing"] = {"other": {"part": "a coil", "read": "outline", "reason": "hidden"}}
		with self.assertRaisesRegex(ValueError, "other: it is not a measured position"):
			wiring.one_drawing(self.seed, self.objects, register.evaluate(self.seed, self.objects), {"other": []})

	def test_one_drawing_has_to_draw_the_part_itself(self):
		self.assertTrue(self.one_drawing(read="centre"))
		for read in ("label", "number", "box", "leader", None):
			with self.subTest(read), self.assertRaisesRegex(ValueError, "the part's outline or centre"):
				self.one_drawing(read=read)
		for missing in ("part", "reason"):
			with self.subTest(missing), self.assertRaisesRegex(ValueError, "needs the part that the drawing draws and the reason"):
				self.one_drawing(**{missing: ""})

	def test_one_drawing_needs_a_drawing_with_a_fit_within_the_limit(self):
		pdf_page = self.seed["pages"]["below"].pop("pdf_page")
		with self.assertRaisesRegex(ValueError, "below is no factory drawing"):
			self.one_drawing()
		self.seed["pages"]["below"]["pdf_page"] = pdf_page
		figures = register.evaluate(self.seed, self.objects)
		for key, value in (("photograph", True), ("frame", "table")):
			with self.subTest(key), mock.patch.object(wiring, "settled", return_value={"part": False}), mock.patch.dict(self.seed["pages"]["below"], {key: value}):
				with self.assertRaisesRegex(ValueError, "below is no factory drawing"):
					wiring.one_drawing(self.seed, self.objects, figures, {"part": []})
		self.seed["pages"]["below"]["controls"][0]["pixel"][1] += 90
		with self.assertRaisesRegex(ValueError, "the controls of below miss each other"):
			self.one_drawing()

	def test_one_drawing_has_to_enclose_the_part(self):
		self.one_drawing()
		for page in ("below", "above"):
			self.read(page, "part", (0.5, 0.95))
		with self.assertRaisesRegex(ValueError, "the controls of below do not enclose it"):
			wiring.one_drawing(self.seed, self.objects, register.evaluate(self.seed, self.objects), {"part": []})

	def test_a_part_that_something_else_shows_does_not_rest_on_one_drawing(self):
		self.objects.update(near=(0.45, 0.5), far=(0.48, 0.5))
		with self.assertRaisesRegex(ValueError, r"the table shows it too, as near 0\.0100 away$"):
			self.one_drawing(table=("near",))
		with self.assertRaisesRegex(ValueError, "as far 0.0400 away, and contradicts the drawing"):
			self.one_drawing(table=("far",))
		with self.assertRaisesRegex(ValueError, "an independent check settles it"):
			self.one_drawing(check=({"object": "near"},))
		self.seed["pages"]["above"].pop("pdf_page")
		self.seed["pages"]["above"]["photograph"] = True
		with self.assertRaisesRegex(ValueError, "an independent check settles it"):
			self.one_drawing()
		self.read("above", "part", (0.48, 0.5))
		with self.assertRaisesRegex(ValueError, "do not confirm the measurement"):
			register.evaluate(self.seed, self.objects)

	def test_the_text_has_to_say_that_one_drawing_holds_the_part(self):
		wiring.refuse_silent(["part"], {"part": f"measured on the drawing; {wiring.ONE_DRAWING}", "other": "measured"})
		for texts in ({"part": "measured on the drawing"}, {}):
			with self.assertRaisesRegex(ValueError, "one drawing alone holds part"):
				wiring.refuse_silent(["part"], texts)

	def test_a_part_outside_the_controls_is_not_settled(self):
		self.seed["pages"]["above"].pop("pdf_page")
		self.seed["pages"]["above"]["photograph"] = True
		for page in ("below", "above"):
			self.read(page, "part", (0.5, 0.95))
		self.seed["positions"] = {"part": {"page": "below", "read": "part", "checks": [{"page": "above", "read": "part"}]}}
		self.assertFalse(wiring.settled(self.seed, self.objects, register.evaluate(self.seed, self.objects)["positions"])["part"])

	def compare(self, change, parts: int = 3) -> bool:
		"""The outlines of ``parts`` L-shaped parts on both drawings; ``change`` alters what the second one draws."""
		def outline(x: float, y: float, corners: list[tuple[float, float]]) -> list[tuple[float, float]]:
			return [(x + a[0] + (b[0] - a[0]) * step / 8, y + a[1] + (b[1] - a[1]) * step / 8) for a, b in zip(corners, corners[1:] + corners[:1]) for step in range(8)]
		shape = [(0, 0), (0.08, 0), (0.08, 0.02), (0.03, 0.02), (0.03, 0.06), (0, 0.06)]
		places = [(0.2 + 0.15 * number, 0.3 + 0.1 * number) for number in range(parts)]
		self.seed["compared"] = [{"pages": ["above", "below"], "parts": {f"part-{number}": {
			"below": [list(self.views["below"](point)) for point in outline(x, y, shape)], "above": [list(self.views["above"](point)) for point in outline(x, y, change(shape))]}
			for number, (x, y) in enumerate(places)}}]
		return wiring.other_art(self.seed, self.objects, "below", "above")

	def test_only_outlines_that_differ_in_shape_make_two_drawings_independent(self):
		self.assertTrue(self.compare(lambda shape: [(x * 1.35, 0.06 - y * 1.3) for x, y in shape]))
		self.assertTrue(self.settled([]))
		with self.assertRaisesRegex(ValueError, "part-0: its outlines on below and above differ by 0.0000, so they are one drawing"):
			self.compare(lambda shape: [(x + 0.012, y - 0.008) for x, y in shape])
		with self.assertRaisesRegex(ValueError, "so they are one drawing"):
			self.compare(lambda shape: [(x * 1.03, y * 0.97) for x, y in shape])
		with self.assertRaisesRegex(ValueError, "not the same part"):
			self.compare(lambda shape: [(x * 1.35 + 0.05, 0.06 - y * 1.3) for x, y in shape])
		with self.assertRaisesRegex(ValueError, "the outlines of 3 parts"):
			self.compare(lambda shape: [(x * 1.35, 0.06 - y * 1.3) for x, y in shape], parts=2)

	def test_a_print_that_colours_a_piece_of_the_part_is_the_same_drawing(self):
		whole = [(math.cos(turn / 20 * math.pi) * 0.04, math.sin(turn / 20 * math.pi) * 0.04) for turn in range(40)]
		self.assertGreater(wiring.outline_difference(whole, [point for point in whole if point[0] <= 0]), wiring.DIFFERENT)
		self.assertLess(wiring.outline_difference([point for point in whole if point[0] <= 0], whole), wiring.DIFFERENT)

	def test_two_controls_on_one_part_are_refused(self):
		wiring.refuse_repeated_controls(self.seed)
		self.seed["pages"]["below"]["controls"][3]["object"] = "c4"
		with self.assertRaisesRegex(ValueError, "below: more than one control names c4"):
			wiring.refuse_repeated_controls(self.seed)

	def test_a_drawing_confirms_a_table_object_and_leaves_its_coordinate(self):
		self.read("below", "gate", (0.425, 0.465))
		self.seed["confirmed"] = {"gate": {"object": "gate", "reads": [{"page": "below", "read": "gate"}]}}
		found = wiring.confirm(self.seed, self.objects)["gate"]
		self.assertEqual((0.42, 0.46), (found["x"], found["y"]))
		self.assertAlmostEqual(0.0071, found["checks"][0]["offset"], places=3)
		self.read("below", "gate", (0.42, 0.49))
		self.refused(wiring.confirm, "lies 0.0300 from gate")
		self.seed["confirmed"]["gate"]["reads"] = []
		self.refused(wiring.confirm, "no read confirms it")

	def test_a_read_nearer_to_another_confirmed_object_is_refused(self):
		self.read("below", "gate", (0.442, 0.46))
		self.seed["confirmed"] = {"gate": {"object": "gate", "reads": [{"page": "below", "read": "gate"}]}}
		wiring.confirm(self.seed, self.objects)
		self.read("below", "neighbour", (0.46, 0.46))
		self.seed["confirmed"]["neighbour"] = {"object": "neighbour", "reads": [{"page": "below", "read": "neighbour"}]}
		self.refused(wiring.confirm, "lies nearer to neighbour")

	def test_the_tables_own_picture_and_a_read_outside_the_controls_confirm_nothing(self):
		self.objects["edge"] = (0.5, 0.95)
		self.read("below", "edge", (0.5, 0.95))
		self.seed["confirmed"] = {"edge": {"object": "edge", "reads": [{"page": "below", "read": "edge"}]}}
		self.refused(wiring.confirm, "do not enclose")
		self.seed["pages"]["below"]["frame"] = "table"
		self.refused(wiring.confirm, "the table's own picture")

	def observe(self, first=(0.5, 0.95), second=(0.5, 0.95)) -> dict:
		self.read("below", "post", first)
		self.read("above", "post", second)
		self.seed["observed"] = {"post": {"page": "below", "read": "post", "also": [{"page": "above", "read": "post"}]}}
		return wiring.observe(self.seed, self.objects)["post"]

	def test_a_part_beyond_the_controls_is_measured_and_never_validated(self):
		found = self.observe()
		self.assertEqual((0.5, 0.95), (found["x"], found["y"]))
		self.assertGreater(found["beyond_hull"]["below"], 0)
		self.assertNotIn("status", found)
		with self.assertRaisesRegex(ValueError, "place it 0.0260 apart"):
			self.observe(second=(0.5, 0.976))

	def test_a_part_inside_the_controls_belongs_to_the_register(self):
		with self.assertRaisesRegex(ValueError, "every page encloses it"):
			self.observe((0.44, 0.5), (0.44, 0.5))

	def raised(self, seen: tuple[float, float], **extra) -> tuple[dict, dict]:
		self.read("above", "lamp", (0.42, 0.46))
		self.read("above", "screw", (0.44, 0.48))
		self.seed["raised"] = {"lamp": {"page": "above", "read": "lamp", **extra}}
		return {"lamp": {"object": "drawn:lamp", "x": seen[0], "y": seen[1], "photos": 3}}, self.seed["raised"]

	def test_photographs_check_a_raised_part_and_the_drawing_places_it(self):
		located, _ = self.raised((0.43, 0.46))
		found = wiring.raised(self.seed, self.objects, located)["lamp"]
		self.assertEqual((0.42, 0.46, 0.01), (found["x"], found["y"], found["offset"]))
		located["lamp"]["x"] = 0.46
		self.refused(wiring.raised, "the photographs place it 0.0400 away", located)
		located["lamp"]["object"] = "drawn:other"
		self.refused(wiring.raised, "no part of the photographs checks it", located)

	def test_photographs_may_show_another_point_of_the_same_assembly(self):
		located, _ = self.raised((0.44, 0.48), by="screw")
		self.assertEqual({"drawn:lamp": (0.44, 0.48)}, {name: tuple(round(value, 6) for value in point) for name, point in wiring.drawn_points(self.seed, self.objects).items()})
		found = wiring.raised(self.seed, self.objects, located)["lamp"]
		self.assertEqual((0.42, 0.46, 0.0), (found["x"], found["y"], found["offset"]))

	def test_photographs_nearer_to_another_raised_part_are_refused(self):
		located, parts = self.raised((0.431, 0.471))
		parts["screw"] = {"page": "above", "read": "screw"}
		located["screw"] = {"object": "drawn:screw", "x": 0.44, "y": 0.48, "photos": 2}
		self.refused(wiring.raised, "nearest to drawn:screw", located)

	def test_two_views_place_the_parts_of_a_back_panel(self):
		above = self.views["above"]
		row = above((0, 0))[1]
		self.seed["panel"] = {"page": "above", "row": row, "edges": [above((0, 0))[0], above((1, 0))[0]], "limit": 0.012, 
			"elevation": {"pdf_page": 3, "controls": [{"pixel": [300, 5]}, {"pixel": [100, 5]}], "reads": {"B-2": {"pixel": [250, 9]}, "B": {"pixel": [151, 9]}}},
			"parts": {"left": {"x": above((0.25, 0))[0], "elevation": "B-2"}, "right": {"x": above((0.75, 0))[0], "elevation": "B"}}}
		found = wiring.panel(self.seed, self.objects)
		self.assertEqual({"left": (0.25, 0.0), "right": (0.75, 0.0)}, {name: (item["x"], abs(item["y"])) for name, item in found.items()})
		self.assertEqual((0.2, True), (found["left"]["beyond_hull"], found["left"]["hold_out_distance"] >= 0.4))
		swapped = copy.deepcopy(self.seed)
		swapped["panel"]["parts"]["left"]["elevation"], swapped["panel"]["parts"]["right"]["elevation"] = "B", "B-2"
		with self.assertRaisesRegex(ValueError, "of the panel's width"):
			wiring.panel(swapped, self.objects)
		bent = copy.deepcopy(self.seed)
		for control in bent["pages"]["above"]["controls"]:
			if self.objects[control["object"]][1] < 0.25:
				control["pixel"][0] += 60
		with self.assertRaisesRegex(ValueError, "misses a held-out control"):
			wiring.panel(bent, self.objects)


@unittest.skipIf(pymupdf is None, "PyMuPDF is not installed")
class PdfTests(unittest.TestCase):
	"""``read_pdf`` and ``verify`` on a small drawing made for the test."""

	def setUp(self):
		self.directory = tempfile.TemporaryDirectory()
		self.addCleanup(self.directory.cleanup)
		self.pdf = Path(self.directory.name) / "drawing.pdf"
		with pymupdf.open() as document:
			sheet = document.new_page(width=200, height=200)
			for x, y in ((60, 50), (120, 90)):
				sheet.draw_circle((x, y), 3.5, color=BLUE)
			sheet.draw_line((20, 20), (180, 20), color=BLACK)
			sheet.insert_text((40, 52), "L1", fontsize=8)
			sheet.insert_text((100, 92), "L2", fontsize=8)
			document.save(self.pdf)
		drawing = {"page": 1, "view": "from below", "area": [0, 0, 200, 200], "symbols": {"bulb": {"colour": list(BLUE), "radius": [3, 4]}}, "labels": [{"pattern": "L[0-9]+", "symbols": ["bulb"]}]}
		self.page = {"drawing": drawing, "reads": wiring.derive(drawing, *wiring.read_pdf(self.pdf, 1)), "controls": [{"object": "a", "pixel": [20, 20]}, {"object": "b", "pixel": [120, 90]}]}

	def test_the_centres_come_from_the_paths(self):
		self.assertEqual({"L1", "L2"}, set(self.page["reads"]))
		for name, point in (("L1", (60, 50)), ("L2", (120, 90))):
			self.assertLess(math.dist(self.page["reads"][name]["pixel"], point), 0.05)
		wiring.verify(self.page, self.pdf)

	def test_a_changed_read_and_an_invented_control_are_found(self):
		changed = copy.deepcopy(self.page)
		changed["reads"]["L1"]["pixel"][0] += 0.2
		with self.assertRaisesRegex(ValueError, "L1: the drawing has it at"):
			wiring.verify(changed, self.pdf)
		changed = copy.deepcopy(self.page)
		changed["reads"]["L3"] = changed["reads"]["L1"]
		with self.assertRaisesRegex(ValueError, "reads differ"):
			wiring.verify(changed, self.pdf)
		changed = copy.deepcopy(self.page)
		changed["controls"].append({"object": "c", "pixel": [90, 21]})
		with self.assertRaisesRegex(ValueError, "no circle and no line's end"):
			wiring.verify(changed, self.pdf)


if __name__ == "__main__":
	unittest.main()
