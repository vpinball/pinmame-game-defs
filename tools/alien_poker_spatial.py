"""Alien Poker (1980) placements: the photo register over the retained table's playfield picture."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.alien-poker.1980"
TABLE = "vpx-table.alien-poker.jpsalas"
SCRIPT = "vpx-script.alien-poker.jpsalas"
MANUAL = "manual.alien-poker.booklet"
BOARDS = "photos.alien-poker-boards"
PICTURES = ("PINMAME_MANUALS_ROOT", Path("by-machine/williams.alien-poker.1980/photos/pinside"), "ff3cc1c0fd2adcbb82bd8a488670ffeb6f4885388a887025d84ab333c1c684aa")

LANES = (11, 12, 23, 24, 25, 27, 32)
SAUCERS = {15: 2, 22: 15, 29: 3}
STANDUPS = (14, 16, 20, 30)
LEAF_SWITCHES = (19, 21, 28, 33, 39, 40)
# Drop-target switch -> the coil that raises the target.
TARGETS = {10: 8, 18: 7, 26: 6, 34: 5, 42: 4}
# Jet bumper in the table -> scoring switch, coil and lamp.
BUMPERS = {"Bumper1": (36, 19, 29), "Bumper2": (35, 17, 30), "Bumper3": (37, 18, 32), "Bumper4": (38, 20, 31)}
INSERT_LAMPS = (*range(1, 27), 28, *range(33, 49))


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {}
	plan.update({("switch", n): f"sw{n}" for n in (*LANES, *SAUCERS, *STANDUPS, *TARGETS)})
	plan.update({("switch", n): f"leaf-{n}" for n in LEAF_SWITCHES})
	plan.update({("switch", 9): "outhole", ("switch", 13): "left-kicker", ("switch", 17): "spinner-crank", ("switch", 31): "playfield-tilt", ("switch", 41): "bank-standup"})
	plan.update({("solenoid", coil): f"sw{switch}" for switch, coil in {**SAUCERS, **TARGETS}.items()})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 21): "drop-bank", ("solenoid", 22): "left-kicker"})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("lamp", 18): ("insert-18", "insert-18-spinner"), ("lamp", 27): "club-ace-lamp", ("lamp", 37): ("insert-37", "insert-37-rear"), ("lamp", 56): "credits-lamp"})
	return plan


_BUMPER = "the jet bumper's centre"
_KICKER = "the slot of the kicker arm in the board"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" for n in INSERT_LAMPS},
	("lamp", 27): "the round hole inside the outlined octagon beside the Club Ace saucer; the bulb stands in a socket below it",
	("lamp", 56): "the round hole in the bare wood under the apron, left of the ball path; the apron has a window above it and the lamp's socket hangs below it",
	**{(group, n): _BUMPER for group, index in (("switch", 0), ("solenoid", 1), ("lamp", 2)) for n in (row[index] for row in BUMPERS.values())},
	("switch", 9): "the outhole, the opening below the apron where the drained ball rests; the blade of the leaf switch reaches into it",
	("solenoid", 1): "the outhole, where the kicker strikes the ball; the coil stands beside it",
	**{("switch", n): "the slot of the standup target in the board" for n in STANDUPS},
	**{("switch", n): "the hole in the board behind the rubber, where the leaf switch stands" for n in LEAF_SWITCHES},
	("switch", 41): "the notch behind the middle of the drop targets' slot, where the bank's standup contact stands",
	("switch", 17): "the hole through which the spinner's crank works its switch below the board, not the blade above it, which the table draws 0.035 to its left",
	("switch", 31): "the foot of the weighted leaf switch below the board, between its two screws; the blade points to the rear",
	("switch", 13): _KICKER + "; its leaf contacts stand in the round holes beside the slot",
	("solenoid", 22): _KICKER,
	**{("switch", n): "the drop target in its slot; the contact that reads it is on the target bank below the board" for n in TARGETS},
	**{("solenoid", n): "the target that it raises; the coil hangs below the board" for n in TARGETS.values()},
	**{("solenoid", n): "the saucer that it empties; the coil hangs below the board" for n in SAUCERS.values()},
	("solenoid", 21): "the middle of the slot of the bank that it drops; the coil hangs below the board",
}
# Parts that the retained table does not model where they are.
UNBOUND = {("switch", 9), ("switch", 31), ("solenoid", 1), ("lamp", 56)}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Alien Poker (Williams 1980)", driver="alpok_l6", definition=Path("machines/author-ready/williams/alien-poker-1980.json"),
	geometry=Path("tools/seeds/williams/alien-poker-1980-spatial.json"), geometry_sha256="5d0773f10cc65f8a88c76c97785860620a3c439ec0c8cd0d6a324e6b57dd725e",
	register=Path("tools/seeds/williams/alien-poker-1980-photo-register.json"), register_sha256="07fb73bf17d6433622b74559b89006bdf0314f330f274566d8efa3f642bf78ed",
	table=placements.Table(source=TABLE, folder=Path("williams/alien-poker-1980"), filename="Alien Poker (Williams 1980).vpx",
		sha256="0d3d61ba86415cd68b97e03bc6f52038a96906fae106bb3315f43f19577361e2", size=16093184, manifest_sha256="c35dcc798caf34769c3f525d4a0a10bc2c554f7cfb1eb410e7b19703706b3c16",
		file_count=748, byte_count=21693281, script_sha256="808b4cd61e0d836a593cf733ae47c09a180e739954314cb55910db2ba4f6e9f7", extracted="extracted"),
	frame_picture="which the table draws edge to edge; photographs of two bare boards confirm it",
	page_sources={"photos/pinside/": BOARDS, "alien-poker-1980/extracted/": TABLE},
	picture_folders=(PICTURES,), plan=_plan(), projections=PROJECTIONS,
	extra_sources={key: (MANUAL,) if key in UNBOUND else (SCRIPT, MANUAL) for key in _plan()}, role_ids=True)
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256}


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	return placements.report(GAME, definition, root)


def report_markdown(data: dict[str, Any]) -> str:
	return placements.report_markdown(GAME, data)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
