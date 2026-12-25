"""Firepower II (1983) placements: the photo register over the 1.1 table's playfield picture."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.firepower-ii.1983"
EXCERPT = Path("evidence/excerpts/williams.firepower-ii.1983/spatial-method.md")
EXCERPT_SHA = "06e06109e224ed11c121688a7d6fefb3ced88595c3364fd23de99ec715f69ffb"
TABLE = "geometry.firepower-ii-1-1"
SCRIPT = "script.firepower-ii-embedded-1-1"
MANUAL = "manual.firepower-ii"
PHOTOS = "photos.firepower-ii"
PICTURES = ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.firepower-ii.1983/photos/pinside"), "c9e010c8463ac86c16ab42337b4e1ee1816b6409254f9a82a98ef380c79f3e2c")
TILT_READS = ("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("williams.firepower-ii.1983/photo-reads-tilt"), "26345b760c9fa233ea4b9437714c28630aec35da0eb1dc852430c3789be761d0")

TARGETS = tuple(range(25, 34))
LANES = (*range(34, 40), 45, 46)
# Leaf switches measured at the hole in the board behind which they stand.
WIRE_SWITCHES = (14, 15, 18, 19)
REBOUNDS = (16, 17, 20, 22)
# Jet bumper in the table -> its number for scoring switch and lamp; the coil is 22 less.
BUMPERS = {"Bumper1": 43, "Bumper2": 42, "Bumper3": 44, "Bumper4": 41}
INSERT_LAMPS = (*range(6, 40), *range(45, 61))
ILLUMINATION = tuple(f"gi-{n:02d}" for n in range(1, 23))
JET_COILS = {41: 19, 42: 20, 43: 21, 44: 22}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {}
	plan.update({("switch", n): f"sw{n}" for n in (12, 23, 24, *TARGETS, *LANES)})
	plan.update({("switch", n): f"contact-{n}" for n in (*WIRE_SWITCHES, *REBOUNDS, 40)})
	plan.update({("switch", 9): "outhole", ("switch", 10): "ramp-first-ball", ("switch", 11): "ramp-second-ball", ("switch", 47): "left-kicker", ("switch", 48): "right-kicker", ("switch", 49): "playfield-tilt"})
	for name, number in BUMPERS.items():
		plan.update({("switch", number): name, ("lamp", number): name, ("solenoid", JET_COILS[number]): name})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 2): "ramp-first-ball", ("solenoid", 3): "sw23", ("solenoid", 4): "orbit-flash", ("solenoid", 11): ILLUMINATION, ("solenoid", 17): "left-kicker", ("solenoid", 18): "right-kicker"})
	return plan


_BUMPER = "the jet bumper's centre"
_KICKER = "the slot of the kicker arm in the board"
_CONTACT = "the hole in the board where the leaf switch stands"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" for n in INSERT_LAMPS},
	**{("lamp", n): _BUMPER for n in BUMPERS.values()},
	**{("switch", n): _BUMPER for n in BUMPERS.values()},
	**{("solenoid", n): _BUMPER for n in JET_COILS.values()},
	("switch", 9): "the left end of the ball ramp's opening, where a drained ball lies on the blade of the leaf switch",
	("solenoid", 1): "the left end of the ball ramp's opening, where the kicker strikes the drained ball; the coil stands beside it",
	("switch", 10): "the right end of the ball ramp's opening, where the first of the two waiting balls lies on the wire of its switch",
	("solenoid", 2): "the right end of the ball ramp's opening, where the thrower strikes the first waiting ball; the coil stands beside it",
	("switch", 11): "the second ball's place in the ball ramp, on the wire of the middle switch",
	("switch", 12): "the slot in the shooter lane through which the wire of the switch reaches the ball",
	("switch", 24): "the slot of the release target in the board",
	**{("switch", n): "the standup target in its slot; its contacts stand below the board" for n in TARGETS},
	**{("switch", n): _CONTACT for n in REBOUNDS},
	("switch", 14): "the hole above the switch at the left end of the cross ramp, under the wire that the ball pushes; the gate itself reaches from there across the ramp",
	("switch", 15): "the hole above the switch at the right end of the cross ramp, under the wire that the ball pushes; the gate itself reaches from there across the ramp",
	("switch", 18): "the hole through which the spinner's crank works its switch below the board; the spinner's blade hangs across the lane beside it",
	("switch", 19): "the hole above the switch of the orbit's entry gate; the gate itself hangs across the lane beside it",
	("switch", 40): "the pivot of the orbit's exit gate, whose hub works the switch below the board; the wire arm that the ball pushes reaches from there across the lane",
	("switch", 47): _KICKER + "; its two leaf switches stand in the round holes at the ends of the slot",
	("switch", 48): _KICKER + "; its two leaf switches stand in the round holes at the ends of the slot",
	("solenoid", 17): _KICKER,
	("solenoid", 18): _KICKER,
	("solenoid", 3): "the saucer that it empties; the coil hangs below the board",
	("switch", 49): "the weight at the end of the leaf switch's long blade, below the board; its contact stack stands about 0.07 of the width to the right and 0.05 of the length nearer the player",
	("solenoid", 4): "the opening in the board under the orbit's arrow insert; the bulb stands in a socket below it",
	("solenoid", 11): "the playfield lamps that the relay switches: 22 holes in the board with a lamp socket. The relay itself is in the backbox",
}
# Parts for which the retained table's script has no object of their own.
UNBOUND = {("switch", 49), ("solenoid", 11)}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Firepower II (Williams 1983)", driver="fpwr2_l2", definition=Path("machines/author-ready/williams/firepower-ii-1983.json"),
	geometry=Path("tools/seeds/williams/firepower-ii-1983-spatial.json"), geometry_sha256="a25b1c131e91ff80db2f7fb3a086f2bcd15f154474781fd95fcaf2a1ddb12198",
	register=Path("tools/seeds/williams/firepower-ii-1983-photo-register.json"), register_sha256="b62eb7dbff546e0b8f208fd4a81b7cbae2f4cb05984ec25726b30c70177cac78",
	table=placements.Table(source=TABLE, folder=Path("williams/firepower-ii-1983/goldchicco-1.1"), filename="FirePower II (Williams 1983) 1.1.vpx",
		sha256="225acbf289239139e069886ebc1c7ba9754905a348ca2aba9f1a3822b1564eeb", size=77561856, manifest_sha256="3331a0e3d69886c1c37f68ee5895469f7352e033611fa0164206e827a9337bc9",
		file_count=1209, byte_count=82666546, script_sha256="7a177b7170ea7113eccd11ba0c8ba232b534dcd92162495dc44b77bfdcf17922", extracted="extracted"),
	frame_picture="which the table draws edge to edge; photographs of two bare boards confirm it",
	page_sources={"photos/pinside/": PHOTOS, "goldchicco-1.1/extracted/": TABLE},
	picture_folders=(PICTURES, TILT_READS), plan=_plan(), projections=PROJECTIONS,
	extra_sources={key: (MANUAL,) if key in UNBOUND else (SCRIPT, MANUAL) for key in _plan()},
	roles={("solenoid", 4): "emitter", ("solenoid", 11): "emitter"})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256}


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	if not (root / EXCERPT).is_file() or placements.sha(root / EXCERPT) != EXCERPT_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {EXCERPT}")
	return placements.read_seeds(GAME, root)


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	return placements.report(GAME, definition, root)


def report_markdown(data: dict[str, Any]) -> str:
	return placements.report_markdown(GAME, data)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	read_seeds(root)
	placements.verify_external(GAME, root, configured_root)
