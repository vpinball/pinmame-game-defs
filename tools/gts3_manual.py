"""Apply what a Premier System 3 (DMD generation) operation manual prints to a machine definition.

A facts seed (``tools/seeds/gottlieb/<machine>-manual.json``) holds one game's lists as printed: switches, lamps, solenoids and
auxiliary drivers with their names, coils, supply wires and fuses, and the pages they stand on. ``apply_facts`` writes the wiring
into the definition and adds one sentence per device. The strobes, returns and drive wires are the same on every sheet read so far,
so they are constants here; each game's own sheets were compared with them, and its excerpts quote them. Only the connector names
differ, because some sheets name the driver board's plugs and others the playboard's.

A drawing seed (``tools/seeds/gottlieb/<machine>-drawing.json``) holds two blind readings of the manual's plain playfield drawing.
``check_drawing`` fits each reading to parts whose positions other evidence settled and to the corners of the drawn board, and a
placement is confirmed when both readings put the drawn part itself within the seed's limit and the controls enclose it.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import drawing_callouts

STROBE_PINS = (9, 10, 11, 12, 13, 14, 6, 5, 4, 3, 2, 1)
STROBE_WIRES = ("400", "411", "422", "433", "444", "455", "466", "477", "700", "711", "722", "733")
SWITCH_RETURN_PINS = (8, 7, 6, 5, 4, 3, 2, 1)
LAMP_RETURN_PINS = (1, 2, 3, 4, 6, 7, 8, 9)
# Pins of SOL.0-15 on the first and of SOL.16-31 on the second solenoid connector.
SOLENOID_PINS = (1, 2, 3, 4, 5, 6, 7, 8, 18, 17, 16, 15, 14, 13, 12, 11), (17, 16, 15, 14, 13, 12, 11, 10, 1, 2, 3, 4, 5, 6, 7, 8)
CONNECTORS = ("strobe", "switch_return", "lamp_return", "solenoid_low", "solenoid_high")

FACTS_FORMAT = "pinmame-gts3-manual-facts"
DRAWING_FORMAT = "pinmame-factory-drawing-check"
# A reading's controls must leave no doubt about the page's scale.
MIN_CONTROLS = 12


def public(code: str) -> int:
	"""The public number of a printed switch or lamp number: ``"6"`` is 6, ``"A3"`` is 103."""
	code = code.rjust(2, "0")
	return int(code[0], 12) * 10 + int(code[1])


def printed(address: int) -> str:
	column, row = divmod(address, 10)
	return f"{'0123456789AB'[column]}{row}".lstrip("0") or "0"


def switch_wiring(address: int, connectors: dict[str, str]) -> dict[str, Any]:
	column, row = divmod(address, 10)
	return {
		"drive_connection": f"{connectors['strobe']}-{STROBE_PINS[column]}", "drive_wire": STROBE_WIRES[column],
		"return_connection": f"{connectors['switch_return']}-{SWITCH_RETURN_PINS[row]}", "return_wire": f"6{row}{row}",
	}


def lamp_wiring(address: int, connectors: dict[str, str]) -> dict[str, Any]:
	column, row = divmod(address, 10)
	return {
		"drive_connection": f"{connectors['strobe']}-{STROBE_PINS[column]}", "drive_wire": STROBE_WIRES[column],
		"return_connection": f"{connectors['lamp_return']}-{LAMP_RETURN_PINS[row]}", "return_wire": f"8{row}{row}",
	}


def solenoid_wire(number: int) -> str:
	bank, row = divmod(number, 8)
	return f"{'2315'[bank]}{row}{row}"


def solenoid_wiring(number: int, connectors: dict[str, str], volts: int | None = None, supply: str | None = None) -> dict[str, Any]:
	"""SOL.n as the schematic numbers it, one below PinMAME's public number."""
	wiring: dict[str, Any] = {
		"board": "A3 driver board", "drive_connection": f"{connectors[CONNECTORS[3 + number // 16]]}-{SOLENOID_PINS[number // 16][number % 16]}",
		"drive_wire": solenoid_wire(number), "driver_transistor": f"Q{number + 1}",
	}
	if volts is not None:
		wiring |= {"nominal_voltage_v": volts, "voltage_type": "dc"}
	if supply is not None:
		wiring["power_wire"] = supply
	return wiring


