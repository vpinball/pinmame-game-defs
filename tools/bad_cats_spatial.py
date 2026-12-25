"""Bad Cats (1989) placements: a photo register for the parts in the board, the rear panel's lamps, and what stays open.

The retained table lays one flat picture of the bare playfield over its whole playfield, so a pixel divided by the picture's
size is a table coordinate. ``PLAN`` names the register position of every device that the photographs settle. The devices of
``TABLE_PLACES`` keep the place that the table's author gave them and stay ``observed``; those of ``UNPLACED`` have no place.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import check_manifest
from photo_register_placements import confirmed_inside, extrapolation_note
from pinmame_game_defs.jsonio import load_json
import playfield_register as register

MACHINE_ID = "williams.bad-cats.1989"
SEED = Path("tools/seeds/williams/bad-cats-1989-photo-register.json")
SEED_SHA = "aea48a2b5519a5ade13a52c020fa432c1508b61b516dce5ede768b4343c2d9c5"
TABLE, PHOTOS, MANUAL = "vpx.bcats.unclewilly", "pinside.bcats.undersides", "manual.bcats.operations"
PHOTO_FOLDER = "bad-cats-1989/pinside-photographs-2026-12-25"
PHOTO_MANIFEST = "9581533f2ad25e9109977fafc200c05eb66326decee9456e80a65013cc6bc52c"
GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.lamp": "lamp", "pinmame.output.solenoid": "solenoid"}
RELAY = ("solenoid", 10)
MACHINES = {"under3a": "III", "under3": "III", "under4": "IV", "under4b": "IV"}

Key = tuple[str, int]
_INSERT = "the insert; its bulb stands below it"
_SLOT = "the slot of the rollover's wire"
_LEAF = "the drilled hole that lets the leaf switch below the board reach the rubber"
_SLING = "the two drilled holes through which the slingshot's paired leaf switches reach the rubber, the rear one first; both contacts close this one address"
_ARM = "the slot of the slingshot's kick arm"
_JET = "the centre of the jet bumper"
_WHEEL = "the wheel's axis"
_OUTHOLE = "the middle of the opening in which the outhole's switch and kicker sit"
# Device -> (register positions in the order of the placement ids, what the place is).
PLAN: dict[Key, tuple[tuple[str, ...], str]] = {
	**{("lamp", n): ((f"l{n}",), _INSERT) for n in (*range(1, 9), 14, 15, 16, *range(21, 30), *range(33, 54))},
	("lamp", 30): (("spin-insert",), _INSERT),
	**{("switch", n): ((f"sw{n}",), _SLOT) for n in (11, 12, 13, 30, 31, 35, 36)},
	("switch", 14): (("sw14",), "the slot of the shooter lane's switch wire"),
	("switch", 9): (("playfield-tilt",), "the tilt contact on the underside"),
	("switch", 10): (("outhole-opening",), _OUTHOLE), ("solenoid", 1): (("outhole-opening",), _OUTHOLE),
	("switch", 16): (("center-ramp-switch",), "the microswitch on the underside; its actuator comes up at the ramp's entrance, to the right of it"),
	("switch", 23): (("tiger-ramp-switch",), "the microswitch on the underside; the gate that works it hangs in the ramp's entrance, in front and to the right of it"),
	("switch", 19): (("fish-opto-board",), "the cut-out in which the opto board of the linear target stands"),
	("switch", 22): (("Ralfie",), "the ball's place in the Doghouse pocket"), ("solenoid", 3): (("Ralfie",), "the Doghouse pocket from which the arm kicks the ball"),
	("switch", 24): (("Bin",), "the ball's place in the garbage-can hole"), ("solenoid", 5): (("Bin",), "the garbage-can hole from which the arm kicks the ball"),
	("switch", 33): (("sw33",), _LEAF), ("switch", 34): (("rubber-2-hole",), _LEAF), ("switch", 40): (("rubber-3-hole",), _LEAF),
	("switch", 44): (("SFWheel",), _WHEEL + "; the opto sits beside the shaft on the motor control board"),
	("solenoid", 15): (("SFWheel",), _WHEEL + ", which the stepper turns"), ("solenoid", 16): (("SFWheel",), _WHEEL + ", which the stepper turns"),
	("switch", 60): (("sw60",), _JET), ("switch", 61): (("sw61",), _JET), ("switch", 62): (("sw62",), _JET),
	("solenoid", 17): (("sw60",), _JET), ("solenoid", 19): (("sw61",), _JET), ("solenoid", 21): (("sw62",), _JET),
	("switch", 63): (("left-sling-contact-upper", "left-sling-contact-lower"), _SLING), ("switch", 64): (("right-sling-contact-upper", "right-sling-contact-lower"), _SLING),
	("solenoid", 18): (("left-sling-arm",), _ARM), ("solenoid", 20): (("right-sling-arm",), _ARM),
	("solenoid", 4): (("milk-bank-slot",), "the middle of the bank's slot; the reset coil lifts the three targets from below"),
	("solenoid", 6): (("bird-bank-slot",), "the middle of the bank's slot; the reset coil lifts the five targets from below"),
	("solenoid", 25): (("fish-flasher",), "the insert of the playfield bulb; the second bulb of the circuit is in the backbox"),
}
_JET_CAP = "the bulb below the jet bumper's cap"
_DRILLED = "a socket behind a drilled hole"
# Sockets of the general illumination, in the order of their placement numbers.
SOCKETS: tuple[str, ...] = (
	"gi-rear-left", "gi-rear-centre", "gi-behind-fish-target", "gi-left-of-collect-insert", "gi-right-of-fish-target", "gi-fishbowl", "gi-lane-1", "gi-lane-2", "gi-lane-3", "gi-lane-4",
	"gi-tiger-ramp-upper", "gi-tiger-ramp-lower", "gi-right-of-lower-jet", "gi-above-bird-bank", "gi-bird-bank-1", "gi-bird-bank-2", "gi-bird-bank-3", "gi-below-bird-bank", "gi-milk-bank-1", "gi-milk-bank-2",
	"gi-left-sling-upper", "gi-left-sling-lower", "gi-right-sling-upper", "gi-right-sling-lower", "gi-left-lane-guide", "gi-right-lane-guide", "sw61", "sw62",
)
_ONE_MACHINE = "only the photographs of machine III show the socket in its hole; the target bank covers it on machine IV"
# Sockets whose place is settled but whose fitment is not.
DOUBTFUL: dict[str, str] = {
	"gi-rear-centre": "one photograph of machine IV shows a socket here, while machine III's shows the hole open before the last parts went in and mostly hidden afterwards",
	"gi-milk-bank-1": _ONE_MACHINE, "gi-milk-bank-2": _ONE_MACHINE,
	"gi-right-sling-upper": "wires hide most of the socket on all three photographs that show it; the matching hole of the left slingshot holds one",
	"sw61": "one photograph of machine IV shows this bumper's cap lit with the general illumination; no other machine was seen lit", "sw62": "one photograph of machine IV shows this bumper's cap lit with the general illumination; no other machine was seen lit",
}
_BANK = ("the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target")
_ON_RAMP = "the switch sits on the ramp above the board and no photograph found shows it from two sides; the place is the table's trigger"
_DOME = "the photographs show a dome here, but its height keeps a fit in the board's plane from placing it; the place is the table's light"
# Devices that keep the table's place, with the reason why it is not confirmed.
TABLE_PLACES: dict[Key, str] = {
	**{("switch", n): _BANK for n in (*range(25, 30), 37, 38, 39)}, ("switch", 41): _ON_RAMP, ("switch", 43): _ON_RAMP,
	**{("solenoid", n): _DOME for n in (26, 27, 28, 31)},
	("lamp", 31): "the bulb stands in the Doghouse above the board and no photograph found shows its socket; the place is the table's light",
}
PANEL_LAMPS = (9, 10, 11, 12, 13, 17, 18, 19)
_PANEL = "photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden"
# Devices without any place, with what is known.
UNPLACED: dict[Key, str] = {
	("lamp", 20): "the lamp list puts JACKPOT on the center ramp; no photograph found shows its socket",
	("solenoid", 29): "the wiring table gives one #906 on the playfield; no photograph found shows where its bulb stands",
	("solenoid", 30): "the wiring table gives three #906 bulbs near the wheel; the photographs show wedge sockets there that no wire color ties to this circuit for certain",
	("solenoid", 32): "the wiring table gives one #906 on the playfield; no photograph found shows its socket",
}
RESOLUTION = "Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions"


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if not (root / SEED).is_file() or sha(root / SEED) != SEED_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {SEED}")
	data = load_json(root / SEED)
	if data["machine_id"] != MACHINE_ID:
		raise RuntimeError(f"{SEED} belongs to another machine")
	return data


def positions(root: Path, objects: dict[str, register.Point]) -> dict[str, dict[str, Any]]:
	"""Every named position.

	A position that checks a table object of its own name takes the object's coordinate. Where one photograph puts
	the part farther from the object than the limit allows, the place read on the playfield picture is recorded
	instead; the same photographs have to confirm that one within the same limit.
	"""
	data, out = read_seed(root), {}
	for name, item in register.evaluate(data, objects)["positions"].items():
		by_table = any(check.get("object") == name for check in item["checks"])
		measured, basis = (item["x"], item["y"]), "measured in the photo register"
		here, refused = measured, None
		if by_table:
			try:
				confirmed_inside(data, objects, name, item["checks"], objects[name])
				here, basis = objects[name], "table object, confirmed by the photo register"
			except RuntimeError as error:
				refused = str(error).replace("the recorded coordinate", "the table object")
		confirmed = item["enclosed"] and confirmed_inside(data, objects, name, item["checks"], here)
		if not confirmed and "extrapolation" not in item:
			raise RuntimeError(f"{name}: no page confirms it inside its controls")
		out[name] = {"x": here[0], "y": here[1], "basis": basis, **({"table_object_not_used": refused} if refused else {}), "measured": {"page": item["page"], "x": item["x"], "y": item["y"]},
			"checks": item["checks"], **({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})}
	return out


def socket_reason(data: dict[str, Any], name: str) -> str | None:
	"""Why a socket is only observed: ``validated`` needs a sight of it on both machines, a clear one on at least one."""
	if name in DOUBTFUL:
		return DOUBTFUL[name]
	seen = data["sockets_seen"][name]
	if {MACHINES[page] for page in seen} != {"III", "IV"} or "seen" not in seen.values():
		raise RuntimeError(f"{name}: not seen on two machines")
	return None


def panel(data: dict[str, Any]) -> dict[int, dict[str, float]]:
	"""Each rear-panel lamp's place along the panel on both photographs, their middle and their difference."""
	along: dict[int, dict[str, float]] = {n: {} for n in PANEL_LAMPS}
	for key, photo in data["rear_panel"]["photographs"].items():
		c = photo["corners"]
		fit = register.homography([(tuple(c[k]), place) for k, place in (("top_left", (0.0, 0.0)), ("top_right", (1.0, 0.0)), ("bottom_left", (0.0, 1.0)), ("bottom_right", (1.0, 1.0)))])
		for n in PANEL_LAMPS:
			along[n][key] = round(register.project(fit, tuple(photo["lamps"][str(n)]))[0], 4)
	return {n: {**values, "x": round(sum(values.values()) / 2, 3), "apart": round(abs(values["panel-iii"] - values["panel-iv"]), 4)} for n, values in along.items()}


