"""Back to the Future (Data East 1990) placements: a photo register over the retained table's playfield picture, cameras for the parts above the board and on the back panel, and the bulbs whose place stays open."""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

MACHINE_ID = "data-east.back-to-the-future.1990"
TABLE = "vpx-table.back-to-the-future-1.4"
MANUAL = f"manual.{MACHINE_ID}"
PHOTOS = "photos.back-to-the-future.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "20fc4fe9530757cc3c336145687586dca28dd66ed2e5da64df454c9d0e7cbec6"
CAMERAS = Path("tools/seeds/data-east/back-to-the-future-1990-photo-cameras.json")
CAMERAS_SHA = "a00be25a6478050cb6552f0e739633f58fdb00a8e506bb8070e66e219ffce73a"
ILLUMINATION_RELAY = 11
RAMP_SWITCH_OPEN = "ramp-switch-31"

INSERTS = (*range(1, 15), *range(17, 25), *range(40, 46), *range(49, 56), 57, 58, 59, 61, 62, 63)
LANES = (17, 18, 19, 20)
TROUGH = (11, 12, 13)
BUMPERS = {46: 17, 47: 18, 48: 19}
SLINGSHOTS = {"left": (21, 20), "right": (22, 21)}
# The holes in the board that carry a socket of the general illumination, then the bulb in each bumper.
ILLUMINATION = (*(f"gi-hole-{n:02d}" for n in range(1, 23)), *(f"bumper-{n}" for n in BUMPERS))
# The six bulbs below each ramp stand in the order red, yellow, green, red, yellow, green from the rear.
RAMP_FLASHERS = {1: (3, 6), 2: (2, 5), 3: (1, 4)}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"trough-switch-{n}" for n in TROUGH}
	plan.update({("switch", n): f"lane-slot-{n}" for n in LANES})
	plan.update({("switch", 10): "outhole-arm", ("switch", 14): "lane-slot-14-rear", ("switch", 29): "vuk-cup", ("switch", 45): "clock-eject-cup"})
	for switch, coil in BUMPERS.items():
		plan.update({("switch", switch): f"bumper-{switch}", ("solenoid", coil): f"bumper-{switch}"})
	for side, (switch, coil) in SLINGSHOTS.items():
		plan.update({("switch", switch): (f"{side}-slingshot-hole-rear", f"{side}-slingshot-hole-front"), ("solenoid", coil): f"{side}-slingshot-arm"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan.update({("lamp", n): f"socket-{n}" for n in (16, 33, 64)})
	plan.update({("solenoid", output): tuple(f"ramp-{side}-{k}" for side in ("left", "right") for k in order) for output, order in RAMP_FLASHERS.items()})
	plan.update({("solenoid", 4): "cable hole left", ("solenoid", 6): ("flash-hole-left-1", "flash-hole-left-2"), ("solenoid", 9): ("flash-hole-right-1", "flash-hole-right-2"), ("solenoid", ILLUMINATION_RELAY): ILLUMINATION,
		("solenoid", 13): "insert-40", ("solenoid", 14): ("flash-tube-14-left", "flash-tube-14-right"), ("solenoid", 15): ("flash-tube-15-left", "flash-tube-15-right"),
		("solenoid", 25): "outhole-arm", ("solenoid", 26): "trough-switch-13", ("solenoid", 27): "lock-cutout", ("solenoid", 28): "clock-eject-cup", ("solenoid", 29): "vuk-cup", ("solenoid", 30): "drop-target-slot"})
	return plan


PLAN = _plan()
_BUMPER = "the turbo bumper's centre"
_BACKBOX = "The other bulbs of this drive are in the back box"
_RAMPS = "two bulbs below the left ramp, the rear one first, then the two at the same places below the right ramp"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 10): "the free end of the switch's arm, at the outhole", **{("switch", n): "the switch in the ball trough below the board" for n in TROUGH},
	("switch", 14): "the rear end of the slot of the rollover's wire, in the shooter lane", **{("switch", n): "the slot of the rollover's wire" for n in LANES},
	("switch", 29): "the cup of the vertical up-kicker, whose switch stands at its side below the board", ("switch", 45): "the cup of the clock eject, whose switch stands at its side below the board",
	**{("switch", n): _BUMPER for n in BUMPERS}, **{("switch", n): "the two holes for the leaf switches behind the slingshot's rubber, the rear one first" for n, _ in SLINGSHOTS.values()},
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS}, **{("lamp", n): "the socket of the small bulb below the large round window, seen from below" for n in (16, 33)}, ("lamp", 64): "the socket on the lamp board below the insert, seen from below; it has the number 64 beside it",
	**{("solenoid", n): _RAMPS for n in RAMP_FLASHERS}, ("solenoid", 4): f"the hole in the board through which the wires of its amber dome pass; the dome stands above it on the plastic in front of the ball lock. {_BACKBOX}",
	("solenoid", 6): "the two holes in the rear left corner of the board, through which the bulbs shine, then the two bulbs on the back panel", ("solenoid", 9): "the two holes in the rear right corner of the board, through which the bulbs shine, then the two bulbs on the back panel",
	("solenoid", ILLUMINATION_RELAY): "the 22 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper, then the socket at the middle of the board's rear edge. Coin door and back box have further bulbs",
	("solenoid", 13): f"the round window in front of the spinner, which the drive shares with lamp 40. {_BACKBOX}", **{("solenoid", n): f"the two bulbs in round tubes below the large window, on both sides of the socket of lamp {lamp}. {_BACKBOX}" for n, lamp in ((14, 16), (15, 33))},
	**{("solenoid", coil): f"{_BUMPER}; the coil is in its body below the board" for coil in BUMPERS.values()}, **{("solenoid", coil): "the slot of the slingshot's arm; the coil hangs below the board" for _, coil in SLINGSHOTS.values()},
	("solenoid", 25): "the outhole, at the free end of the switch's arm; the coil beside it kicks the ball from there into the trough", ("solenoid", 26): "the last position of the trough, from which the coil throws the ball into the shooter lane",
	("solenoid", 27): "the cutout in the board in which the lock's cam turns; the coil stands beside it below the board", ("solenoid", 28): "the cup in which the ball rests; the coil stands below it", ("solenoid", 29): "the cup in which the ball rests; the coil stands below it",
	("solenoid", 30): "the middle of the slot in which the three targets stand; the coil hangs beside the bank below the board",
}