def _cite(device: dict[str, Any], source_id: str) -> None:
	if source_id not in device["provenance"]["source_refs"]:
		device["provenance"]["source_refs"].append(source_id)


def apply_facts(definition: dict[str, Any], facts: dict[str, Any], source_id: str) -> None:
	"""Write the manual's wiring, coils, bulbs and names into the built definition."""
	if facts.get("format") != FACTS_FORMAT or facts["machine_id"] != definition["machine"]["id"]:
		raise ValueError("the manual facts belong to another machine")
	connectors, pages = facts["connectors"], facts["pages"]
	devices = {(item["binding"]["group"].rsplit(".", 1)[1], item["binding"]["device"]): item for side in ("inputs", "outputs") for item in definition[side]}

	def note(device: dict[str, Any], *sentences: str) -> None:
		_cite(device, source_id)
		device["physical"]["notes"] = " ".join([device["physical"]["notes"], *(s for s in sentences if s)])

	for code, item in facts["switches"].items():
		device = devices["switch", public(code)]
		if item["name"] == facts["unused_name"]:
			if device["availability"] != "unused":
				raise ValueError(f"the manual calls switch {code} unused")
			note(device, f"The manual's list has {item['name']} for SW{code} too ({pages['switches']}).")
			continue
		if device["availability"] == "unused":
			raise ValueError(f"the manual names switch {code}, which the definition calls unused")
		device["wiring"] = switch_wiring(public(code), connectors)
		if "part" in item:
			device["physical"]["part_number"] = item["part"]
		note(device, f"The manual lists it as SW{code} \"{item['name']}\" ({pages['switches']}).", item.get("note", ""))
	for code, item in facts["lamps"].items():
		device = devices["lamp", public(code)]
		device["wiring"] = lamp_wiring(public(code), connectors)
		note(device, f"The manual lists L{code} as {item['name']}, {item.get('bulb', facts['lamp_bulb'])} ({pages['lamps']}).", item.get("note", ""))
	for number, item in facts["solenoids"].items():
		device = devices["solenoid", int(number) + 1]
		if item["name"] == facts["unused_name"]:
			if device["availability"] != "unused":
				raise ValueError(f"the manual calls SOL.{number} unused")
			note(device, f"The manual's list has {item['name']} for SOL.{number} too ({pages['solenoids']}), and its wire {solenoid_wire(int(number))} ends open ({pages['schematic']}).")
			continue
		if device["availability"] == "unused":
			raise ValueError(f"the manual names SOL.{number}, which the definition calls unused")
		device["wiring"] = solenoid_wiring(int(number), connectors, item.get("volts"), item.get("supply"))
		if "coil" in item:
			device["physical"]["part_number"] = item["coil"]
		if "bulbs" in item:
			device["physical"]["quantity"] = item["bulbs"]
		fuse = f", fused by {item['fuse']}" if "fuse" in item else ""
		note(device, f"The manual lists it as SOL.{number} \"{item['name']}\" ({pages['solenoids']}){fuse}.", item.get("note", ""))
	for number, item in facts.get("aux_drivers", {}).items():
		device = devices["lamp", 120 + int(number)]
		device["wiring"] = {
			"board": "auxiliary driver board", "drive_connection": item["pin"], "drive_wire": item["wire"],
			"nominal_voltage_v": item["volts"], "power_wire": item["supply"], "voltage_type": "dc",
		}
		device["physical"]["quantity"] = item["bulbs"]
		note(device, f"The manual lists it as DRV.{number}, {item['bulbs']} lamp{'s' if item['bulbs'] > 1 else ''} of type #{item['bulb']} on the lightbox insert ({pages['aux_drivers']}).", item.get("note", ""))
	for address, item in facts.get("cabinet", {}).items():
		note(devices["switch", int(address)], item)


