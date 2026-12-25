#!/usr/bin/env python3
"""Deterministic curator for Bally Playboy (1978).

Regenerates the Playboy definition, its knowledge note and its spatial report from the
tables below and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected.
``--check`` refuses drift and never writes; ``--regenerate`` writes. Generation never reads the
external evidence roots; ``tests/test_playboy.py`` rechecks the seeds against them when they are
present.

The tables are the curated result of the evidence in the priority the runbook sets out: the retained
ROM's own self tests and gameplay for the public-address translation and runtime semantics, the IPDB
manual and schematics for construction, wiring and the printed identification numbers, the
known-working script for runtime bindings, and pinned PinMAME for emulator topology. Three facts here
look like tidy-ups and are not:

- the printed solenoid numbers are self-test numbers, not public addresses (the ROM pairs them);
- the back box SHOOT AGAIN is public 11 (the second branch of its SCR), not 43 as on Harlem Globetrotters;
- the playfield sheet's unlabelled coil on A3J5-8 does not make public 15 a used output.

Placements are objects of the retained known-working table, frozen in ``tools/seeds/bally/playboy-1978-spatial.json``,
or openings of the board. Each one is measured on photographs of real boards with ``tools/playfield_register.py`` and
the seed ``playboy-1978-photo-register.json``. A placement that no photograph checks is refused. What photographs from below
say of the coil under the drop target bank (``playboy-1978-cameras.json``) is reported, but places nothing.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

MACHINE_ID = "bally.playboy.1978"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "playboy-1978.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / "playboy-1978.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "playboy-1978.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / "playboy-1978.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / "playboy-1978.md"
EXCERPT_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-excerpts.json"
KNOWLEDGE_SOURCE_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-knowledge.md"
SPATIAL_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-spatial.json"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-callouts.json"
REGISTER_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-photo-register.json"
CAMERA_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-cameras.json"
RUNTIME_SUMMARY = "evidence/runtime/by35/playboy-1978-harness.json"
AWARDS_SUMMARY = "evidence/runtime/by35/playboy-1978-awards.json"
EXCERPT_DIR = "evidence/excerpts/bally.playboy.1978"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "628192de7dca7bc1ccfd363fb70431c3274f5b7c"
PROFILE_COMMITTED_AT = "2026-10-22T09:15:55Z"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_COMMITTED_AT = "2026-07-07T06:37:05Z"
SCRIPT_SHA = "bf3817f43e25a6078ce2fbeb26b1b4e88eeea4c6ee90908816517a53ed078a3e"
MANUAL_SHA = "dcae17eee0c0fd92aa6162879d0d53a24da0e06f83d46d8f12d52270d86d4b27"
SCHEMATICS_SHA = "5826b6be6ab0f90b63370aa3a391b5c09d254ff9e5ac3e05b28be49817c617d6"
IPDB_PAGE_SHA = "cc5d3007a2fc31a9d850a3347acf1943369abb213f0c92c7ed6a843f5e2534a6"
IPDB_2106_PAGE_SHA = "f1d7357bb7513555da858c7d4165149fdb991a1abf8488777ced0bda9510b4ef"
BALLY_VBS_SHA = "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c"
CORE_VBS_SHA = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by35"
S_IPDB = "ipdb.1823"
S_IPDB_2106 = "ipdb.2106"
S_MANUAL = "manual.bally.playboy.1978"
S_SCHEMATICS = "schematics.bally.playboy.1978"
S_LIBRARY = "vpinmame-library.bally-vbs"
S_SCRIPT = "vpx-script.playboy.hirez00-apophis-2023"
S_TABLE = "vpx-table.playboy.hirez00-apophis-2025"
S_CALLOUTS = "drawing-callouts.playboy.2026-12-04"
S_RUNTIME = "runtime.playboy.harness"
S_AWARDS = "runtime.playboy.awards"
S_CARDS = "photo.playboy.apron-cards"
S_LIT = "photo.playboy.lit-machine"
# Pages of the photo register that have a source record of their own; the others are Pinside photographs.
PAGE_SOURCES = {"picture": S_TABLE, "j-drop-bank": "photo.playboy.j-drop-bank"}
IPDB_PICTURES = {
	S_CARDS: ("image-24.jpg", "f75cc28e671a34d0d7a7fc412656af0cd0f4c74a31c6a9741563b59722f9bb98", "2026-12-04T10:13:09Z", "The score card and the instruction card on the apron (480x640 pixels)."),
	S_LIT: ("image-34.jpg", "6bc6de39076c0ec9017ac3093595172ccacdab654e754516cfe0835d3f607c63", "2026-12-04T10:13:07Z", "The playfield of a machine that is switched on, with the caps of its three bumpers lit (1200x1600 pixels)."),
	"photo.playboy.j-drop-bank": ("image-41.jpg", "56a224c965ee0cc943b5d813cefa26984509a5810f5c24c0f72186c4b77684d3", "2026-12-04T10:12:42Z", "The drop target bank of an assembled machine, close, from its left (1200x900 pixels), with the rebound blade behind the middle targets."),
}
PINSIDE = "by-machine/bally.playboy.1978/pinside"
# Readings of the drop target bank's opening and second readings of its coil, under the review-artifacts root.
DROP_BANK_READS = "bally.playboy.1978/drop-bank-reads"
DROP_BANK_READS_MANIFEST = "3754c3569e4fad9cc13ee27c5b71048f853eb3d21cdb9937c37786307c6113d3"
PINSIDE_MANIFEST = "643844d7b0afc146bd275a9e8d835edff0ac275c351ac9f5a2d4264a3a094153"
TOPIC = "https://pinside.com/pinball/forum/topic/"
# page -> (retained file, SHA-256, topic and post, when it was fetched, what it shows)
PINSIDE_PHOTOS = {
	"c-top": ("c-top-bare-6883943.jpg", "d6e82854066bc9cf5ad254d1ebc751ab075e1152e68215971c1da554aa7d6d70",
		"used-bally-playboy-playfield-for-sale#post-6883943", "2026-12-24T20:37:43Z",
		"Post 6883943: a used board, bare, from above"),
	"b-top": ("b-top-bare-8244918-0.jpg", "2705167a58ea5f5e740e6919a93293009c470fb68ef40a808466a1473566ced5",
		"bally-playboy-playfield-used-1#post-8244918", "2026-12-24T20:36:23Z",
		"Post 8244918: a second used board, bare, from above"),
	"a-top-front": ("a-top-front-bare-2818891-1.jpg", "1ea696d14d8f59cdeb2e70a73cac6c55f2a8324e9fdcc61784b40b36610b7da5",
		"1978-bally-playboy-pinball-machine-nos-original-playfield-ne#post-2818891", "2026-12-24T20:34:48Z",
		"Post 2818891: the front half of an unused original board from above"),
	"b-underside": ("b-underside-bare-8244918-1.jpg", "a3e19f26a07b70a4e92f9715524aaba180ae94ed41cef8ea406f3016baa60cf3",
		"bally-playboy-playfield-used-1#post-8244918", "2026-12-24T20:36:26Z",
		"Post 8244918: the second used board, bare, from below"),
	"d-underside": ("d-underside-5618303.jpg", "ddbcc6f11d915ca6c898989365dba1feee1d647c460cdb2c5ac4c1968c73721e",
		"bally-playboy-playfield-used#post-5618303", "2026-12-24T20:36:20Z",
		"Post 5618303: a third used board from below without its front edge, with its general illumination sockets"),
	"e-underside": ("e-underside-6856712.jpg", "74dd212c6a108de7410cf234ae3ec41a763d7b4f7ed1fa7763e7c52762e1c526",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/7#post-6856712", "2026-12-24T20:37:05Z",
		"Post 6856712: a board from below with its general illumination sockets and bare wires, without mechanisms"),
	"f-underside": ("f-underside-wired-5200350.jpg", "1b2eea2cadf43b8d0b55330b5b3e8f29a94af977ac9ef24e8fbc89f6f06212a3",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/2#post-5200350", "2026-12-24T20:36:59Z",
		"Post 5200350: a complete board from below, wired, with its mechanisms"),
	"g-underside": ("g-underside-wired-6805681-2.jpg", "793d92ed2ee6eff5e72a547922984bd3542544c905d9a05f3e29ede0cf02b4bc",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/7#post-6805681", "2026-12-24T20:37:02Z",
		"Post 6805681: a second complete board from below, wired, with its mechanisms"),
	"h-underside": ("h-underside-wired-6832484-1.jpg", "ea5209de740cd20b0ba36ef7e87b7d3342f7d3381e1190fb5d99502da81fd18e",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/7#post-6832484", "2026-12-24T20:37:04Z",
		"Post 6832484: a third complete board from below, from the front end"),
	"k-top": ("k-top-assembled-871166.jpg", "6d778b734e4c37c1899e92a4191e910716a84c1182d99fb7c0b739bd888eddd3",
		"bally-playboy-restoration/page/2#post-871166", "2026-12-24T20:36:47Z",
		"Post 871166: a board being assembled, from above, with its drop targets up and no plastics"),
	"l-top": ("l-top-assembled-6650055.jpg", "eb0acc1a8dca0dcfdeb84b703d511a9ea528ef75482042cda2fd8fdd135fc19f",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/6#post-6650055", "2026-12-24T20:37:08Z",
		"Post 6650055: a complete machine from above its left front corner, with its drop targets up"),
	"i-underside-front": ("i-underside-front-8612712-21.jpg", "d495e1112c2e777eab745c938aabf7e1c693c414ed741b9bd6be46d280051bb0",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/11#post-8612712", "2026-12-24T20:37:22Z",
		"Post 8612712: a restored board from below, front and middle, with switch and coil labels"),
	"i-underside-bank": ("i-underside-drop-bank-8612712-24.jpg", "e19eabf8d13b679a17f237ed98a71c52dbbfdacdfcfe6a2173db3e098d85fdf2",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/11#post-8612712", "2026-12-24T20:37:28Z",
		"Post 8612712: the same board from below, the drop target bank and its reset coil"),
	"i-underside-grotto": ("i-underside-grotto-8612712-29.jpg", "3599a9f7fbd93318813082c1eba7c9eef9222ee1670c835a15b26c6ea826a693",
		"bally-playboy-pinball-club-all-owners-and-playboy-lovers-welcome/page/11#post-8612712", "2026-12-24T20:37:38Z",
		"Post 8612712: the same board from below, the left edge with the Grotto kicker, labelled C 03, and the Playmate switches, labelled SW25 to SW28"),
}
AWARDS_MANIFEST_AT = "2026-12-24T20:57:19Z"
RUNTIME_MANIFEST_AT = "2026-12-04T10:43:03Z"
# When the table was copied from the local table library into the evidence root (the retained copy's folder time).
TABLE_ACQUIRED_AT = "2026-12-04T13:53:14Z"
# When the callout check's retained artifacts manifest was written.
CALLOUTS_ACQUIRED_AT = "2026-12-04T16:18:58Z"

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


LEAF_NOTE = "The manual's switch assembly adjustments say all leaf springs are \"adjusted for a 1/16\" gap in the open position\", so the contact rests open."
READ_NOTE = "The CPU reads the matrix uninverted: the ROM's switch test shows this number only while the host closes the address."
CAPACITOR_NOTE = "The playfield sheet draws a .05 MFD capacitor across this matrix cell, as it does for the #5 key target, the five Playmate targets, the rollover button and the three thumper bumpers only."
COIL_TEST_NOTE = "The manual's switch table notes that the slingshot and thumper bumper coils are energized when their switch is made."
def at(name: str) -> tuple[float, float]:
	item = OBJECTS[name]
	return item["x"], item["y"]


def table_object(name: str) -> str:
	item = OBJECTS[name]
	how = {"drag_point_centroid": "the mean of its drag points", "center": "its stored centre", "position": "its stored position"}[item["method"]]
	return f"{item['type']} {name} ({how})"


class Board:
	"""The table objects and the openings of the bare board that place the devices, and the readings of the coil below it."""

	def __init__(self) -> None:
		self.register = json.loads(REGISTER_SEED_PATH.read_text(encoding="utf-8"))
		self.cameras = json.loads(CAMERA_SEED_PATH.read_text(encoding="utf-8"))
		self.openings = playfield_register.evaluate(self.register, {name: at(name) for name in OBJECTS})
		for name, found in self.openings["positions"].items():
			if not found["enclosed"] and "extrapolation" not in found:
				raise SystemExit(f"{name}: no controls surround this opening and no two boards extrapolate it")
		page = self.register["pages"]["picture"]
		size = page["image"]["width"], page["image"]["height"]
		picture = {f"picture:{name}": (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in page["reads"].items()}
		self.raised = photo_cameras.evaluate(self.cameras, picture)
		self.coil = self.coil_readings(picture)
		self.checks: dict[str, list[str]] = {}

	def coil_readings(self, picture: dict[str, tuple[float, float]]) -> dict:
		"""What the photographs say of the reset coil, whose own position stays unconfirmed."""
		name, other = "drop-bank-reset-coil", "drop-bank-reset-coil-third-board"
		found = photo_camera_stability.measure(self.cameras, picture, (name, other), lens_range="controls")
		seen, bank = self.raised["parts"][name], self.openings["positions"]["slot-drop-targets"]
		focal = {}
		for photo, item in self.cameras["photos"].items():
			size = max(item["image"]["width"], item["image"]["height"]) / 1000
			lengths = [lens[0] / size for lens in photo_camera_stability.lenses(item, self.cameras.get("levels", {}), tuple(self.cameras["bounds"]), picture, "controls")]
			focal[photo] = [round(min(lengths), 3), round(max(lengths), 3)]
		return {
			"x": seen["x"], "y": seen["y"], "limit": self.cameras["limit"],
			"from_bank_middle": round(playfield_register.distance((seen["x"], seen["y"]), (bank["x"], bank["y"])), 3),
			"lens_range": f"every focal length, with and without distortion, at which the residual of the controls is at most {photo_camera_stability.RESIDUAL_GROWTH} times the smallest one, each photograph by itself",
			"focal_lengths_in_long_sides": focal,
			"two_boards": {key: found[name][key] for key in ("read_error_pixels", "worst", "mixed")},
			"third_board": {"offset": self.raised["parts"][other]["offset"], **{key: found[other][key] for key in ("read_error_pixels", "worst", "mixed")}},
		}

	def pages_of(self, name: str) -> list[str]:
		position = self.register["positions"][name]
		return [position["page"], *(check["page"] for check in position["checks"] if "page" in check)]

	def photographs(self, name: str) -> str:
		count = len([page for page in self.pages_of(name) if page != "picture"])
		text = "one photograph of a real board" if count == 1 else f"{count} photographs of real boards"
		claim = self.openings["positions"][name].get("extrapolation")
		if claim:
			text += f"; it lies outside the controls of two of them, of different boards, which agree within {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})"
		return text

	def locate(self, spec: str) -> tuple[tuple[float, float], list[str], str, str]:
		"""The point, its sources, its check in words and the sentence for the device's note."""
		name, _, opening = spec.partition("@")
		if name.startswith("opening:"):
			opening = name.removeprefix("opening:")
			found = self.openings["positions"][opening]
			return (found["x"], found["y"]), [page_source(page) for page in self.pages_of(opening)], f"opening {opening}", (
				f"Placed at {OPENING_WORDS.get(opening, 'its opening in the board')}, read on {self.photographs(opening)}.")
		point = at(name)
		found = self.openings["positions"][opening]
		offset = playfield_register.distance(point, (found["x"], found["y"]))
		if offset > self.register["limit"]:
			raise SystemExit(f"{name} does not lie on {opening}")
		return point, [S_TABLE, *(page_source(page) for page in self.pages_of(opening))], f"opening {opening}", (
			f"Placed at the retained table's {table_object(name) if name not in LIGHTS else 'Light ' + name}, {offset:.3f} from {OPENING_WORDS.get(opening, 'the opening of its insert')}, read on {self.photographs(opening)}.")


