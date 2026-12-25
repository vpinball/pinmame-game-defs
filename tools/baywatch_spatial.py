"""Baywatch (Sega 1995) placements: a photo register for the flat parts, cameras for the raised ones and for the trough."""
from __future__ import annotations

import functools
import json
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "sega.baywatch.1995"
MANUAL = "manual.baywatch.production"
TABLE = "vpx-table.baywatch.kiwi-1-0-5"
OWNERS = "photos.baywatch.owners"
FOLDER = Path("by-machine") / MACHINE_ID
PHOTO_MANIFEST = "23fb20546a0301d1bb500f2f7bc663258791f8410eaf9fe3311ea47ec2582950"
DRAWING_MANIFEST = "214a68d493863d9b46d0205343c6b7606238059145bb910c8f5728fac4bbc57c"
CAMERAS = Path("tools/seeds/sega/baywatch-1995-photo-cameras.json")
CAMERAS_SHA = "c64850b412f77ca1176adbf240c086f7114ee1fa24bbde26450915449a52fc75"
BELOW = Path("tools/seeds/sega/baywatch-1995-photo-cameras-below.json")
BELOW_SHA = "e7e312c094ff70cc27eaa96bfada464a874c3ce30a45729d1e08de4c6ff89f56"

# The playfield bulbs of the G.I. relay in the order of their published ids; the last two have no light in the table.
ILLUMINATION = (
	"guide-l2", "guide-l1", "guide-r3", "guide-r2", "guide-r1", "sl-l4", "sl-l2", "sl-r4", "sl-r2", "h51", "h87", "h1551", "h1184", "h1181", "h1357", "h1613", "h1281", "h1210", "h1633",
	"h195", "h425", "h1621", "h696s", "slot-210", "h398", "h527", "h669", "h1008", "h1172", "h1334", "h1498", "corner-l", "corner-r", "bumper-front", "bumper-right", "liteflip", "liteorbit",
)
CABINET_LAMPS = (7, 8, 64)
RAISED_LAMPS = (6, 11, 12, 13, 33, 34, 35)
INSERTS = tuple(n for n in range(1, 65) if n not in (*CABINET_LAMPS, *RAISED_LAMPS, 10))
SWITCHES = {
	32: "sq-1358", 33: "slot-return-l", 36: "sq-239", 37: "sq-477", 38: "lane-1", 39: "lane-2", 40: "lane-3", 41: "bumper-left", 42: "bumper-front", 43: "bumper-right", 44: "vuk", 45: "slot-orbit",
	46: "super-vuk", 48: "sq-734", 54: "slot-1580", 55: "sw55", 56: "scoop", 57: "slot-out-l", 58: "slot-out-r", 59: "slot-outer", 60: "slot-inner", 61: "sl-l-arm", 62: "sl-r-arm",
}
COILS: dict[int, str | tuple[str, ...]] = {
	1: "trough-notch", 5: "vuk", 6: "super-vuk", 7: "scoop", 9: "gate-upper", 11: ILLUMINATION, 12: "big-left", 13: ("h101", "flip-ur"), 16: "drops", 17: "bumper-left", 18: "bumper-front", 19: "bumper-right",
	20: "sl-l-arm", 21: "sl-r-arm", 26: ("bar-red", "o88"), 27: "h1645", 28: "slot-418", 29: ("insert-62", "insert-61"), 30: "insert-63", 31: ("h1358o", "disc-front", "disc-rear"), 32: "bar-yellow",
}
PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	**{("lamp", n): f"insert-{n}" for n in INSERTS}, ("lamp", 10): "bumper-left", ("lamp", 25): ("insert-25L", "insert-25R"),
	**{("switch", n): name for n, name in SWITCHES.items()}, **{("solenoid", n): names for n, names in COILS.items()},
}
# The number in the placement id where a circuit's flat bulbs are not simply counted from one. Number 1 of circuit 28 is retired: the table's light there is a glow.
NUMBERS = {27: (1,), 28: (4,), 30: (2,), 32: (1,)}
FLASHERS = {27: "flasher.upper-right-flipper-flashers", 28: "flasher.upper-left-flipper-and-ramp-flashers", 30: "flasher.spinner-entrance-flashers", 32: "flasher.right-sling-and-ramp-flashers"}