# Parts that only cameras place: the part in the camera seed, and what it is.
_TARGET = "the middle of the target's face"
LETTERS = dict(zip(range(25, 33), "DELOREAN"))
RAISED: dict[placements.Key, tuple[str, str]] = {
	("switch", 28): ("spinner-28", "the middle of the spinner's plate"), ("switch", 30): ("ramp-switch-30", "the switch on the left branch of the ramp, in the rear left corner"),
	**{("switch", n): (f"target-{n}", _TARGET) for n in (25, 26, 27, *range(33, 38), 41, 42, 43)}, **{("switch", n): (f"lock-switch-{n}", "the switch beside the wire ramp, at the place of one locked ball") for n in (38, 39, 40)},
	**{("lamp", n): (f"sign-{n}", f"the middle of the words {text} on the box over the ramp's mouth; the bulb stands behind them") for n, text in
		((15, "SKILL SHOT"), (56, "TWIN 1885 JACKPOT"), (60, "UNLIMITED MILLIONS"), (46, "LEFT RAMP SKILL SHOT"), (47, "TWIN 2015 JACKPOT"), (48, "UNLIMITED MILLIONS"))},
	**{("lamp", n): (f"letter-{n}", f"the middle of the letter {letter}, number {n - 24} of the eight on the back panel, which the lamp lights from behind") for n, letter in LETTERS.items()},
	("solenoid", 5): ("dome-5", f"the cap of the amber dome in the rear left corner. {_BACKBOX}"), ("solenoid", 8): ("dome-8", f"the cap of the clear dome behind the clock tower. {_BACKBOX}"),
	("solenoid", 12): ("dome-12", f"the cap of the red dome in the rear right corner. {_BACKBOX}"), ("solenoid", 16): ("dome-16", f"the cap of the red dome beside the DOC targets. {_BACKBOX}"),
}
_PANEL_PATH = "Resolution path: a photograph of the back panel's rear side from straight behind, with both ends of the board's rear edge"
_PANEL = "One photograph shows the two bulbs on the rear side of the back panel, from the side. The places are estimates along the row of the letters' sockets, good to about 0.02 for the inner and 0.03 for the outer bulb"
# Places that nothing confirms: the number of the first placement, the places, what they are, and why they stay open.
OBSERVED: dict[placements.Key, tuple[int, tuple[tuple[float, float], ...], str, str]] = {
	("switch", 31): (1, ((0.823, 0.023),), "the switch on the right branch of the ramp, in the rear right corner, from 4 photographs through cameras", "It lies about 0.013 behind the parts of the board to which the cameras are fitted. Resolution path: two photographs of one machine from different sides that show the switch with the board's rear corners"),
	("solenoid", 6): (3, ((0.12, 0.0), (0.02, 0.0)), "the inner and the outer bulb at the left end of the back panel", f"{_PANEL}. {_PANEL_PATH}"),
	("solenoid", 9): (3, ((0.795, 0.0), (0.852, 0.0)), "the inner and the outer bulb at the right end of the back panel", f"{_PANEL}. {_PANEL_PATH}"),
	("solenoid", ILLUMINATION_RELAY): (26, ((0.55, 0.0),), "the socket at the middle of the board's rear edge", "It stands just behind the edge, outside the controls of every picture. Resolution path: a photograph of the board's rear edge from above with the back panel removed"),
}
# Outputs without any place on the playfield.
UNPLACED: dict[placements.Key, str] = {
	("solenoid", 7): "Three of its four bulbs are in the back box. The coil wiring calls the group CENTER RAMP / TOP LEFT INSERT, so the fourth belongs to the middle of the ramp, but no drawing, no photograph and no line of the retained table's script shows it. "
		"Resolution path: an owner runs the coil test of an unmodified machine and notes which bulb outside the back box flashes while the display reads FLASHER TOP CENT",
}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "emitter"}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Back to the Future (Data East 1990)", driver="bttf_a28", definition=Path("machines/partial/data-east/back-to-the-future-1990.json"),
	geometry=Path("tools/seeds/data-east/back-to-the-future-1990-geometry.json"), geometry_sha256="5957e2c38293fd47cbe94e15a8e42ea7027d064327edf39029b67aa8475feee4",
	register=Path("tools/seeds/data-east/back-to-the-future-1990-photo-register.json"), register_sha256="570ba70dbdb60a5a3ec87f52508e900766ace361b8f209ed00275677d6a8ef85",
	table=placements.Table(source=TABLE, folder=Path("data-east/back-to-the-future-1990"), filename="Back To The Future (Data East 1990) 1.4.vpx", sha256="f647f665f56db22564315adf3660df4bf2d9c30071a1fe9e68fe759f8a9d8acf",
		size=139427840, manifest_sha256="af7f51cc5383e867bb0ff088776252f57f6443b26807e69ce764ed6400869ae8", file_count=1270, byte_count=163664256, script_sha256="33819082569953cec4239379cbd2e565086df737f1591004a88ccfee69a0c784", extracted="vpxtool-extract"),
	frame_picture="a picture of the whole board that the table draws edge to edge", page_sources={"photos-20270101/": PHOTOS, "vpxtool-extract/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST),), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	roles={("solenoid", n): "emitter" for n in (*range(1, 10), *range(11, 17))},
)
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _objects(root: Path, seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The artwork that holds the cameras, and what checks the parts: the table's objects and the register's positions."""
	geometry, positions = placements.read_seeds(GAME, root)[0], placements.positions(GAME, root)["positions"]
	return {**{name: tuple(point) for name, point in seed["artwork"].items()}, **{name: (p["x"], p["y"]) for name, p in positions.items()}, **{name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}}


def seen(root: Path) -> dict[str, Any]:
	"""Every part as the cameras see it; a part too far from its object, or outside the controls, stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, _objects(root, seed))


