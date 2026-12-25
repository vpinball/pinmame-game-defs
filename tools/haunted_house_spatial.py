"""Haunted House (1982) placements: two photo registers for three levels, and what stays open.

The main and attic pictures of the retained table each cover the whole table, so a pixel divided by the picture's size is a
table coordinate. The cellar picture covers only the cellar and the table lays it on a tilted rectangle, so the cellar has a
register of its own, and ``to_table`` carries its places over to the player's view of the whole table.
"""
from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import check_manifest
from photo_register_placements import confirmed_inside, extrapolation_note
from pinmame_game_defs.jsonio import load_json
import playfield_register as register

MACHINE_ID = "gottlieb.haunted-house.1982"
SIZE = (1116.0, 2186.0)
SEEDS = {
	"main": (Path("tools/seeds/gottlieb/haunted-house-1982-photo-register.json"), "b7fb256dd595c6106cd88ea5955f54f3043c5cc72fbf34f819b18387f9dbf744"),
	"cellar": (Path("tools/seeds/gottlieb/haunted-house-1982-cellar-register.json"), "e58fc08b014dc9153e8c69902dbc21203f1d16c827c93fcbf027cd6c8779cbd7"),
}
TABLE, PHOTOS, LIT = "vpx.haunted-house.table", "photos.haunted-house.owners", "ipdb.haunted-house.photo-59173"
PHOTO_FOLDER = "gottlieb.haunted-house.1982/pinside-photographs-2026-12-25"
PHOTO_MANIFEST = "10655dbe7137a358bf3eb04b930a7b6b02ea658513c67a10f690030d61522f90"
GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.lamp": "lamp", "pinmame.output.solenoid": "solenoid", "pinmame.output.gi": "gi"}