# Parts above or below the board: key -> (placement number, camera part).
RAISED: dict[placements.Key, tuple[tuple[int, str], ...]] = {
	**{("lamp", n): ((1, f"lamp-{n}"),) for n in RAISED_LAMPS},
	**{("switch", n): ((1, f"rivet-{n}"),) for n in range(10, 15)}, ("switch", 15): ((1, "coil-2"),),
	**{("switch", n): ((1, f"switch-{n}"),) for n in (9, *range(16, 27), 28, 30, 31, 47, 49, 52, 53)},
	("solenoid", 2): ((1, "coil-2"),), ("solenoid", 3): ((1, "switch-16"),), ("solenoid", 4): ((1, "switch-47"),), ("solenoid", 14): ((1, "coil-14"),), ("solenoid", 22): ((1, "coil-22"),),
	("solenoid", 25): ((1, "panel-1"), (2, "panel-2")), ("solenoid", 27): ((2, "dome-r2"),), ("solenoid", 28): ((2, "dome-lm"), (3, "dome-lr")), ("solenoid", 30): ((1, "dome-r1"),), ("solenoid", 32): ((2, "dome-c"),),
}

_INSERT = "the insert; its bulb stands in a socket below it"
_BUMPER = "the middle of the pop bumper's cut-out"
_TARGET = "the rivet in the middle of the stand-up target's face"
_DROP = "the middle of the top edge of the drop target"
_SLING = "the slot of the slingshot's kicking arm; two leaf switches on this one address stand behind the rubber, one on each side of the arm"
_ROLLOVER = "the slot in the board in which the rollover's wire stands"
_SIGN = "the bulb that stands in the notch at the top of the sign"
_TOWER = "the bulb on the front of the lifeguard tower"
_UPKICKER = ("the table's kicker in the trough's rear end, where the ball lies in front of the opto pair until the up-kicker lifts it. Through the hole of the up-kicker photographs of one machine see the plunger at {seen}, "
	"and with every lens and read it stays within {worst} of the recorded place")
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _INSERT for n in INSERTS}, ("lamp", 25): "the two outlane inserts, left then right; one bulb stands below each", ("lamp", 10): _BUMPER + "; the bulb is in the bumper's body",
	**{("lamp", n): _SIGN for n in (6, 12, 13)}, **{("lamp", n): _TOWER for n in (33, 34, 35)},
	("lamp", 11): "the table's bulb behind the DANGER! NO SWIMMING sign",
	**{("switch", n): _TARGET for n in (9, *range(17, 22), 31, 53)}, **{("switch", n): _DROP for n in (22, 23, 24)},
	**{("switch", n): "the square hole in the board below the stand-up target, which stands above it on the ramp's side" for n in (32, 36, 37, 48)},
	**{("switch", n): "the right-hand rivet of the trough switch's body, seen from above through the trough's cut-out; the switch's roller lies about 0.01 to the right and 0.01 nearer the rear" for n in range(10, 15)},
	("switch", 15): _UPKICKER, ("solenoid", 2): _UPKICKER,
	("switch", 16): "the bend of the rollover's wire in the shooter lane", ("switch", 25): "the middle of the wire gate at the ramp's entrance", ("switch", 26): "the micro switch at the ramp's exit, half way between its two screws",
	("switch", 28): "the wire gate over the ramp's entrance", ("switch", 30): "the round opening at the ramp's exit through which the ball drops past the switch",
	**{("switch", n): _ROLLOVER for n in (33, 38, 39, 40, 45, 54, 57, 58, 59, 60)}, **{("switch", n): _BUMPER for n in (41, 42, 43)}, **{("solenoid", n): _BUMPER for n in (17, 18, 19)},
	**{(group, n): "the hole of the rear up-kicker" for group, n in (("switch", 44), ("solenoid", 5))}, **{(group, n): "the square hole of the up-kicker under the apron" for group, n in (("switch", 46), ("solenoid", 6))},
	**{(group, n): "the middle of the scoop's cut-out" for group, n in (("switch", 56), ("solenoid", 7))},
	("switch", 47): "the block of the rollover in the slot of the upper launch lane", ("switch", 49): "the tip of the rollover's wire where it comes through its slot",
	("switch", 52): "the eye of the dolphin that is printed on the spinner's plate; the switch stands at the end of the axle",
	("switch", 55): "the end of the switch's lever, seen on two undersides; the ball rolls over it in the ramp below the playfield",
	**{("switch", n): _SLING for n in (61, 62)}, **{("solenoid", n): "the slot of the slingshot's kicking arm" for n in (20, 21)},
	("solenoid", 1): "the notch in the front edge of the trough's cut-out in which the bracket of the lock ball assembly shows on two photographs and to which the coil drawing's arrow 1L points; the coil hangs below it, and its cam holds the ball back beside it",
	("solenoid", 3): "the ball's place on the rollover in the shooter lane, where the launcher strikes it; the coil lies in front of it, at the front edge of the board",
	("solenoid", 4): "the ball's place on rollover 47, where the plunger strikes it; the coil lies about 0.01 nearer the apron and below the board",
	("solenoid", 9): "the cut-out of the gate; its blade hangs about 0.02 nearer the rear", ("solenoid", 14): "the middle of the top ridge of the gate's plate",
	("solenoid", 12): "the opening in the board through which the ball falls when the trapdoor in the ramp above it opens; the coil stands on the ramp",
	("solenoid", 13): "the shafts of the upper flippers, left then right", ("solenoid", 16): "the middle of the slot of the three drop targets, which the reset coil below it lifts",
	("solenoid", 22): "the free end of the kicker's plunger in the left outlane",
	("solenoid", 11): "the playfield bulbs that the relay switches: 33 in drilled holes and slots, two in the front and right bumper, and one each below the LITE SHARK FLIP and LITE ORBIT inserts, in this order. The relay itself is not on the playfield",
	("solenoid", 25): "the two red domes that hang in front of the rear panel, left then right: the middle of the lower edge of each",
	("solenoid", 26): "the red bar on the rescue truck's roof and the slot between the S and H targets, both lit from below",
	("solenoid", 27): "the first is the round hole right of the spinner lane, the second the top of the dome beside the upper right flipper",
	("solenoid", 28): "the tops of the front and of the rear dome on the left side, and the slot in the board below the left ramp, which is the last",
	("solenoid", 29): "the second bulb inside the EARTHQUAKE insert of lamp 62 and the one inside the TIDAL WAVE insert of lamp 61",
	("solenoid", 30): "the top of the dome beside the spinner, then the second bulb inside the TIDAL WAVE insert of lamp 63",
	("solenoid", 31): "the oval hole between the bumpers and the front and the rear clear disc, in this order", ("solenoid", 32): "the yellow bar on the lifeguard station's roof, lit from below, and the top of the dome in the middle of the ramps",
}

