"""Measured positions of the production Radical! record.

The pinned photo register measures drilled openings, slots and insert pockets on the table's flat picture of the playfield, or on
photographs where the picture does not draw the part, and compares them with photographs of other boards. Its landmarks (steps, bracket
bolt holes and cable hole of the bare front end, corners of the trough's mounting plate) carry the fit of the wired undersides over the
trough and tie the factory drawing of the trough switches to the board. ``apply`` writes what the
register gives over the observed table and drawing positions of ``radical_spatial``. The prototype record keeps its observed positions,
because no photograph shows a machine that is known to be a prototype.
"""

from __future__ import annotations

import copy
import hashlib
import math
from pathlib import Path
from typing import Any

import playfield_register as register
from build_external_evidence_manifest import check_manifest
from dr_dude_spatial import drawings, landmarks
import radical_spatial
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "bally.radical.1990"
GAME = "radcl_l1"
SEED = Path("tools/seeds/bally/radical-1990-photo-register.json")
SEED_SHA256 = "8503c167061a3d4c06d08da4bd20ec0e9ce52c83166bc9269f26ed1d2ff53f34"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "c54de30ccb9eca9ef01874c497a2d3e65d030f69172f76b2f250e9d571453543",
	"placement-reads": "f699364e98ddd6be729603ddee539d89c77be9d0f0f0f28d3f88250359a67d5d",
	"trough": "1d032df7e4dd7bebbc42d6360cc691ae00d8ac4b5e8c79b3083a8261b35adbc3",
}
TABLE_AGREEMENT = 0.02
PHOTOS = "photos.radical.boards"
WIDTH_RATIO = 952 / 1974
MANUAL = "manual.radical"
PARTS = "parts.radical"
GI = "output.playfield-gnl-illum-relay-10"
# Table bulbs without a socket on the board: openings that hold nothing or pass wires, a contact or a flashlamp, and bare wood.
NO_SOCKET = (2, 4, 6, 17, 20, 21, 38, 39)
UNSETTLED_SOCKET = f"{GI}.placement-27"
JET_BULBS = (16, 18, 24, 25)

# The curator writes this on every coil and flasher; it does not hold for a measured one.
UNSURVEYED = "observed emitter/effect placements are recorded separately where available. Fitted socket and coil centers have not been physically surveyed."

WHAT = {
	"switch.outhole-10": "the roller on the lever of the outhole switch",
	"switch.trough-1-right-11": "the point where the wire of the trough switch reaches the trough slot",
	"switch.trough-2-left-12": "the free end of the wire of the trough switch",
	"switch.shooter-lane-14": "the slit of the shooter lane switch",
	"switch.snake-run-16": "the drop hole that its target hangs in",
	"switch.ball-diverter-20": "the opening of the diverter shaft, whose cam works the switch",
	"switch.spot-letter-28": "the opening of its target",
	"switch.lock-lane-38": "the slot of the rollover",
	"switch.advance-bonus-43": "the point of the common slot opposite the rear pair of bracket screws",
	"switch.bonus-increase-44": "the point of the common slot opposite the front pair of bracket screws",
	"switch.left-return-46": "the slot of the rollover",
	"switch.right-return-47": "the slot of the rollover",
	"switch.right-outlane-48": "the slot of the rollover",
	"switch.left-outlane-51": "the slot of the rollover",
	"output.outhole-1": "the square lower left end of the trough slot, where a drained ball lies",
	"output.ball-shooter-lane-feeder-2": "the round upper right end of the trough slot, where the ball leaves for the shooter lane",
	"output.ball-diverter-7": "the opening of the diverter shaft",
	"output.ball-locker-8": "the pin of the ball locker in its slot",
	"output.lwr-dr-bank-lt-face-flasher-9": "the opening of its socket",
	"output.right-ball-gate-13": "the opening of the gate shaft",
	"output.left-outlane-kicker-14": "the rollover slot of the lane whose ball the coil kicks back",
	"output.left-curl-ramp-16": "the opening of its socket",
	"output.left-kicker-sling-18": "the slot of the slingshot arm",
	"output.right-kicker-sling-20": "the slot of the slingshot arm",
	"output.drop-hole-title-flasher-30": "the large drop hole",
}
for _bank, _ends in (("bottom", "lower"), ("top", "upper")):
	for _side in ("left", "middle", "right"):
		_number = {"bottom": {"left": 24, "middle": 23, "right": 22}, "top": {"left": 32, "middle": 31, "right": 30}}[_bank][_side]
		WHAT[f"switch.{_bank}-drop-tgt-{_side}-{_number}"] = f"the {_side} third of the slot of the {_ends} target bank"