LIGHTS = set(SEED["lamp_lights"].values())


def page_source(page: str) -> str:
	return PAGE_SOURCES.get(page, f"photo.playboy.{page}")


# What stands in an opening, where "its opening in the board" does not say it.
OPENING_WORDS = {
	"outhole": "the middle of the outhole cut-out",
	"grotto-slot-narrow-middle": "the middle of the narrow rear part of the Grotto opening, where the leaf switch stands",
	"grotto-slot-wide-middle": "the middle of the wide front part of the Grotto opening, above the kicker's bracket",
	"bank-stem-centre": "the stem of the T-shaped opening behind the drop target bank, through which the rebound blade stands",
	"slot-drop-targets": "the middle of the drop target bank's long opening",
	"sling-left-kicker": "the triangular opening of the left kicker's arm",
	"sling-right-kicker": "the triangular opening of the right kicker's arm",
	"tilt-bracket-screw-front": "the front screw of the panel tilt's bracket under the board",
	"socket-credit": "the bulb socket below the apron's credit window",
	"star-button": "the opening of the star button",
	**{f"target-foot-{letter}": "the foot of the target in its slot" for letter in "abcde"},
	**{f"bumper-{side}": "the middle of the bumper's openings" for side in ("left", "right", "bottom")},
	**{f"flipper-{side}": "the opening of the flipper's shaft" for side in ("left", "right")},
	**{f"target-{name}": "the slot of the target" for name in ("march", "may", "january", "july", "september", "key-5")},
	**{f"sling-{side}-{end}-inner": f"the {end} round opening of the slingshot's leaf switches" for side in ("left", "right") for end in ("rear", "front")},
	**{f"lane-{name}": "the middle of the rollover's slot" for name in ("1", "2", "3", "4", "left-inner", "left-outer", "right-inner", "right-outer", "right-upper")},
}

# How a note names the contacts of a switch that has two.
CONTACTS = {"left": "Left", "right": "Right", "sensor": "Rear", "sensor-front": "Front"}

BOARD = Board()


def coil_reading(coil: dict) -> str:
	"""Why the reset coil is not placed at itself."""
	two, third = coil["two_boards"], coil["third_board"]
	return (
		f"Photographs of two boards from below show it near ({coil['x']}, {coil['y']}), {coil['from_bank_middle']} from the middle of the bank, and two photographs of a third board {third['offset']} from there. "
		f"That place is not confirmed. With the lenses that the controls allow, the coil moves up to {two['worst']} with all reads off by the two readers' largest difference of {two['read_error_pixels']} pixels, "
		f"and the third board's check moves up to {third['mixed']} over every mixture of the two readers' reads and up to {third['worst']} with all reads off by {third['read_error_pixels']} pixels, where the limit is {coil['limit']}."
	)