# The one lamp whose bulb can be turned by hand: one rivet holds its socket to the sign's bracket. What was measured of it, and what the drawing shows.
AIMED = ("lamp", 11)
AIMED_PARTS = {"bulb": ("lamp-11-bulb-front", "lamp-11-bulb"), "sleeve": ("lamp-11", "lamp-11-b"), "rivet": ("lamp-11-rivet",)}
AIMED_DRAWN = ("parts-drawing", "lamp-11-bulb")
RESOLUTION = "Show on the holder itself, or on a page that draws it, that the socket cannot turn on its rivet, or settle that a lamp which can be turned is placed at its fixed mounting, for which the figures are given here."


def _published(plan: dict[placements.Key, str | tuple[str, ...]]) -> dict[placements.Key, tuple[str, ...]]:
	return {("solenoid", n): tuple(f"{FLASHERS[n]}.emitter.{number}" for number in numbers) for n, numbers in NUMBERS.items()}


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Baywatch (Sega 1995)", driver="baywatch", definition=Path("machines/partial/sega/baywatch-1995.json"),
	geometry=Path("tools/seeds/sega/baywatch-1995-geometry.json"), geometry_sha256="3f344a8c5af9b455a59cf8a5487ad29fc092caebeb731e0f3765e4c520f70b88",
	register=Path("tools/seeds/sega/baywatch-1995-photo-register.json"), register_sha256="8155bdd4a9cc1ffc09d49b90d7d201e86c59c82fc636637f093b7cefc99b7364",
	table=placements.Table(source=TABLE, folder=Path("sega/baywatch-1995"), filename="Baywatch (Sega) 1.0.5.vpx", sha256="50458a3ec79586a307a2cd576efc5d176cb0f3f540ab28f2a197006c32cf6f27", size=44396544, manifest_sha256="6716fdbf9c5f594fb3183a4f4bd44529e8e33a8c77d6593f85a5af4c92301090", file_count=1638, byte_count=60271928, script_sha256="a4206e78394fa2405493a1f26c694e7f934d33a4701e75013894c2242af0181e"),
	frame_picture="which is redrawn from a real board edge to edge",
	page_sources={"/photos/pinside-photographs-2026-12-25/": OWNERS, "/location-drawings/": MANUAL, "extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_MANUALS_ROOT", FOLDER / "photos/pinside-photographs-2026-12-25", PHOTO_MANIFEST), ("PINMAME_MANUALS_ROOT", FOLDER / "location-drawings", DRAWING_MANIFEST)),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN}, roles={("solenoid", n): "emitter" for n in (11, *range(25, 33))},
	role_ids=True, id_separator=".", published_ids=_published(PLAN))
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA, BELOW: BELOW_SHA}


