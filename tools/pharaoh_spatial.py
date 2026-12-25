"""Pharaoh (1981) placements: the photo register over the VR Room 2.0.3 table's two playfield pictures."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.pharaoh.1981"
EXCERPT = Path("evidence/excerpts/williams.pharaoh.1981/spatial-method.md")
EXCERPT_SHA = "5f1e8dedcebee3ea3a0c6f261da3983a32a55a8c73e38346dae7e121bbae7435"
TABLE = "geometry.pharaoh-vr-room-2-0-3"
EMBEDDED = "script.pharaoh-embedded"
MANUAL = "manual.pharaoh-booklet"
DRAWINGS = "manual.pharaoh-drawing-set"
PINSIDE = "photos.pharaoh-pinside"
FOLDERS = {
	"threads": ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.pharaoh.1981/photos/pinside-threads"), "56a6264ec12c7a902ff044cb943e32c52abac9e81f8663f184b5534ba5216d34"),
	"ramp switch": ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.pharaoh.1981/photos/pinside-ramp-switch"), "62031284271df8afcea1b2030e54972f20116740c76fac9153656a75d8a60db3"),
	"ramp switch reads": ("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("pharaoh-1981/photo-reads-ramp-switch"), "4815eeed2f1055930f749ddeca6c69989da2468f4b976e098e243b8dd67fec79"),
	"booklet": ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.pharaoh.1981/register-pages"), "237a7984fe1d10f5f5383dcaf7e235b67b71bf0b832fbafe145bfe3d546cc7bb"),
}

INSERT_LAMPS = (*range(8, 36), 43, *range(46, 65))
DROP_TARGETS = (17, 18, 19, 21, 22, 23, 25, 26, 27, 29, 30, 31)
# The bulbs that each playfield G.I. relay switches, by the position that marks them.
UPPER_GI = tuple(f"gi-upper-{n}" for n in ("rear-center", "beside-target", "below-eject", "kicker", "bracket-front", "bracket-rear-left", "bracket-left"))
LOWER_GI = tuple(f"gi-lower-{n}" for n in ("left-front", "left-rear", "left-lane", "center-left", "center-right", "right-stripes", "right-middle", "right-rear", "left-kicker", "right-kicker"))


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {}
	plan.update({("switch", n): f"sw{n}" for n in (13, 14, 15, 16, 28, 32)})
	plan.update({("switch", n): f"sw{n}p" for n in DROP_TARGETS})
	plan.update({("switch", 20): "upper-kicker", ("switch", 24): "left-kicker", ("switch", 44): "right-kicker", ("switch", 33): "slaves-tomb-slot", ("switch", 34): "Kicker34",
		("switch", 35): "Kicker35", ("switch", 36): "outhole", ("switch", 38): "Slot", ("switch", 39): "ball-ramp-right", ("switch", 40): "shooter-lane", ("switch", 41): "SW41",
		("switch", 42): "playfield-tilt", ("switch", 43): "Kicker43"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("lamp", 44): "lamp-44", ("lamp", 45): ("captive-left", "captive-right")})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 2): "ball-ramp-right", ("solenoid", 4): UPPER_GI, ("solenoid", 5): LOWER_GI, ("solenoid", 6): "slaves-tomb-slot", ("solenoid", 7): "Kicker43",
		("solenoid", 9): "upper-left-bank", ("solenoid", 10): "upper-rear-bank", ("solenoid", 11): "lower-center-bank", ("solenoid", 12): "lower-right-bank", ("solenoid", 13): "Kicker34",
		("solenoid", 14): "Kicker35", ("solenoid", 17): "upper-kicker", ("solenoid", 18): "left-kicker", ("solenoid", 19): "right-kicker", ("solenoid", 21): "MagnetL", ("solenoid", 22): "MagnetR"})
	return plan


_KICKER = "the slot of the kicker arm in the board"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" for n in INSERT_LAMPS},
	("lamp", 44): "the single hole in the board inside the tomb's loop, where its socket stands",
	("lamp", 45): "the two holes in the oval that the captive ball's lane surrounds; each holds one of the two sockets",
	**{("switch", n): "the drop target in its slot; the contact that reads it is on the target bank below the board" for n in DROP_TARGETS},
	**{("switch", n): _KICKER + "; its leaf contacts stand in the holes beside the slot" for n in (20, 24, 44)},
	**{("solenoid", n): _KICKER for n in (17, 18, 19)},
	**{("switch", n): "the slot of the bull's-eye target" for n in (28, 32)},
	**{("switch", n): "the shooter's slot, over which the ball rests; its contact is below the board" for n in (33, 43)},
	("solenoid", 6): "the shooter's slot, through which the coil's arm strikes the ball",
	("solenoid", 7): "the Hidden Tomb Shooter's slot, where the arm of coil 8L30 that this relay switches strikes the ball; Figure 2's leader ends elsewhere, perhaps at the relay itself",
	**{("switch", n): "the eject hole; the contact that senses the ball is on the kicker assembly below it" for n in (34, 35)},
	**{("solenoid", n): "the eject hole that the coil below it empties" for n in (13, 14)},
	("switch", 38): "the body of the switch on the plate below the ramp; its wire lever reaches the ball at the open end of the plate's slot, about 0.03 of the width farther toward the shooter lane",
	("switch", 39): "the shooter end of the ball ramp, where the first ball rests; the switch below the board reaches it with a bent wire",
	("solenoid", 2): "the shooter end of the ball ramp, where the thrower's arm strikes the ball",
	("switch", 36): "the drain end of the long opening below the apron, where a drained ball rests",
	("solenoid", 1): "the outhole, where the coil's arm strikes the ball",
	("switch", 42): "the hole in the front of the board under the apron, at the left, where the tilt hangs",
	**{("solenoid", n): "the middle of the slot of the bank that it resets; the coil hangs below the board" for n in (9, 10, 11, 12)},
	**{("solenoid", n): "the core of the magnet that this relay switches, under its printed emblem; Figure 2's leader ends elsewhere, perhaps at the relay itself" for n in (21, 22)},
	("solenoid", 4): ("the places of the upper board's general illumination that the relay switches, as far as photographs of its underside and of the board without its plastics show them: four sockets in holes and "
		"three brackets above the board, each marked by its fixing screw; the front and the rear left bracket carry two bulbs each, and the bulbs stand a little way from the screw. No source prints a count"),
	("solenoid", 5): "the ten sockets of the lower board's general illumination that the relay switches, as photographs of three undersides show them on one pair of bare wires. No source prints a count",
}
UNSETTLED: dict[placements.Key, str] = {}
GAME = placements.Game(
	machine_id=MACHINE_ID, title="Pharaoh (Williams 1981)", driver="pharo_l2", definition=Path("machines/author-ready/williams/pharaoh-1981.json"),
	geometry=Path("tools/seeds/williams/pharaoh-1981-geometry.json"), geometry_sha256="5d4146c9dc48a6e1e0009b2e78dbaa9864be2f95f60a6f0b2affb1335eb8a6d1",
	register=Path("tools/seeds/williams/pharaoh-1981-photo-register.json"), register_sha256="8f1e17cb256391baf8ada9e3e3fd8733e59382f2b568b765f9c1f1612df29de5",
	table=placements.Table(source=TABLE, folder=Path("williams/pharaoh-1981/vr-room-2.0.3"), filename="Pharaoh (Williams 1981) w VR Room v2.0.3.vpx",
		sha256="a1b6622a73d9d5164c1a3c7f1891e7e198d78c468d75a34a354a7057233d8737", size=94449664, manifest_sha256="7f39b6ab5f11063bd344a7ec5d5aed7a011f10b54478e4016231e0060b47851c",
		file_count=2099, byte_count=126482772, script_sha256="a90ef335d6c998c887b7fa5ad92bca0cad0a5d3bffdfe472e2907e3058d39c7b"),
	frame_picture="a pair of pictures, one for each board, that the table draws on its own bounds and that photographed bare boards confirm",
	page_sources={"photos/pinside-": PINSIDE, "register-pages/booklet-": MANUAL, "vr-room-2.0.3/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=_plan(), projections=PROJECTIONS,
	extra_sources={**{("switch", n): (EMBEDDED,) for n in (13, 14, 15, 16, *DROP_TARGETS, 28, 32, 33, 34, 35, 36, 38, 39, 40, 41, 43)}, **{("lamp", n): (EMBEDDED,) for n in INSERT_LAMPS},
		("lamp", 44): (DRAWINGS,), ("lamp", 45): (DRAWINGS,), ("solenoid", 4): (DRAWINGS,), ("solenoid", 5): (DRAWINGS,)},
	roles={("solenoid", 4): "emitter", ("solenoid", 5): "emitter"}, unsettled=UNSETTLED)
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