def place(device_id: str, suffixes: tuple[str, ...], specs: tuple[str, ...], role: str, *refs: str) -> tuple[dict, str]:
	"""The spatial record and the sentences that say where each placement comes from."""
	placements, sentences = [], []
	for suffix, spec in zip(suffixes, specs, strict=True):
		(x, y), found, check, sentence = BOARD.locate(spec)
		identifier = f"{device_id}.{suffix}"
		BOARD.checks[identifier] = [check]
		placements.append({"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov("validated", *found, *refs)})
		sentences.append(f"{CONTACTS[suffix]} contact: {sentence[0].lower()}{sentence[1:]}" if len(specs) > 1 and role == "sensor" else sentence)
	return {"status": "validated", "placements": placements}, " ".join(sentences)


# Where each playfield switch stands: a table object checked at an opening of the board, or the opening itself.
SWITCH_SPECS = {
	1: ("sw1@target-foot-a",), 2: ("sw2@target-foot-b",), 3: ("sw3@target-foot-c",), 4: ("sw4@target-foot-d",), 5: ("sw5@target-foot-e",),
	7: ("opening:tilt-bracket-screw-front",), 8: ("opening:outhole",), 17: ("sw17@target-key-5",),
	18: ("sw18@lane-4",), 19: ("sw19@lane-3",), 20: ("sw20@lane-2",), 21: ("sw21@lane-1",), 22: ("sw22@lane-right-outer",), 23: ("sw23@lane-left-outer",),
	24: ("sw24@lane-left-inner", "sw24a@lane-right-inner"),
	25: ("opening:target-september",), 26: ("opening:target-july",), 27: ("opening:target-january",), 28: ("opening:target-may",), 29: ("opening:target-march",),
	30: ("sw30@star-button",), 31: ("sw31@lane-right-upper",), 32: ("opening:grotto-slot-narrow-middle",), 33: ("opening:bank-stem-centre",),
	36: ("opening:sling-right-rear-inner", "opening:sling-right-front-inner"), 37: ("opening:sling-left-rear-inner", "opening:sling-left-front-inner"),
	38: ("Bumper1@bumper-bottom",), 39: ("Bumper2@bumper-right",), 40: ("Bumper3@bumper-left",),
}
# Placement suffixes; the slingshots' rear contacts keep the identity their single placement was published with.
SWITCH_SUFFIX = {24: ("left", "right"), 36: ("sensor", "sensor-front"), 37: ("sensor", "sensor-front")}
COIL_SPECS = {
	7: "opening:outhole", 8: "opening:grotto-slot-wide-middle", 9: "Bumper3@bumper-left", 10: "Bumper2@bumper-right", 11: "Bumper1@bumper-bottom",
	12: "opening:sling-left-kicker", 13: "opening:slot-drop-targets", 14: "opening:sling-right-kicker",
}
LAMP_OPENINGS = {
	1: "insert-1",
	2: "insert-5",
	3: "insert-9",
	4: "insert-key-1",
	5: "insert-key-5",
	6: "insert-grotto-1",
	7: "insert-grotto-5",
	8: "insert-march",
	9: "insert-september",
	17: "insert-2",
	18: "insert-6",
	19: "insert-10",
	20: "insert-key-2",
	21: "insert-grotto-25000",
	22: "insert-grotto-2",
	23: "insert-5x",
	24: "insert-may",
	25: "star-button",
	33: "insert-3",
	34: "insert-7",
	35: "insert-20",
	36: "insert-key-3",
	37: "insert-5000-arrow",
	38: "insert-grotto-3",
	39: "insert-3x",
	40: "insert-january",
	41: "insert-arrow-special",
	43: "insert-shoot-again",
	44: "insert-right-25000",
	49: "insert-4",
	50: "insert-8",
	51: "insert-5keys-special",
	52: "insert-key-4",
	53: "insert-target-special",
	54: "insert-grotto-4",
	55: "insert-2x",
	56: "insert-july",
	57: "insert-arrow-extra-ball",
	59: "socket-credit",
	60: "insert-left-25000",
}
# How the known-working script drives each placed coil: the placement is the part the coil drives, not a script binding.
COIL_BINDING = {
	7: "The script's bsTrough.SolOut serves the ball from the BallRelease kicker in the shooter lane, which stands in for the kick's result; the coil kicks at the outhole, where switch 8 also stands.",
	8: "The script's bsSaucer.SolOut kicks the ball out of its sw32 kicker, which stands in for the switch and the coil.",
	9: "The script's callback for this coil is empty; the table's Bumper object kicks the ball itself as a VPX collision object, and its hit event only pulses a switch and plays a sound.",
	10: "The script's callback for this coil is empty; the table's Bumper object kicks the ball itself as a VPX collision object, and its hit event only pulses a switch and plays a sound.",
	11: "The script's callback for this coil is empty; the table's Bumper object kicks the ball itself as a VPX collision object, and its hit event only pulses a switch and plays a sound.",
	12: "The script has no callback for this coil; the table's slingshot wall kicks the ball itself as a VPX slingshot, and its Slingshot event corrects the ball's velocity, pulses the switch, plays a sound and animates the arm.",
	14: "The script has no callback for this coil; the table's slingshot wall kicks the ball itself as a VPX slingshot, and its Slingshot event corrects the ball's velocity, pulses the switch, plays a sound and animates the arm.",
}
BUMPER_NOTE = (
	"The known-working script crosses two bumper handlers: Bumper2_Hit, the table's upper right bumper, pulses 38, and Bumper1_Hit, its bottom bumper, pulses 39. "
	"Figure V prints 38 beside the bottom ring and 39 beside the upper right ring, the playfield sheet names 38 BOTTOM BUMPER and 39 RIGHT BUMPER, "
	"and the ROM fires the bottom bumper coil (11) for 38 and the right bumper coil (10) for 39, so the placement follows the machine, not the handler. "
	"The table hides the defect because its Bumper objects kick the ball themselves as VPX collision objects, without the solenoid callbacks; a recreation that copies the handlers and drives its bumpers from the ROM "
	"answers a hit on the upper right bumper with the bottom bumper's coil."
)
# The bulbs outside the lamp matrix, by the placement's name -> the opening they stand in.
GI_SOCKETS = {
	"rear-left-inner": "socket-rear-left-inner", "rear-left-outer": "socket-rear-left-outer", "rear-right-inner": "socket-rear-right", "rear-right-outer": "hole-rear-right-big",
	**{f"top-lanes-{n}": f"socket-lanes-{n}" for n in range(1, 6)},
	"arch-right-rear": "socket-arch-right-rear", "arch-right-front": "socket-arch-right-front",
	**{f"left-wall-{n}": f"socket-left-{n}" for n in range(1, 4)}, **{f"right-side-{n}": f"socket-right-{n}" for n in range(1, 4)},
	"right-wall-rear": "socket-right-wall-rear", "right-wall-front": "socket-right-wall-front",
	**{f"slingshot-{side}-{end}": f"sling-{side}-{end}-outer" for side in ("left", "right") for end in ("rear", "front")},
	**{f"bumper-{side}": f"bumper-{side}" for side in ("left", "right", "bottom")},
}
# What the ROM does with the lit rollover button, from the retained award runs.
AWARD_RULE = (
	"The button scores 5,000 at any time. Lit for the extra ball (25 and 57) with S15 on, it also awards the extra ball: the shoot-again lamps 11 and 43 come on and the next drain keeps the ball in play; "
	"with S15 off it scores 20,000 more instead, 25,000 in all. Lit for the special (25 and 41) with S14 and S15 on, it gives one credit; in every other setting of the two it scores 50,000 more, 55,000 in all. "
	"With S31 on, an award that is not collected stays lit for the next ball; with S31 off the drain puts it out. After a collection 57 or 41 goes out, and 25 stays lit while the ball is in play."
)

# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

# number -> (label, switch_type, pulse, roles, location, printed description, script binding)
SWITCHES = {
	1: ('Drop target "A" (top)', "leaf", False, [], "Five-target drop bank down the right side of the upper playfield, top", "DROP TARGET A (TOP)", "DT1"),
	2: ('Drop target "B"', "leaf", False, [], "Five-target drop bank, second from the top", "DROP TARGET B", "DT2"),
	3: ('Drop target "C"', "leaf", False, [], "Five-target drop bank, middle", "DROP TARGET C", "DT3"),
	4: ('Drop target "D"', "leaf", False, [], "Five-target drop bank, fourth from the top", "DROP TARGET D", "DT4"),
	5: ('Drop target "E" (bottom)', "leaf", False, [], "Five-target drop bank, bottom", "DROP TARGET E (BOTTOM)", "DT5"),
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", "CREDIT BUTTON", None),
	7: ("Tilt (panel, plumb bob and ball roll tilts)", "tilt", False, ["cabinet.tilt"], "Panel tilt under the playfield; plumb bob and ball roll tilt on the left cabinet side near the front door", "TILT (3)", "vpmNudge"),
	8: ("Outhole", "leaf", False, ["internal.trough"], "Outhole between the flippers", "OUTHOLE", "bsTrough"),
	9: ("Coin III (right)", "other", True, ["cabinet.coin-door"], "Coin door, right chute (chute #3)", "COIN III (RIGHT)", None),
	10: ("Coin I (left)", "other", True, ["cabinet.coin-door"], "Coin door, left chute (chute #1, hinge side)", "COIN I (LEFT)", None),
	11: ("Coin II (middle)", "other", True, ["cabinet.coin-door"], "Coin door, middle chute (chute #2)", "COIN II (MIDDLE)", None),
	16: ("Slam (door and cabinet)", "tilt", False, ["cabinet.slam-tilt"], "Front door slam switch and a cabinet slam switch", "SLAM (2)", None),
	17: ("#5 key red target", "leaf", True, [], "Red stand-up target in the centre of the playfield, below the bottom thumper bumper", "#5 KEY—RED TARGET", "sw17"),
	18: ("#4 top key rollover", "leaf", True, [], "Top rollover lanes, rightmost of four", "#4 TOP KEY R.O.", "sw18"),
	19: ("#3 top key rollover", "leaf", True, [], "Top rollover lanes, third from the left", "#3 TOP KEY R.O.", "sw19"),
	20: ("#2 top key rollover", "leaf", True, [], "Top rollover lanes, second from the left", "#2 TOP KEY R.O.", "sw20"),
	21: ("#1 top key rollover", "leaf", True, [], "Top rollover lanes, leftmost of four", "#1 TOP KEY R.O.", "sw21"),
	22: ("Right outlane", "leaf", True, [], "Right outlane", "RIGHT OUTLANE", "sw22"),
	23: ("Left outlane", "leaf", True, [], "Left outlane", "LEFT OUTLANE", "sw23"),
	24: ("Left and right flipper feeder lanes", "leaf", True, [], "Left and right flipper return (feeder) lanes", "L & R FLIPPER FEEDER LANE", "sw24 and sw24a"),
	25: ("September Playmate target", "leaf", True, [], "Left side Playmate targets, bottom of five", "SEPTEMBER TARGET", "sw25"),
	26: ("July Playmate target", "leaf", True, [], "Left side Playmate targets, fourth from the top", "JULY TARGET", "sw26"),
	27: ("January Playmate target", "leaf", True, [], "Left side Playmate targets, middle", "JANUARY TARGET", "sw27"),
	28: ("May Playmate target", "leaf", True, [], "Left side Playmate targets, second from the top", "MAY TARGET", "sw28"),
	29: ("March Playmate target", "leaf", True, [], "Left side Playmate targets, top of five", "MARCH TARGET", "sw29"),
	30: ("Arrow rollover button", "leaf", True, [], "Star rollover button in the upper left, below the left top arch", "ARROW R.O. BUTTON", "sw30"),
	31: ("Right lane rollover", "leaf", True, [], "Lane to the right of the drop target bank", "RIGHT LANE R.O.", "sw31"),
	32: ("Playboy Grotto rollover", "leaf", False, [], "Playboy Grotto, the kickback lane down the upper left wall", "PLAYBOY GROTTO R.O.", "bsSaucer"),
	33: ("Drop target rebound", "leaf", True, [], "Rebound blade behind the drop target bank", "DROP TARGET REBOUND", "sw33"),
	36: ("Right slingshot", "leaf", True, [], "Right slingshot", "RIGHT SLINGSHOT", "RightSlingShot"),
	37: ("Left slingshot", "leaf", True, [], "Left slingshot", "LEFT SLINGSHOT", "LeftSlingShot"),
	38: ("Bottom thumper bumper", "leaf", True, [], "Lower centre thumper bumper skirt", "BOTTOM THUMPER BUMPER", "Bumper2"),
	39: ("Right thumper bumper", "leaf", True, [], "Upper right thumper bumper skirt", "RIGHT THUMPER BUMPER", "Bumper1"),
	40: ("Left thumper bumper", "leaf", True, [], "Upper left thumper bumper skirt", "LEFT THUMPER BUMPER", "Bumper3"),
}
QUANTITY = {7: 3, 16: 2, 24: 2, 36: 2, 37: 2}
CABINET = {6, 9, 10, 11, 16}
BLANK = (12, 13, 14, 15, 34, 35)
CAPACITOR = {17, 25, 26, 27, 28, 29, 30, 38, 39, 40}
PLAYFIELD_STROBE_WIRES = ("51", None, "52", "53", "31")
PLAYFIELD_RETURN_WIRES = ("54", "56", "57", "58", "60", "63", "65", "70")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = ("15", "65", "20", "21", "23", "25", "27", "30")
# The playfield sheet's wording where it differs from the manual's switch table.
PLAYFIELD_SHEET_NAMES = {
	1: 'TOP "A"', 2: '"B"', 3: '"C"', 4: '"D"', 5: '(BOTTOM)"E" DROP TARGET', 17: "✱5 KEY TARGET", 18: "✱4 KEY LANE", 19: "✱3 KEY LANE", 20: "✱2 KEY LANE", 21: "✱1 KEY LANE",
	24: "L & R FLIP. FEEDER LANES", 30: "ROLLOVER BUTTON", 31: "5000 ARROW LANE", 32: "GROTTO KICKBACK", 33: "100 PT DROP TARGET REB.",
	38: "BOTTOM BUMPER", 39: "RIGHT BUMPER", 40: "LEFT BUMPER",
}
CABINET_SHEET_NAMES = {6: "CREDIT RESET", 9: "COIN NO.3", 10: "COIN NO.1", 11: "COIN NO.2", 16: "SLAM"}

SWITCH_NOTES = {
	1: "The script raises DT1-DT5 together from output 13 (dtDropSolDropUp). In play, knocking this target down fifth, the last of the bank, made the ROM fire the drop target reset (13) and light DROP TAR. SPECIAL (53) and LEFT OUTLANE (60).",
	2: (
		"In play its closure fired nothing; the ROM waits for the whole bank. The VPinMAME Bally library's generic constant swBallRollTilt names public 2; it is a Bally-wide default the table does not use, "
		"and the game's own manual and ROM make public 2 this drop target (the ball roll tilt is one of the three contacts on public 7)."
	),
	3: "In play its closure fired nothing; the ROM waits for the whole bank.",
	4: "In play its closure fired nothing; the ROM waits for the whole bank.",
	5: "In play its closure fired nothing; the ROM waits for the whole bank.",
	6: "Pressing it with credits and the ball in the outhole starts a game: the ROM fires the drop target reset (13), raises the flipper-enable relay (19) and kicks the ball with the outhole kicker (7) a few seconds later.",
	7: (
		"The manual's installation page lists three normally open tilt switches on this address: the panel tilt on the bottom of the playfield panel, the plumb bob on the left side of the cabinet near the front door, "
		"and the ball tilt above the plumb bob. The playfield sheet draws TILT in the ST0/I6 cell of the playfield connector (A4J2-1, wire 51, and A4J2-14, wire 65), which the wiring below records; "
		"the cabinet sheet draws TILT PLUMB BOB and TILT ROLL CAGE in parallel, with capacitor C1, through CR10 on the cabinet connector's ST0 (A4J3-2, wire 13) and I6 (A4J3-15, wire 27), and Figure V's legend puts 07 in the cabinet. "
		"The script hands 7 to vpmNudge. Closing it in play made the ROM drop the flipper-enable relay (19) and light the TILT lamp (61). "
		"The panel tilt is a weighted leaf switch that hangs under the board to the right of the outhole, and the placement is this contact's; the other two are in the cabinet and have no playfield position."
	),
	8: "The ball drains into the outhole and closes this switch; the ROM adds and counts down the bonus, then fires the outhole kicker (7) and the drop target reset (13). Figure V prints 08 below the outhole and 01 (the kicker) in it. The script's bsTrough reads it.",
	9: "Figure V's legend puts 09 on the door. The VPinMAME Bally library calls public 9 swCoin3.",
	10: (
		"Figure V's legend puts 10 on the door. The VPinMAME Bally library calls public 10 swCoin2 and public 11 swCoin1; the game's own manual calls 10 Coin I (left), and its coin options call the left chute #1 (hinge side). "
		"In play a coin dropped the coin lockout (18) for about a second."
	),
	11: "Figure V's legend puts 11 on the door. The VPinMAME Bally library calls public 11 swCoin1; the manual calls it Coin II (middle).",
	16: "The manual says there is one factory slam switch on the front door and that operators may add more; Figure V's legend puts 16 on both the cabinet and the door, the switch table prints (2), and the cabinet sheet draws two SLAM switches on this cell, through CR12 and CR11.",
	17: "The fifth Playboy key. In play, with the four top keys made, its closure lit Grotto #5 (7), GROTTO 25K (21) and 2X (55), relit the four key lane lamps and advanced the bonus from 1K to 2K.",
	18: "Key 4. In play its closure put out #4 KEY LANE (52) and lit GROTTO #4 (54).",
	19: "Key 3. In play its closure put out #3 KEY LANE (36) and lit GROTTO #3 (38).",
	20: "Key 2. In play its closure put out #2 KEY LANE (20) and lit GROTTO #2 (22).",
	21: "Key 1. In play its closure put out #1 KEY LANE (4) and lit GROTTO #1 (6).",
	22: "The RIGHT OUT LANE lamp (44) lights its 25,000.",
	23: "The LEFT OUT LANE lamp (60) lights its 25,000.",
	24: "In play its closure moved the lit outlane from the left (60) to the right (44).",
	25: "In play, with the other four Playmates lit, its closure put the four out and lit the rollover button lamp (25) and E.B. ARROW (57); a second set lit 25 with SPECIAL ARROW (41).",
	26: "In play its first closure lit JULY TARGET (56).",
	27: "In play its first closure lit JANUARY TARGET (40).",
	28: "In play its first closure lit MAY TARGET (24).",
	29: "In play its first closure lit MARCH TARGET (8).",
	30: (
		"Its closure advances the bonus by one step and moves the lit outlane between the left (60) and the right (44). " + AWARD_RULE
	),
	31: "In play each closure advanced the bonus by one step, from 1K (1) to 24K (35 with 49), and moved the lit outlane.",
	32: "The ROM fires the Grotto kicker (8) while the ball rests on this switch, in play; the script's bsSaucer kicks the ball out on that callback.",
	33: (
		"The playfield sheet prints this cell 100 PT DROP TARGET REB., and in play its closure scored 100 (player 1 8,320 to 8,420) and fired no output; "
		"the general operation page's 10 points for rebound switches does not apply to it."
	),
	36: "The ROM fires the right slingshot coil (14) for a closure, in play and in the switch test.",
	37: "The ROM fires the left slingshot coil (12) for a closure, in play and in the switch test.",
	38: "The ROM fires the bottom thumper bumper coil (11) for a closure, in play and in the switch test.",
	39: "The ROM fires the right thumper bumper coil (10) for a closure, in play and in the switch test.",
	40: "The ROM fires the left thumper bumper coil (9) for a closure, in play and in the switch test.",
}


def matrix_wiring(number: int) -> dict:
	column, row = (number - 1) // 8, (number - 1) % 8
	if number in CABINET:
		return {
			"board": "MPU module A4", "control_connection": f"A4J3-{2 + column}", "control_wire": CABINET_STROBE_WIRES[column],
			"return_connection": f"A4J3-{9 + row}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	wiring = {"board": "MPU module A4", "control_connection": f"A4J2-{1 + column}", "return_connection": f"A4J2-{8 + row}", "return_wire": PLAYFIELD_RETURN_WIRES[row]}
	if PLAYFIELD_STROBE_WIRES[column]:
		wiring["control_wire"] = PLAYFIELD_STROBE_WIRES[column]
	return dict(sorted(wiring.items()))


def switch_sources(number: int) -> list[str]:
	refs = [S_MANUAL, S_SCHEMATICS, S_RUNTIME]
	if SWITCHES[number][6]:
		refs.append(S_SCRIPT)
	if number in SWITCH_SPECS:
		refs.append(S_TABLE)
	if number in (17, 18, 19, 20, 21, 25, 26, 27, 28, 29, 30, 31):
		refs.append(S_AWARDS)
	if number in (2, 6, 7, 9, 10, 11, 16):
		refs.append(S_LIBRARY)
	return refs


def matrix_switch(number: int) -> dict:
	label, switch_type, pulse, roles, location, printed, binding = SWITCHES[number]
	physical: dict = {"switch_type": switch_type, "location": location}
	notes = [f'Printed switch description "{printed}", self-test display number {number:02d}; the ROM\'s switch test shows {number:02d} when public {number} closes.']
	if number in PLAYFIELD_SHEET_NAMES:
		notes.append(f'The playfield wiring sheet names the cell "{PLAYFIELD_SHEET_NAMES[number]}".')
	if number in CABINET_SHEET_NAMES:
		notes.append(f'The cabinet wiring sheet names it "{CABINET_SHEET_NAMES[number]}".')
	if number in SWITCH_NOTES:
		notes.append(SWITCH_NOTES[number])
	if number in (36, 37, 38, 39, 40):
		notes.append(COIL_TEST_NOTE)
	if number in CAPACITOR:
		notes.append(CAPACITOR_NOTE)
	if number in QUANTITY:
		notes.append(f"{QUANTITY[number]} physical contacts are wired in parallel on this one address, so the controller cannot tell which closed.")
		physical["quantity"] = QUANTITY[number]
	if switch_type == "leaf":
		notes.append(LEAF_NOTE)
	if binding and number not in (7,):
		notes.append(f"The known-working script binds it as {binding}.")
	if number in (38, 39):
		notes.append(BUMPER_NOTE)
	base = f"switch.{slug(label)}"
	spatial = None
	if number in SWITCH_SPECS:
		spatial, where = place(base, SWITCH_SUFFIX.get(number, ("sensor",)), SWITCH_SPECS[number], "sensor", S_SCRIPT, S_MANUAL, *((S_SCHEMATICS, S_RUNTIME) if number in (38, 39) else ()))
		notes.append(where)
	notes.append(READ_NOTE)
	physical["notes"] = " ".join(notes)
	item = {
		"id": base,
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number), ("manual.address", number)),
		"normally_closed": False,
		"pulse": pulse,
		"availability": "used",
		"physical": physical,
		"wiring": matrix_wiring(number),
		"provenance": prov("validated", *switch_sources(number)),
	}
	item["spatial"] = spatial or not_applicable("cabinet_or_service", S_MANUAL)
	if roles:
		item["roles"] = roles
	return item


def unused_switch(number: int) -> dict:
	if number in BLANK:
		note = (
			f"The manual's switch table prints {number:02d} with no description, Figure V has no {number:02d}, the playfield and cabinet sheets label nothing on the cell, and the known-working script binds nothing to it. "
			f"The ROM's switch test still shows {number:02d} when the host closes it, which proves only that the matrix position is readable, not that a switch is fitted."
		)
		if 9 <= number <= 16:
			note += (
				" Column 2 (9-16) holds only door and cabinet switches: the cabinet sheet's ST1 strobe carries the three coin switches and the slam, and its I3, I4 and I6 returns are printed with no switch on them. "
				"The playfield sheet draws its ST1 column with unlabelled switches and prints wire 93 on A4J2-2 (ST1), where the plug-connector sheet draws a wire with no number."
			)
		refs = (S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME)
	else:
		note = (
			"Playboy wires five switch columns: the manual's switch table stops at 40, the MPU's playfield and cabinet strobe connectors carry ST0-ST4 and ST0-ST1 only, "
			"and the known-working script binds nothing above 40. The ROM's switch test showed nothing when the host closed 41-48; PinMAME's sixth column has nothing behind it on this game."
		)
		refs = (S_MANUAL, S_SCHEMATICS, S_CORE, S_RUNTIME)
	return {
		"id": f"switch.unused-{number}",
		"label": f"Unused switch matrix position {number}",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


def service_switch(number: int, label: str, location: str, notes: str, role: str) -> dict:
	refs = [S_LIBRARY, S_CORE, S_MANUAL]
	if number == -7:
		refs.extend([S_SCHEMATICS, S_RUNTIME])
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"normally_closed": False,
		"pulse": False,
		"availability": "used",
		"physical": {"switch_type": "button", "location": location, "notes": notes},
		"roles": [role],
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("cabinet_or_service", S_LIBRARY, S_CORE),
	}


def sound_diagnostic_input() -> dict:
	"""Public -5 reaches the sound board's diagnostic callback, which the -32 sound module does not have."""
	notes = (
		"The retained VPinMAME Bally library names it swSoundDiag. Pinned by35.c passes this input to sndbrd_0_diag on every switch update, and sndbrd_diag calls the board's diag handler only when it is set; "
		"all five drivers use SNDBRD_BY32, whose by32Intf leaves that handler NULL (by35snd.c), so nothing reads the input. The manual does not describe a sound diagnostic button."
	)
	return {
		"id": "switch.sound-diagnostic-button",
		"label": "Sound diagnostic button",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": -5},
		"aliases": aliases(("pinmame.switch", -5)),
		"availability": "unused",
		"physical": {"notes": notes},
		"provenance": prov("validated", S_CORE, S_LIBRARY, S_MANUAL),
		"spatial": not_applicable("unused", S_CORE),
	}


FLIPPER_COLUMN_BITS = {81: 0x01, 82: 0x02, 83: 0x04, 84: 0x08, 85: 0x10, 86: 0x20, 87: 0x40, 88: 0x80}
# public -> (label, core.h bit name) for the flipper-column positions this machine does not use.
UNUSED_FLIPPER_COLUMN = {
	81: ("Lower-right flipper end-of-stroke position", "CORE_SWLRFLIPEOSBIT"),
	83: ("Lower-left flipper end-of-stroke position", "CORE_SWLLFLIPEOSBIT"),
	85: ("Upper-right flipper end-of-stroke position", "CORE_SWURFLIPEOSBIT"),
	86: ("Upper-right flipper button position", "CORE_SWURFLIPBUTBIT"),
	87: ("Upper-left flipper end-of-stroke position", "CORE_SWULFLIPEOSBIT"),
	88: ("Upper-left flipper button position", "CORE_SWULFLIPBUTBIT"),
}
FLIPPER_COLUMN_NOTE = (
	"PinMAME keeps a generic flipper column at internal column 11 (CORE_FLIPPERSWCOL), which core_swSeq2m publishes at 81-88 (public = matrix index - 7), "
	"so public {number} is bit 0x{bit:02X}, {macro}."
)


def flipper_button(number: int, label: str, side: str) -> dict:
	outputs = (45, 46) if side == "right" else (47, 48)
	pin = "A3J2-1 R. FLIP. SW. (wire 10)" if side == "right" else "A3J2-2 L. FLIP. SW. (wire 20)"
	macro = "CORE_SWLRFLIPBUTBIT" if side == "right" else "CORE_SWLLFLIPBUTBIT"
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"normally_closed": False,
		"pulse": False,
		"availability": "used",
		"physical": {
			"switch_type": "button",
			"location": "Cabinet side",
			"notes": (
				f"Public {number} is the {side} cabinet flipper button. The buttons are not in the switch matrix: the plug-connector sheet wires them to the solenoid driver ({pin}), the cabinet sheet returns both to A2J2-9 (wire 70), "
				"and each reaches its coil line only through a contact of the K1 flipper-enable relay. "
				+ FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro)
				+ f" The driver declares FLIP_SW(FLIP_L) without FLIP_SOL or FLIP_SWNO, so core_updateSw raises the {side} flipper outputs {outputs[0]} and {outputs[1]} from this bit while the button is held and the relay (19) is up, "
				"and never copies it into the game matrix: the ROM never reads it. "
				+ ("In play, holding 82 raised 45 and 46, and a tilt dropped them while it was held." if side == "right" else "In play, holding 84 raised 47 and 48, and after a tilt holding it raised nothing.")
			),
		},
		"roles": [f"flipper.lower.{side}.button"],
		"provenance": prov("validated", S_CORE, S_PROFILE, S_LIBRARY, S_SCHEMATICS, S_RUNTIME),
		"spatial": not_applicable("cabinet_or_service", S_CORE, S_SCHEMATICS),
	}