def camera_seed(root: Path, path: Path = CAMERAS) -> dict[str, Any]:
	if not (root / path).is_file() or placements.sha(root / path) != SEEDS[path]:
		raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / path)


def camera_objects(root: Path, path: Path = CAMERAS) -> dict[str, register.Point]:
	"""The table's objects and the features of its playfield picture that the cameras are fitted to."""
	geometry, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size, own = (frame["image"]["width"], frame["image"]["height"]), camera_seed(root, path)
	reads = {name: read["pixel"] for name, read in frame["reads"].items()} | own["frame_reads"]
	return {name: (o["x"], o["y"]) for name, o in (geometry["objects"] | own.get("table_points", {})).items()} | {name: (x / size[0], y / size[1]) for name, (x, y) in reads.items()}


@functools.lru_cache(maxsize=2)
def _cameras(root: Path, digests: tuple[str, ...]) -> str:
	result, above = {}, {}
	for name, path in (("above", CAMERAS), ("below", BELOW)):
		seed, objects = camera_seed(root, path), camera_objects(root, path) | above
		found = photo_camera_stability.measure(seed, objects, list(seed["parts"]), lens_range="controls")
		result[name] = {"located": cameras.evaluate(seed, objects), "stability": found, "lenses": photo_camera_stability.describe_ranges(photo_camera_stability.lens_ranges(seed, objects))}
		above = {f"above-{part}": (item["x"], item["y"]) for part, item in found.items() if part.startswith("rivet-")}
	return json.dumps(result)


def located(root: Path) -> dict[str, Any]:
	"""For the cameras above and below the board: the fits, how far other lenses and the second reader move every part, and the lenses tried."""
	return json.loads(_cameras(root, tuple(placements.sha(root / path) for path in SEEDS)))