Key = tuple[str, int]
_INSERT = "the insert; its bulb stands in a bracketed socket behind it"
_LEAF = "the drilled hole that lets the leaf switch below the board reach the rubber"
_DROP = "the lower edge of the drop target's plate, where it meets the board; the contact that reads it is on the bank below"
_TARGET = "the round hole in which the target stands"
_SLOT = "the slot of the rollover's wire"
_KICKING = "the cut-out in which the kicking target stands"
_BUMPER = "the cross-shaped cut-out of the pop bumper; its skirt contact is below the board"
# Device -> (positions in the order of the published placement ids, what the place is).
PLAN: dict[Key, tuple[tuple[str, ...], str]] = {
	**{("lamp", n): ((f"l{n}",), _INSERT) for n in (3, 8, 18, 19, 20, 22, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 46, 47, 51)},
	("lamp", 40): (("y2",), _INSERT), ("lamp", 41): (("y3",), _INSERT), ("lamp", 42): (("y4",), _INSERT), ("lamp", 44): (("red",), _INSERT),
	("lamp", 21): (("L21-left", "L21-right"), "the two bulbs that stand at the attic's front edge"),
	("lamp", 23): (("ds",), _INSERT), ("lamp", 24): (("i1",), _INSERT), ("lamp", 45): (("sp",), _INSERT),
	("lamp", 25): (("i2", "al"), "the inserts of the second sequence light and of the arrow at the left target, in this order; each has a bulb of its own"),
	("lamp", 26): (("i3", "ar"), "the inserts of the third sequence light and of the arrow at the right target, in this order; each has a bulb of its own"),
	("lamp", 12): (("up",), "the hole of the cellar up-kicker whose coil the relay switches"),
	("lamp", 13): (("cellar-bank",), "the middle of the bank's slot; the reset coil lifts the five targets from below"),
	("lamp", 15): (("sw65",), "the slot of the kicker at the right edge"),
	("lamp", 16): (("trapdoor",), "the middle of the trap door's opening; the coil opens the door from below"),
	("solenoid", 1): (("cup-c",), "the hole from which the coil kicks the ball"), ("solenoid", 2): (("cup-r",), "the hole from which the coil lifts the ball"),
	("solenoid", 5): (("attic-bank",), "the middle of the bank's slot; the reset coil lifts the four targets from below"),
	("solenoid", 6): (("hole",), "the hole from which the coil kicks the ball"),
	("solenoid", 9): (("outhole",), "the middle of the opening in which the outhole kicker and its switch sit"),
	**{("switch", 10 * i): ((f"cellar-drop-{i + 1}",), _DROP) for i in range(5)},
	**{("switch", 10 * i + 2): ((f"attic-drop-{i + 1}",), _DROP) for i in range(4)},
	**{("switch", 10 * i + 3): ((f"t{i + 1}",), _TARGET) for i in range(4)},
	("switch", 1): (("cellar-bumper",), _BUMPER), ("switch", 43): (("attic-bumper",), _BUMPER), ("switch", 44): (("bumper-front", "bumper-rear"), _BUMPER),
	**{("switch", n): ((f"sw{n}",), _SLOT) for n in (4, 21, 34, 54)}, **{("switch", n): ((f"sw{n}",), _KICKING) for n in (11, 14, 24)},
	("switch", 15): (("sw15",), _TARGET), ("switch", 50): (("tr",), _TARGET), ("switch", 60): (("tl",), _TARGET), ("switch", 55): (("sw55",), "the slot in which the target stands"),
	("switch", 31): (("up",), "the hole of the up-kicker"), ("switch", 41): (("hole",), "the hole that holds the ball"), ("switch", 45): (("cup-r",), "the hole that holds the ball"), ("switch", 46): (("cup-c",), "the hole that holds the ball"),
	("switch", 35): (("gi-j",), "the drilled hole of the rollunder's switch"), ("switch", 64): (("gi-c",), "the drilled hole of the roundabout's switch"),
	("switch", 42): (("hc", "hl"), _LEAF), ("switch", 51): (("g6", "g3", "g4", "g5"), _LEAF + "; the last two belong to one kicking rubber and are wired in parallel"),
	("switch", 65): (("sw65",), "the slot of the kicker at the right edge"), ("switch", 67): (("outhole",), "the middle of the opening in which the outhole kicker and its switch sit"),
	("switch", 66): (("gi-h", "gi-e", "gi-g"), _LEAF + "; the last two belong to the kicking rubber at the right"),
}
_WINDOW = "a #313 bulb under the main board beside the cellar window"
_SOCKET = "a socket behind a drilled hole"
_BARE = "a bulb above the board"
# Sockets of the general illumination: placement name -> (position, what stands there).
SOCKETS: dict[str, tuple[str, str]] = {
	**{f"main-{i}": (name, _SOCKET) for i, name in enumerate(("gi-a", "gi-b", "gi-d", "gi-f", "gi-i", "gi-k"), 1)},
	"main-7": ("bumper-rear", "the bulb in the cap of the pop bumper"), "main-8": ("bumper-front", "the bulb in the cap of the pop bumper"),
	**{f"attic-{i}": (f"attic-gi-rear-{i}", _BARE) for i in (1, 2, 3)}, "attic-4": ("attic-gi-target-1", _BARE), "attic-5": ("attic-gi-target-2", _BARE),
	"attic-6": ("attic-gi-rearward", _BARE), "attic-7": ("y1", "the insert before the first target; it is lit with the general illumination"), "attic-8": ("attic-bumper", "the bulb in the cap of the pop bumper"),
	**{f"cellar-{i}": (name, _SOCKET) for i, name in enumerate(("g1", "g2", "g7", "g8", "g9", "g10"), 1)},
	"cellar-7": ("cellar-gi-left-target", "the socket at the edge of the left target's hole"), "cellar-8": ("cellar-gi-right-target", "the socket at the edge of the right target's hole"),
	"cellar-9": ("cellar-gi-hole", "the bulb beside the lower hole"), "cellar-10": ("cellar-bumper", "the bulb in the cap of the pop bumper"),
	**{f"window-{i}": (f"window-left-{i}", _WINDOW) for i in (1, 2, 3, 4)}, **{f"window-{i + 4}": (f"window-right-{i}", _WINDOW) for i in (1, 2, 3, 4)},
}
GI = ("gi", 0)
_TROUGH = ("the switch hangs on a ball trough some way below the board; the undersides show it from different sides and put it at different places, and cameras fitted to one machine's photographs move it by more than the limit "
	"when the lens varies; the place is the ball-path trigger of the table")