def unused_flipper_column(number: int) -> dict:
	label, macro = UNUSED_FLIPPER_COLUMN[number]
	notes = [
		FLIPPER_COLUMN_NOTE.format(number=number, bit=FLIPPER_COLUMN_BITS[number], macro=macro),
		"The driver declares FLIP_SW(FLIP_L) with no FLIP_SWNO, FLIP_SOL or FLIP_EOS, so core_updateSw's flipper mask holds only the two lower button bits (82 and 84): "
		"it never sets this bit, FLIP_SWL and FLIP_SWR are zero so it copies nothing from the column into the game matrix, the synthetic flipper outputs 45-48 follow only the lower button bits, "
		"and whatever a host writes here is kept but never read.",
	]
	if macro.endswith("EOSBIT"):
		notes.append("The flippers' end-of-stroke contacts are in their coil circuits, not MPU inputs: the playfield sheet draws a contact beside the upper winding of each flipper, with no label printed on either.")
	else:
		notes.append("The game has two flippers and no upper flipper button.")
	if number in (81, 83):
		notes.append("The VPinMAME Bally library names it as an upper flipper switch and may write it for a staged flipper key; in play, holding it changed no output.")
	refs = [S_CORE, S_PROFILE, S_SCHEMATICS]
	if number in (81, 83):
		refs.extend([S_LIBRARY, S_RUNTIME])
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": " ".join(notes)},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", S_CORE, S_PROFILE),
	}


DIP_FUNCTIONS = {
	**{n: "Credits per coin, coin chute #1 (hinge side), bit of S1-S5" for n in range(1, 6)},
	6: "High score to date award, with S7 (no award, one, two or three credits)",
	7: "High score to date award, with S6",
	8: "Sound option, with S32 (chime or noise for coins and scoring)",
	**{n: "Credits per coin, coin chute #3, bit of S9-S13" for n in range(9, 14)},
	14: "High score feature award, with S15 (replay, extra ball or no award). With S15 on it also makes the special on the lit rollover button a credit; otherwise the button scores 50,000 for it",
	15: "High score feature award, with S14. It also makes the extra ball on the lit rollover button an extra ball; with S15 off the button scores 20,000 for it",
	16: "Balls per game (ON 5, OFF 3)",
	**{n: "Maximum credits, bit of S17-S19 (5 to 40)" for n in range(17, 20)},
	20: "Credit display (ON shown)",
	21: "Match feature (ON enabled)",
	22: "Drop target special (ON lit until collected, OFF lit until the ball drains)",
	23: "Five keys memory (ON keys made are held over to the next ball)",
	24: "Outlane 25,000 (ON both lanes lit, OFF the lit lane alternates)",
	**{n: "Credits per coin, coin chute #2, bit of S25-S28 (all off = same as chute #1)" for n in range(25, 29)},
	29: "Keys 2 and 3 tied together (ON)",
	30: "Keys 1 and 4 tied together (ON)",
	31: "Rollover button extra ball and special held for the next ball until collected (ON); with it off the drain puts them out",
	32: "Sound option, with S8",
}


def dip_switch(number: int) -> dict:
	notes = f"Printed function: {DIP_FUNCTIONS[number]}. The manual's game-adjustment pages assign all thirty-two switches; their tables are transcribed in the game-adjustment excerpt."
	return {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
		"provenance": prov("validated", S_MANUAL, S_CORE, *((S_AWARDS,) if number in (14, 15, 31) else ())),
		"spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [
		service_switch(
			-7, "Self-test button", "Inside the coin door",
			"The manual's self-test button inside the front door. Its Figure IV runs the lamp, display, solenoid, sound and stuck-switch tests on successive presses; in the retained runs three presses reach the solenoid test, "
			"a fourth ends it and a fifth starts the switch test. The front door adjustments reach the first high score level after about five presses, and the bookkeeping entries after nine. "
			"The cabinet sheet wires it to A4J3-1 (wire 10), returned through A3J2-7 (wire 31).",
			"service.self-test",
		),
		service_switch(-6, "CPU diagnostic button", "MPU module",
			"The switch button S33 on the MPU module A4 (manual Figure III). The manual uses it to set each bookkeeping register to zero after it is recorded, alternating with the Self-Test button, "
			"and to set the adjustable scores to 00. Pinned by35.c drives the CPU NMI line from this input (line 477), and its LISY build reads S33 for the same line (line 479). "
			"Named swCPUDiag in the retained VPinMAME Bally library.", "service.diagnostic"),
		sound_diagnostic_input(),
	]
	for number in range(1, 49):
		items.append(matrix_switch(number) if number in SWITCHES else unused_switch(number))
	items.extend([
		unused_flipper_column(81),
		flipper_button(82, "Right flipper button", "right"),
		unused_flipper_column(83),
		flipper_button(84, "Left flipper button", "left"),
	])
	items.extend(unused_flipper_column(number) for number in range(85, 89))
	items.extend(dip_switch(number) for number in range(1, 33))
	return items


# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

FUSED = "fused +43 VDC"
# public -> (self-test number, label, kind, connection, wire, printed connector name, part, roles, supply, transistor, playfield, notes)
COILS = {
	7: (1, "Outhole kicker", "coil", "A3J1-5", "95", "OUTHOLE", "AN-26-1200", ["internal.trough"], FUSED, "Q4", True,
		"Kicks the ball from the outhole to the shooter alley. The ROM fires it a few seconds after a credit starts a game and after each drain while switch 8 is closed, together with the drop target reset (13). "
		"The playfield sheet draws it fed through the playfield fuse \"1A. S.B.\" (wire 30 after the fuse). The script binds it to bsTrough.SolOut."),
	6: (2, "Knocker", "coil", "A3J2-5", "85", "KNOCKER", "AR-26-1200", ["cabinet.knocker"], None, "Q3", False,
		"Figure V's legend puts solenoid 02 in the cabinet, the cabinet sheet draws the knocker coil between a supply printed A8J2-2 (wire 40) and A3J2-5 (wire 85), and the sound option table fires the knocker for replay credits. "
		"The same sheet prints A8J2-2 (wire 20) for the speaker's second lead, so the knocker's printed supply pin is probably a misprint and its real supply connector is not established here; the drive pin A3J2-5 agrees with the plug sheet. "
		"Its driver Q3 also reaches A3J3-4, which the plug-connector sheet prints \"N/U (83)\". The script binds it to the knocker sound."),
	8: (3, "Playboy Grotto kicker", "coil", "A3J5-10", "74", "GROTTO KICKBACK", "AN-26-1200", [], FUSED, "Q8", True,
		"The Grotto kickback at the foot of the upper left kickback lane. Fired by the ball resting on switch 32; the ROM also fires it once at start-up. The parts list prints \"Grotto Kickback\". The script binds it to bsSaucer.SolOut."),
	9: (4, "Left thumper bumper", "coil", "A3J5-12", "75", "LEFT BUMPER", "AN-26-1200", [], FUSED, "Q13", True,
		"Fired by switch 40. The script's SolCallback(9) is an empty string commented \"Light as flasher\"."),
	10: (5, "Right thumper bumper", "coil", "A3J5-11", "78", "RIGHT BUMPER", "AN-26-1200", [], FUSED, "Q14", True,
		"Fired by switch 39. The script's SolCallback(10) is an empty string commented \"Light as flasher\"."),
	11: (6, "Bottom thumper bumper", "coil", "A3J5-9", "71", "BOTTOM BUMPER", "AN-26-1200", [], FUSED, "Q9", True,
		"Fired by switch 38. The script's SolCallback(11) is an empty string commented \"Light as flasher\"."),
	12: (7, "Left slingshot", "coil", "A3J5-15", "85", "LEFT SLINGSHOT", "AN-26-1200", [], FUSED, "Q10", True, "Fired by switch 37."),
	14: (8, "Right slingshot", "coil", "A3J5-14", "83", "RIGHT SLINGSHOT", "AN-26-1200", [], FUSED, "Q11", True, "Fired by switch 36."),
	13: (9, "Drop target reset", "coil", "A3J5-13", "80", "DROP TARGET RESET", "NO-24-1400", [], FUSED, "Q12", True,
		"Raises the five drop targets 1-5 together. The ROM fires it at start-up, when a credit starts a game, with the outhole kick of each new ball and when the fifth target of the bank goes down. "
		"The script binds it to dtDropSolDropUp, which raises DT1-DT5. The placement is a projection onto the bank that the coil lifts. The coil itself hangs elsewhere below the board, toward the front end of the bank. " + coil_reading(BOARD.coil)),
	18: (10, "Coin lockout door", "coil", "A3J2-8", "36", "COIN LOCKOUT", "FO-36-7000", ["cabinet.coin-door"], None, "Q19", False,
		"A continuous output: the A3 sheet's CONT. 4 driver (PB5, Q19), labelled COIN LOCK OUT on A3J4-9 and \"COIN LD.\" at J2 pin 8; the cabinet sheet draws the coil as \"COIN LOCK OUT\" L1 with diode CR1, "
		"fed +43 VDC on wire 40 from A2J2-2 and returned on wire 36 to A3J2-8. Figure V's legend puts solenoid 10 on the door. "
		"The ROM raises it at power-up and holds it energized in attract mode and play; a coin drops it for about a second, and while the outhole bonus counts down it drops it and raises it twice before the kick."),
	19: (11, "K1 relay (flipper enable)", "relay", None, None, None, None, ["cabinet.relay"], None, "Q15", False,
		"A continuous output: the A3 sheet's CONT. 1 driver (PB6, Q15), whose A3J4-8 line it labels FLIPPER DISABLE and whose relay coil it labels \"FLIPPER ENABLE RLY.\", returned directly to 43 VDC with suppression diode CR20 across it; the relay sits on the A3 board. "
		"Raised by the ROM when a credit starts a game and held until game over; a tilt drops it and the flipper buttons then do nothing. The ROM's start-up pulses it once for a fraction of a second. "
		"Figure V's legend puts solenoid 11 in the back box, and the drawing prints 11 beside both flippers, whose coil lines its contacts switch."),
}
UNUSED_MOMENTARY = (1, 2, 3, 4, 5)
# Unused momentary public -> (driver, the A3 pins its collector reaches on the solenoid driver sheet, how the plug-connector sheet prints them).
UNUSED_DRIVE = {
	1: ("Q2", "A3J2-4 and A3J1-3", "N/U and N/U"),
	2: ("Q1", "A3J2-9 and A3J1-2", "\"N/U (58)\" and NOTE 1 (reserved for future use)"),
	3: ("Q5", "A3J2-10", "\"N/U (57)\""),
	4: ("Q6", "A3J2-11", "\"N/U (56)\""),
	5: ("Q7", "A3J2-12", "\"N/U (54)\""),
}
DRIVE_NOTE = (
	"Public n is the solenoid driver sheet's U2 output n - 1: the sheet's routes for public 6-14 end on the pins their loads are named on. "
)


def coil_output(address: int) -> dict:
	test, label, kind, connection, wire, printed, part, roles, supply, transistor, playfield, notes = COILS[address]
	device_id = f"device.{slug(label)}"
	physical: dict = {"location": label}
	if part:
		physical["part_number"] = part
	text = (
		f"Printed self-test number {test:02d}. The printed number is the order in which the ROM's solenoid test fires the coils, not a public address; "
		f"the retained solenoid test fires public {address} while it shows {test:02d}, identically on all four ROM sets."
	)
	if printed:
		text += f' The plug-connector sheet names connector pin {connection} "{printed}" (wire {wire}).'
	text += " " + notes
	spatial = None
	if address in COIL_SPECS:
		spatial, where = place(device_id, ("effect",), (COIL_SPECS[address],), "effect", S_SCRIPT, S_MANUAL)
		text += f" {where} {COIL_BINDING.get(address, '')}".rstrip()
	physical["notes"] = text
	refs = [S_MANUAL, S_SCHEMATICS, S_RUNTIME]
	if address in (6, 7, 8, 9, 10, 11, 13):
		refs.append(S_SCRIPT)
	if playfield:
		refs.append(S_TABLE)
	if address == 13:
		refs.extend(page_source(page) for page in sorted(BOARD.cameras["photos"]))
	item = {
		"id": device_id,
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address), ("manual.self-test", test)),
		"availability": "used",
		"physical": physical,
		"provenance": prov("validated", *refs),
	}
	wiring: dict = {"board": "Solenoid driver / voltage regulator A3"}
	if connection:
		wiring["drive_connection"] = connection
		wiring["drive_wire"] = wire
	if transistor:
		wiring["driver_transistor"] = transistor
	if supply == FUSED:
		wiring.update({"power_wire": "30", "nominal_voltage_v": 43, "voltage_type": "dc"})
	item["wiring"] = wiring
	if roles:
		item["roles"] = roles
	item["spatial"] = spatial or not_applicable("cabinet_or_service", S_MANUAL)
	return item


