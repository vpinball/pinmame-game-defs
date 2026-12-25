"""Flash (1979) placements: the photo register over the playfield picture of the 1.3.0 table."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "williams.flash.1979"
EXCERPT = Path("evidence/excerpts/williams.flash.1979/spatial-method.md")
EXCERPT_SHA = "3c6ef177e96ae2c710065742555cf492e94a5c98905d542c804e94bcb04c03e9"
TABLE = "vpx.flash-table"
SCRIPT = "vpx.flash-script"
MANUAL = "manual.flash-manual"
RESTORATION = "photos.flash-restoration"
MACHINES = "photos.flash-machines"
RETAINED = Path("williams.flash.1979")
FOLDERS = {
	"restoration": ("PINMAME_REVIEW_ARTIFACTS_ROOT", RETAINED / "pinside-1979-williams-flash-restoration-1", "c9ad074100ea2ec98c9f38196eee19794c8664d941b9aa13a5871bf084c7510b"),
	"machines": ("PINMAME_REVIEW_ARTIFACTS_ROOT", RETAINED / "pinside-other-machines", "4f220ac628192175c190a1958387684e3a321a32808912a08b79b41e4dec8049"),
}

WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n + 1: f"n{n}" for n in range(1, 10)}, 12: "n10", 13: "n20", 14: "2x", 15: "3x", 16: "shoot-again", 17: "thunder", 18: "lightning", 19: "tempest", 20: "super-flash",
	21: "left-special", 22: "right-special", 23: "left-3-bonus", 24: "right-3-bonus", **{30 - n: f"arrow-five-{n}" for n in range(1, 6)}, **{33 - n: f"arrow-three-{n}" for n in range(1, 4)},
	33: "eject-5000", 34: "eject-10000", 35: "eject-extra-ball", **{35 + n: f"lane-lamp-{n}" for n in range(1, 5)},
	43: ("arrow-left-1", "arrow-left-2"), 44: ("arrow-spinner", "star-C"), 45: ("star-D", "star-E"),
}
ROLLOVERS = {**{11 + n: f"lane-{n}" for n in range(1, 5)}, 43: "lane-outer-left", 44: "lane-inner-left", 45: "lane-inner-right", 46: "lane-outer-right"}
STARS = {9: "star-A", 10: "star-B", 21: "star-C", 22: "star-D", 23: "star-E"}
STANDUPS = {n: f"hole-sw{n}" for n in (11, 16, 24, 25, 26)}
TARGETS = {39: "target-left", 40: "target-right"}
DROPS = (28, 29, 30, *range(32, 37))
BUMPERS = {(18, 18, 40): "bumper-rear-left", (19, 17, 41): "bumper-rear-right", (20, 19, 42): "bumper-front"}
PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	**{("lamp", n): name for n, name in WINDOWS.items()}, ("lamp", 56): "socket-credit",
	**{("switch", n): name for table in (ROLLOVERS, STARS, STANDUPS, TARGETS) for n, name in table.items()}, **{("switch", n): f"sw{n}" for n in DROPS},
	("switch", 31): "sw29", ("solenoid", 4): "sw29", ("switch", 37): "sw34", ("solenoid", 2): "sw33", ("solenoid", 3): "targets-4-5",
	("switch", 38): ("bank-standup-rear", "bank-standup-front"), ("switch", 17): "spinner", ("switch", 27): "eject", ("solenoid", 5): "eject",
	**{(group, n): name for numbers, name in BUMPERS.items() for group, n in zip(("switch", "solenoid", "lamp"), numbers)},
	("switch", 41): ("hole-kicker-left-rear", "hole-kicker-left-front"), ("solenoid", 21): "kicker-left",
	("switch", 42): ("hole-kicker-right-rear", "hole-kicker-right-front"), ("solenoid", 20): "kicker-right",
	("switch", 47): "tilt-stack", ("switch", 48): "outhole", ("solenoid", 1): "outhole", ("solenoid", 6): ("crescent-socket-left", "crescent-socket-right"),
}
# The playfield's illumination string: name in the placement id -> position. The two stars are lit from below by the string.
ILLUMINATION = {**{f"socket-{n}": f"socket-{n}" for n in range(1, 30)}, "outside-star": "star-A", "inside-star": "star-B"}
GI = "gi.general-illumination"

_BUMPER = "the jet bumper's centre"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the opening in the board under the window; the bulb stands in a socket below it" for n in WINDOWS},
	("lamp", 43): "the openings in the board under the two arrows; a bulb stands in a socket below each",
	("lamp", 44): "the openings in the board under the spinner's arrow and the upper right star; a bulb stands in a socket below each",
	("lamp", 45): "the openings in the board under the center right and the lower right star; a bulb stands in a socket below each",
	("lamp", 56): "the bulb hole in the board; the bulb shines through a window of the apron",
	**{("switch", n): "the slot in the board through which the rollover wire stands" for n in ROLLOVERS},
	**{("switch", n): "the round hole of the star button, which presses a leaf switch below the board" for n in STARS},
	**{("switch", n): "the hole in the board behind the rubber, where the leaf switch stands" for n in STANDUPS},
	**{("switch", n): "the opening in the board in which the target stands" for n in TARGETS},
	**{("switch", n): "the raised drop target; the contact that reads it is on the target bank below the board" for n in DROPS},
	**{("switch", n): "the middle target of the bank whose series contact it is" for n in (31, 37)},
	("solenoid", 4): "the middle target of the bank that it raises",
	("solenoid", 2): "the middle one of the three rear targets that it raises",
	("solenoid", 3): "the point between the two front targets that it raises",
	("switch", 38): "the middle of each of the two pairs of screw holes behind the bank, where its two contacts stand",
	("switch", 17): "the middle of the bar that carries the spinning target; the contact stands below the board",
	("switch", 27): "the eject hole; the contact that senses the ball is on the kicker assembly below it",
	("solenoid", 5): "the eject hole that the coil below it empties",
	("switch", 41): "the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand",
	("switch", 42): "the holes in the board behind and in front of the kicker arm, in which its two leaf contacts stand",
	**{("solenoid", n): "the slot of the kicker arm in the board" for n in (20, 21)},
	**{(group, n): _BUMPER for numbers in BUMPERS for group, n in zip(("switch", "solenoid", "lamp"), numbers)},
	("switch", 47): "the weighted leaf switch below the board",
	("switch", 48): "the outhole opening in the board, in which the drained ball rests",
	("solenoid", 1): "the outhole opening in the board, through which the coil below it kicks the ball",
	("solenoid", 6): "the two sockets below the curved window",
}
# Devices whose place the table's script does not support: it leaves them out, or puts them elsewhere.
WITHOUT_SCRIPT = {("lamp", 44), ("lamp", 45), ("lamp", 40), ("lamp", 41), ("lamp", 42), ("lamp", 56), ("switch", 31), ("switch", 38), ("switch", 47), ("switch", 48), ("solenoid", 2), ("solenoid", 3)}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Flash (Williams 1979)", driver="flash_l1", definition=Path("machines/author-ready/williams/flash-1979.json"),
	geometry=Path("tools/seeds/williams/flash-1979-spatial.json"), geometry_sha256="de84b1f1403d010f1ce28e4c9e21635c28d8da1ef1bc6520c44328e598643cae",
	register=Path("tools/seeds/williams/flash-1979-photo-register.json"), register_sha256="98ad4a56204761ec077c37471151267f27cd9d7a7932e27ca7e6b82d68307691",
	table=placements.Table(source=TABLE, folder=Path("williams/flash-1979"), filename="Flash (1979).vpx",
		sha256="88e561ba0dbdd42ad3fe12682184c7997f14c8de353efc7788ed750e208e89a8", size=9756672, manifest_sha256="c6bb6dfc2ea42082ba443db01680b00927c0c076cc89e48efa2930bd796d5e84",
		file_count=631, byte_count=13927616, script_sha256="d4b703862be884bcb967388f6b1cc132d7464642e9522650fb27a694ca3671d6", extracted="Flash (1979)"),
	page_sources={"pinside-1979-williams-flash-restoration-1/": RESTORATION, "pinside-other-machines/": MACHINES, "flash-1979/Flash (1979)/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=PLAN, projections=PROJECTIONS, roles={("solenoid", 6): "emitter"},
	frame_picture="a redrawn image of a bare board that the table draws edge to edge",
	extra_sources={key: (MANUAL,) if key in WITHOUT_SCRIPT else (SCRIPT, MANUAL) for key in PLAN})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256}


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	if not (root / EXCERPT).is_file() or placements.sha(root / EXCERPT) != EXCERPT_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {EXCERPT}")
	return placements.read_seeds(GAME, root)


def illumination(root: Path) -> list[dict[str, Any]]:
	"""One row for each bulb of the playfield's string, every one confirmed by the register."""
	known, rows = placements.positions(GAME, root)["positions"], []
	for name, position in ILLUMINATION.items():
		item = known[position]
		if item["status"] != "validated":
			raise RuntimeError(f"illumination bulb without an enclosed confirmation: {name}")
		rows.append({"placement_id": f"{GI}.{name}", "position": position, "role": "emitter", "x": item["x"], "y": item["y"], "status": item["status"], "source_refs": item["sources"],
			**({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	device, rows = next(d for d in definition["outputs"] if d["id"] == GI), illumination(root)
	device["spatial"] = {"status": "validated", "placements": [{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"],
		"provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in rows]}
	device["physical"]["quantity"] = len(rows)
	device["physical"]["notes"] += "".join(f" {r['placement_id'].rsplit('.', 1)[1]} is {placements.extrapolation_note(r['extrapolation'])}." for r in rows if "extrapolation" in r)
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	return {**placements.report(GAME, definition, root), "general_illumination": illumination(root)}


def report_markdown(data: dict[str, Any]) -> str:
	rows = data["general_illumination"]
	lines = ["## General illumination", "", f"{len(rows)} bulbs of the playfield's string, every one `validated`. A socket's place is its bulb hole in the board; the two stars are the round holes of the buttons that a bulb "
		"lights from below.", "", "| Placement | x | y |", "| --- | ---: | ---: |", *(f"| `{r['placement_id']}` | {r['x']} | {r['y']} |" for r in rows), "",
		*(f"- `{r['placement_id']}`: {placements.extrapolation_note(r['extrapolation'])}." for r in rows if "extrapolation" in r), ""]
	return placements.report_markdown(GAME, data) + "\n" + "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	read_seeds(root)
	placements.verify_external(GAME, root, configured_root)