_ALONE = "one photograph of one board shows it"
UNSETTLED: dict[Key, str] = {
	**{("switch", n): _TROUGH for n in (6, 16, 26, 36)},
	("switch", 5): "the target stands in an opening of the board and only one photograph shows its contacts; the place is the table's",
	("switch", 25): "the target stands behind the rear edge of the board and only one photograph shows it; the place is the table's",
}
RESOLUTION = "Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions"


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def seed(root: Path, part: str) -> dict[str, Any]:
	path, digest = SEEDS[part]
	if not (root / path).is_file() or sha(root / path) != digest:
		raise RuntimeError(f"spatial evidence absent or changed: {path}")
	data = load_json(root / path)
	if data["machine_id"] != MACHINE_ID:
		raise RuntimeError(f"{path} belongs to another machine")
	return data


def to_table(frame: dict[str, float], point: register.Point) -> register.Point:
	"""A place on the cellar picture in the player's view: along the picture's rectangle, foreshortened by its tilt about the pivot."""
	x = frame["left"] + point[0] * (frame["right"] - frame["left"])
	y = frame["top"] + point[1] * (frame["bottom"] - frame["top"])
	return x / SIZE[0], (frame["pivot_y"] + (y - frame["pivot_y"]) * math.cos(math.radians(frame["tilt_degrees"]))) / SIZE[1]


def from_table(frame: dict[str, float], point: register.Point) -> register.Point:
	y = frame["pivot_y"] + (point[1] * SIZE[1] - frame["pivot_y"]) / math.cos(math.radians(frame["tilt_degrees"]))
	return (point[0] * SIZE[0] - frame["left"]) / (frame["right"] - frame["left"]), (y - frame["top"]) / (frame["bottom"] - frame["top"])


def _source(page: dict[str, Any]) -> str:
	path = page["image"]["path"]
	matches = [ref for part, ref in ((PHOTO_FOLDER, PHOTOS), ("extract-1.0/images/", TABLE), ("ipdb-photos/59173", LIT)) if part in path]
	if len(matches) != 1:
		raise RuntimeError(f"no single source for {path}")
	return matches[0]


def positions(root: Path) -> dict[str, dict[str, Any]]:
	"""Every named position in the player's view with its status, checks and sources.

	``validated`` asks for the register's enclosed confirmation or its extrapolation from two boards, and for two boards among
	the pages, the table's picture counting as one. A position of ``single_reads`` was read on pages that do not agree or on one page only.
	"""
	out: dict[str, dict[str, Any]] = {}
	for part in SEEDS:
		data = seed(root, part)
		measured = register.evaluate(data, {})
		pairs = {key: register._pairs(data, key, {}) for key, page in data["pages"].items() if page.get("frame") != "table"}
		place = (lambda p: to_table(data["frame"], p)) if part == "cellar" else (lambda p: p)
		for name, item in measured["positions"].items():
			here = (item["x"], item["y"])
			confirmed = confirmed_inside(data, {}, name, item["checks"], here)
			used = [item["page"], *(c["page"] for c in item["checks"])]
			boards = {data["pages"][key]["board"] for key in used}
			x, y = place(here)
			out[name] = {"level": part, "x": round(x, 4), "y": round(y, 4), "page": item["page"], "boards": len(boards), "checks": {c["page"]: c["offset"] for c in item["checks"]},
				"status": "validated" if len(boards) > 1 and ((item["enclosed"] and confirmed) or "extrapolation" in item) else "observed",
				"sources": sorted({TABLE, *(_source(data["pages"][key]) for key in used)})}
			if "extrapolation" in item:
				out[name]["extrapolation"] = item["extrapolation"]
		for name, item in data["single_reads"].items():
			(here,), _ = register._locate(data, pairs, item["page"], [name], (9.0, 9.0))
			spread = {key: round(register.distance(register._locate(data, pairs, key, [name], (9.0, 9.0))[0][0], here), 4) for key in item["others"]}
			x, y = place(here)
			out[name] = {"level": part, "x": round(x, 4), "y": round(y, 4), "page": item["page"], "boards": len({data["pages"][key]["board"] for key in (item["page"], *item["others"])}), "checks": spread, "status": "observed", "sources": sorted({TABLE, *(_source(data["pages"][key]) for key in (item["page"], *item["others"]))})}
	return out