def unused_coil(address: int) -> dict:
	if address == 15:
		note = (
			"A3J5-8, wire 18, driven by Q16 (U2 output 14), whose collector also reaches A3J2-6 and A3J3-7, both printed NOTE 1 (reserved for future use) on the plug-connector sheet. The plug-connector sheet prints the pin \"N/U (18)\" and the solenoid driver sheet leaves J5 pin 8 unlabelled, but the playfield sheet draws a coil with a diode on A3J5-8 (18) beside the right slingshot and prints no name under it. Its winding is drawn open: the coil's lower end stops short of the lead to its lower terminal, where the right slingshot's winding beside it joins both terminals. "
			"Nothing else knows that coil: the manual's solenoid table and parts list name no further playfield coil, Figure V numbers none, the known-working script binds nothing to 15, and the ROM's solenoid test and gameplay never fire 15; "
			"after the power-on reset the retained runs never assert it. The same pin carries the drop target reset at public 15 on Harlem Globetrotters, drawn on the same Bally sheet templates, so the unnamed coil reads as template residue rather than a fitted load."
		)
		label = "Unused solenoid output 15"
		refs = (S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME)
	elif address in (17, 20):
		cont, line, transistor, pin = ("CONT. 2", "PB4", "Q17", "J5 pin 7") if address == 17 else ("CONT. 3", "PB7", "Q18", "J2 pin 15, J5 pin 3 and J3 pin 9 (one junction)")
		plug = "prints A3J5-7 \"N/U (81)\"" if address == 17 else "leaves A3J2-15 blank and prints A3J5-3 and A3J3-9 NOTE 1 (reserved for future use)"
		note = (
			f"A continuous output: the A3 sheet's {cont} driver ({line}, {transistor}), drawn to {pin}, printed N/U; the plug-connector sheet {plug}, and the manual's solenoid table names no load for it. "
			"The retained runs show it asserted only in the power-on reset pulse that drives all four continuous outputs (17-20) together for a few tens of milliseconds, never during the self tests or a game."
		)
		label = f"Unused continuous output {address}"
		refs = (S_MANUAL, S_SCHEMATICS, S_RUNTIME)
	else:
		note = (
			f"The manual's solenoid table names eleven loads and the ROM's solenoid test fires public 6-14, 18 and 19, never {address}; the retained runs never assert {address}. "
			"The A3 J1, J2 and J3 load connectors carry no further named coil: their remaining pins are printed N/U, NOTE 1 (reserved) or blank. "
			+ DRIVE_NOTE
			+ "Its driver, {0}, reaches {1}, which the plug-connector sheet prints {2}.".format(*UNUSED_DRIVE[address])
		)
		label = f"Unused solenoid output {address}"
		refs = (S_MANUAL, S_SCHEMATICS, S_RUNTIME)
	return {
		"id": f"device.unused-solenoid-{address}",
		"label": label,
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


FLIPPER_SYNTHETIC_NOTE = "Synthetic pair 45/46 (right) or 47/48 (left) rises together for the enabled cabinet-button closure; neither is physical winding/EOS telemetry."


def flipper_output(address: int, side: str) -> dict:
	connection, wire, button, button_wire, obj = ("A3J1-8", "40", "A3J2-2", "20", "LeftFlipper") if side == "left" else ("A3J1-9", "70", "A3J2-1", "10", "RightFlipper")
	notes = (
		f"One flipper coil, the lower {side} flipper. The parts list prints \"Flipper Left & Right (2)\", AQ-25-500/34-4500. "
		f"The coil is not on a driver transistor: the plug-connector sheet runs it to {connection} \"{'L.' if side == 'left' else 'R.'} FLIP COIL\" (wire {wire}) and the {side} button to {button} (wire {button_wire}), switched through the K1 flipper-enable relay (19); "
		"it takes +43 VDC before the playfield fuse. The playfield sheet draws two windings with a contact beside the upper winding and prints no label on the contact. "
		f"PinMAME publishes the generic lower-{side} flipper output {address} while the {side} button ({84 if side == 'left' else 82}) is held with the relay up, and raises {address - 1} with it; "
		f"the known-working script moves {obj} from {address}. Figure V prints 11, the K1 relay's number, beside it. " + FLIPPER_SYNTHETIC_NOTE
	)
	label, device_id = (f"{side.title()} flipper", f"device.{side}-flipper")
	spatial, where = place(device_id, ("effect",), (f"{obj}@flipper-{side}",), "effect", S_SCRIPT, S_MANUAL)
	notes += " " + where
	return {
		"id": device_id,
		"label": label,
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"location": f"Lower {side} flipper assembly", "part_number": "AQ-25-500/34-4500", "quantity": 1, "notes": notes},
		"wiring": {"board": "Hard-wired flipper circuit switched by the K1 relay", "control_connection": button, "control_wire": button_wire, "drive_connection": connection, "drive_wire": wire, "nominal_voltage_v": 43, "voltage_type": "dc"},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_TABLE, S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": spatial,
	}


def synthetic_flipper(address: int, side: str) -> dict:
	return {
		"id": f"device.{side}-flipper-synthetic-duplicate",
		"label": f"{side.title()} flipper synthetic duplicate",
		"kind": "virtual",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {
			"notes": FLIPPER_SYNTHETIC_NOTE + f" In play, holding {'82' if side == 'right' else '84'} raised {address} with {address + 1}; the known-working script binds nothing to {address}.",
		},
		"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": not_applicable("virtual", S_CORE, S_RUNTIME),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (label, connector pin, wire, function printed on the lamp driver sheet W-1182-11c)
LAMPS = {
	1: ("Bonus 1K", "A5J1-18", "58", "BONUS 1K"),
	2: ("Bonus 5K", "A5J1-19", "60", "BONUS 5K"),
	3: ("Bonus 9K", "A5J1-17", "57", "BONUS 9K"),
	4: ("#1 key lane", "A5J1-23", "56", "#1KEY LANE"),
	5: ("#5 key target", "A5J1-14", "54", "#5KEY TARGET"),
	6: ("Grotto #1", "A5J1-15", "13", "GROTTO #1"),
	7: ("Grotto #5", "A5J1-16", "12", "GROTTO #5"),
	8: ("March target", "A5J1-28", "78", "MARCH TARGET"),
	9: ("September target", "A5J1-24", "50", "SEPTEMBER TARGET"),
	11: ("Shoot again", "A5J2-21", "47", "SHOOT AGAIN"),
	13: ("Ball in play", "A5J2-22", "62", "BALL IN PLAY"),
	14: ("#1 player", "A5J2-16", "34", "#1 PLAYER"),
	15: ("1st player up", "A5J2-14", "12", "1ST PLAYER UP"),
	17: ("Bonus 2K", "A5J1-1", "41", "BONUS 2K"),
	18: ("Bonus 6K", "A5J1-9", "52", "BONUS 6K"),
	19: ("Bonus 10K", "A5J1-8", "51", "BONUS 10K"),
	20: ("#2 key lane", "A5J1-3", "45", "#2 KEY LANE"),
	21: ("Grotto 25K", "A5J1-2", "43", "GROTTO 25K"),
	22: ("Grotto #2", "A5J1-10", "32", "GROTTO #2"),
	23: ("5X bonus", "A5J1-7", "34", "5X BONUS"),
	24: ("May target", "A5J1-6", "25", "MAY TARGET"),
	25: ("Rollover button", "A5J1-5", "48", "R.O. BUTTON"),
	27: ("Match", "A5J2-8", "93", "MATCH"),
	29: ("High score to date", "A5J2-23", "97", "HIGH SCORE TO DATE"),
	30: ("#2 player", "A5J2-20", "35", "#2 PLAYER"),
	31: ("2nd player up", "A5J2-15", "32", "2ND PLAYER UP"),
	33: ("Bonus 3K", "A5J3-26", "38", "BONUS 3K"),
	34: ("Bonus 7K", "A5J3-25", "36", "BONUS 7K"),
	35: ("Bonus 20K", "A5J3-19", "67", "BONUS 20K"),
	36: ("#3 key lane", "A5J3-17", "27", "#3 KEY LANE"),
	37: ("5000 arrow", "A5J3-16", "25", "5000 ARROW"),
	38: ("Grotto #3", "A5J3-23", "98", "GROTTO #3"),
	39: ("3X bonus", "A5J3-27", "40", "3X BONUS"),
	40: ("January target", "A5J1-13", "96", "JANUARY TARGET"),
	41: ("Special arrow", "A5J3-21", "30", "SPECIAL ARROW"),
	43: ("Same player shoots again", "A5J3-22", "23", "S.P. SHOOTS AGAIN"),
	44: ("Right outlane", "A5J3-24", "72", "RIGHT OUTLANE"),
	45: ("Game over", "A5J2-11", "95", "GAME OVER"),
	46: ("#3 player", "A5J2-6", "85", "#3 PLAYER"),
	47: ("3rd player up", "A5J2-2", "20", "3RD. PLAYER UP"),
	49: ("Bonus 4K", "A5J3-1", "10", "BONUS 4K"),
	50: ("Bonus 8K", "A5J3-12", "21", "BONUS 8K"),
	51: ("5 keys special", "A5J3-15", "53", "5 KEYS SPECIAL"),
	52: ("#4 key lane", "A5J3-11", "20", "#4 KEY LANE"),
	53: ("Drop target special", "A5J3-9", "15", "DROP TARGET SPECIAL"),
	54: ("Grotto #4", "A5J3-3", "81", "GROTTO #4"),
	55: ("2X bonus", "A5J3-4", "14", "2X BONUS"),
	56: ("July target", "A5J3-2", "95", "JULY TARGET"),
	57: ("Extra ball arrow", "A5J3-10", "91", "E.B. ARROW"),
	59: ("Credit indicator", "A5J3-13", "13", "CREDIT INDICATOR"),
	60: ("Left outlane", "A5J3-14", "84", "LEFT OUTLANE"),
	61: ("Tilt", "A5J2-10", "98", "TILT"),
	62: ("#4 player", "A5J2-7", "91", "#4 PLAYER"),
	63: ("4th player up", "A5J2-1", "60", "4TH PLAYER UP"),
}
BACKBOX_LAMPS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62, 63}
# public -> (every connector pin its SCR reaches, with the wire the plug-connector sheet prints)
NOT_USED_LAMPS = {
	10: ("A5J1-25", "90"),
	12: ("A5J1-27", "53"),
	26: ("A5J1-11", "65"),
	28: ("A5J1-12", "61"),
	42: ("A5J3-20", "64"),
	58: ("A5J3-18", "56"),
}
# A second pin on the same SCR, as the plug-connector sheet prints it.
# Public -> the SCR this game's lamp driver sheet draws to both of its branches.
BRANCH_SCR = {11: "Q3", 12: "Q7", 27: "Q23", 28: "Q21", 43: "Q40", 44: "Q39", 59: "Q52", 60: "Q53"}
SECOND_BRANCH = {
	11: "A5J1-26 \"N/U (91)\"", 12: "A5J2-13 \"N/U (53)\"", 27: "A5J1-4 \"N/U (35)\"", 28: "A5J2-12 \"N/U (61)\"",
	43: "A5J2-9 \"N/U\"", 44: "A5J2-4 \"N/U (72)\"", 59: "A5J2-5 \"N/U\"", 60: "A5J2-3 \"N/U (84)\"",
}
# The plug-connector sheet's wording where it differs from the lamp driver sheet's.
PLUG_WORDING = {
	8: "MARCH TAR.", 9: "SEPTEMBER TAR.", 40: "JANUARY TAR.", 43: "S.P.S.A", 44: "RIGHT OUT LANE", 47: "3RD PLAYER UP", 53: "DROP TAR. SPECIAL", 60: "LEFT OUT LANE", 23: "5 X BONUS",
}
# The playfield sheet's wording where it differs from the lamp driver sheet's.
PLAYFIELD_WORDING = {25: "ROLLOVER BUTTON", 43: "S.P.S.A.", 53: "DROP TAR. SPECIAL", 51: "5KEYS SPECIAL", 49: "BONUS 1K"}
# Lamps whose steps the bonus and key run and the award runs show.
AWARD_LAMPS = {1, 17, 33, 49, 2, 18, 34, 50, 3, 19, 35, 4, 20, 36, 52, 5, 55, 39, 23, 51, 25, 57, 41, 11, 43}
RUNTIME_LAMP_NOTES = {
	4: "The #1 top key rollover (21) put it out in play, and completing the five keys relit it.",
	6: "The #1 top key rollover (21) lit it in play, and the drain put it out.",
	7: "The #5 key target (17) lit it in play once the four top keys were made, and the drain put it out.",
	8: "The first hit of the March target (29) lit it in play, and the fifth Playmate put it out.",
	17: "The bonus step lamp for 2,000: the #5 key target advanced the bonus to it in play, and the rollover button moved it on to 3K (33).",
	20: "The #2 top key rollover (20) put it out in play, and completing the five keys relit it.",
	21: "Completing the five keys lit it in play with all five Grotto lamps, and the drain put it out.",
	22: "The #2 top key rollover (20) lit it in play, and the drain put it out.",
	24: "The first hit of the May target (28) lit it in play, and the fifth Playmate put it out.",
	25: "The fifth Playmate lit it in play, with E.B. ARROW (57) for the first set and SPECIAL ARROW (41) for the second. It stays lit after the button collects the award, until the ball drains; option S31 on keeps it with an award that was not collected.",
	33: "The rollover button (30) advanced the bonus to it in play, and the right lane (31) moved it on to 4K (49).",
	36: "The #3 top key rollover (19) put it out in play, and completing the five keys relit it.",
	38: "The #3 top key rollover (19) lit it in play, and the drain put it out.",
	40: "The first hit of the January target (27) lit it in play, and the fifth Playmate put it out.",
	44: "In play it took over the lit 25,000 from the left outlane (60) on closures of the rollover button (30) and the feeder lanes (24).",
	49: "The right lane rollover (31) advanced the bonus to it in play, after 3K (33).",
	52: "The #4 top key rollover (18) put it out in play, and completing the five keys relit it.",
	53: "The fifth drop target down lit it in play, and the drain put it out.",
	54: "The #4 top key rollover (18) lit it in play, and the drain put it out.",
	55: "Completing the five keys the first time lit it in play, the manual's first multiplier.",
	56: "The first hit of the July target (26) lit it in play, and the fifth Playmate put it out.",
	57: "The fifth Playmate (25) lit it in play, and the rollover button (30) put it out when it collected the award.",
	11: "It comes on with 43 when the rollover button awards the extra ball (option S15 on).",
	41: "The second set of Playmates lit it in play with the button lamp (25), and the rollover button (30) put it out when it collected the special.",
	43: "It comes on with 11 when the rollover button awards the extra ball (option S15 on).",
	39: "The second set of five keys lit it in play, in place of 2X (55).",
	23: "The third set of five keys lit it in play, in place of 3X (39).",
	51: "The third set of five keys lit it in play with 5X (23), and it stayed lit after the fourth.",
	60: "The fifth drop target down lit it in play; it alternated with the right outlane (44) as the rollover button, the right lane and the feeder lanes closed.",
	37: "In play it toggled with many closures (the fifth drop target and the feeder lanes lit it, the fifth Playmate and the rollover button put it out); the manual does not describe the 5000 arrow.",
	61: "A tilt in play lit it, and the next ball's serve put it out.",
}

