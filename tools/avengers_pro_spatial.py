"""The Avengers Pro (2012) placements, measured on the Pro's own maps and on photographs of a Pro.

The Pro manual draws every hole of the board on its coil and lamp maps, but prints labels over them. The
Limited Edition's plan of the same board has no labels, so it is the frame. The Pro's maps and photographs
are fitted to it through holes that both show. Where the two boards differ, the Pro's own pictures count.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any, Callable

import avengers_le_spatial as le
from build_external_evidence_manifest import check_manifest
import playfield_register as register
from pinmame_game_defs.jsonio import load_json

REGISTER = Path("tools/seeds/stern/avengers-pro-2012-photo-register.json")
REGISTER_SHA = "2eca830289380fb73fc36c088cb04a9f7905268d11d66392220af34c622d28cd"
RETAINED_GAME = "avengers-pro-2012"
MANUAL_PATH = Path("by-machine/stern.avengers-pro.2012/official-stern-avengers-pro-manual/Avengers-Pro-Manual.pdf")
MANUAL_SHA = "fdabec154947bc814d1b172fe68e91ad440780282c759f71668cfe7754f50031"
BORROWED = ("plan", "top-view", "bottom-view")

MANUAL = "manual.avengers-pro"
SCRIPT = "vpx.avengers-pro.vpw-1-3-1"
RUNTIME = "runtime.avengers-pro.boot-start"
TARGET_LAMPS = "runtime.avengers-pro.avs-170.target-lamps"
TABLE = "vpx-table.avengers-pro-archive-45de3964"
GALLERY = "photos.avengers-pro.pinside-gallery"
PAGE_SOURCES = {"coil-map": MANUAL, "lamp-map": MANUAL, "switch-map": MANUAL, "flyer": GALLERY, "owner": GALLERY, "table": TABLE}
OUTLINES = ("coil-map", "lamp-map", "plan")
GI_BULBS = 27

CABINET_SWITCHES = (le.CABINET_SWITCHES - {86}) | {15, 16}
CABINET_LAMPS = {1: "cabinet.start", 2: "cabinet.tournament-start"}
CABINET_OUTPUTS = {8: "cabinet.shaker", 24: "cabinet.coin-meter"}
BANKS = {"thor-bank": (4, 3, 2, 1), "hulk-bank": (52, 53, 54, 55)}
STACKED_LAMPS = (71, 73, 75)
UNUSED_LAMPS = (40, 56, 59, 64, 72, 74, 76, 77, 79, 80)


def plan() -> dict[tuple[str, int], list[tuple[str, str]]]:
	"""Every placed device: its group and address, and for each placement a suffix and its position name."""
	switches: dict[int, list[str]] = {n: [f"target-{n}"] for n in (1, 2, 3, 4, 7, 13, 14, 34, 35, 36, 52, 53, 54, 55, 63)}
	switches.update({n: [f"lane-{n}"] for n in (10, 11, 12, 23, 24, 25, 28, 29, 33, 47, 61)})
	switches.update({n: [f"trough-{n}"] for n in range(18, 23)})
	switches.update({
		26: ["sling-switch-left-rear", "sling-switch-left-front"], 27: ["sling-switch-right-rear", "sling-switch-right-front"],
		30: ["lamp-60"], 31: ["lamp-61"], 32: ["lamp-62"], 41: ["hulk-figure"], 42: ["hulk-figure"], 43: ["ramp-exit-left"], 44: ["spinner"],
		45: ["tesseract-disc"], 46: ["tesseract-disc"], 48: ["ramp-exit-right"], 49: ["lock-49"], 50: ["lock-50"], 51: ["lock-51"], 57: ["hulk-plate"], 62: ["eject-hole"],
		81: ["flipper-shaft-right"], 83: ["flipper-shaft-left"],
	})
	coils = {
		1: ["trough-lift"], 2: ["lane-slot-mouth"], 3: ["hulk-figure"], 4: ["hulk-figure"], 5: ["eject-hole"], 6: ["hulk-bank"], 7: ["gate-7"], 9: ["lamp-60"], 10: ["lamp-61"], 11: ["lamp-62"],
		12: ["ramp-gate"], 13: ["sling-arm-left"], 14: ["sling-arm-right"], 15: ["flipper-shaft-left"], 16: ["flipper-shaft-right"], 17: ["hulk-figure"], 18: ["red-dome"], 19: ["flasher-19"],
		20: ["sling-dome-right", "sling-dome-left"], 21: ["spot-right-mouth"], 22: ["lock-post"], 23: ["hulk-magnet"], 25: ["flasher-25"], 26: ["tesseract-disc"],
		**{26 + n: [f"panel-dome-{n}"] for n in range(1, le.PANEL_PARTS + 1)},
	}
	out: dict[tuple[str, int], list[tuple[str, str]]] = {}
	for group, items in (("switch", switches), ("solenoid", coils)):
		for address, names in items.items():
			out[group, address] = [("" if len(names) == 1 else str(i), name) for i, name in enumerate(names, 1)]
	# These two had one placement before the second contact got its own.
	for address in (26, 27):
		out["switch", address] = [("" if i == 0 else str(i + 1), name) for i, name in enumerate(switches[address])]
	for n in range(3, 81):
		if n not in UNUSED_LAMPS:
			out["lamp", n] = [("", f"lamp-{n}")]
	out["gi", 0] = [(str(n), f"gi-{n}") for n in range(1, GI_BULBS + 1)]
	return out


# Shown by one drawing or placed by the table; no second picture confirms the part or its place.
ANCHORS = {
	"ramp-exit-left": ("top-view", "ramp-exit-left"), "red-dome": ("top-view", "red-dome"), "spot-right-mouth": ("top-view", "spot-right-mouth"), "lock-post": ("bottom-view", "down-post"),
	"lock-49": ("top-view", "lock-49"), "lock-50": ("top-view", "lock-50"), "lock-51": ("top-view", "lock-51"), "lane-61": ("plan", "lane-58"),
}
# Devices whose placement stays observed, with the reason that goes into the device's note.
_LOCK = "The placement is the opto pair's own on the Limited Edition's top view of the lock. The Pro's switch map prints one box beside the lane for all three, and the photographs of a Pro show the lock beyond their controls."
_STACK = "The three lamps stand one above another on the upright plastic at the left rear, so they share one point of the board but not one height. The lamp map prints one box for all three beside the place; the point comes from the retained table alone."
OBSERVED = {
	("switch", 41): le.HULK_ROTATION, ("switch", 42): le.HULK_ROTATION, ("switch", 45): le.DISC_OPTOS, ("switch", 46): le.DISC_OPTOS,
	("switch", 43): "The sensor is an opto pair on the left ramp; the placement is the end of the ramp on the Limited Edition's top view, not the beam. The retained table has its switch 0.008 away.",
	("switch", 48): "The placement is the retained table's switch at the end of the right ramp. The switch map's label stands beside it.",
	("switch", 49): _LOCK, ("switch", 50): _LOCK, ("switch", 51): _LOCK,
	("switch", 61): "The placement is the slot on the Limited Edition's plan of the holes, and a photograph of a Pro from above shows the lane 0.004 from it, beyond its controls. The Pro's own maps draw the slot 0.03 further to the front.",
	("lamp", 28): "The Pro's coil and lamp maps draw the insert here, 0.10 to the rear of where the retained table has it. The ramp hides it on every photograph of a Pro at hand.",
	**{("lamp", n): _STACK for n in STACKED_LAMPS},
	("solenoid", 12): "The placement is the gate's wall in the retained table. The box on the coil map stands a fifth of the board further to the front, and the Limited Edition's top view shows its gate coil for that ramp at (0.059, 0.308).",
	("solenoid", 18): "The placement is the point of the board below the red dome on the left ramp, the only flash lamp at the left side on the photographs of a Pro. The retained table has this lamp there too. The box on the coil map stands a quarter of the board further to the front, where the board has no opening for it.",
	("solenoid", 19): "The placement is the hole where the Limited Edition's coil map draws its flash lamp 19. The Pro's coil map draws the same hole, but its box stands below it and hides another; the retained table puts the lamp at the oval opening behind it, at (0.954, 0.356).",
	("solenoid", 20): "The two red domes stand on the plastics of the slingshots. The placements are the retained table's domes; the Limited Edition's top view has both within 0.01.",
	("solenoid", 21): "The placement is the mouth of the right one of two lamps in reflectors that stand beside the left pop bumper and point at Hulk; the retained table lights this output there. The coil chart lists one bulb, and no source says which of the two it is or what drives the other. The box on the coil map stands beside Hulk.",
	("solenoid", 22): "The placement is the slot in the board beside the lock on the Limited Edition's bottom view. The box on the Pro's coil map stands next to it. No drawing names the part that reaches through the slot.",
	("solenoid", 26): "The placement is the middle of the Tesseract's disc, on which the coil map prints this output and where the retained table lights it. No picture shows the lamp.",
}
PROJECTED = {
	**{("switch", n): "The two leaf switches stand behind the slingshot's rubber; each has its own placement." for n in (26, 27)},
	**{("switch", n): "Placed at the flipper's shaft, whose crank opens the contact below the board." for n in (81, 83)},
	**{key: "The working table's script gives the left bumper the right one's address and the other way round. The placement follows the manual's maps." for key in (("switch", 30), ("switch", 31), ("solenoid", 9), ("solenoid", 10))},
	("switch", 23): "Placed at the middle of the slot at the front end of the shooter lane.",
	**{("solenoid", n): "Placed at the opening Hulk stands in; the coil turns him from below." for n in (3, 4)}, ("solenoid", 17): "Placed at the opening Hulk stands in; the coil works the arms of the figure above it.",
	**{("solenoid", n): le.PROJECTED["solenoid", n] for n in (1, 2, 13, 14, 15, 16)}, ("solenoid", 6): "Placed at the middle of the bank's opening; one coil resets all four targets from below.",
	**{("solenoid", 26 + n): le.PROJECTED["solenoid", 26 + n] for n in range(1, le.PANEL_PARTS + 1)},
	("gi", 0): "The Pro manual neither counts nor draws the general illumination bulbs. The 27 placements are the retained table's bulbs, moved to the board's own bulb hole where one lies within 0.02. All stay observed, and their number is not the machine's.",
}


def read_seed(root: Path) -> dict[str, Any]:
	if not (root / REGISTER).is_file() or le.sha(root / REGISTER) != REGISTER_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {REGISTER}")
	return framed(load_json(root / REGISTER), le.read_seed(root))


def framed(seed: dict[str, Any], other: dict[str, Any]) -> dict[str, Any]:
	"""The seed with the Limited Edition's plan and views of the same board, which carry the Limited Edition's lamp numbers."""
	pages = {key: {**page, "reads": {name: {"pixel": pixel} for name, pixel in page["reads"].items()}} for key, page in seed["pages"].items()}
	return {**seed, "pages": {**{key: other["pages"][key] for key in BORROWED}, **pages}, "other": other}


def bank(seed: dict[str, Any], name: str, addresses: tuple[int, ...]) -> dict[str, dict[str, Any]]:
	"""The four targets of a bank, evenly spaced along the opening that the plan and the Pro's lamp map draw."""
	ends = [le._read(seed, "plan", f"{name}-{end}") for end in ("first", "last")]
	apart = max(register.distance(point, le._read(seed, "lamp-map", f"{name}-{end}")) for point, end in zip(ends, ("first", "last")))
	if apart > seed["drawing_limit"]:
		raise ValueError(f"the opening of {name} lies {apart:.4f} away on the lamp map")
	out = {}
	for i, n in enumerate(addresses):
		x, y = (ends[0][axis] + (2 * i + 1) / 8 * (ends[1][axis] - ends[0][axis]) for axis in (0, 1))
		checks = [{"page": "lamp-map", "part": "the ends of the opening", "offset": round(apart, 4)}]
		if name == "thor-bank":
			# The switch map numbers the four plates from the rear; which address each has comes from the ROM.
			offset = register.distance((x, y), le._read(seed, "switch-map", f"plate-thor-{i + 1}"))
			if offset > seed["limit"]:
				raise ValueError(f"target {n} lies {offset:.4f} from its plate on the switch map")
			checks.append({"page": "switch-map", "part": "the target's plate", "offset": round(offset, 4)})
		out[f"target-{n}"] = {"x": round(x, 3), "y": round(y, 3), "basis": "its quarter of the bank's opening on the plan of the holes", "pages": ["plan", *(check["page"] for check in checks)], "checks": checks}
	return out


