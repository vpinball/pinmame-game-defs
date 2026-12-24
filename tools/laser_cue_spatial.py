"""Laser Cue (1984) placements: the photo register over the 3.0.2 table's playfield picture."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.laser-cue.1984"
EXCERPT = Path("evidence/excerpts/williams.laser-cue.1984/spatial-method.md")
EXCERPT_SHA = "a150372ea928fd9991ff7a24ab5cd55f596b9072e415b068d47e73170f2a8657"
TABLE = "geometry.laser-cue-3-0-2"
EMBEDDED = "script.laser-cue-3-0-2-embedded"
PHOTOS = "photos.laser-cue"
BOARDS = "photos.laser-cue-boards"
OWNERS = Path("by-machine/williams.laser-cue.1984/photos")
FOLDERS = {
	"market": ("PINMAME_MANUALS_ROOT", OWNERS / "pinside-market", "7b6b0bb440211c32ef631847b6c51abaff02f2315a6d465f8777ba6c8b74b5e1"),
	"threads": ("PINMAME_MANUALS_ROOT", OWNERS / "pinside-threads", "be1517b82981139cae065fee6e49060f32cec7d176d299861620853453d6fd47"),
	"gallery": ("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("laser-cue-1984/pinside-photos"), "9fe027fdb8df408b6698c9364ec50369d4daecd83a360995e747fc9b5e00625f"),
	"ipdb": ("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("laser-cue-1984/ipdb-photos"), "de7465fe3f21436f82ec0db0971c5668166cb273ba8190f8c49393f38bbe12b2"),
}

INSERT_LAMPS = tuple(range(7, 65))
DROP_TARGETS = tuple(range(33, 38))
STANDUPS = (20, 21, 22, 23, 38, 39, 40)
CUE_TARGETS = (25, 26, 27)
# The wood holes with a general-illumination socket, and the three jet bumpers with a lamp in the cap.
ILLUMINATION = (*(f"gi-{n:02d}" for n in range(1, 29)), "Bumper1", "Bumper2", "Bumper3")


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {}
	plan.update({("switch", n): f"sw{n}" for n in (10, 11, 12, *STANDUPS, *CUE_TARGETS, 28, 29, 30, 31)})
	plan.update({("switch", n): f"sw{n}p" for n in DROP_TARGETS})
	plan.update({("switch", n): f"leaf-{n}" for n in (15, 16, 42)})
	plan.update({("switch", 9): "outhole", ("switch", 17): "Bumper1", ("switch", 18): "Bumper2", ("switch", 19): "Bumper3", ("switch", 24): "spinner-crank", ("switch", 32): "playfield-tilt", ("switch", 41): "left-kicker"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERT_LAMPS})
	plan.update({("solenoid", n - 31): f"sw{n}p" for n in DROP_TARGETS})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 7): "five-bank", ("solenoid", 11): ILLUMINATION, ("solenoid", 17): "left-kicker", ("solenoid", 18): "Bumper3", ("solenoid", 19): "Bumper2", ("solenoid", 20): "Bumper1"})
	return plan


_BUMPER = "the jet bumper's centre"
_LEAF = "the hole in the board behind the rubber, where the leaf switch stands"
_KICKER = "the slot of the kicker arm in the board"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the insert; the bulb stands in a socket below it" for n in INSERT_LAMPS},
	("switch", 9): "the outhole, the slanted opening below the apron where a drained ball rests",
	("solenoid", 1): "the outhole, where the kicker's arm strikes the ball; the coil hangs below the board",
	**{("switch", n): _BUMPER for n in (17, 18, 19)},
	**{("solenoid", n): _BUMPER for n in (18, 19, 20)},
	**{("switch", n): "the slot of the standup target in the board" for n in STANDUPS},
	**{("switch", n): "the face of the standup target, which stands with its two neighbours in one long slot" for n in CUE_TARGETS},
	("switch", 24): "the hole through which the spinner's crank reaches the long leaf switch below the board, not the blade above it, which the table draws 0.04 to its left",
	**{("switch", n): _LEAF for n in (15, 16, 42)},
	("switch", 32): "the foot of the weighted leaf switch below the board; its long blade points to the rear and carries the weight about 0.05 further back",
	("switch", 41): _KICKER + "; its leaf contacts stand in the round holes beside the slot",
	("solenoid", 17): _KICKER,
	**{("switch", n): "the drop target in its slot; the contact that reads it is on the target bank below the board" for n in DROP_TARGETS},
	**{("solenoid", n - 31): "the target that it raises; the coil hangs below the board" for n in DROP_TARGETS},
	("solenoid", 7): "the middle of the slot of the bank that it drops; the coil hangs below the board",
	("solenoid", 11): "the lamps that the relay switches: 28 wood holes with a lamp socket and the lamps in the three jet-bumper caps. The relay itself is in the backbox",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Laser Cue (Williams 1984)", driver="lsrcu_l2", definition=Path("machines/author-ready/williams/laser-cue-1984.json"),
	geometry=Path("tools/seeds/williams/laser-cue-1984-spatial.json"), geometry_sha256="197022b58ea636ab73aa0f47f5083f9758127d80f253526b996271067764f094",
	register=Path("tools/seeds/williams/laser-cue-1984-photo-register.json"), register_sha256="e6db07abe549fe24d8f33dd59efca5f45b813ffc640771dcc5e73b8d84bf8f8c",
	table=placements.Table(source=TABLE, folder=Path("williams/laser-cue-1984/unclepaulie-3.0.2"), filename="Laser Cue (Williams 1984) 3.0.2.vpx",
		sha256="8f8ed8818b1a6bcb7f730cfab61223e0e4a6eff56653701515fdce3dac8339f2", size=259293184, manifest_sha256="71677d425b03a92fa512c125dee9129a03359a95bdf60bf58dbbe6700804e5ce",
		file_count=3292, byte_count=318899548, script_sha256="b6d50648b4599317e67a88e83c5e1f941dd44e781bc1d350dcdcc5bc9d719fdb"),
	frame_picture="which its script says was redrawn from a weak image found online; the table draws it edge to edge, and two photographed bare boards confirm it",
	page_sources={"photos/pinside-": BOARDS, "1984/pinside-photos/": PHOTOS, "1984/ipdb-photos/": PHOTOS, "unclepaulie-3.0.2/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=_plan(), projections=PROJECTIONS,
	extra_sources={key: (EMBEDDED,) for key in _plan() if key not in {("switch", 24), ("switch", 32)}},
	roles={("solenoid", 11): "emitter"})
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