def reason(name: str, item: dict[str, Any]) -> str:
	"""Why a position is only observed."""
	if not item["checks"]:
		return _ALONE
	far = max(item["checks"].values())
	if far <= 0.02:
		return "the photographs that show it are all of one board" if item["boards"] < 2 else f"a photograph of another board agrees within {far}, but shows it outside its controls and misses held-out controls there by more than 0.02"
	return f"photographs of different boards put it up to {far} apart, more than 0.02" + ("; the bulb hangs below the board" if name.startswith("window") else "")


def _settled_by_table(name: str, item: dict[str, Any], point: register.Point | None) -> bool:
	"""Two photographs of one board and the table's own object, which its author placed independently, agree within the limit."""
	return item["status"] == "observed" and bool(item["checks"]) and max(item["checks"].values()) <= 0.02 and point is not None and register.distance((item["x"], item["y"]), point) <= 0.02


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""One row for each measured placement; the table's places are those that ``definition`` carries before ``apply``."""
	known, out = positions(root), []
	devices = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	for key, (names, meaning) in sorted(PLAN.items()):
		device = devices[key]
		before = device.get("spatial", {}).get("placements", [])
		for number, name in enumerate(names, 1):
			item = known[name]
			old = before[number - 1] if number <= len(before) else None
			by_table = _settled_by_table(name, item, (old["x"], old["y"]) if old and key[0] == "switch" else None)
			out.append({"key": key, "device_id": device["id"], "placement_id": old["id"] if old else f"{device['id']}.placement-{number}", "position": name, "role": {"switch": "sensor", "solenoid": "effect"}.get(key[0]) or ("emitter" if device["kind"] == "lamp" else "effect"),
				"x": item["x"], "y": item["y"], "status": "validated" if by_table else item["status"], "source_refs": item["sources"], "projection": meaning, **({"confirmed_by_table": True} if by_table else {}),
				**({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})})
	for name, (position, meaning) in SOCKETS.items():
		item = known[position]
		out.append({"key": GI, "device_id": devices[GI]["id"], "placement_id": f"{devices[GI]['id']}.{name}", "position": position, "role": "emitter", "x": item["x"], "y": item["y"], "status": item["status"], "source_refs": item["sources"], "projection": meaning,
			**({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})})
	for row in out:
		if row["status"] == "observed":
			row["reason"] = reason(row["position"], known[row["position"]])
	return out


