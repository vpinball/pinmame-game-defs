"""Barracora (1981) placements: the photo register over the 3.0.5 table's playfield picture."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.barracora.1981"
EXCERPT = Path("evidence/excerpts/williams.barracora.1981/spatial-method.md")
EXCERPT_SHA = "28c3c401970592f06eaf113233a0db8b7b39528ee41cda3f4d982a4cbd96cf6d"
TABLE = "geometry.barracora-3-0-5"
EMBEDDED = "script.barracora-3-0-5-embedded"
MANUAL = "manual.barracora-booklet"
PINSIDE = "photos.barracora-pinside"
IPDB_IMAGES = "photos.barracora-ipdb"
PHOTOS = Path("by-machine/williams.barracora.1981/photos")
FOLDERS = {
	"gallery": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-gallery", "f7d9f0fba09e2eeabe520608293153f7e3fe86986f81f610173597f98e62692f"),
	"threads": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-threads", "bf1906b9e6fa86296a60b121a47d41d5a2c407564ac3c99a7b2030e32109fe72"),
	"undersides": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-undersides", "664c29c3468e4c88ec0a5ca9283c3f9907aa49d4af7a9ab6f8ce8c38cce5eb41"),
	"ipdb": ("PINMAME_MANUALS_ROOT", PHOTOS / "ipdb-177", "43ec327f937b8155155d63e2d8273d236b060de50bd9dfe125c7073c30cb83af"),
	"handbook": ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.barracora.1981/register-pages"), "1feb5c83efce7e28984fbb7f1db7ef27f02da859664c814a00d406a000b3f263"),
}


INSERT_LAMPS = tuple(range(7, 65))


def _plan() -> dict[placements.Key, str]:
	plan: dict[placements.Key, str] = {}
	plan.update({("switch", n): f"sw{n}" for n in (9, 10, 11, 16, 17, 18, 19, 23, 24, 27, 28, 31, 32, 33)})
	plan.update({("switch", n): f"sw{n}p" for n in range(41, 49)})
	plan.update({("switch", n): f"standup-{n}" for n in (37, 38, 39, 40)})
	plan.update({("switch", 20): "Bumper1", ("switch", 21): "Bumper2", ("switch", 22): "Bumper3", ("switch", 25): "spinner-25", ("switch", 26): "turnaround-gate"})
	plan.update({("switch", 12): "outhole", ("switch", 13): "ball-ramp-left", ("switch", 14): "ball-ramp-center", ("switch", 15): "ball-ramp-right", ("switch", 36): "playfield-tilt"})
	plan.update({("switch", 29): "left-kicker", ("switch", 30): "right-kicker"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("solenoid", n): f"sw{40 + n}p" for n in range(1, 9)})
	plan.update({("solenoid", 9): "three-bank", ("solenoid", 10): "five-bank", ("solenoid", 11): "outhole", ("solenoid", 12): "ball-ramp-thrower", ("solenoid", 13): "sw10", ("solenoid", 14): "sw11",
		("solenoid", 17): "upper-eject-gate", ("solenoid", 18): "Bumper1", ("solenoid", 19): "Bumper2", ("solenoid", 20): "Bumper3", ("solenoid", 21): "left-kicker", ("solenoid", 22): "right-kicker"})
	return plan


_BUMPER = "the jet bumper's centre"
_KICKER = "the slot of the kicker arm in the board"
_STANDUP = "the hole in the board behind the rubber, where the leaf switch stands"
_RAMP = "the wire of the ramp switch where a resting ball presses it, in the long opening below the apron"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" for n in INSERT_LAMPS},
	("switch", 9): "the slanted slot of the lane rollover",
	("switch", 12): "the drain end of the long opening below the apron, where a drained ball rests; the blade of the outhole switch ends 0.03 to 0.04 to its right on two views of one underside and at it on another",
	**{("switch", n): _RAMP for n in (13, 14, 15)},
	**{("switch", n): _BUMPER for n in (20, 21, 22)},
	**{("solenoid", n): _BUMPER for n in (18, 19, 20)},
	("switch", 25): "the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it",
	("switch", 26): "the hole through which the turnaround's wire gate reaches the long leaf switch below the board",
	**{("switch", n): "the slot of the bull's-eye target" for n in (27, 28, 33)},
	**{("switch", n): _KICKER + "; its leaf contacts stand in the two holes beside the slot" for n in (29, 30)},
	**{("solenoid", n): _KICKER for n in (21, 22)},
	**{("switch", n): _STANDUP for n in (37, 38, 40)},
	("switch", 39): "the end of the side arm of the five-target slot, where the standup behind the bank stands",
	**{("switch", n): "the drop target in its slot; the contact that reads it is on the target bank below the board" for n in range(41, 49)},
	**{("solenoid", n): "the target that it raises; the coil hangs below the board" for n in range(1, 9)},
	**{("solenoid", n): "the middle of the slot of the bank that it drops; the coil itself hangs below the board near the player's end of the bank" for n in (9, 10)},
	("solenoid", 11): "the outhole, where the coil's arm strikes the ball; Figure 2 shows the coil itself above the board under the apron, to the right of the outhole",
	("solenoid", 12): "the thrower's arm where it enters the shooter end of the long opening; the coil hangs below the board beside it",
	**{("switch", n): "the eject hole; the contact that senses the ball is on the kicker assembly below it" for n in (10, 11)},
	**{("solenoid", n): "the eject hole that the coil below it empties" for n in (13, 14)},
	("solenoid", 17): "the middle of the bare wood on the lane side of the upper eject hole, where the gate that the coil works hangs; the table's gate is 0.01 away. Photographs of two assembled machines show a flap ending above that wood; they lie outside their own controls there and do not show which of the two covered assemblies beside the hole holds the coil",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Barracora (Williams 1981)", driver="barra_l1", definition=Path("machines/author-ready/williams/barracora-1981.json"),
	geometry=Path("tools/seeds/williams/barracora-1981-spatial.json"), geometry_sha256="d080f5cc20b6b376ab0224ddffcb865d7d52cdfd9f7f2acdc4f677b3d0e5c106",
	register=Path("tools/seeds/williams/barracora-1981-photo-register.json"), register_sha256="57cdf2e106269f0cd1d671af25f985942a60a4879f042a818374d253fb733541",
	table=placements.Table(source=TABLE, folder=Path("williams/barracora-1981/uncle-paulie-3.0.5"), filename="Barracora (Williams 1981) v3.0.5.vpx",
		sha256="b7f6151adf43fdc7d4bc131cee32a13795f826c4a624ffdb32e2d4306ba18059", size=247255040, manifest_sha256="5a7b57cf2443740f94ae2508c9742dfcdc2b1962f5e4da2e7fccfc18c527af04",
		file_count=3124, byte_count=323991790, script_sha256="4b0e394d238170a1b0e74f871c24ca3c1862a15fdff6dfd82f3b095b630b0af9"),
	frame_picture="a drawing that its script says was made from a scan of a reproduction board; the table draws it edge to edge, and three photographed boards confirm it",
	page_sources={"photos/pinside-": PINSIDE, "photos/ipdb-177/": IPDB_IMAGES, "register-pages/handbook-": MANUAL, "uncle-paulie-3.0.5/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=_plan(), projections=PROJECTIONS,
	extra_sources={**{key: (EMBEDDED,) for key in _plan() if key != ("switch", 36)}, ("solenoid", 11): (MANUAL,)})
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