def _enclosed(point: tuple[float, float], others: list[tuple[float, float]]) -> bool:
	"""Whether the point lies inside the convex hull of the others."""
	ordered = sorted(set(others))

	def half(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
		chain: list[tuple[float, float]] = []
		for p in points:
			while len(chain) > 1 and (chain[-1][0] - chain[-2][0]) * (p[1] - chain[-2][1]) - (chain[-1][1] - chain[-2][1]) * (p[0] - chain[-2][0]) <= 0:
				chain.pop()
			chain.append(p)
		return chain[:-1]

	hull = half(ordered) + half(ordered[::-1])
	return all(
		(b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0]) >= 0
		for a, b in zip(hull, hull[1:] + hull[:1])
	)


def check_drawing(definition: dict[str, Any], seed: dict[str, Any]) -> dict[str, Any]:
	"""Fit both readings and decide every checked placement; raise if the page cannot be trusted."""
	if seed.get("format") != DRAWING_FORMAT or seed["machine_id"] != definition["machine"]["id"]:
		raise ValueError("the drawing seed belongs to another machine")
	known = {
		placement["id"]: ((placement["x"], placement["y"]), placement["provenance"]["status"])
		for side in ("inputs", "outputs") for device in definition[side] for placement in (device.get("spatial") or {}).get("placements", [])
	}
	# Every spelling of a control or check names both readings' pixels.
	controls = []
	for item in seed["controls"]:
		if "placement" in item:
			target, status = known[item["placement"]]
			if status != "validated":
				raise ValueError(f"drawing control {item['placement']} is not settled by other evidence")
		else:
			target = tuple(item["corner"])
		controls.append((item["pixels"], target))
	if len(controls) < MIN_CONTROLS:
		raise ValueError(f"the drawing needs {MIN_CONTROLS} controls")
	result: dict[str, Any] = {"limit": seed["limit"], "controls": len(controls), "readings": [], "placements": {}}
	fits = []
	for reading in range(2):
		pairs = [(tuple(pixels[reading]), target) for pixels, target in controls]
		offsets = drawing_callouts.leave_one_out(pairs)
		if max(offsets) > seed["control_limit"]:
			raise ValueError(f"reading {reading + 1}: control {seed['controls'][offsets.index(max(offsets))]} misses the fit by {max(offsets):.4f}")
		fits.append((drawing_callouts.fit(pairs), [pair[0] for pair in pairs]))
		result["readings"].append({"largest_control_offset": round(max(offsets), 4)})

	def read(name: str, pixels: list[list[float]]) -> list[tuple[float, float]]:
		for (_, hull), pixel in zip(fits, pixels, strict=True):
			if not _enclosed(tuple(pixel), hull):
				raise ValueError(f"no controls enclose the drawn part of {name}")
		return [drawing_callouts.apply(transform, pixel) for (transform, _), pixel in zip(fits, pixels, strict=True)]

	for name, item in seed["checks"].items():
		target, status = known[name]
		if status == "validated":
			raise ValueError(f"{name} is settled already")
		offsets = [drawing_callouts.distance(point, target) for point in read(name, item["pixels"])]
		if max(offsets) > seed["limit"]:
			raise ValueError(f"the drawing puts {name} {max(offsets):.4f} away")
		result["placements"][name] = {"part": item["part"], "x": target[0], "y": target[1], "largest_offset": round(max(offsets), 4)}
	return result