LAMP_CHAIN = (
	"PinMAME publishes the main lamp board as public = 16 * d + a + 1 (d the lamp-data line PD0-PD3, a the latched decoder address 0-14), and the AS-2518-23 board takes each decoder output "
	"through its own SCR to fixed connector pins; this record takes that board chain from the Kiss and Harlem Globetrotters records, which carry the same board. "
	"The function on each pin is read from this game's A5 lamp driver sheet (W-1182-11c) and plug-connector sheet (W-1187-7c), which agree pin for pin, "
	"and every SCR this game's sheet draws to two pins (Q3, Q7, Q21, Q23, Q39, Q40, Q52, Q53) pairs the same pins as that chain."
)


def lamp_output(public: int) -> dict:
	label, connection, wire, printed = LAMPS[public]
	device_id = f"lamp.{slug(label)}"
	notes = [f'Connector pin {connection} (wire {wire}), printed "{printed}" on the lamp driver sheet.']
	if public in PLUG_WORDING:
		notes.append(f'The plug-connector sheet prints it "{PLUG_WORDING[public]}".')
	physical: dict = {}
	if public in BACKBOX_LAMPS:
		physical["location"] = "backglass"
		notes.append("The A5 J2 connector is marked TO BACK BOX, this sheet set has no table routing a J2 pin on to the playfield, and the known-working script assigns no playfield light object (Set Lights) to this lamp number, so it is a back box lamp with no playfield position.")
		if public == 13:
			notes.append(
				"The known-working script also reads lamp 13 in UpdateMultipleLamps (lines 646-663) to switch its playfield G.I. light collections GI_a, GI_b and GI_Extra, and its VR back glass draws it as \"Lit\" (line 766). "
				"The G.I. switching is a visual proxy in that table, not this lamp: this game's lamp driver and plug-connector sheets put BALL IN PLAY on A5J2-22, TO BACK BOX, and the playfield sheet feeds its G.I. lamps 5.9 VAC from A2J1, switched by no lamp output. "
				"A recreation that copies the script's G.I. behaviour will blank its playfield lighting whenever the ball-in-play lamp is off."
			)
		if public == 11:
			notes.append(
				"This game's lamp driver sheet draws one SCR, Q3, to both A5J1-26, printed N/U, and A5J2-21, so the back box lamp lights with whatever drives A5J1-26; the playfield S.P.S.A. insert is public 43 on A5J3-22."
			)
	else:
		physical["location"] = "playfield"
		if public in PLAYFIELD_WORDING:
			if public == 49:
				notes.append(
					"The playfield sheet prints this pin \"BONUS 1K\"; the lamp driver and plug-connector sheets print it \"BONUS 4K\" (and give BONUS 1K to A5J1-18 on all three sheets), and the ROM lit it after 3K when the right lane advanced the bonus, so the playfield sheet misprints it."
				)
			else:
				notes.append(f'The playfield sheet prints it "{PLAYFIELD_WORDING[public]}".')
		if public == 59:
			notes.append("It is the apron's credit window, on J3 TO PLAYFIELD and on the playfield sheet; the coin step of the retained gameplay lit it.")
		light, opening = SEED["lamp_lights"][str(public)], LAMP_OPENINGS[public]
		spatial, where = place(device_id, ("emitter",), (f"opening:{opening}" if public == 59 else f"{light}@{opening}",), "emitter", S_SCRIPT)
		notes.append(f"The known-working script binds the table's Light {light} as Lights({public}). {where}")
		if public == 25:
			notes.append("The bulb lights the star button from below, beside the leaf switch 30.")
		elif public == 59:
			notes.append("The window is a hole in the apron, and the table draws it with its creditlight_prim primitive.")
		elif public == 53:
			notes.append("The drop target bank hides its socket on the wired boards seen from below.")
		else:
			notes.append("One bulb socket hangs under it on the wired boards seen from below.")
	if public in SECOND_BRANCH and public != 11:
		notes.append(f"This game's lamp driver sheet draws its SCR, {BRANCH_SCR[public]}, to {SECOND_BRANCH[public]} as well; that branch carries no lamp on this game.")
	if public in RUNTIME_LAMP_NOTES:
		notes.append(RUNTIME_LAMP_NOTES[public])
	notes.append(LAMP_CHAIN)
	physical["notes"] = " ".join(notes)
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)),
		"availability": "used",
		"physical": physical,
		"wiring": {"board": "Lamp driver A5 (AS-2518-23)", "drive_connection": connection, "drive_wire": wire},
	}
	refs = [S_SCHEMATICS, S_SCRIPT]
	if public in RUNTIME_LAMP_NOTES or public == 59:
		refs.append(S_RUNTIME)
	if public in AWARD_LAMPS:
		refs.append(S_AWARDS)
	if public in BACKBOX_LAMPS:
		item["roles"] = ["cabinet.backglass"]
		item["provenance"] = prov("validated", *refs)
		item["spatial"] = not_applicable("cabinet_or_service", S_SCHEMATICS)
		return item
	item["provenance"] = prov("validated", *refs, S_TABLE)
	item["spatial"] = spatial
	return item