def stable(root: Path) -> dict[str, Any]:
	"""How far each part moves from its measured place with the lenses that the controls allow and with the difference between two readers, the observed ramp switch included; slow, so tests run it only with the retained evidence."""
	seed = camera_seed(root)
	parts = {**seed["parts"], **{name: {"reads": item["reads"]} for name, item in seed["observed"].items()}}
	bare = {**seed, "parts": {name: {k: v for k, v in part.items() if k != "object"} for name, part in parts.items()}}
	return stability.measure(bare, _objects(root, seed), list(parts), lens_range="controls")


def letters(root: Path) -> dict[int, dict[str, float]]:
	"""The letters of the back panel, placed by two sets of photographs; refused unless the sets agree along the panel."""
	seed = camera_seed(root)
	parts, moved, limit, out = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], {}
	for lamp in LETTERS:
		part, second = f"letter-{lamp}", f"letter-{lamp}-second"
		machines = [{seed["photos"][key]["machine"] for key in seed["parts"][name]["reads"]} for name in (part, second)]
		if machines[0] & machines[1]:
			raise RuntimeError(f"{part}: both sets of photographs show {sorted(machines[0] & machines[1])}")
		apart = round(abs(parts[part]["x"] - parts[second]["x"]), 3)
		if max(apart, moved[second]["apart_mixed_along"], moved[part]["mixed_along"], moved[second]["mixed_along"]) > limit:
			raise RuntimeError(f"{part}: the two sets do not put it at the same place along the panel")
		out[lamp] = {"first": parts[part]["x"], "second": parts[second]["x"], "apart": apart, "apart_mixed": moved[second]["apart_mixed_along"]}
	return out


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The placements that only the cameras give."""
	seed, devices, rows = camera_seed(root), placements.devices_by_key(definition), []
	parts, moved, limit, panel = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], letters(root)
	for name in parts:
		if moved[name]["mixed_along" if "panel" in seed["parts"][name] else "mixed"] > limit:
			raise RuntimeError(f"{name}: it moves farther than {limit}")
	for key, (part, what) in sorted(RAISED.items()):
		place, along = parts[part], key[0] == "lamp" and key[1] in LETTERS
		note = f"{what.rstrip('.')}; {place['height']} units above the board, from {place['photos']} photographs through cameras; it moves by at most {moved[part]['mixed_along' if along else 'mixed']}{' along the panel' if along else ''} with the lenses and the readers"
		if along:
			other = panel[key[1]]
			note += f". Photographs of other machines put it at x {other['second']} instead of {other['first']}. The panel stands on the rear edge of the board, so y is 0"
		elif "object" in place:
			note += f", and the object `{place['object']}` of the table lies {place['offset']} away"
		rows.append({"group": key[0], "address": key[1], "device_id": devices[key]["id"], "placement_id": f"placement.{key[0]}-{key[1]}", "part": part, "role": ROLES[key[0]], "x": place["x"], "y": 0.0 if along else place["y"],
			"status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	return rows


def observed_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The places that no second picture or no enclosing control confirms."""
	seed, devices, rows = camera_seed(root)["observed"][RAMP_SWITCH_OPEN], placements.devices_by_key(definition), []
	if OBSERVED["switch", 31][1] != ((seed["x"], seed["y"]),):
		raise RuntimeError("the right ramp switch is not where the camera seed has it")
	for key, (first, places, what, reason) in sorted(OBSERVED.items()):
		for number, (x, y) in enumerate(places, first):
			rows.append({"group": key[0], "address": key[1], "device_id": devices[key]["id"], "placement_id": f"placement.{key[0]}-{key[1]}" + (f"-{number}" if key in PLAN else ""), "role": ROLES[key[0]], "x": x, "y": y,
				"status": "observed", "what": what, "reason": reason, "source_refs": [PHOTOS, MANUAL]})
	return rows