def apply_drawing(definition: dict[str, Any], seed: dict[str, Any], *source_ids: str) -> dict[str, Any]:
	"""Validate the placements the drawing confirms. Their coordinates stay the table's."""
	result = check_drawing(definition, seed)
	for side in ("inputs", "outputs"):
		for device in definition[side]:
			placements = (device.get("spatial") or {}).get("placements", [])
			for placement in placements:
				item = result["placements"].get(placement["id"])
				if item is None:
					continue
				provenance = placement["provenance"]
				provenance["status"] = "validated"
				provenance["source_refs"] += source_ids
				how = f"The manual's plain playfield drawing ({seed['page']['printed']}) draws {item['part']} within {max(item['largest_offset'], .0005):.3f} of it in two blind readings"
				which = f"Placement {placement['id'].rsplit('.', 1)[1]}: " if len(placements) > 1 else ""
				device["physical"]["notes"] += f" {which}{how}. This position rests on that one drawing and the table."
				for source_id in source_ids:
					_cite(device, source_id)
			if placements and all(placement["provenance"]["status"] == "validated" for placement in placements):
				device["spatial"]["status"] = "validated"
	return result


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	return {"page": seed["page"], "controls_note": seed["controls_note"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], **result}


def report_lines(check: dict[str, Any]) -> list[str]:
	"""The drawing's section of a spatial review."""
	lines = [
		"## Checked on the manual's drawing",
		"",
		f"The plain playfield drawing ({check['page']['printed']}) was read by {check['read_by']}. Each reading is fitted by {check['controls']} controls: {check['controls_note']} "
		f"Left out one at a time, the controls miss by at most {' and '.join(str(r['largest_control_offset']) for r in check['readings'])}. A placement counts if the drawing shows the "
		f"part itself, both readings put it within {check['limit']} normalized of the published point, and the controls enclose it.",
		"",
		"These positions rest on one drawing and the table. All drawings of the manual are one drawing, so its numbered pages are no second source.",
		"",
		"| Placement | x, y | Drawn part | Largest offset |",
		"| --- | --- | --- | --- |",
	]
	lines += [f"| `{name}` | {item['x']}, {item['y']} | {item['part']} | {item['largest_offset']} |" for name, item in check["placements"].items()]
	return [*lines, ""]


def verify_pages(directory: Path, manifest_sha256: str) -> None:
	"""Prove a manual's retained page images against their pinned manifest."""
	manifest = directory / "pages.manifest.json"
	if hashlib.sha256(manifest.read_bytes()).hexdigest() != manifest_sha256:
		raise RuntimeError(f"the retained pages' manifest is not the pinned one: {manifest}")
	for item in json.loads(manifest.read_text(encoding="utf-8"))["pages"]:
		if hashlib.sha256((directory / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
			raise RuntimeError(f"a retained page differs from its manifest: {item['path']}")


def verify_retained(seed: dict[str, Any], manuals_root: Path, artifacts_root: Path) -> None:
	"""Prove the page and both readings against the retained files."""
	page = manuals_root / seed["page"]["path"]
	if hashlib.sha256(page.read_bytes()).hexdigest() != seed["page"]["sha256"]:
		raise RuntimeError(f"the retained drawing page is not the pinned one: {page}")
	directory = artifacts_root / seed["retained_artifacts"]["directory"]
	manifest = directory / "manifest.json"
	if hashlib.sha256(manifest.read_bytes()).hexdigest() != seed["retained_artifacts"]["manifest_sha256"]:
		raise RuntimeError(f"the retained readings' manifest is not the pinned one: {manifest}")
	for item in json.loads(manifest.read_text(encoding="utf-8"))["files"]:
		if hashlib.sha256((directory / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
			raise RuntimeError(f"a retained reading differs from its manifest: {item['path']}")
	readings = [
		json.loads((directory / name).read_text(encoding="utf-8"))["clean"] for name in seed["retained_artifacts"]["readings"]
	]
	marks = [{tuple(f["pixel"]) for f in reading["features"] if f.get("pixel")} for reading in readings]
	corners = {tuple(v) for k, v in readings[1]["corners"].items() if k != "remark"}
	for item in [*seed["controls"], *seed["checks"].values()]:
		for index, pixel in enumerate(item["pixels"]):
			if tuple(pixel) not in (corners if "corner" in item else marks[index]):
				raise RuntimeError(f"the seed's pixel {pixel} is not in reading {index + 1}")