def trough(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The four-ball trough: the side view in the Limited Edition's manual draws it, and the Pro's lamp map draws the same opening."""
	corners = [name for name in seed["pages"]["lamp-map"]["reads"] if name.startswith("trough-")]
	apart = max(register.distance(le._read(seed, "plan", name), le._read(seed, "lamp-map", name)) for name in corners)
	if len(corners) != 3 or apart > seed["drawing_limit"]:
		raise ValueError(f"the trough's opening lies {apart:.4f} away on the lamp map")
	drawn = le.trough(seed["other"])
	names = {"trough-lift": "trough-lift", **{f"trough-{n}": f"trough-{n + 1}" for n in range(18, 23)}}
	return {name: {**drawn[there], "pages": [*drawn[there]["pages"], "lamp-map"], "checks": [*drawn[there]["checks"], {"page": "lamp-map", "part": "three corners of the opening", "offset": round(apart, 4)}]} for name, there in names.items()}


def back_panel(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The six domes of the panel: two photographs of a Pro must show them in the same row.

	Both cameras stand over the middle of the board, so the raised row is only stretched about the middle.
	"""
	out = {name: {**item, "pages": list(item["pages"]), "checks": list(item["checks"])} for name, item in le.back_panel(seed["other"]).items() if name.startswith("panel-dome-")}
	for page in ("flyer", "owner"):
		pairs = {name: (item["x"] - 0.5, le._read(seed, page, name.removeprefix("panel-"))[0] - 0.5) for name, item in out.items() if name.removeprefix("panel-") in seed["pages"][page]["reads"]}
		stretch = sum(x * d for d, x in pairs.values()) / sum(d * d for d, _ in pairs.values())
		for name, (drawn, seen) in pairs.items():
			offset = abs(seen / stretch - drawn)
			if len(pairs) < 5 or not 1.0 < stretch < 1.25 or offset > seed["drawing_limit"]:
				raise ValueError(f"{name} lies {offset:.4f} from its place in the row on {page}")
			out[name]["pages"].append(page)
			out[name]["checks"].append({"page": page, "part": "its place in the photograph's row", "offset": round(offset, 4)})
	return out


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and pages."""
	return located(read_seed(root))


def located(seed: dict[str, Any]) -> dict[str, Any]:
	measured, edges = register.evaluate(seed, {}), le.board_edges(seed)
	drawn = {page: item for page, item in le.board_edges(seed["other"]).items() if page in BORROWED}
	out = le.confirmed(seed, measured, {**drawn, **edges}, lambda name, page, read: page in OUTLINES)
	for name, addresses in BANKS.items():
		out.update(bank(seed, name, addresses))
	out.update(trough(seed))
	out.update(back_panel(seed))
	ends = [out[f"lane-slot-{end}"] for end in ("end", "mouth")]
	out["lane-23"] = {"x": round((ends[0]["x"] + ends[1]["x"]) / 2, 3), "y": round((ends[0]["y"] + ends[1]["y"]) / 2, 3), "basis": "middle of the slot between its two ends", "checks": [check for end in ends for check in end["checks"]], "pages": ends[0]["pages"]}
	for name, (page, read) in ANCHORS.items():
		x, y = le._read(seed, page, read)
		out[name] = {"x": round(x, 3), "y": round(y, 3), "basis": "drawn there", "checks": [], "pages": [page], "settled": False}
	for name, item in seed["table"]["points"].items():
		out[name] = {"x": round(item["x"], 3), "y": round(item["y"], 3), "basis": f"the table's {', '.join(item['objects'])}", "checks": [], "pages": ["table"], "settled": False}
	for name, read in seed["gi_holes"].items():
		x, y = le._read(seed, "plan", read)
		apart = register.distance((x, y), (out[name]["x"], out[name]["y"]))
		if apart > seed["limit"]:
			raise ValueError(f"{name}: the board's bulb hole lies {apart:.4f} from the table's bulb")
		out[name] = {"x": round(x, 3), "y": round(y, 3), "basis": f"the board's bulb hole beside {out[name]['basis']}", "checks": [], "pages": ["table", "plan"], "settled": False}
	return {"register": measured, "board_edges": {page: item["largest_offset"] for page, item in edges.items()}, "positions": {name: {**item, "pages": list(dict.fromkeys(item["pages"]))} for name, item in out.items()}}


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	known, devices, out = positions(root)["positions"], le.devices_by_key(definition), []
	for (group, address), items in sorted(plan().items()):
		device = devices[group, address]
		role = "sensor" if group == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for suffix, name in items:
			position = known[name]
			settled = position.get("settled", True) and (group, address) not in OBSERVED
			out.append({"group": group, "address": address, "device_id": device["id"], "placement_id": f"{device['id']}.{role}" + (f".{suffix}" if suffix else ""), "position": name, "role": role, "x": position["x"], "y": position["y"],
				"basis": position["basis"], "status": "validated" if settled else "observed", "source_refs": list(dict.fromkeys([*(PAGE_SOURCES.get(page, le.MANUAL) for page in position["pages"]), *([TARGET_LAMPS] if group == "switch" and name[7:].isdigit() and int(name[7:]) in (1, 2, 3, 4, 52, 53, 54, 55) and name.startswith("target-") else [])]))})
	return out


def _not_applicable(device: dict[str, Any], reason: str, role: str | None, *source_refs: str) -> None:
	device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": {"status": "validated", "source_refs": list(source_refs)}}
	if role:
		device.setdefault("roles", [role])


def apply_spatial(definition: dict[str, Any], root: Path) -> None:
	"""Give every device its placements or the reason it has none."""
	devices = le.devices_by_key(definition)
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition, root):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for key, items in placed.items():
		device = devices[key]
		if device["availability"] == "unused":
			raise RuntimeError(f"{device['id']} is not fitted")
		device["spatial"] = {"status": "observed" if any(r["status"] == "observed" for r in items) else "validated", "placements": [
			{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in items]}
		if key[0] in ("lamp", "solenoid") or key[0] == "switch" and len(items) > 1:
			device.setdefault("physical", {})["quantity"] = len(items)
		for text in (PROJECTED.get(key), OBSERVED.get(key)):
			if text:
				le._note(device, text)
	for kind in ("inputs", "outputs"):
		for device in definition[kind]:
			address = device["binding"]["device"]
			if "spatial" in device:
				continue
			if device["kind"] == "dip_switch":
				_not_applicable(device, "dip_switch", None, MANUAL)
			elif device["kind"] == "virtual":
				_not_applicable(device, "virtual", None, SCRIPT, RUNTIME)
			elif device["availability"] == "unused":
				_not_applicable(device, "unused", None, MANUAL, SCRIPT)
			elif kind == "inputs" and address in CABINET_SWITCHES:
				_not_applicable(device, "cabinet_or_service", CABINET_ROLES[address], MANUAL)
			elif device["kind"] == "lamp" and address in CABINET_LAMPS:
				_not_applicable(device, "cabinet_or_service", CABINET_LAMPS[address], MANUAL, SCRIPT)
			elif kind == "outputs" and device["kind"] != "lamp" and address in CABINET_OUTPUTS:
				_not_applicable(device, "cabinet_or_service", CABINET_OUTPUTS[address], MANUAL, SCRIPT)
			else:
				raise RuntimeError(f"{device['id']} has no placement and no reason to have none")


CABINET_ROLES = {**le.CABINET_ROLES, 66: "cabinet.coin.center", 68: "cabinet.coin.fourth"}

OPEN_POINTS = [
	"The flash lamps of outputs 18, 19, 21 and 26. The coil map's boxes are labels beside the parts: those of 18 and 19 stand up to a quarter of the board in front of the lamps, that of 21 stands beside Hulk and that of 26 covers the disc. Output 18 is placed under the red dome of the left ramp, 19 at one of two openings at the right edge, 21 at one of two reflectors beside the left pop bumper and 26 at the disc. Resolution path: the single coil test of a Pro at outputs 18, 19, 21 and 26, noting which lamp lights, or the wires at the sockets (violet-red is output 18, violet-orange 19, violet-green 21, black-red 26).",
	"The left ramp's gate, output 12, and the lock's post, output 22. The Pro manual has no assembly drawings; the gate comes from the retained table and the post from the Limited Edition's bottom view. Resolution path: a photograph of the left ramp's rear end from above with the plastics off, and one of the board's underside at the lock.",
	"Lamp 28. Both maps of the Pro draw its insert under the left ramp at (0.144, 0.183), the retained table has it at (0.181, 0.281), and the ramp hides it on the photographs. Resolution path: a photograph of a Pro's playfield with the left ramp off, or of its underside.",
	"Lamps 71, 73 and 75. They stand one above another on the upright plastic at the left rear, and only the retained table gives their point. Resolution path: a photograph from above of the left rear corner that shows the plastic with the lane slots of switches 33 and 47.",
	"The right orbit switch, 61. The Limited Edition's plan and a photograph of a Pro agree, but the photograph shows the lane beyond its controls, and the Pro's own maps draw the slot about 1.3 inches further to the front. Resolution path: a photograph of a Pro's right rear corner from above, with the plastics off.",
	"The two optos of Hulk's wheel, switches 41 and 42, and those of the Tesseract's disc, 45 and 46. The maps print one box for each pair. Resolution path: photographs of the two assemblies below the board, or the switch test while each sensor is covered by hand.",
	"The sensors at the ends of the two ramps, switches 43 and 48, and the three opto pairs of the lock, 49 to 51. The Pro's switch map prints labels beside them, and the photographs show them beyond their controls. Resolution path: a photograph of each from straight above that also shows lane slots or inserts on every side of it.",
	"The two domes of output 20 over the slingshots. The retained table and the Limited Edition's top view agree within a tenth of an inch or two, but the photograph from above shows both domes further out. Resolution path: a photograph from straight above each slingshot that shows the dome with the outlane and return-lane slots.",
	"The general illumination. The Pro manual neither counts nor draws its bulbs; the 27 placements follow the retained table, and the Limited Edition's plan of the same board letters 40 bulb holes. Resolution path: a photograph of a Pro's underside, or of a lit Pro with the glass and the plastics off.",
]
NOTES = [
	"The frame is the plan of the holes in the Limited Edition's manual (PDF page 117), because the Pro's own maps print labels over the holes. The Pro's coil and lamp maps repeat it hole for hole within the limits given here, except at lamps 24 to 28, 31 to 36 and the right orbit slot.",
	"The two editions number their lamps differently. A read of `plan`, `top-view` or `bottom-view` carries the Limited Edition's number.",
	"The Pro's maps draw the inserts of lamps 31 to 36 half an inch to an inch further to the rear than two photographs of a Pro. The Limited Edition's plan agrees with the photographs, so these six do not use the Pro's maps.",
	"The Pro's inserts 24 to 27 stand where the Pro's own maps and two photographs of a Pro have them, not where the Limited Edition has its lamps of that row and not where the retained table has them.",
	"The switch map numbers the four THOR targets 1 to 4 from the rear. In the ROM, switch 1 stops lamp 14 blinking, 2 lamp 15 and 3 lamp 16. Switch 4 completes the row, so all four blink again, and lamp 17 is the one left for it. The lamp map has 14 at the front and 17 at the rear. The placements follow the ROM, as the retained table does.",
	"The retained table lights lamp 47 between 50 and 51. The lamp map has 47 to 50 from left to right below the HULK targets, and in the ROM drop targets 52 to 55 light 47 to 50.",
	"The working table swaps the switches of the left and right pop bumpers. The placements follow the switch and coil maps: 30 and output 9 left, 31 and output 10 right.",
	"The retained table swaps lamps 37 and 38. The lamp matrix and the lamp map name 37 the upper one.",
]


def spatial_audit(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	known, placed = positions(root), rows(definition, root)
	used = {r["position"] for r in placed}
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": definition["machine"]["id"], "decision": "partial", "unresolved": OPEN_POINTS,
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the outline of the board on the Limited Edition's plan of the holes; three decimals",
		"seeds": {REGISTER.as_posix(): REGISTER_SHA, le.REGISTER.as_posix(): le.REGISTER_SHA}, "manual_sha256": MANUAL_SHA, "read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"], "table": {"source": TABLE, "extraction": seed["table"]["extraction"]},
		"register": {"limit": seed["limit"], "drawing_limit": seed["drawing_limit"], "board_edges": known["board_edges"], "pages": {key: {"image": page["image"]["path"], "sha256": page["image"]["sha256"], "shows": page["locator"], **known["register"]["pages"][key]} for key, page in seed["pages"].items()}},
		"positions": {name: item for name, item in sorted(known["positions"].items()) if name in used},
		"counts": {"devices": dict(sorted(Counter(group for group, _ in plan()).items())), "placements": len(placed), "observed": sum(r["status"] == "observed" for r in placed)},
		"placements": placed, "projections": {f"{group} {address}": text for (group, address), text in PROJECTED.items()}, "notes": NOTES,
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs") for d in definition[kind] if d["spatial"]["status"] == "not_applicable"},
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts, reg = data["counts"], data["register"]
	lines = ["# The Avengers Pro (Stern 2012) spatial audit", "", f"Every device fitted on the playfield has a position. {counts['observed']} of the {counts['placements']} placements are only observed.", "", "## Unresolved placements", "", *(f"- {text}" for text in data["unresolved"]), "", "## Counts", "",
		f"{counts['devices']['switch']} switches, {counts['devices']['lamp']} lamps, {counts['devices']['solenoid']} solenoid outputs and the general illumination have {counts['placements']} placements.", "", "## Method", "",
		"The frame is the plan of the holes in the Limited Edition's manual. The Pro's own maps and the photographs of a Pro are fitted to it through holes that both show. "
		f"A position is measured on one picture and checked on another. Generation fails when a drawing of the same outline lies more than {reg['drawing_limit']} away, or a label, a plate or a photograph more than {reg['limit']}. A hole that helps to fit a picture takes no part in the fit that checks it.", "",
		data["read_by"]["method"], "", data["read_by"]["verification"], "",
		"| Picture | Shows | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	for key, page in reg["pages"].items():
		lines.append(f"| `{key}` | {page['shows']} | {page.get('controls') or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	edges = ", ".join(f"`{page}` {offset}" for page, offset in reg["board_edges"].items())
	lines += ["", f"No validated position is extrapolated: each lies inside the controls and the edges of the board on the picture that confirms it. Largest distance of a drawing's edge of the board from the plan's: {edges}.", "", "## Placements", "", "| Device | x | y | Status | Position | Basis |", "| --- | ---: | ---: | --- | --- | --- |"]
	for row in data["placements"]:
		lines.append(f"| `{row['device_id']}` | {row['x']} | {row['y']} | {row['status']} | `{row['position']}` | {row['basis']} |")
	lines += ["", "## Projections", "", *(f"- {key}: {text}" for key, text in data["projections"].items()), "", "## Notes", "", *(f"- {note}" for note in data["notes"]), ""]
	return "\n".join(lines)


def table_point(folder: Path, objects: list[str]) -> register.Point:
	"""The mean centre of the named objects of the extracted table, normalized to its board."""
	points = []
	for name in objects:
		(item,) = json.loads((folder / f"{name}.json").read_text(encoding="utf-8")).values()
		centre = item.get("center") or item.get("position")
		corners = [centre] if isinstance(centre, dict) else item["drag_points"]
		points.append(tuple(sum(corner[axis] for corner in corners) / len(corners) / size for axis, size in (("x", le.WIDTH), ("y", le.HEIGHT))))
	return tuple(sum(point[axis] for point in points) / len(points) for axis in (0, 1))


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	le.verify_external(root, configured_root)
	raw = load_json(root / REGISTER)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for page in raw["pages"].values():
			if le.sha(review / page["image"]["path"]) != page["image"]["sha256"]:
				raise RuntimeError(f"register picture changed: {page['image']['path']}")
		if check_manifest(review / raw["retained_artifacts"]["directory"], RETAINED_GAME) != raw["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError("retained photo reads changed")
		for name, item in raw["table"]["points"].items():
			if register.distance(table_point(review / raw["table"]["extraction"], item["objects"]), (item["x"], item["y"])) > 1e-5:
				raise RuntimeError(f"{name}: the retained table has its objects elsewhere")
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None and le.sha(manuals / MANUAL_PATH) != MANUAL_SHA:
		raise RuntimeError("retained manual changed")