def rows(definition: dict[str, Any], objects: dict[str, register.Point], root: Path) -> list[dict[str, Any]]:
	data, known, out = read_seed(root), positions(root, objects), []
	devices = by_key(definition)
	def add(key: Key, number: int, point: register.Point, status: str, refs: list[str], role: str, meaning: str, **extra: Any) -> None:
		out.append({"key": key, "device_id": devices[key]["id"], "placement_id": f"{devices[key]['id']}.placement-{number}", "role": role, "x": point[0], "y": point[1], "status": status, "source_refs": refs, "projection": meaning, **extra})
	roles = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}
	for key, (names, meaning) in PLAN.items():
		for number, name in enumerate(names, 1):
			item = known[name]
			add(key, number, (item["x"], item["y"]), "validated", [TABLE, PHOTOS], "emitter" if devices[key]["kind"] == "flasher" else roles[key[0]], meaning, position=name, **({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {}))
	for number, name in enumerate(SOCKETS, 1):
		item, why = known[name], socket_reason(data, name)
		add(RELAY, number, (item["x"], item["y"]), "observed" if why else "validated", [TABLE, PHOTOS], "emitter", _JET_CAP if name.startswith("sw") else _DRILLED, position=name, **({"reason": why} if why else {}), **({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {}))
	for n, item in panel(data).items():
		add(("lamp", n), 1, (item["x"], 0.0), "observed", [PHOTOS, MANUAL], "emitter", f"on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at {item['panel-iii']} and {item['panel-iv']}, {item['apart']} apart", reason=_PANEL)
	return out


def by_key(definition: dict[str, Any]) -> dict[Key, dict[str, Any]]:
	return {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}


def apply(definition: dict[str, Any], objects: dict[str, register.Point], root: Path) -> list[dict[str, Any]]:
	"""Write the measured placements over the table's and explain every open one. Returns the rows."""
	found, devices = rows(definition, objects, root), by_key(definition)
	for key in dict.fromkeys(row["key"] for row in found):
		device, mine = devices[key], [row for row in found if row["key"] == key]
		device["spatial"] = {"status": "validated" if all(row["status"] == "validated" for row in mine) else "observed", "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}} for row in mine]}
		notes = [f"Position: {mine[0]['projection']}."] if key != RELAY else []
		for row in mine:
			which = f"`{row['placement_id']}` is " if len(mine) > 1 else "Position "
			if "extrapolation" in row:
				notes.append(f"{which}{extrapolation_note(row['extrapolation'])}.")
			if "reason" in row:
				notes.append(f"{which}not confirmed: {row['reason']}.")
		_note(device, " ".join(notes))
	for key, why in TABLE_PLACES.items():
		if devices[key]["spatial"]["status"] != "observed":
			raise RuntimeError(f"{devices[key]['id']}: only an observed place may stay unsettled")
		_note(devices[key], f"Position not confirmed: {why}.")
	for key, why in UNPLACED.items():
		if "spatial" in devices[key]:
			raise RuntimeError(f"{devices[key]['id']} has a place")
		_note(devices[key], f"No position is recorded: {why}.")
	return found


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


def report(definition: dict[str, Any], found: list[dict[str, Any]], objects: dict[str, register.Point], root: Path) -> dict[str, Any]:
	data, devices = read_seed(root), by_key(definition)
	measured = register.evaluate(data, objects)
	still_open = [{"id": row["placement_id"], "reason": row["reason"]} for row in found if "reason" in row]
	still_open += [{"id": p["id"], "reason": why} for key, why in TABLE_PLACES.items() for p in devices[key]["spatial"]["placements"]]
	still_open += [{"id": devices[key]["id"], "reason": why} for key, why in UNPLACED.items()]
	return {
		"register": {"seed": SEED.as_posix(), "sha256": SEED_SHA, "limit": data["limit"], "read_by": data["read_by"], "retained_reads": data["retained_artifacts"], "photographs": {"directory": PHOTO_FOLDER, "manifest_sha256": PHOTO_MANIFEST},
			"pages": {key: {"image": page["image"]["path"], "sha256": page["image"]["sha256"], "locator": page["locator"], **({"board": page["board"]} if "board" in page else {}), **measured["pages"][key]} for key, page in data["pages"].items()}},
		"positions": dict(sorted(positions(root, objects).items())), "sockets_seen": data["sockets_seen"], "rear_panel": {str(n): item for n, item in panel(data).items()},
		"placements": [{k: v for k, v in row.items() if k != "key"} for row in found],
		"unresolved": [{**item, "reason": f"{item['reason']}. {RESOLUTION}"} for item in still_open],
	}


def markdown(data: dict[str, Any]) -> list[str]:
	pages = data["register"]["pages"]
	settled = sum(row["status"] == "validated" for row in data["placements"])
	return ["## Method", "", "The frame is the flat picture of the bare playfield that the retained table lays over its whole playfield, so a pixel divided by the picture's size is a table coordinate. "
		"Every photograph is fitted to it by a homography through holes, windows and slots visible in both. A part is measured on one page and has to come out within 0.02 on every other page that shows it, with the controls nearer than 0.02 left out of the fit. "
		"A placement is `validated` when a page whose controls surround it confirms it, or when photographs of two boards agree beyond their controls and predict held-out controls at twice that distance. "
		"A table object supplies the coordinate when the register confirms it. Where one photograph puts the part more than 0.02 from the object, the place read on the playfield picture is recorded, which the same photograph has to confirm. Machine III's underside photographs show a replacement playfield with the factory's harness, sockets and switches; machine IV and both bare boards are original.", "",
		data["register"]["read_by"]["method"], "", data["register"]["read_by"]["verification"], "",
		f"{settled} of the {len(data['placements'])} placements measured on photographs are `validated`.", "",
		"| Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {page['locator']} | {page.get('board', '-')} | {page.get('controls') or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in pages.items()), "",
		"## Measured placements", "", "| Placement | x | y | Status | What the place is |", "| --- | ---: | ---: | --- | --- |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | {row['status']} | {row['projection']} |" for row in data["placements"]), "",
		"## Table objects that a photograph refuses", "", *(f"- {item['table_object_not_used']}. Recorded: the place on the playfield picture, {item['x']}, {item['y']}." for item in data["positions"].values() if "table_object_not_used" in item), "",
		"## Placements beyond the controls", "", "For the outhole the two wired undersides were tried first and failed: one held-out control came out 0.0214 from its place. The mouth of the trough on the two bare boards passes, and both undersides agree with it.", "", *(f"- `{row['placement_id']}`: {extrapolation_note(row['extrapolation'])}." for row in data["placements"] if "extrapolation" in row), "",
		"## Rear panel", "", "The place along the panel at the board's rear edge, from the panel's four corners on each photograph.", "",
		"| Lamp | Machine III | Machine IV | Apart |", "| ---: | ---: | ---: | ---: |", *(f"| {n} | {item['panel-iii']} | {item['panel-iv']} | {item['apart']} |" for n, item in data["rear_panel"].items()), "",
		"## Unresolved", "", *(f"- `{item['id']}`: {item['reason']}." for item in data["unresolved"])]


def verify_external(root: Path, configured_root: Callable[[str], str | None]) -> None:
	"""Check the register's pictures, the readings and the photographs under the configured roots."""
	data = read_seed(root)
	bases = {"vpx-sources": configured_root("PINMAME_VPX_SOURCES_ROOT"), "review-artifacts": configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")}
	for page in (*data["pages"].values(), *data["rear_panel"]["photographs"].values()):
		if base := bases[page["image"]["root"]]:
			path = Path(base) / page["image"]["path"]
			if not path.is_file() or sha(path) != page["image"]["sha256"]:
				raise RuntimeError(f"register picture absent or changed: {page['image']['path']}")
	if review := bases["review-artifacts"]:
		for folder, digest in ((data["retained_artifacts"]["directory"], data["retained_artifacts"]["manifest_sha256"]), (PHOTO_FOLDER, PHOTO_MANIFEST)):
			if check_manifest(Path(review) / folder, "bcats_l5") != digest:
				raise RuntimeError(f"retained folder changed: {folder}")