def unused_lamp(public: int) -> dict:
	pin, wire = NOT_USED_LAMPS[public]
	branch = f" This game's lamp driver sheet draws its SCR, {BRANCH_SCR[public]}, to {SECOND_BRANCH[public]} as well." if public in SECOND_BRANCH else ""
	note = (
		f"The board chain takes public {public} to {pin} (wire {wire}), which the lamp driver, plug-connector and playfield sheets all print N/U.{branch} "
		"The known-working script maps no light to it. The ROM lights it only in the self-test lamp test, which flashes every lamp circuit; no game step of the retained runs lit it. "
		+ LAMP_CHAIN
	)
	refs = (S_SCHEMATICS, S_SCRIPT, S_RUNTIME)
	return {
		"id": f"lamp.unused-{public}",
		"label": f"Unused lamp driver output {public}",
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", pin)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


ALWAYS_ON = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination() -> list[dict]:
	"""The uncontrolled strings, one output each, with every playfield bulb placed."""
	strings = [
		("gi.general-illumination", "General illumination", "Playfield", len(GI_SOCKETS),
		 {"power_connection": "A2J1-8, A2J1-5", "power_wire": "10 (A2J1-8), 70 (A2J1-5)", "return_connection": "A2J1-1, A2J1-2", "return_wire": "50 (A2J1-1), 40 (A2J1-2)"},
		 f"The playfield's bulbs outside the lamp matrix. {ALWAYS_ON} The playfield sheet draws one lamp symbol for all of them and prints no count, so the {len(GI_SOCKETS)} bulbs are counted on photographs. "
		 "Nineteen stand in round openings of the board, and their sockets hang on bare wires under two boards that have no other wiring. Four stand in the outer round openings of the two slingshots, beside the leaf switches. "
		 "Three light the caps of the bumpers: no line of the lamp driver, plug-connector or playfield sheet is a bumper lamp, the caps are lit on a machine that is switched on, and on two wired boards sleeved leads run from the bare wires into the bumpers. "
		 "The known-working script switches its own playfield light collections from lamp 13, Ball In Play; that is a stand-in of that table and not this machine's wiring."),
		("gi.back-box-fifteen", "Back box general illumination, fifteen lamps", "Back box insert A1", 15,
		 {"power_connection": "A2J3-11", "power_wire": "10", "return_connection": "A2J3-2", "return_wire": "50"},
		 f"The plug-connector sheet draws this string of fifteen lamps on the A1 insert. {ALWAYS_ON}"),
		("gi.back-box-fourteen", "Back box general illumination, fourteen lamps", "Back box insert A1", 14,
		 {"power_connection": "A2J3-10", "power_wire": "70", "return_connection": "A2J3-1", "return_wire": "40"},
		 f"The plug-connector sheet draws this string of fourteen lamps on the A1 insert. {ALWAYS_ON}"),
		("gi.coin-door", "Coin door general illumination", "Coin door", 3,
		 {"power_connection": "A2J2-1", "power_wire": "38", "return_connection": "A2J2-5", "return_wire": "41"},
		 f"The cabinet sheet draws three lamps in parallel on the GEN. ILL. BUS (5.9 VAC). {ALWAYS_ON}"),
	]
	items = []
	for number, (device_id, label, location, quantity, wiring, notes) in enumerate(strings, 1):
		item = {
			"id": device_id, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": number}, "aliases": [], "availability": "used",
			"physical": {"location": location, "quantity": quantity, "notes": notes},
			"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "nominal_voltage_v": 5.9, "voltage_type": "ac", **wiring},
			"provenance": prov("validated", S_SCHEMATICS, S_PROFILE),
		}
		if number == 1:
			item["provenance"] = prov("validated", S_SCHEMATICS, S_PROFILE, S_LIT, *(page_source(page) for page in ("d-underside", "e-underside", "f-underside", "g-underside")))
			item["spatial"], _ = place(device_id, tuple(GI_SOCKETS), tuple(f"opening:{opening}" for opening in GI_SOCKETS.values()), "emitter", S_SCHEMATICS)
		else:
			item["roles"] = ["cabinet.coin-door" if number == 4 else "cabinet.backglass"]
			item["spatial"] = not_applicable("cabinet_or_service", S_SCHEMATICS)
		items.append(item)
	return items


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in sorted(COILS)]
	items.extend(unused_coil(address) for address in (*UNUSED_MOMENTARY, 15, 17, 20))
	items.extend([synthetic_flipper(45, "right"), flipper_output(46, "right"), synthetic_flipper(47, "left"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in sorted(LAMPS))
	items.extend(unused_lamp(public) for public in sorted(NOT_USED_LAMPS))
	items.extend(general_illumination())
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers, sources
# ----------------------------------------------------------------------------------------------

def sid(number: int) -> str:
	return f"switch.{slug(SWITCHES[number][0])}"


def did(address: int) -> str:
	return f"device.{slug(COILS[address][1])}"


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None, status: str = "validated") -> dict:
	item = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov(status, *refs)}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"mechanism.outhole", "Outhole and shooter feed", "kicker", [did(7)], [sid(8)],
			"A one-ball game with no trough: the ball drains into the outhole between the flippers, closing switch 8, and the outhole kicker (public 7) serves it to the shooter alley, where the player launches it with the plunger. "
			"The ROM adds the bonus when the ball enters the outhole and counts it down, toggling the coin lockout (18), then kicks the ball and fires the drop target reset (13) in the same step; "
			"a credit with the ball in the outhole starts the game, fires 13, raises the flipper relay (19) and kicks the ball with 7 a few seconds later.",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.drop-target-bank", "Five drop targets", "drop_target_bank", [did(13)], [sid(1), sid(2), sid(3), sid(4), sid(5)],
			"A bank of five drop targets down the right side of the upper playfield, A (switch 1) at the top to E (switch 5) at the bottom, with the rebound switch 33 behind them. "
			"Knocking down all five the first time lights the side outlanes for 25,000 and the target special, and the second time scores the special; option S22 keeps the special lit until collected or only until the ball drains. "
			"The shared reset coil (public 13) raises all five: the ROM fires it at start-up, at game start, with each new ball's serve and when the fifth target goes down.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, S_CARDS, part="ASE-2795-58"),
		mechanism(
			"mechanism.playboy-grotto", "Playboy Grotto kickback lane", "kicker", [did(8)], [sid(32)],
			"An upper left kickback lane down the left wall. A ball reaching the Grotto rollover (switch 32) makes the ROM fire the Grotto kickback (public 8), which returns it to play. "
			"The Grotto scores 1,000 to 5,000 and advances the bonus once per lit Grotto lamp (Grotto #1-#5: 6, 22, 38, 54 and 7, lit by the five keys), plus 25,000 when all five are lit (GROTTO 25K, 21). The ROM also fires 8 once at start-up.",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.playboy-keys", "Playboy Bunny key feature", "other", [], [sid(21), sid(20), sid(19), sid(18), sid(17)],
			"Five keys: the four top rollover lanes (switches 21, 20, 19 and 18 for keys 1-4) and the red #5 key target in the centre (17). The keys are lit at the start of a game; each made key puts out its lamp and lights the matching Grotto lamp. "
			"Completing the five advances the bonus, relights the keys and lights 2X (55), then 3X (39) in its place, then 5X (23) in its place together with the special (51); both stay lit after the fourth set, which scores the special, as every later one does. Option S23 holds keys made over to the next ball; S29 ties keys 2 and 3 and S30 keys 1 and 4.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, S_AWARDS, S_CARDS),
		mechanism(
			"mechanism.playmate-targets", "Five Playmate targets", "other", [], [sid(29), sid(28), sid(27), sid(26), sid(25)],
			"Five white stand-up targets down the left side, March (switch 29) at the top, then May (28), January (27), July (26) and September (25). Each lights the first time it is hit and then scores 500 and advances the bonus. "
			"The fifth puts the five out and lights the rollover button (25), with E.B. ARROW (57) for the first set and SPECIAL ARROW (41) for the second; the rollover button's mechanism says what the button then awards.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, S_AWARDS, S_CARDS, part="ASE-2911-20"),
		mechanism(
			"mechanism.rollover-button", "Arrow rollover button", "other", [], [sid(30)],
			"A star rollover button in the upper left that advances the bonus by one step and collects the extra ball or the special that the Playmates light it for. " + AWARD_RULE
			+ " The instruction card on the apron gives the same 20,000 for the extra ball and 50,000 for the special.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, S_AWARDS, S_CARDS),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other", [did(9), did(10), did(11)], [sid(40), sid(39), sid(38)],
			"Two bumpers in the upper middle (left and right) and one below them in the centre (bottom). Each skirt switch makes the ROM fire its own coil: 40 fires 9, 39 fires 10 and 38 fires 11. Their caps are lit by the general illumination, not by a lamp output; the general operation page gives 10 points for a bumper that is not lit, but it also describes a spinner, which this game does not have.",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.slingshots", "Two slingshots", "other", [did(12), did(14)], [sid(37), sid(36)],
			"The pair above the flippers. Each has two leaf switches behind its rubber, one at each side of the kicker's arm, wired in parallel: switch 37 makes the ROM fire the left slingshot (12) and switch 36 the right (14).",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.flippers", "Two flippers", "other", ["device.left-flipper", "device.right-flipper", did(19)],
			["switch.left-flipper-button", "switch.right-flipper-button"],
			"Two lower flippers. Each cabinet button fires its flipper through a contact of the K1 relay (public 19), which the ROM raises from game start to game over and drops on a tilt. "
			"Figure II lists the flipper-and-shaft subassembly as ASE-2214-24, quantity two.",
			S_MANUAL, S_SCHEMATICS, S_SCRIPT, S_RUNTIME, S_IPDB),
	]


def relationships() -> list[dict]:
	items = [
		("rel.left-slingshot", "direct", sid(37), did(12)),
		("rel.right-slingshot", "direct", sid(36), did(14)),
		("rel.left-thumper-bumper", "direct", sid(40), did(9)),
		("rel.right-thumper-bumper", "direct", sid(39), did(10)),
		("rel.bottom-thumper-bumper", "direct", sid(38), did(11)),
		("rel.playboy-grotto", "pulse", sid(32), did(8)),
		("rel.outhole", "pulse", sid(8), did(7)),
		("rel.left-flipper", "relay_gated", "switch.left-flipper-button", "device.left-flipper"),
		("rel.right-flipper", "relay_gated", "switch.right-flipper-button", "device.right-flipper"),
	]
	return [{"id": rid, "kind": kind, "source": source, "destination": destination, "provenance": prov("validated", S_MANUAL, S_RUNTIME)} for rid, kind, source, destination in items]


def displays() -> list[dict]:
	refs = (S_CORE, S_MANUAL, S_RUNTIME)
	items = []
	for number, start in enumerate((2, 10, 18, 26), start=1):
		items.append({
			"id": f"display.player-{number}-score", "label": f"Player {number} score, six digits", "kind": "segment",
			"controller_index": number - 1, "segment_start": start, "width": 6,
			"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
		})
	items.append({
		"id": "display.credits", "label": "Credits, two digits", "kind": "segment", "controller_index": 4, "segment_start": 35, "width": 2,
		"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})
	items.append({
		"id": "display.ball-in-play-match", "label": "Match and ball in play, two digits", "kind": "segment", "controller_index": 5, "segment_start": 38, "width": 2,
		"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})
	return items


SAME_BEHAVIOUR = (
	"In the retained runs it fires the same eleven solenoid-test outputs in the same order as playboy, publishes the same sixty lamps and thirteen solenoid addresses, lights the same six N/U lamps only in the lamp test "
	"and fires the same solenoids for the same gameplay stimuli."
)


def drivers() -> list[dict]:
	seven = [
		{"target": f"display.player-{number}-score", "segment_start": start, "width": 7, "provenance": prov("validated", S_CORE, S_RUNTIME)}
		for number, start in enumerate((1, 9, 17, 25), start=1)
	]
	return [
		{"id": "playboy", "description": "Playboy", "year": "1978", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The 1978 production ROM set (743-14_1.716, 743-12_2.716, U6 720-30_6.716, sound 729-18_3.123) and the reference for this definition: GEN_BY35, six-digit displays (dispBy6), FLIP_SW(FLIP_L), lampCol 0, sound board SNDBRD_BY32."},
		{"id": "playboyb", "clone_of": "playboy", "description": "Playboy (7-digit conversion rev. 20)", "year": "2004", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "compatible",
		 "variant_notes": (
			 "A Bally/Oliver conversion ROM (one 2732 game ROM play2732.u2 and the U6 3032d7.bin, the same sound ROM) that widens the four player displays to seven digits (dispBy7); it needs seven-digit display hardware and otherwise drives the same machine. "
			 "The catalog dates it 2004 and pinned driver.c's comment 05/05. " + SAME_BEHAVIOUR + " It shows the same forty switches in the switch test. The known-working script runs this driver."
		 ),
		 "display_overrides": seven},
		{"id": "playboyc", "clone_of": "playboy", "description": "Playboy (Free Play rev. 3)", "year": "2008", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A Bally/Oliver free-play firmware (play2732.u2 with the U6 strekc.u6, the same sound ROM) on the standard six-digit displays; it changes firmware only. " + SAME_BEHAVIOUR},
		{"id": "playboyd", "clone_of": "playboy", "description": "Playboy (/10 Scoring Free Play)", "year": "2008", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A Bally/Oliver free-play firmware with scores divided by ten (play2732.u2 with the U6 strekd.u6, the same sound ROM) on the standard six-digit displays; it changes firmware only. " + SAME_BEHAVIOUR},
		{"id": "sexygirl", "clone_of": "playboy", "description": "Sexy Girl", "year": "1980", "manufacturer": "Arkon (Germany)", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": (
			 "Arkon's 1980 conversion kit (IPDB 2106): a wired playfield with the Playboy layout, a new backglass and a projector that shows a pin-up picture on a screen in the playfield. "
			 "Pinned PinMAME loads the Playboy production ROMs and sound ROM with the same CRCs under this name, with the same GEN_BY35, dispBy6, FLIP_SW(FLIP_L) and SNDBRD_BY32, so the driver runs this machine's firmware unchanged. "
			 "The kit's own EPROMs, which IPDB says need an unusual MPU jumper setting, are not what PinMAME runs, and nothing retained describes how the projector is driven; this record does not cover the projector."
		 )},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		path = ROOT / EXCERPT_DIR / f"{item['name']}.md"
		entry = {
			"id": f"excerpt.playboy.{item['name']}",
			"locator": item["locator"],
			"path": f"{EXCERPT_DIR}/{item['name']}.md",
			"sha256": file_sha256(path),
			"method": item.get("method", "manual"),
			"transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"),
			"reviewed": True,
		}
		if item.get("image_derivation"):
			image = ROOT / EXCERPT_DIR / f"{item['name']}.webp"
			entry["image"] = f"{EXCERPT_DIR}/{item['name']}.webp"
			entry["image_sha256"] = file_sha256(image)
			entry["image_derivation"] = item["image_derivation"]
		entries.append(entry)
	return entries


def sources() -> list[dict]:
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries playboy, playboyb, playboyc, playboyd and sexygirl (each a clone of playboy); acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 18-27 (dispBy6 and dispBy7 layouts), 380-414 (playboy, playboyb, playboyc and playboyd: INITGAME GEN_BY35, FLIP_SW(FLIP_L), lampCol 0, SNDBRD_BY32; playboyb dispBy7; their ROM sets) "
			 "and 1852-1862 (sexygirl: the same INITGAME and the playboy ROM CRCs); src/wpc/driver.c lines 100 and 186-189 (the five drivers and their date comments); src/wpc/by35.c (PIA handlers, by35_lampStrobe, core_updateSw(core_getSol(19)), and lines 477-481: switch -6 drives the CPU NMI line, the LISY build reading S33 for it, and switch -5 is passed to sndbrd_0_diag); "
			 "src/wpc/by35snd.c lines 88-90 (by32Intf, whose diag handler is NULL); src/wpc/sndbrd.c lines 81-85 (sndbrd_diag calls the handler only when it is set) and src/wpc/sndbrd.h line 50 (the handler's place in sndbrdIntf); "
			 "src/wpc/core.c lines 1793-1870 (core_updateSw: the flipper column, FLIP_SWL/FLIP_SWR copied into the game matrix only for FLIP_SWNO, the synthetic flipper outputs raised from the lower button bits while the enable is up, "
			 "every other column bit kept as written), lines 2832-2838 (flipMask: the lower button bits, plus the upper and end-of-stroke bits only for FLIP_UL/FLIP_UR or FLIP_EOS) "
			 "and line 2208 (core_swSeq2m: public = matrix index - 7); src/wpc/core.h line 332 (CORE_FLIPPERSWCOL 11), lines 351-358 (the eight flipper-column bits) and sLRFlip 46, sLLFlip 48. acquired_at is the pinned revision's commit time"
		 ),
		 "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
		 "rights": (
			 "The pinned LICENSE puts files whose first line reads \"// license:BSD-3-Clause\" under the 3-Clause BSD License and leaves every other file under the inherited old MAME license. "
			 "Of the files cited here by35.c, by35games.c and by35snd.c carry that marker; core.c, core.h, driver.c, sndbrd.c and sndbrd.h do not."
		 )},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by35 as last changed at the revision given: public ranges for switches (-7..-5, 1..48, 81..88), option switches 1..32, solenoids 1..15, 17..20 and 45..48, and lamps; momentary address = selector + 1, continuous outputs at 17-20, the synthetic flipper pairs 45/46 and 47/48",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1823", "acquired_at": "2026-12-04T10:13:24Z",
		 "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb-1823-machine-page.html",
		 "locator": (
			 "IPDB machine id 1823: Playboy, Bally Manufacturing Corporation, project date December 9, 1976, manufactured December 1978, model number 1116-E, MPU Bally AS-2518-35, 18,250 units; "
			 "notable features 'Flippers (2), Pop bumpers (3), Slingshots (2), Standup targets (6), 5-bank drop targets (1), Star rollover (1), Upper left kickback lane (the Grotto)'; design Jim Patla, art Paul Faris; "
			 "documentation: the English manual and the schematics this record cites. Retained as saved from the page (47,187 bytes)."
		 ),
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is the page only, kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_IPDB_2106, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2106", "acquired_at": "2026-12-04T10:13:30Z",
		 "sha256": IPDB_2106_PAGE_SHA, "original_filename": "ipdb-2106-sexy-girl-page.html",
		 "locator": (
			 "IPDB machine id 2106: Sexy Girl, Arkon Automaten GmbH of Frankfurt, manufactured December 1980, MPU Bally AS-2518-35, conversion kit; its notes give the playfield layout as identical to Bally's 1978 Playboy and list the kit "
			 "(wired playfield, backglass, projector, film cartridge and instruction manual). Retained as saved from the page (42,992 bytes)."
		 ),
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is the page only, kept locally for curation", "excerpts": excerpt_entries(S_IPDB_2106)},
		{"id": S_MANUAL, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/bally.playboy.1978/ipdb-1823/Bally_1978_Playboy_Manual.pdf",
		 "sha256": MANUAL_SHA, "original_filename": "Bally_1978_Playboy_Manual.pdf", "source_id": "ipdb.1823", "acquired_at": "2026-12-04T10:12:04Z",
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 "34-page image-only scan of the Bally game #1116-E Playboy installation and general game operation instructions (IPDB file Bally_1978_Playboy_Manual.pdf, 11,448,233 bytes, https://www.ipdb.org/files/1823/Bally_1978_Playboy_Manual.pdf). "
			 "PDF pages 4-8: installation, general operation, bookkeeping, feature operation and scoring; 9-12: game adjustments; 13: Figure II parts lists; 18: self diagnostic test; 21: solenoid and switch identification; "
			 "22: Figure V switch and solenoid locations; 23-24: assembly adjustments and parts list."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		{"id": S_SCHEMATICS, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/bally.playboy.1978/ipdb-1823/Bally_1978_Playboy_Schematics.pdf",
		 "sha256": SCHEMATICS_SHA, "original_filename": "Bally_1978_Playboy_Schematics.pdf", "source_id": "ipdb.1823", "acquired_at": "2026-12-04T10:12:14Z",
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 "9-page image-only scan of the Bally game #1116-E Playboy schematics, a set that includes reused sheets titled for other games, among them the cabinet wiring sheet W-1186-5c (1112-E) (IPDB file Bally_1978_Playboy_Schematics.pdf, 14,788,685 bytes, https://www.ipdb.org/files/1823/Bally_1978_Playboy_Schematics.pdf). "
			 "PDF page 2: A5 lamp driver W-1182-11c; 3: A3 solenoid driver and voltage regulator W-1183-11c; 5: power transformer module W-1185-1c; 6: cabinet wiring W-1186-5c; 7: plug connectors W-1187-7c; 8: switch matrix and playfield wiring W-1192-7c."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_SCHEMATICS)},
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/playboy-1978/library/Bally.vbs",
		 "sha256": BALLY_VBS_SHA, "acquired_at": "2026-12-04T10:27:25Z",
		 "locator": f"Bally.vbs (header 'Last Updated in VBS v3.61') and core.vbs (SHA-256 {CORE_VBS_SHA}), the VPinMAME libraries the table loads, copied from the local VPinMAME scripts folder: cabinet-switch constants, flipper key handlers and the flipper solenoid constants.",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/Playboy%20%28Bally%201978%29.vbs",
		 "revision": SCRIPT_REVISION, "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": SCRIPT_COMMITTED_AT,
		 "locator": (
			 "Playboy (Bally 1978).vbs (4,069 lines), HiRez00 and Apophis's 2023 VPX table script: cGameName playboyb, SolCallback and flipper callbacks, the outhole and Grotto ball stacks, the drop target bank, "
			 "switch handlers and the playfield lamp list. acquired_at is the pinned corpus revision's commit time. The retained table's embedded script has the same 4,069 lines and equals this file except for whitespace."
		 ),
		 "license": "NOASSERTION", "attribution": "HiRez00, Apophis and vpxtable_scripts contributors", "excerpts": excerpt_entries(S_SCRIPT)},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/playboy-1978/source/Playboy (Bally 1978).vpx",
		 "sha256": SEED["table_sha256"], "original_filename": "Playboy (Bally 1978).vpx", "known_working": True, "acquired_at": TABLE_ACQUIRED_AT,
		 "locator": (
			 f"HiRez00 and Apophis's table, version 5.0, the edit its description calls \"mods as of 8-25\" (saved 2025-08-27), copied from the local table library; vpxtool git:v0.33.3 extraction, canonical manifest {SEED['extraction_manifest_sha256']}. "
			 f"Playfield bounds left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}, so normalized coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g}. "
			 "Its objects are frozen in tools/seeds/bally/playboy-1978-spatial.json, and its playfield picture, images/pf.png, is a retouched picture of a whole bare board that fills the bounds and serves as the frame of the photo register; acquired_at is when the copy was retained."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "HiRez00, Apophis, Teisen, DGrimmReaper and HauntFreaks", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": "internal:tools/seeds/bally/playboy-1978-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH), "acquired_at": CALLOUTS_ACQUIRED_AT,
		 "locator": (
			 "2026-12-04 factory location-drawing callout check of the manual's Figure V (PDF 22, printed 18), switch circles and solenoid squares checked as two pages of one render: every number transcribed independently on gridded tiles of the retained render, "
			 "per-page control and callout fits; a callout within 0.07 normalized of a placement under both fits supports it (tools/drawing_callouts.py). Reads and overlays are retained under review-artifacts with a pinned manifest; acquired_at is when that manifest was written."
		 ),
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors", "rights": "NOASSERTION"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": RUNTIME_MANIFEST_AT,
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the solenoid test of playboy, playboyb, playboyc and playboyd paired with its displayed numbers, the switch test over all forty-eight matrix addresses on playboy and playboyb, and gameplay probes of all four and a tilt probe of playboy. Raw runs, scenarios and hashes are listed in the summary; acquired_at is the time its retained run manifest was written.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_AWARDS, "kind": "runtime_scenario", "uri": f"internal:{AWARDS_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / AWARDS_SUMMARY), "acquired_at": AWARDS_MANIFEST_AT,
		 "locator": "Pinned LibPinMAME harness runs of playboy from empty NVRAM: the rollover button lit for the extra ball and for the special under all eight settings of S14, S15 and S31, and one run that steps the bonus from 1K to 28K and completes the five keys four times. acquired_at is the time the retained run manifest was written.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		*({"id": source, "kind": "human_review", "uri": f"https://www.ipdb.org/images/1823/{filename}", "sha256": digest, "original_filename": filename, "source_id": "ipdb.1823", "acquired_at": acquired,
		   "locator": f"{locator} Retained as external:pinmame-manuals/by-machine/bally.playboy.1978/ipdb-1823/{filename}.",
		   "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Internet Pinball Database picture contributor",
		   **({"excerpts": excerpt_entries(source)} if source == S_CARDS else {})}
		  for source, (filename, digest, acquired, locator) in IPDB_PICTURES.items()),
		*({"id": f"photo.playboy.{page}", "kind": "human_review", "uri": f"{TOPIC}{topic}", "sha256": digest, "original_filename": filename, "acquired_at": acquired,
		   "locator": f"{locator}. Retained as external:pinmame-manuals/{PINSIDE}/{filename}.",
		   "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor"}
		  for page, (filename, digest, topic, acquired, locator) in PINSIDE_PHOTOS.items()),
	]



def apply_callouts(definition: dict) -> dict:
	"""Compare the placements with the callouts of Figure V: an agreeing one is a second check, any other is only stated."""
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	for device in (*definition["inputs"], *definition["outputs"]):
		sentences = []
		for item in (device.get("spatial") or {}).get("placements") or []:
			decision = decisions["placements"].get(item["id"])
			if decision is None:
				continue
			worst = max(decision["control_offset"], decision["callout_offset"])
			if decision["agrees"]:
				item["provenance"]["source_refs"].append(S_CALLOUTS)
				BOARD.checks[item["id"]].append(f"Figure V, callout {decision['label']}")
			else:
				sentences.append(f"Figure V prints callout {decision['label']} {worst:.3f} from there, farther than the {seed['limit']} its check allows, so the photographs and not the drawing place it.")
		if sentences:
			device["physical"]["notes"] += " " + " ".join(sentences)
	return decisions


def build_definition() -> dict:
	definition = _build_definition()
	apply_callouts(definition)
	placed = {item["id"] for device in (*definition["inputs"], *definition["outputs"]) for item in (device.get("spatial") or {}).get("placements") or []}
	if placed != set(BOARD.checks):
		raise SystemExit(f"placements without a check: {sorted(placed ^ set(BOARD.checks))}")
	return definition


def _build_definition() -> dict:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Playboy", "manufacturer": "Bally", "year": 1978, "kind": "physical_pinball",
			"ipdb_id": 1823, "opdb_id": "GrkOB-MJVvl",
			"playfield": {"width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx", "provenance": prov("validated", S_TABLE)},
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
				"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "display_inventory": "validated",
				"spatial_placement": "validated",
			},
		},
		"controller": {"platform": "pinmame.by35", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": "knowledge/bally/playboy-1978.md", "status": "complete"},
		"conflicts": [],
	}