def confirmations(part: str, seen: dict[str, Any]) -> list[tuple[str, float]]:
	"""The second sources of a part: what it is compared with, and how far apart the two can lie with every lens and read."""
	above, below, parts = seen["above"]["stability"], seen["below"]["stability"], seen["parts"]
	found = [(f"the table's `{parts[name]['object']}`" + (", second machine" if name != part else ""), above[name]["worst"]) for name in (part, f"{part}-b") if "object" in parts.get(name, {})]
	if "agrees_with" in parts.get(f"{part}-b", {}):
		found.append(("a second machine", above[f"{part}-b"]["apart_worst"]))
	if f"{part}-below" in below:
		found.append(("other machines, from below", below[f"{part}-below"]["worst"]))
	return found


def drawn(root: Path, page: str, read: str) -> register.Point:
	"""Where a drawing of the manual has a part that no placement rests on alone."""
	seed = placements.read_seeds(GAME, root)[1]
	pairs = {page: register._pairs(seed, page, camera_objects(root))}
	(rough,), _ = register._locate(seed, pairs, page, [read], (9.0, 9.0))
	(place,), enclosed = register._locate(seed, pairs, page, [read], rough)
	if not enclosed:
		raise RuntimeError(f"the controls of {page} do not enclose {read}")
	return round(place[0], 3), round(place[1], 3)


def aimed(root: Path) -> dict[str, Any]:
	"""The lamp that can be turned: its parts on two machines, the drawing's bulb, and how far the bulb is apart."""
	seen = located(root)["above"]["stability"]
	places = {name: [{"part": part, "machine": machine, **{k: seen[part][k] for k in ("x", "y", "height", "worst")}} for part, machine in zip(parts, ("first", "second") if len(parts) == 2 else ("second",))]
		for name, parts in AIMED_PARTS.items()}
	apart = {name: round(register.distance(*((item["x"], item["y"]) for item in pair)), 3) for name, pair in places.items() if len(pair) == 2}
	if apart["bulb"] <= camera_seed(root)["limit"]:
		raise RuntimeError(f"the bulb agrees on both machines within the limit: {apart}")
	return {"measured": places, "apart": apart, "drawn_bulb": list(drawn(root, *AIMED_DRAWN)), "table_bulb": list(camera_objects(root)["BulboF11"])}