def apply(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""Write the measured placements over the table's; devices of ``UNSETTLED`` keep the table's place. Returns the rows."""
	found = rows(definition, root)
	devices = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	for key in dict.fromkeys(row["key"] for row in found):
		device, mine = devices[key], [row for row in found if row["key"] == key]
		device["spatial"] = {"status": "validated" if all(row["status"] == "validated" for row in mine) else "observed", "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}} for row in mine]}
		notes = [] if key == GI else [f"Position: {mine[0]['projection']}."]
		for row in mine:
			which = f"`{row['placement_id']}` is " if len(mine) > 1 else "Position "
			if "extrapolation" in row:
				notes.append(f"{which}{extrapolation_note(row['extrapolation'])}.")
			if row["status"] == "observed":
				notes.append(f"{which}not confirmed: {row['reason']}.")
		if len(mine) != device["physical"].get("quantity", 1) and key != ("lamp", 3):
			device["physical"]["quantity"] = len(mine)
		device["physical"]["notes"] = " ".join([device["physical"]["notes"].strip(), *notes])
	for key, why in UNSETTLED.items():
		if devices[key]["spatial"]["status"] != "observed":
			raise RuntimeError(f"{devices[key]['id']}: only an observed place may stay unsettled")
		devices[key]["physical"]["notes"] = devices[key]["physical"]["notes"].strip() + f" Position not confirmed: {why}."
	return found


def report(definition: dict[str, Any], found: list[dict[str, Any]], root: Path) -> dict[str, Any]:
	devices = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	still_open = [{"placement_id": row["placement_id"], "reason": f"{row['reason']}. {RESOLUTION}"} for row in found if row["status"] == "observed"]
	still_open += [{"placement_id": p["id"], "reason": f"{why}. {RESOLUTION}"} for key, why in UNSETTLED.items() for p in devices[key]["spatial"]["placements"]]
	registers = {}
	for part, (path, digest) in SEEDS.items():
		data = seed(root, part)
		measured = register.evaluate(data, {})
		registers[part] = {"seed": path.as_posix(), "sha256": digest, "limit": data["limit"], "read_by": data["read_by"], "retained_reads": data["retained_artifacts"], **({"frame": data["frame"]} if "frame" in data else {}),
			"pages": {key: {"image": page["image"]["path"], "sha256": page["image"]["sha256"], "board": page["board"], "locator": page["locator"], **measured["pages"][key]} for key, page in data["pages"].items()}}
	return {"registers": registers, "positions": {k: {a: b for a, b in v.items() if a != "sources"} for k, v in sorted(positions(root).items())},
		"placements": [{k: v for k, v in row.items() if k != "key"} for row in found], "unresolved": still_open}


def markdown(data: dict[str, Any]) -> list[str]:
	lines = ["## Method", "", "The retained table's main and attic pictures each cover the whole table, so they are the frame of those levels. Its cellar picture is a frame of its own; the table lays it on a rectangle that leans 11 degrees, "
		"and the report carries the cellar's places over to the player's view by that rectangle. The hole of the cellar up-kicker then lies 0.005 of the width and 0.01 of the length from the square hole in the main board above it. "
		"Every photograph is fitted to its level's picture by a homography through parts visible in both. A part is measured on one page and has to come out within 0.02 on another; controls near the part are left out of the fit that checks it. "
		"A placement is `validated` when a page whose controls surround it confirms it, or when photographs of two boards agree beyond their controls and predict held-out controls at twice that distance, and only when the pages show two boards; the table's picture counts as one. "
		"For the five cellar drop targets, two photographs of one board and the table's own objects agree.", "", data["registers"]["main"]["read_by"]["method"], "", data["registers"]["main"]["read_by"]["verification"], "",
		"| Level | Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | --- | --- | ---: | ---: | ---: |"]
	for part, item in data["registers"].items():
		for key, page in item["pages"].items():
			lines.append(f"| {part} | `{key}` | {page['locator']} | {page['board']} | {page.get('controls') or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	beyond = [row for row in data["placements"] if "extrapolation" in row]
	return [*lines, "", "## Placements beyond the controls", "", *(f"- `{row['placement_id']}`: {extrapolation_note(row['extrapolation'])}." for row in beyond), "",
		"## Unresolved", "", *(f"- `{item['placement_id']}`: {item['reason']}." for item in data["unresolved"]), ""]


def verify_external(root: Path, configured_root: Callable[[str], str | None]) -> None:
	"""Check every register picture and the two retained folders under the configured roots."""
	bases = {"vpx-sources": configured_root("PINMAME_VPX_SOURCES_ROOT"), "review-artifacts": configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")}
	for part in SEEDS:
		data = seed(root, part)
		for page in data["pages"].values():
			if base := bases[page["image"]["root"]]:
				path = Path(base) / page["image"]["path"]
				if not path.is_file() or sha(path) != page["image"]["sha256"]:
					raise RuntimeError(f"register picture absent or changed: {page['image']['path']}")
		if "frame" in data and bases["vpx-sources"]:
			path = Path(bases["vpx-sources"]) / data["frame"]["path"]
			flasher = load_json(path)["Flasher"]
			xs, ys = [p["x"] for p in flasher["drag_points"]], [p["y"] for p in flasher["drag_points"]]
			if sha(path) != data["frame"]["sha256"] or (min(xs), max(xs), min(ys), flasher["pos_y"], flasher["rot_x"]) != tuple(data["frame"][k] for k in ("left", "right", "top", "pivot_y", "tilt_degrees")) or abs(max(ys) - data["frame"]["bottom"]) > 0.001:
				raise RuntimeError("the table's cellar rectangle changed")
	if review := bases["review-artifacts"]:
		retained = seed(root, "main")["retained_artifacts"]
		for folder, digest in ((retained["directory"], retained["manifest_sha256"]), (PHOTO_FOLDER, PHOTO_MANIFEST)):
			try:
				same = check_manifest(Path(review) / folder, "hh") == digest
			except (OSError, ValueError) as exc:
				raise RuntimeError(f"retained folder absent or changed: {folder}: {exc}") from exc
			if not same:
				raise RuntimeError(f"retained folder absent or changed: {folder}")