def build_report(definition: dict) -> tuple[dict, str]:
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	not_applicable_counts: dict[str, int] = {}
	unplaced, rows = [], []
	for device in (*definition["inputs"], *definition["outputs"]):
		spatial = device.get("spatial")
		if spatial is None:
			if device.get("availability") == "used":
				unplaced.append(device["id"])
		elif spatial["status"] == "not_applicable":
			not_applicable_counts[spatial["reason"]] = not_applicable_counts.get(spatial["reason"], 0) + 1
		else:
			rows += [{"device_id": device["id"], "placement_id": item["id"], "x": item["x"], "y": item["y"], "status": item["provenance"]["status"], "checks": BOARD.checks[item["id"]]} for item in spatial["placements"]]
	by_status = {status: sum(row["status"] == status for row in rows) for status in sorted({row["status"] for row in rows})}
	summary = drawing_callouts.summary(seed, decisions, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH))
	register, cameras = BOARD.openings, BOARD.raised
	extrapolated = {name: item["extrapolation"] for name, item in register["positions"].items() if "extrapolation" in item}
	report = {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": definition["coverage"]["status"],
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"] + " Objects are frozen in tools/seeds/bally/playboy-1978-spatial.json. An opening is its pixel on the table's picture of the bare board divided by the picture's size, or on a photograph by that photograph's fit, rounded to three places.",
		"source_hashes": {
			"vpx_table_sha256": SEED["table_sha256"],
			"extraction_manifest_sha256": SEED["extraction_manifest_sha256"],
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(REGISTER_SEED_PATH),
			"camera_seed_sha256": file_sha256(CAMERA_SEED_PATH),
			"callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH),
			"manual_sha256": MANUAL_SHA,
			"schematics_sha256": SCHEMATICS_SHA,
			"script_sha256": SCRIPT_SHA,
			"pinside_manifest_sha256": PINSIDE_MANIFEST,
		},
		"retained_evidence": {
			"vpx_table": "external:pinmame-vpx-sources/bally/playboy-1978/source/Playboy (Bally 1978).vpx",
			"extraction_manifest": "external:pinmame-vpx-sources/bally/playboy-1978/extracted-vpxtool/manifest.json",
			"extraction_inventory": SEED["extraction_inventory"],
			"photographs": f"external:pinmame-manuals/{PINSIDE}/manifest.json",
			"callout_artifacts_manifest": "external:pinmame-review-artifacts/playboy-1978/callout-check/manifest.json",
			"callout_render": "external:pinmame-manuals/by-machine/bally.playboy.1978/callout-renders/figure-v-pdf-22.png",
		},
		"placement_status_counts": by_status,
		"not_applicable_counts": dict(sorted(not_applicable_counts.items())),
		"placements": rows,
		"photo_register": {"seed": REGISTER_SEED_PATH.relative_to(ROOT).as_posix(), "read_by": BOARD.register["read_by"], **register},
		"photo_cameras": {"seed": CAMERA_SEED_PATH.relative_to(ROOT).as_posix(), "read_by": BOARD.cameras["read_by"], **cameras},
		"projections": [{"devices": ["device.drop-target-reset"], "onto": "slot-drop-targets", "disclosure": "The reset coil is placed at the middle of the bank it lifts; the coil itself hangs elsewhere below the board."}],
		"unconfirmed_readings": {"parts": {"drop-bank-reset-coil": BOARD.coil}, "retained": DROP_BANK_READS, "manifest_sha256": DROP_BANK_READS_MANIFEST},
		"general_illumination": {"device": "gi.general-illumination", "sockets": GI_SOCKETS},
		"callout_check": summary,
		"script_binding_defects": [
			{"devices": ["switch.bottom-thumper-bumper", "switch.right-thumper-bumper"], "defect": "Bumper2_Hit (upper right bumper) pulses 38 and Bumper1_Hit (bottom bumper) pulses 39; Figure V, the playfield sheet and the ROM's coil responses put 38 at the bottom bumper and 39 at the upper right, so the placements follow the machine"},
		],
		"unplaced_physical_devices": unplaced,
		"unresolved": [],
	}
	holes = register["open_holes"]
	lines = [
		"# Playboy (Bally 1978) spatial audit",
		"",
		f"Coverage: **{definition['coverage']['status']}**. {len(rows)} placements, all validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records "
		f"({', '.join(f'{count} {reason}' for reason, count in sorted(not_applicable_counts.items()))}).",
		"",
		"## Coordinate frame",
		"",
		f"The frame is the retained `Playboy (Bally 1978).vpx` (HiRez00 and Apophis, version 5.0, saved 2025-08-27) at SHA-256 `{SEED['table_sha256']}`, bounds "
		f"`left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}`: a table object is x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places. "
		f"It was extracted with vpxtool into `extracted-vpxtool` ({SEED['extraction_inventory']['files']:,} files, {SEED['extraction_inventory']['bytes']:,} bytes), whose `manifest.json` has the canonical digest `{SEED['extraction_manifest_sha256']}`. "
		"Its embedded script equals the pinned known-working script except for whitespace. The table's playfield picture is a retouched picture of a whole bare board and fills the bounds, so an opening on it is its pixel divided by the picture's size.",
		"",
		"Photographs of real boards, bare and with their parts, are registered to that frame by the lamp inserts, lane slots and round openings they share with it. "
		"Every placement is an object of the table that lies within 0.02 of its opening, or the opening itself; each opening is read on at least one photograph besides the one that gives its position. " + BOARD.register["read_by"],
		"",
		"## Fits of the photographs",
		"",
		"| Photograph | Board | Controls | Largest offset | Largest offset when left out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| {name} | {BOARD.register['pages'][name].get('board', '')} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for name, page in register["pages"].items() if page["controls"]),
		"",
		"## Evidence decisions",
		"",
		"- The table's walls for the five Playmate targets stand at their faces, about 0.023 to the right of the slots in the board. The placements are the slots. A label on one restored board names the switches from the front, SW25 to SW28, which confirms the order.",
		"- Each slingshot has two leaf switches, in the inner round openings beside the kicker's arm. The outer round openings hold bulbs of the general illumination.",
		"- The Grotto opening has a narrow rear part, in which the leaf switch 32 stands, and a wide front part above the bracket of the kicker 8.",
		"- The rebound switch 33 is the blade behind the drop targets; it stands through the stem of the T-shaped opening behind the bank.",
		f"- The reset coil is placed at the middle of the drop target bank it lifts, read on five views of bare boards. That is a projection: the coil itself hangs elsewhere below the board. {coil_reading(BOARD.coil)}",
		"- Of the three contacts on public 7 only the panel tilt is on the playfield assembly. Its weighted leaf switch hangs from a bracket to the right of the outhole; the placement is the bracket's front screw, because the weight itself lies outside the controls of the camera views.",
		"- The outhole switch and the outhole kicker share the middle of the outhole cut-out.",
		f"- The general illumination has {len(GI_SOCKETS)} bulbs on the playfield: nineteen in round openings, four beside the slingshots and three in the bumpers.",
		"- The script crosses two bumper handlers: Bumper2_Hit, the upper right bumper, pulses 38 and Bumper1_Hit, the bottom bumper, pulses 39. "
		"Figure V, the playfield sheet and the ROM's responses (coil 11 for 38, coil 10 for 39) place 38 at the bottom and 39 at the upper right, so the placements follow the machine and the defect is stated on both switches.",
		f"- Figure V is a second check only. Of the {summary['checked']} placements whose number it prints on or beside the part, {summary['validated']} lie within {decisions['limit']} of it under both fits. The other callouts lie farther off, and the drawing has only two flipper pivots and three bumper rings to be fitted by.",
		"",
		"## Openings outside the controls of a photograph",
		"",
		"Each is claimed on photographs of two different boards, whose fits predict the outermost controls when those are left out:",
		"",
		*(f"- `{name}`: the boards agree within {claim['disagreement']}; {playfield_register.extrapolation_figures(claim)}." for name, claim in sorted(extrapolated.items())),
		"",
		"## Openings of the board",
		"",
		f"A reader listed the open holes and slots of the bare board that are not inserts, {len(holes)} in all. Those that are no position of the register:",
		"",
		*(f"- ({hole['x']}, {hole['y']}): {hole['part']}." for hole in holes if "part" in hole),
		"",
		"| Opening | x | y | Offsets of the checks |",
		"| --- | ---: | ---: | --- |",
		*(f"| {name} | {item['x']} | {item['y']} | {', '.join('%s %s' % (check.get('page', check.get('object')), check['offset']) for check in item['checks'])} |" for name, item in register["positions"].items()),
		"",
		"## The coil below the board",
		"",
		"| Photograph | Controls | RMS (pixels) | Largest (pixels) |",
		"| --- | ---: | ---: | ---: |",
		*(f"| {name} | {photo['controls']} | {photo['rms_pixels']} | {photo['largest_pixels']} |" for name, photo in cameras["photos"].items()),
		"",
		"| Part | x | y | Height (table units) | Photographs | Largest miss (pixels) |",
		"| --- | ---: | ---: | ---: | ---: | ---: |",
		*(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} |" for name, part in cameras["parts"].items()),
		"",
		"The focal lengths that the controls of each photograph allow, in lengths of its long side:",
		"",
		"| Photograph | Shortest | Longest |",
		"| --- | ---: | ---: |",
		*(f"| {name} | {low} | {high} |" for name, (low, high) in BOARD.coil["focal_lengths_in_long_sides"].items()),
		"",
		"## Objects not used",
		"",
		"The table excerpt `evidence/excerpts/bally.playboy.1978/vpx-table.md` lists them: the Grotto's visible wire rollover Trigger001 (sound only), the flipper helpers, the BallRelease kicker, the G.I. and back glass player lights, and the drop and stand-up target animation parts.",
		"",
	]
	return report, chr(10).join(lines)


def build_knowledge() -> str:
	return KNOWLEDGE_SOURCE_PATH.read_text(encoding="utf-8")


def shown(path: Path) -> str:
	"""A path for the console: repository-relative when it lies inside the repository."""
	try:
		return path.resolve().relative_to(ROOT.resolve()).as_posix()
	except ValueError:
		return str(path)


def inside(path: Path, directory: Path) -> bool:
	try:
		path.resolve().relative_to(directory.resolve())
	except ValueError:
		return False
	return True


def author_ready_refusal(status: str, explicit: Path | None, target: Path, definition: bytes, writing: bool, others: tuple[tuple[str, Path], ...] = ()) -> str | None:
	"""Why this run must not touch the author-ready tree, or None.

	Checked before anything is written or removed. A build that is not author ready never replaces,
	removes or shadows an author-ready definition: demoting one is a reviewed change, never a side
	effect of regeneration. An explicit ``--definition`` exists for test copies and may never point
	into ``machines/author-ready/``, and neither may the knowledge note or either report. Even an author-ready build refuses to overwrite an author-ready
	definition whose bytes differ from what it would write.
	"""
	if status != "author_ready" and AUTHOR_READY_PATH.exists():
		return (
			f"refusing: this build is {status}, but an author-ready definition exists at {shown(AUTHOR_READY_PATH)}; "
			"demote it through a reviewed change instead of regenerating over it"
		)
	if explicit is not None and inside(explicit, AUTHOR_READY_DIR):
		return f"refusing: --definition {shown(explicit)} points into {shown(AUTHOR_READY_DIR)}; use a copy outside the author-ready tree"
	for option, path in others:
		if inside(path, AUTHOR_READY_DIR):
			return f"refusing: {option} {shown(path)} points into {shown(AUTHOR_READY_DIR)}; it never writes into the author-ready tree"
	if writing and status == "author_ready" and target.exists() and target.read_bytes() != definition:
		return f"refusing to overwrite a changed author-ready definition: {shown(target)}"
	return None


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=None, help="definition path to check or write instead of the one its coverage status names (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	args = parser.parse_args()
	built = build_definition()
	status = built["coverage"]["status"]
	named = AUTHOR_READY_PATH if status == "author_ready" else PARTIAL_PATH
	target = args.definition or named
	definition = canonical_bytes(built)
	others = (("--knowledge", args.knowledge), ("--report-json", args.report_json), ("--report-md", args.report_md))
	refusal = author_ready_refusal(status, args.definition, target, definition, writing=args.regenerate, others=others)
	if refusal:
		print(refusal, file=sys.stderr)
		return 2
	note = build_knowledge().encode("utf-8")
	report, report_md = build_report(built)
	outputs = ((target, definition), (args.knowledge, note), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")))
	# Only a promotion retires the other status's file, and only the partial one: nothing here ever removes an author-ready definition.
	stale = PARTIAL_PATH if status == "author_ready" and args.definition is None else None
	if args.check:
		drifted = stale is not None and stale.exists()
		if drifted:
			print(f"stale partial definition beside the author-ready one: {stale}", file=sys.stderr)
		for path, want in outputs:
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Playboy definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	if stale is not None and stale.exists():
		stale.unlink()
		print(f"removed {shown(stale)}")
	for path, want in outputs:
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(want)
		print(f"wrote {shown(path)}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