def _add(device: dict[str, Any], row: dict[str, Any]) -> None:
	spatial = device.setdefault("spatial", {"status": row["status"], "placements": []})
	spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": list(row["source_refs"])}})
	if row["status"] != "validated":
		spatial["status"] = row["status"]
	note = f" Position: {row['projection']}." if "projection" in row else f" Position not confirmed for {row['what']}: {row['reason']}."
	physical = device.setdefault("physical", {})
	if note.strip() not in physical.get("notes", ""):
		physical["notes"] = (physical.get("notes", "") + note).strip()


def _filled(definition: dict[str, Any]) -> dict[str, Any]:
	"""The shared functions want a disposition on every device; an output without a place gets a stand-in while they run."""
	devices = placements.devices_by_key(definition)
	for key in UNPLACED:
		if "spatial" in devices[key]:
			raise RuntimeError(f"{devices[key]['id']} has a place and is named as unplaced")
		devices[key]["spatial"] = {"status": "not_applicable", "reason": "stand-in"}
	return devices


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, observed = placements.devices_by_key(definition), observed_rows(definition, root)
	for row in raised_rows(definition, root) + [r for r in observed if (r["group"], r["address"]) not in PLAN]:
		_add(devices[row["group"], row["address"]], row)
	_filled(definition)
	placements.apply(GAME, definition, root)
	for key, why in UNPLACED.items():
		del devices[key]["spatial"]
		devices[key]["physical"]["notes"] += f" It has no placement. {why}."
	for row in observed:
		if (row["group"], row["address"]) in PLAN:
			_add(devices[row["group"], row["address"]], row)
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	filled = deepcopy(definition)
	_filled(filled)
	data, seed, photographed = placements.report(GAME, filled, root), camera_seed(root), seen(root)
	devices, observed, raised = placements.devices_by_key(definition), observed_rows(definition, root), raised_rows(definition, root)
	for key in UNPLACED:
		del data["not_applicable"][devices[key]["id"]]
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"],
		"letters": {str(lamp): item for lamp, item in letters(root).items()}, "placements": raised, "notes": seed["notes"], "other_sets": seed["other_sets"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	data["observed_placements"], data["observed_part"] = observed, seed["observed"]
	data["placement_count"] += len(raised) + len(observed)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in observed]
	data["unplaced"] = {devices[key]["id"]: why for key, why in UNPLACED.items()}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, observed = data["raised"], data["observed_placements"]
	rows = [*data["placements"], *raised["placements"], *observed]
	per = Counter((row["group"], row["address"], row["device_id"]) for row in rows)
	kinds = Counter(group for group, _, _ in per)
	*most, last = (f"`{device}` with {count}" for (_, _, device), count in sorted(per.items(), key=lambda item: item[0][2]) if count > 1)
	several = ", ".join(most) + " and " + last
	shared = placements.report_markdown(GAME, data).rstrip("\n").split("\n")
	if "one placement each" not in shared[2]:
		raise RuntimeError("the shared report's summary moved")
	shared[2] = (f"{kinds['switch']} switches, {kinds['lamp']} lamps and {kinds['solenoid']} outputs have one placement each, except {several}: {len(rows)} in all. "
		f"{len(rows) - len(data['unresolved'])} are `validated`. The other {len(data['unresolved'])} are `observed`: " + ", ".join(f"`{row['placement_id']}`" for row in data["unresolved"])
		+ ". " + ", ".join(f"`{device}`" for device in data["unplaced"]) + " has no placement. The JSON report lists every position with its checks.")
	lines = ["\n".join(shared), "", "## Output without a place", "", *(f"- `{device}`: {why}." for device, why in data["unplaced"].items()), "", "## The parts above the board and the back panel", "",
		f"{len(raised['placements'])} placements, all `validated`, come from photographs through cameras: {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the readers' reads and every lens that the controls allow; a letter on the back panel must do so along the panel.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Checked by, distance | Mixed | Worst |", "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {p['object'] + ', ' + str(p['offset']) if 'object' in p else '-'} | {moved['mixed']} | {moved['worst']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "### The letters of the back panel, from two sets of photographs", "", "| Lamp | First set, x | Second set, x | Apart | Apart for every mixture of the readers |", "| ---: | ---: | ---: | ---: | ---: |",
		*(f"| {lamp} | {item['first']} | {item['second']} | {item['apart']} | {item['apart_mixed']} |" for lamp, item in raised["letters"].items()), "", "No machine is in both sets.",
		"", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		"For comparison:", "", *(f"- {text}" for text in raised["other_sets"]), "", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), "",
		"## Places that are not confirmed", "", "| Placement | x | y | What |", "| --- | ---: | ---: | --- |", *(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | {row['what']} |" for row in observed), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")