WHAT["output.top-drop-target-bank-4"] = "the middle of the slot of the upper target bank"
WHAT["output.bottom-drop-target-bank-6"] = "the middle of the slot of the lower target bank"
for _name in ("top", "left", "right", "bottom"):
	_switch, _coil = {"top": (50, 22), "left": (52, 17), "right": (53, 19), "bottom": (54, 21)}[_name]
	WHAT[f"switch.{_name}-jet-{_switch}"] = WHAT[f"output.{_name}-jet-bumper-{_coil}"] = "the middle between the bumper's two stem holes"

EXTRA = {
	"switch.outhole-10": "The switch drawing prints 10 at the lower left end of the trough slot.",
	"switch.trough-1-right-11": "The switch drawing prints 11 at the upper right end of the trough slot. The microswitch itself hangs on a bracket beside the slot.",
	"switch.trough-2-left-12": "The switch drawing prints 12 between 10 and 11 in the trough slot. On both wired undersides the harness hides the end of this wire.",
	"switch.ball-diverter-20": "The leader of 20 on the switch drawing and that of 7A on the solenoid drawing end here. The table's wall stands for the flap of the diverter and not for its shaft.",
	"output.ball-diverter-7": "The leader of 7A on the solenoid drawing ends here. The table's wall stands for the flap of the diverter and not for its shaft.",
	"output.right-ball-gate-13": "The leader of 13 on the solenoid drawing ends at this shaft. The table's wall stands for the lane that the gate closes.",
	"output.drop-hole-title-flasher-30": "The name on the solenoid table is Drop Hole. On two wired undersides a large bayonet socket stands at the left edge of the hole and points into it. The table's dome stands elsewhere and is not used. The three backbox bulbs of this circuit have no playfield place.",
	"output.outhole-1": "The coil sits on the bottom arch above the board (B-11873).",
	"output.left-outlane-kicker-14": "The coil body under the board is not measured.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if not (root / SEED).is_file() or sha(root / SEED) != SEED_SHA256:
		raise RuntimeError(f"spatial evidence absent or changed: {SEED}")
	seed = load_json(root / SEED)
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the photo register belongs to another machine")
	return seed


def measured_devices(root: Path) -> frozenset[str]:
	return frozenset(name.rsplit(".", 1)[0] for name in read_seed(root)["positions"])


def _devices(definition: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}


def _observed(definition: dict[str, Any], root: Path) -> dict[str, tuple[float, float]]:
	"""The table and drawing positions that ``radical_spatial`` gives, whatever positions ``definition`` holds."""
	bare = copy.deepcopy(definition)
	for device in _devices(bare).values():
		if "placements" in device.get("spatial", {}):
			del device["spatial"]
	radical_spatial.apply_spatial(bare, root)
	return {p["id"]: (p["x"], p["y"]) for d in _devices(bare).values() for p in d.get("spatial", {}).get("placements", [])}


def measurements(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""What the register gives for each placement, next to the table and drawing positions."""
	before = _observed(definition, root)
	rows = {}
	seed = read_seed(root)
	points = landmarks(seed)
	for name, item in register.evaluate(seed, points)["positions"].items():
		row = {
			"x": item["x"], "y": item["y"], "page": item["page"], "opening": item["read"],
			"seen_on": [check["page"] for check in item["checks"]], "largest_offset": max(check["offset"] for check in item["checks"]),
			"enclosed": item["enclosed"], "status": "validated" if item["enclosed"] or "extrapolation" in item else "observed",
		}
		if "extrapolation" in item:
			row["extrapolation"] = item["extrapolation"]
		lamp, sling = name.startswith("lamp."), "-sling-" in name and name.startswith("switch.")
		if name in before and not sling:
			offset = round(math.dist((item["x"], item["y"]), before[name]), 4)
			row["drawing_offset" if lamp else "table_offset"] = offset
			if lamp and offset > TABLE_AGREEMENT:
				raise RuntimeError(f"the lamp drawing disagrees with the measured insert: {name}")
			if not lamp and offset <= TABLE_AGREEMENT:
				row.update(x=before[name][0], y=before[name][1])
		rows[name] = row
	for name, drawing in drawings(seed, points, WIDTH_RATIO).items():
		for part, item in drawing["parts"].items():
			if part in rows:
				raise ValueError(f"{part}: measured twice")
			rows[part] = {"x": item["x"], "y": item["y"], "page": name, "opening": item["read"], "seen_on": [], "enclosed": item["enclosed"], "status": "validated" if item["enclosed"] else "observed"}
	return rows


def _page(name: str) -> str:
	return "the picture of the playfield" if name == "picture" else "the photograph " + name


def _words(items: list[str]) -> str:
	return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _seen(pages: list[str]) -> str:
	if pages == ["picture"]:
		return _page("picture")
	photos = [page for page in pages if page != "picture"]
	text = ("the photograph " if len(photos) == 1 else "the photographs ") + _words(photos)
	return text + (" and on the picture of the playfield" if "picture" in pages else "")


def extrapolated(row: dict[str, Any]) -> str:
	figures = [f"{v['beyond_hull']} outside the controls on {_page(k)} (controls held out as far as {v['hold_out_distance']} from the rest come out within {v['worst_held_out_error']})"
		for k, v in sorted(row["extrapolation"]["pages"].items()) if v["beyond_hull"] > 0]
	return " and ".join(figures) + f", where photographs of two boards differ by {row['extrapolation']['disagreement']}"


def _sentence(row: dict[str, Any], what: str) -> str:
	if not row["seen_on"]:
		return f"{what}, placed by the {row['page']} alone, which its mounting plate ties to the board; it lies outside the plate's corners that both wired undersides show, so it stays observed"
	text = f"{what}, measured on {_page(row['page'])} and seen within {row['largest_offset']} on {_seen(row['seen_on'])}"
	if "extrapolation" in row:
		text += f"; it lies {extrapolated(row)}"
	if "drawing_offset" in row:
		text += f"; the insert on the lamp drawing lies {row['drawing_offset']} away"
	if "table_offset" in row:
		text += f"; the table's object lies {row['table_offset']} away and {'gives the coordinate' if row['table_offset'] <= TABLE_AGREEMENT else 'is not used'}"
	return text


def _number(name: str) -> int:
	return int(name.rsplit("-", 1)[1])


def _gi_note(rows: dict[str, dict[str, Any]], names: list[str]) -> str:
	table = max(rows[n]["table_offset"] for n in names if "table_offset" in rows[n])
	return (
		f"Position (see the spatial report): {len(names)} sockets, each measured at its opening and seen within {max(rows[n]['largest_offset'] for n in names)} on photographs of other boards. "
		f"Table bulbs stand at {len(names) - 2} of them, at most {table} away, and give the coordinate; the table has none at placements 40 and 41. Placements {_words([str(n) for n in JET_BULBS])} are the bulbs of the jet bumpers. "
		f"The parts list has 28 #44 sockets without a diode and four #555 bulbs in the jet bumpers, which is the same count. Yellow wires reach the sockets on photographs of three wired undersides. "
		"Eight table bulbs (numbers 2, 4, 6, 17, 20, 21, 38 and 39) have no socket under them and have no placement. "
		"Placement 27 stays observed: its opening holds a socket with yellow wires on one machine and no socket on another. A bracket at the edge of the opening at .676, .093 holds one more lamp with one yellow wire, which may be a matrix lamp; it has no placement. No quantity is stated until these two are settled. "
		+ " ".join(f"Placement {_number(n)} lies {extrapolated(rows[n])}." for n in names if "extrapolation" in rows[n]))


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Write the measured positions into the production definition and return the measurements."""
	if definition["machine"]["id"] != MACHINE_ID:
		raise RuntimeError("the photo register belongs to the production machine")
	rows = measurements(definition, root)
	devices = _devices(definition)
	definition["sources"].append(photo_source())
	by_device: dict[str, list[str]] = {}
	for name in rows:
		by_device.setdefault(name.rsplit(".", 1)[0], []).append(name)
	for identifier, names in by_device.items():
		names.sort(key=_number)
		device = devices[identifier]
		old = {p["id"]: p for p in device.get("spatial", {}).get("placements", [])}
		if identifier == GI:
			removed = {f"{GI}.placement-{n}" for n in NO_SOCKET}
			if set(old) - set(names) != removed | {UNSETTLED_SOCKET}:
				raise RuntimeError("a general illumination bulb has neither a socket nor a reason")
		elif not set(old) <= set(names):
			raise RuntimeError(f"a placement has no measurement: {identifier}")
		role = "sensor" if identifier.startswith("switch.") else "emitter" if identifier.startswith("lamp.") or identifier == GI else "effect"
		placements = []
		for name in names:
			row = rows[name]
			refs = [PHOTOS]
			if "drawing_offset" in row:
				refs.append("manual.radical.lamp-location")
			elif row.get("table_offset", 1) <= TABLE_AGREEMENT:
				refs = [*old[name]["provenance"]["source_refs"], PHOTOS]
			elif not row["seen_on"]:
				refs = [MANUAL, PHOTOS]
			elif identifier in WHAT:
				refs.append(MANUAL)
			placements.append({"id": name, "role": old[name]["role"] if name in old else role, "space": "playfield", "x": row["x"], "y": row["y"],
				"provenance": {"status": row["status"], "source_refs": refs}})
		if identifier == GI:
			placements = sorted([*placements, old[UNSETTLED_SOCKET]], key=lambda p: _number(p["id"]))
			note = _gi_note(rows, names)
		elif identifier.startswith("lamp."):
			note = f"Position (see the spatial report): {_sentence(rows[names[0]], 'the pocket of its insert')}. The socket under the insert is not measured separately."
		elif len(names) == 2:
			note = ("The two leaf switches stand behind and before the arm; the photographs do not tell which of them is SW-1A-114 and which is SW-1A-120. "
				f"Position (see the spatial report): Placement 1: {_sentence(rows[names[0]], 'the opening of the rear contact')}. Placement 2: {_sentence(rows[names[1]], 'the opening of the front contact')}.")
		else:
			note = f"Position (see the spatial report): {_sentence(rows[names[0]], WHAT[identifier])}. {EXTRA.get(identifier, '')}".strip()
		status = "validated" if all(p["provenance"]["status"] == "validated" for p in placements) else "observed"
		device["spatial"] = {"status": status, "placements": placements}
		physical = device.setdefault("physical", {})
		physical["notes"] = f"{physical.get('notes', '').replace(UNSURVEYED, '').strip()} {note}".strip()
	return rows


def photo_source() -> dict[str, Any]:
	return {"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{MACHINE_ID}/photos/manifest.json", "sha256": FOLDERS["photos"],
		"acquired_at": "2026-12-25T00:38:40Z", "license": "Copyright of the photographers; retained for research only", "attribution": "Pinside posters in the Radical! owners' topic",
		"locator": "Owners' photographs of bare and stripped boards from above and below and of wired undersides; sources.json names the post and the time of every picture. The openings, controls and pixels are in " + SEED.as_posix() + "."}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the register with the retained files it was read from."""
	if review_artifacts:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	seed = read_seed(root)
	for page in [*seed["pages"].values(), *seed["drawings"].values()]:
		image = page["image"]
		base = vpx_sources if image.get("root") == "vpx-sources" else review_artifacts
		if base and sha(base / image["path"]) != image["sha256"]:
			raise RuntimeError(f"retained picture changed: {image['path']}")


BLOCKERS = [
	"Trough switch 12: the harness hides the end of its wire on both wired undersides, and on the factory drawing of the trough it lies .005 beyond the corners of the mounting plate that both photographs show. Resolution path: a straight photograph of the underside of a machine whose harness is pulled away from the trough's mounting plate.",
	"Switches 15, 18, 19 and 37 sit on the raised ramps, and no picture shows them or switch 27 from a measurable side. Resolution path: a straight photograph of each detached ramp with its switches and screw holes, and one of the side of the board where switch 27 sits.",
	"Spinners 17 and 29: the undersides show the lever of each spinner switch over an opening, but the coordinate stands for the spinner's axle above the board. Resolution path: a straight photograph from above of a complete machine that shows both spinner brackets.",
	"Lock switches 39 and 40 lie under the bracket of the ball locker coil on every wired underside. Resolution path: a photograph of the lock with that bracket removed, or one of its lane from above with the ramp off.",
	"Flashers 25, 26, 27, 28, 29, 31 and 32 stand under domes on ramps and posts and take their wires through openings of the board; the table's domes alone give their places. Resolution path: two photographs from above of a complete machine that show the domes from different sides.",
	"General illumination placement 27 and the lamp on the bracket at .676, .093: one machine has a socket at placement 27 and another has none, and the wires of the bracket lamp are half hidden. Resolution path: a photograph of the underside behind the lower drop targets and behind the upper right corner that shows both wires of each socket.",
]


def extend_report(report: dict[str, Any], definition: dict[str, Any], root: Path) -> None:
	"""Add the measurements to the production report and replace what they settle."""
	seed = read_seed(root)
	statuses = [p["provenance"]["status"] for entry in report["located"] for p in entry["placements"]]
	points = landmarks(seed)
	fits = register.evaluate({**seed, "positions": {}}, points)["pages"]
	report.update(
		placement_status_counts={status: statuses.count(status) for status in sorted(set(statuses))},
		blockers=list(BLOCKERS), measurements=measurements(definition, root),
		photographs={name: {"locator": page["locator"], **({"board": page["board"]} if "board" in page else {}), "sha256": page["image"]["sha256"], **fits[name]} for name, page in seed["pages"].items()},
		landmarks={name: list(point) for name, point in points.items()},
		drawings={name: {"locator": seed["drawings"][name]["locator"], "sha256": seed["drawings"][name]["image"]["sha256"], **result} for name, result in drawings(seed, points, WIDTH_RATIO).items()},
		promotion_decision="Remain partial: the places that the remaining evidence names are not measured.")
	report["source_hashes"].update(photo_register=SEED_SHA256, **{f"retained_{name.replace('-', '_')}": digest for name, digest in FOLDERS.items()})


def report_markdown(report: dict[str, Any]) -> str:
	rows, counts = report["measurements"], report["placement_status_counts"]
	lines = ["# bally.radical.1990 spatial evidence", "",
		f"Coverage: **partial**. {counts['validated']} of {report['placement_count']} placements are validated; the other {counts['observed']} stay observed.", "",
		report["coordinate_convention"], "", "## Measured placements", "",
		f"The photo register (`{SEED.as_posix()}`) measures {len(rows)} placements. The frame is the picture of the playfield that the table lies on. Drilled openings are measured on that picture; insert pockets, the trough, the lock pin and two targets, which it does not draw or draws only as art, are measured on photographs. Every place is compared with photographs of other boards, each fitted by a homography to the openings that the picture shows too. Controls within .02 of a measured part are left out of the fits that measure and check it. The limit is .02. An independent reader read the trough, the lane slot, the lock pin and the targets on enlargements without any coordinate; the retained folder `placement-reads` holds them.", "",
		"| Photograph | What it shows | Board | Controls | Largest residual | Largest leave-one-out error |", "| --- | --- | --- | ---: | ---: | ---: |"]
	lines += [f"| {name} | {page['locator']} | {page['board']} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for name, page in report["photographs"].items() if page["controls"]]
	drawn = report["drawings"]["trough drawing"]
	wire = drawn["compared"]["switch.trough-1-right-11.placement-1"]
	right = rows["switch.trough-1-right-11.placement-1"]
	lines += ["", f"The front end of the board lies beyond the openings that the picture draws. Seven landmarks there, the two steps of the outline, the four bolt holes of the hinge brackets and the cable hole, are measured on two bare undersides and one stripped board from above, each by the rule for placements outside the controls. As controls they enclose the trough on the photographs machine eight and machine nine. Four corners of the trough's mounting plate, measured on both, tie the factory drawing of the trough switches (PDF 71) to the board: the drawing is seen from below, so it is mirrored, and a similarity leaves at most {drawn['residual_max']} (left out, {drawn['leave_one_out_max']}). It puts the end of the wire of switch 11 {round(math.dist((wire['x'], wire['y']), (right['x'], right['y'])), 3)} from the point where the photographs show that wire at the slot. The curator and a second reader, who knew neither those reads nor any coordinate, read these points separately; both sets give switches 10, 11 and 12 the same places within .002.", "",
		"| Landmark | x | y |", "| --- | ---: | ---: |"]
	lines += [f"| {name.removeprefix('landmark.').replace('_', ' ')} | {x} | {y} |" for name, (x, y) in report["landmarks"].items()]
	lines += ["", "Boards five and eight have the large round hole of the prototype's ball popper at the rear left, as the handbook's drawings show it; the seven other boards whose rear is photographed are solid there. Machine eight has no popper in the hole, and its drop hole carries the production target. All openings that these two boards share with the others agree within the limit.", "",
		"A table coordinate stays when it lies within .02 of the measurement; otherwise the measurement is recorded. For lamps the measured insert pocket is always recorded, and the last column gives its distance from the insert on the lamp drawing.", "",
		"| Placement | x | y | Status | Measured on | Seen on | Largest offset | Distance from the table or drawing |", "| --- | ---: | ---: | --- | --- | --- | ---: | ---: |"]
	lines += [f"| `{name}` | {row['x']} | {row['y']} | {row['status']} | {row['page']} | {', '.join(row['seen_on'])} | {row.get('largest_offset', '')} | {row.get('table_offset', row.get('drawing_offset', ''))} |" for name, row in rows.items()]
	lines += ["", "### Placements outside the controls", "", "Each of these is accepted because photographs of two boards agree and because controls held out over at least twice the distance come out within the limit.", ""]
	lines += [f"- `{name}`: {extrapolated(row)}." for name, row in rows.items() if "extrapolation" in row]
	lines += ["", "## Decisions", "",
		"- **Lamps 37, 39, 54, 55 and 56.** Earlier readings of the lamp drawing took a wrong mark: the number 37 instead of its circle, a hole without a number instead of the arrow of 39, and 54, 55 and 56 moved round by one. The drawing prints 54 at the front left circle, 55 at the front right one and 56 at the rear right one.",
		"- **Switch 16.** The third B-11696-4 target of the parts list hangs in the drop hole.",
		"- **Diverter 7 and 20, ball gate 13.** The drawings' leaders end at the shafts, which are measured; the table's walls stand for the parts that they move.",
		"- **Flasher 30.** Its playfield bulb shines into the drop hole that names it; the table's dome is not used.",
		f"- **General illumination.** {len([n for n in rows if n.startswith(GI)])} sockets are counted. Eight table bulbs without a socket are gone, and two sockets that the table does not have are new (placements 40 and 41).",
		"- **Slingshots.** The inventory lists two leaf switches under each number; both openings are recorded.",
		"- **Trough switches 11 and 12.** Each microswitch works through a wire that reaches into the trough slot. The recorded place is the wire at the slot, where the ball presses it, and not the switch body or its lever.",
		"- **Coil 1.** Its effect is recorded at the lower left end of the trough slot, where the drained ball lies.",
		"", "## Observed placements", "",
		"- Ramp switches 15, 18, 19 and 37, spinners 17 and 29 and the lock switches 39 and 40 keep their table objects; the lock objects are the ball kickers and not separate switch bodies.",
		"- Middle Man 27 keeps the midpoint of its own horizontal blade on PDF 82, projected by that page's six-control fit and extrapolated.",
		"- Flashers 25 to 29, 31 and 32 keep the callback-bound VPW dome bases, whose origins were checked against the exported world mesh.",
		"- Exact objects, hashes, drawing pixels and transforms are retained in `tools/seeds/bally/radical-1990-spatial.json`.",
		"", "## Remaining evidence", ""]
	lines += [f"- {blocker}" for blocker in report["blockers"]]
	lines += ["", report["promotion_decision"], ""]
	return "\n".join(lines)