def aimed_text(data: dict[str, Any], limit: float) -> str:
	(front, rear), (first, second), [rivet] = (data["measured"][name] for name in ("bulb", "sleeve", "rivet"))
	place = lambda item: f"{item['x']}, {item['y']}"
	return (f"One rivet holds the socket of lamp 11 to the bracket of its sign, so the bulb can be turned. The middle of the bulb's round end lies at {place(front)} on the first machine, where it points to the front, and at {place(rear)} on the second, "
		f"where it points to the rear: {data['apart']['bulb']} apart, more than the limit of {limit}. The playfield parts drawing (PDF 53 / printed 49, item 9) has the bulb at {data['drawn_bulb'][0]}, {data['drawn_bulb'][1]} and the table at "
		f"{data['table_bulb'][0]:.3f}, {data['table_bulb'][1]:.3f}, both like the second machine. The fixed mounting differs less: the middle of the socket's sleeve lies at {place(first)} and {place(second)}, {data['apart']['sleeve']} apart, and the rivet, "
		f"which only the second machine shows, at {place(rivet)}")


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""A part with a table object keeps that place, another one the place that the photographs of the first machine give.

	It is ``validated`` when every second source stays within the seed's limit for all lenses and reads.
	"""
	seed, points, devices, rows = camera_seed(root), camera_objects(root), placements.devices_by_key(definition), []
	seen = located(root) | {"parts": seed["parts"]}
	for key, parts in sorted(RAISED.items()):
		for number, part in parts:
			device, place = devices[key]["id"], seen["above"]["stability"][part]
			role = GAME.roles.get(key, placements.ROLES[key[0]])
			x, y = points[seed["parts"][part]["object"]] if "object" in seed["parts"][part] else (place["x"], place["y"])
			checks = confirmations(part, seen)
			if not checks or max(worst for _, worst in checks) > seed["limit"]:
				raise RuntimeError(f"{device}: {part} is not confirmed within {seed['limit']}: {checks}")
			rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "part": part, "role": role, "x": round(x, 6), "y": round(y, 6),
				"seen": [place["x"], place["y"]], "status": "observed" if key == AIMED else "validated", "checks": [{"with": other, "apart_at_most": worst} for other, worst in checks],
				"projection": PROJECTIONS[key].format(seen=f"{place['x']}, {place['y']}", worst=place["worst"]) if part == "coil-2" else PROJECTIONS[key], "source_refs": [TABLE, OWNERS, MANUAL]})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, later = placements.devices_by_key(definition), []
	for row in raised_rows(definition, root):
		key, device = (row["group"], row["address"]), devices[row["group"], row["address"]]
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
		elif "spatial" in device:
			device["spatial"]["placements"].append(entry)
		else:
			device["spatial"] = {"status": row["status"], "placements": [entry]}
			device["physical"]["notes"] = device["physical"]["notes"].rstrip() + f" Position: {row['projection']}."
			if key == AIMED:
				device["physical"]["notes"] += f" Position not confirmed: {aimed_text(aimed(root), camera_seed(root)['limit'])}."
	placements.apply(GAME, definition, root)
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		device["spatial"]["placements"].sort(key=lambda p: int(p["id"].rsplit(".", 1)[1]))
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, rows, seen = placements.report(GAME, definition, root), raised_rows(definition, root), located(root)
	data["seeds"] |= {path.as_posix(): SEEDS[path] for path in (CAMERAS, BELOW)}
	data["placement_count"] += len(rows)
	keys = set(PLAN) | set(RAISED)
	data["counts"] = {group: sum(key[0] == group for key in keys) for group in sorted({key[0] for key in keys})}
	turned, limit = aimed(root), camera_seed(root)["limit"]
	observed = [row["placement_id"] for row in rows if row["status"] == "observed"]
	if definition["coverage"]["status"] != "partial" or len(observed) != 1:
		raise RuntimeError(f"the lamp that can be turned keeps this machine partial: {observed}")
	data |= {"format": "pinmame-spatial-blockers", "status": f"partial at {GAME.definition.as_posix()}",
		"unresolved": [{"placement_id": observed[0], "reason": aimed_text(turned, limit), "resolution_path": RESOLUTION}]}
	data["raised"] = {"limit": limit, "placements": rows, "turned": turned, "gate": {"drawn_screw": list(drawn(root, "switch-drawing", "gate-screw"))}}
	for name, path in (("above", CAMERAS), ("below", BELOW)):
		seed, found = camera_seed(root, path), seen[name]
		data["raised"][name] = {
			"pixel_limit": seed["pixel_limit"], "lenses": found["lenses"], "stability": found["stability"],
			"parts": {part: {**{k: item[k] for k in ("object", "agrees_with", "level_with") if k in item}, "photographs": sorted({key for reads in item.get("ends") or [item["reads"]] for key in reads})} for part, item in seed["parts"].items()},
			"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], "locator": seed["photos"][key]["locator"], **fit} for key, fit in found["located"]["photos"].items()},
		}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Parts above and below the board", "",
		"Signs, domes, targets, gates and wires stand above the board and the trough hangs below it. The camera of each photograph is fitted to features of the board, and a part stands where the lines of sight of photographs of one machine meet. "
		"A second reader read every part again on new enlargements without knowing the first reading, the place or the result. `tools/photo_camera_stability.py` then solves every camera with all the lenses that its controls allow and moves the reads by the "
		f"largest distance between the two readings, all at once in the worst directions (`strict`), or takes every mixture of the two readings (`mixed`). A placement counts only when its second source stays within {raised['limit']} at worst.", "",
		"The one exception is lamp 11, which can be turned; see Unresolved. Its row compares the socket's sleeve with the table's bulb, and its place stays `observed`.", "",
		"The second source is the table's object, a second machine, or for the trough switches the rivets of the same switches seen from below on two other machines. A part with a table object keeps the table's coordinate; the others have the coordinate that the first machine gives.", "",
		"| Placement | x | y | Seen at | Second source and largest distance |", "| --- | ---: | ---: | --- | --- |",
		*(f"| `{r['placement_id']}` | {r['x']} | {r['y']} | {r['seen'][0]}, {r['seen'][1]} | " + "; ".join(f"{c['with']} {c['apart_at_most']}" for c in r["checks"]) + " |" for r in raised["placements"])]
	for name, title in (("above", "From above"), ("below", "From below")):
		part = raised[name]
		lines += ["", f"### {title}", "", part["lenses"], "", "| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
			*(f"| `{key}` | {p['machine']}, {p['locator']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in part["photos"].items()), "",
			"| Part | Photographs | x | y | Height | Read error, pixels | Compared with | Strict | Mixed |", "| --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |"]
		for key, item in part["parts"].items():
			moved, pair = part["stability"][key], "agrees_with" in item
			other = f"`{item.get('agrees_with') or item['object']}`" if pair or "object" in item else "its own place"
			lines.append(f"| `{key}` | {', '.join(item['photographs'])} | {moved['x']} | {moved['y']} | {moved['height']} | {moved['read_error_pixels']} | {other} | {moved['apart_worst' if pair else 'worst']} | {moved['apart_mixed' if pair else 'mixed']} |")
	gate, hole, moved = (raised["above"]["stability"][name] for name in ("gate-screw", "gate-hole", "lamp-12-moved"))
	lines += ["", "What the figures do not say:", "",
		"- The domes of the back panel stand at the upper edge of some photographs, far behind their rearmost control. Two more photographs of the first machine (`4897`, `3ad7`) put them 15 to 17 pixels from where the others see them and are left out for that reason. "
		"The domes hang about 0.04 in front of the board's rear edge, so they are judged in the plane of the board like any raised part. The coil drawing (PDF 43) prints them at 0.62 and 0.736 across.",
		f"- Lamp 12 and switch 28: on the second machine the whole entry gate of the right ramp, with its micro switch and the TOURIST SEASON sign, stands lower on the ramp, the bulb at {moved['x']}, {moved['y']}. The gate was moved there. "
		f"The ramp's flange still has an empty screw hole at {hole['x']}, {hole['y']}, and on the first machine the gate's left screw sits at {gate['x']}, {gate['y']}, at most {hole['apart_worst']} from it with every lens and read. "
		f"The switch drawing (PDF 39 / printed 35) has that screw at {raised['gate']['drawn_screw'][0]}, {raised['gate']['drawn_screw'][1]}, and the ramp's assembly drawing (PDF 78 / printed 74, item 4) shows the gate just behind the paired screws of the side ramp's guard, as on the first machine. "
		"The lamp drawing (PDF 41 / printed 37) prints the socket at 0.723, 0.419, nearer to the lower place, but it moves the tower's lamps to the front as well. Two measured machines carry the sign at the recorded place, and so does a third (listing 71518).",
		"- The bulbs of the signs on some machines are LED bulbs or carry coloured caps. They stand in the factory's own sockets; the read is the bulb's round end, and the two machines still agree within the limit.",
		"- `rivet-14-below` shows on one photograph only and takes its height from its neighbour `rivet-13-below`.", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		for seed in (camera_seed(root), camera_seed(root, BELOW)):
			for key, photo in seed["photos"].items():
				path = manuals / photo["image"]["path"]
				if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
					raise RuntimeError(f"camera photograph absent or changed: {key}")
