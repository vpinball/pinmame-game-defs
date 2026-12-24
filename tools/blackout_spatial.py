"""Blackout (1980) placements: the photo register over the SBR34 1.0.1 table's scan of a real playfield."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.blackout.1980"
EXCERPT = Path("evidence/excerpts/williams.blackout.1980/spatial-method.md")
EXCERPT_SHA = "18b66cae83233cfe32564d252c49f1c7f022b5e54426f1bba6306a8c855c1734"
TABLE = "geometry.blackout-sbr34-1-0-1"
EMBEDDED = "script.blackout-sbr34-embedded"
MANUAL = "manual.blackout-booklet"
PINSIDE = "photos.blackout-pinside"
IPDB_IMAGES = "photos.blackout-ipdb"
PHOTOS = Path("by-machine/williams.blackout.1980/photos")
FOLDERS = {
	"gallery": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-gallery", "30441f52a1a67285adef21b4fcf61b299f85eb9accf3ccb59c50d181ecea3ebe"),
	"threads": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-threads", "f50eba4de763d091e387b92374e950864a30c61ad7f7bdf59d5538a2b3674d4d"),
	"ipdb": ("PINMAME_MANUALS_ROOT", PHOTOS / "ipdb-317", "a517f7839fca76566ba25ca9bb5163ffac1a2a8e23234561367d737f27deb6b1"),
	"handbook": ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.blackout.1980/register-pages"), "124192a5a5f1cf3e00d036dd8174dc28549d3592efa1197a06cf4394c74ea4ae"),
}


INSERT_LAMPS = tuple(n for n in range(1, 50) if n not in {11, 25, 26, 27})


def _plan() -> dict[placements.Key, str]:
	plan: dict[placements.Key, str] = {}
	plan.update({("switch", n): f"sw{n}" for n in (10, 21, 22, 23, 29, 30, 31, 40, 41, 42, 45)})
	plan.update({("switch", n): f"tsw{n}" for n in (11, 12, 13, 14, 15, 20)})
	plan.update({("switch", n): f"psw{n}" for n in (25, 26, 27, 33, 34, 35)})
	plan.update({("switch", n): f"spinner-{n}" for n in (18, 37, 39)})
	plan.update({("switch", n): f"standup-{n}" for n in (19, 38)})
	plan.update({("switch", 9): "outhole", ("switch", 28): "center-bank", ("switch", 32): "playfield-tilt", ("switch", 36): "top-bank", ("switch", 43): "right-kicker", ("switch", 44): "left-kicker"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("lamp", 25): "sw21", ("lamp", 26): "sw22", ("lamp", 27): "sw23", ("lamp", 56): "credits-lamp"})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 4): "center-bank", ("solenoid", 5): "top-bank", ("solenoid", 6): "sw40", ("solenoid", 17): "sw22", ("solenoid", 18): "sw21",
		("solenoid", 19): "sw23", ("solenoid", 20): "left-kicker", ("solenoid", 21): "right-kicker"})
	return plan


_BUMPER = "the jet bumper's centre"
_KICKER = "the slot of the kicker arm in the board"
_SPINNER = "the hole through which the spinner's crank reaches the leaf switch below the board, not the blade above it"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" + ("" if n in {2, 22} else ", which the wired underside shows within 0.015 of the opening") for n in INSERT_LAMPS},
	**{("switch", n): "the drop target in its slot; the contact that reads it is on the target bank below the board" for n in (25, 26, 27, 33, 34, 35)},
	("lamp", 56): "the round hole in the board through which the bulb shines",
	("switch", 9): "the outhole opening in the board, which the drained ball rests in",
	("solenoid", 1): "the outhole opening in the board, through which the coil below it kicks the ball",
	**{("switch", n): _SPINNER for n in (18, 37, 39)},
	**{("switch", n): "the hole in the board behind the rubber, where the leaf switch stands" for n in (19, 38)},
	**{(group, n): _BUMPER for group, numbers in (("switch", (21, 22, 23)), ("lamp", (25, 26, 27)), ("solenoid", (17, 18, 19))) for n in numbers},
	**{("switch", n): "the middle of the slot of the bank whose series contact it is" for n in (28, 36)},
	**{("solenoid", n): "the middle of the slot of the bank that it raises" for n in (4, 5)},
	**{("switch", n): _KICKER + "; its two leaf contacts stand on either side of the slot" for n in (43, 44)},
	**{("solenoid", n): _KICKER for n in (20, 21)},
	("switch", 40): "the eject hole; the contact that senses the ball is on the kicker assembly below it",
	("solenoid", 6): "the eject hole that the coil below it empties",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Blackout (Williams 1980)", driver="blkou_l1", definition=Path("machines/author-ready/williams/blackout-1980.json"),
	geometry=Path("tools/seeds/williams/blackout-1980-spatial.json"), geometry_sha256="e2b58dba763217ea189c19332624aba3198d5d1cca337ec201bd1b699ce33a46",
	register=Path("tools/seeds/williams/blackout-1980-photo-register.json"), register_sha256="376d519609213dc5db130600bc7815d3227baf1707b39847ad39ee706750107d",
	table=placements.Table(source=TABLE, folder=Path("williams/blackout-1980/sbr34-1.0.1"), filename="Blackout (Williams 1980) v1.0.1 - SBR34.vpx",
		sha256="8b62fa464257f7fabfb2a6ac6c85c3360c7a6dfb2b60db50830dc6e792d2c483", size=112779264, manifest_sha256="59f4d6100868769d07d42b71ab5552065eae9e4577dee94f9f464358495fe841",
		file_count=1288, byte_count=149422129, script_sha256="bf07e51ad81d77d358c6b94132100bca087ab0e7f696bb9cbf9133e9cde2a508"),
	page_sources={"photos/pinside-": PINSIDE, "photos/ipdb-317/": IPDB_IMAGES, "register-pages/handbook-": MANUAL, "sbr34-1.0.1/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=_plan(), projections=PROJECTIONS, extra_sources={key: (EMBEDDED,) for key in _plan() if key not in {("lamp", 25), ("lamp", 26), ("lamp", 56), ("switch", 32)}})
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
