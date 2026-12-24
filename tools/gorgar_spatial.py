"""Gorgar (1979) placements: the photo register over the v1.0 table's scan of a real playfield."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.gorgar.1979"
EXCERPT = Path("evidence/excerpts/williams.gorgar.1979/spatial-method.md")
EXCERPT_SHA = "ab6817ca4b3339f48bdc4e5667b9f3378dfc165bb962246ad3be7749cd68b1ea"
TABLE = "vpx.gorgar-table"
SCRIPT = "vpx.gorgar-script"
RETRO_SCRIPT = "vpx.gorgar-retro-script"
BOOK = "manual.gorgar-booklet"
THREADS = "photos.gorgar-threads"
GALLERY = "photos.gorgar-gallery"
PHOTOS = Path("by-machine/williams.gorgar.1979/photos")
FOLDERS = {
	"threads": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-threads", "22684ded4739f3a88db1b9d1983b645d814e751f969846f3e0fdb88aaa448dc5"),
	"gallery": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-gallery", "9bed51b8ce2433b15cca6cffde9049fbdbc87ff2c0aa46d1f7d39c9808737786"),
}

WINDOWS = {
	1: "shoot-again", 2: "special-left", 3: "special-right", 4: "2x", 5: "3x", 6: "star-left", 7: "star-right",
	**{n + 7: f"n{n}" for n in range(1, 10)}, 18: "n10", 19: "n20", 20: "lane-A", 21: "lane-B", 22: "lane-C", 23: "D", 24: "E",
	**{n + 24: f"sun-{n}" for n in range(1, 5)}, **{n + 28: f"arrow-{n}" for n in range(1, 5)},
	33: "snake-5000", 34: "snake-10000", 35: "snake-20000", 36: "snake-30000", 37: "snake-50000",
	41: "gar-5000", 42: "GOR", 43: "GAR", 44: "eject-10000", 45: "eject-15000", 46: "xtra-ball", 48: "spinner-1000",
}
ROLLOVERS = {10: "slot-left-5000", 11: "slot-left-3000", 26: "slot-A", 27: "slot-B", 28: "slot-C", 34: "slot-right-5000", 35: "slot-right-3000"}
STANDUPS = {13: "hole-23", 16: "hole-21", 17: "hole-16", 24: "hole-7", 25: "hole-5"}
TARGETS = {14: "target-left", 31: "target-right-1", 32: "target-right-2", 33: "target-right-3"}
DROPS = (18, 19, 20, 41, 42, 43)
PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	**{("lamp", n): name for n, name in WINDOWS.items()}, ("lamp", 56): "hole-38",
	**{("switch", n): name for table in (ROLLOVERS, STANDUPS, TARGETS) for n, name in table.items()}, **{("switch", n): f"sw{n}" for n in DROPS},
	("switch", 21): "sw19", ("solenoid", 4): "sw19", ("switch", 44): "sw42", ("solenoid", 3): "sw42", ("switch", 22): "gor-notch", ("switch", 40): "gar-notch",
	("switch", 9): "opening", ("solenoid", 1): "opening", ("switch", 15): "eject-hole", ("solenoid", 2): "eject-hole",
	("switch", 12): "kicker-left", ("solenoid", 20): "kicker-left", ("switch", 36): "kicker-right", ("solenoid", 21): "kicker-right",
	("switch", 37): "bumper-left", ("solenoid", 18): "bumper-left", ("lamp", 39): "bumper-left",
	("switch", 38): "bumper-top-right", ("solenoid", 17): "bumper-top-right", ("lamp", 38): "bumper-top-right",
	("switch", 39): "bumper-bottom", ("solenoid", 19): "bumper-bottom", ("lamp", 40): "bumper-bottom",
	("switch", 23): "magnet-hole", ("solenoid", 5): "magnet-pocket", ("solenoid", 6): ("hole-3", "hole-1"), ("switch", 29): "playfield-tilt", ("switch", 30): "sw30",
}

_BUMPER = "the jet bumper's centre"
_KICKER = "the slot of the kicker arm in the board"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the window; the bulb stands in a socket below it" for n in WINDOWS},
	("lamp", 56): "the bulb hole in the board; the bulb shines through the round window of the apron",
	**{("switch", n): "the slot in the board through which the rollover wire stands" for n in ROLLOVERS},
	**{("switch", n): "the hole in the board behind the rubber, where the leaf switch stands" for n in STANDUPS},
	**{("switch", n): "the opening in the board in which the target stands" for n in TARGETS},
	**{("switch", n): "the raised drop target; the contact that reads it is on the target bank below the board" for n in DROPS},
	**{("switch", n): "the middle target of the bank whose series contact it is" for n in (21, 44)},
	**{("solenoid", n): "the middle target of the bank that it raises" for n in (3, 4)},
	**{("switch", n): "the notch in the board behind the bank's slot, where the leaf switch stands" for n in (22, 40)},
	("switch", 9): "the outhole opening in the board, in which the drained ball rests",
	("solenoid", 1): "the outhole opening in the board, through which the coil below it kicks the ball",
	("switch", 15): "the eject hole; the contact that senses the ball is on the kicker assembly below it",
	("solenoid", 2): "the eject hole that the coil below it empties",
	**{("switch", n): _KICKER + "; its two leaf contacts stand on either side of the slot" for n in (12, 36)},
	**{("solenoid", n): _KICKER for n in (20, 21)},
	**{(group, n): _BUMPER for group, numbers in (("switch", (37, 38, 39)), ("lamp", (38, 39, 40)), ("solenoid", (17, 18, 19))) for n in numbers},
	("switch", 23): "the hole in the board in which the magnet switch stands",
	("solenoid", 5): "the pocket below the snake pit that holds the magnet which this relay grounds; the relay itself, 8L5, sits below the rear left guide at about (0.34, 0.16)",
	("solenoid", 6): "the two bulb holes on either side of the magnet switch hole",
	("switch", 29): "the weighted leaf switch below the board",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Gorgar (Williams 1979)", driver="grgar_l1", definition=Path("machines/author-ready/williams/gorgar-1979.json"),
	geometry=Path("tools/seeds/williams/gorgar-1979-spatial.json"), geometry_sha256="8d215a21de1f39c4394427347d02beedc024ea5f7c804efa2898e83a3de484c8",
	register=Path("tools/seeds/williams/gorgar-1979-photo-register.json"), register_sha256="4caabcaf4b0281915c37d2baff441ef36b6179694b9de55bb4ab1882334b37e1",
	table=placements.Table(source=TABLE, folder=Path("williams/gorgar-1979"), filename="Gorgar (Williams 1979).vpx",
		sha256="0aaa39e3661d041bc0592d03fd49cb0dfc84283ba5968eeb51e28b8d1f12ac13", size=31555584, manifest_sha256="6c8ac9ab13d97dee93b859f48dab3bf72cd72c90d3dcbd81b25914d21b7b001f",
		file_count=541, byte_count=36600579, script_sha256="638ca86386370e717073c702eac367798ae9c15d6493ca9f8ec9689f71312cff", extracted="extracted"),
	page_sources={"photos/pinside-threads/": THREADS, "photos/pinside-gallery/": GALLERY, "ipdb-43263": "ipdb.gorgar-underside", "ipdb-45065": "ipdb.gorgar-stripped",
		"booklet-oriented/": BOOK, "gorgar-1979/extracted/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=PLAN, projections=PROJECTIONS, roles={("solenoid", 6): "emitter"},
	extra_sources={key: ((SCRIPT,) if key not in {("switch", 13), ("switch", 22), ("switch", 24), ("switch", 29), ("lamp", 56)} else (RETRO_SCRIPT,) if key != ("switch", 29) else ()) + (BOOK,) for key in PLAN})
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
