"""Table placements for the Stern Family Guy (2007) definition.

The switches and lamps of the main playfield that the factory's location drawings check. Every other placement is measured in
``family_guy_register.py``. Coordinates are the normalized stored centres of the retained table's objects
(``tools/seeds/stern/family-guy-2007-spatial.json``, produced by
``pinmame_game_defs.spatial.extract_spatial_candidates`` from the exact retained table). A device
takes the object the *manual's location drawings* put it at, not the object the table's script binds
where the two disagree (the table binds its rear pop-bumper object to the manual's front bumper, and
lights the mini-playfield name LEDs under the wrong names); each such choice is stated on the device.
Every placement stays ``observed`` until the factory-drawing callout check agrees with it.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import family_guy_register as register
from family_guy_devices import CORE, MANUAL, SCRIPT, provenance

TABLE = "vpx.table.family-guy-2020"
ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools/seeds/stern/family-guy-2007-spatial.json"

# switch -> (object name, exact placement role note)
SWITCH_OBJECTS: dict[int, str] = {
	1: "Wall.CPC", 2: "Wall.CPC", 3: "HitTarget.sw3", 4: "HitTarget.sw4", 5: "HitTarget.sw5", 6: "Trigger.sw6", 7: "Trigger.sw7", 8: "HitTarget.sw8", 9: "Wall.sw9", 10: "HitTarget.sw10",
	13: "Kicker.sw13", 23: "Trigger.sw23", 24: "Trigger.sw24", 25: "Trigger.sw25", 28: "Trigger.sw28", 29: "Trigger.sw29",
	30: "Bumper.Bumper1", 31: "Bumper.Bumper2", 32: "Bumper.Bumper3", 33: "Primitive.LeftGateSwitch", 35: "Wall.CastleGuardsw", 39: "Spinner.sw39", 40: "Trigger.sw40",
	41: "HitTarget.sw41", 42: "HitTarget.sw42", 43: "HitTarget.sw43", 48: "Trigger.sw48", 49: "Wall.sw49",
	57: "Trigger.sw57", 64: "Kicker.sw64",
}
# lamp -> light name (lamp 61 is the front (bottom) bumper's LED; l61 is the table's second light on the rear bumper)
LAMP_OBJECTS: dict[int, str] = {**{n: f"Light.l{n}" for n in range(3, 59)}, 61: "Light.l61a", **{n: f"Light.l{n}" for n in (62, 63, 64, 65, 66, 67, 70)}}
NOT_APPLICABLE_SWITCH_ROLES = {15, 16}
# Outputs outside the playfield: (group, address) -> role.
CABINET_OUTPUTS = {
	("pinmame.output.lamp", 1): "cabinet.start", ("pinmame.output.lamp", 2): "cabinet.tournament", ("pinmame.output.solenoid", 24): "cabinet.coin-meter",
	("physical.output.ticket", 33): "cabinet.ticket", ("physical.output.ticket", 35): "cabinet.ticket",
}


def load_seed() -> dict[str, Any]:
	return json.loads(SEED_PATH.read_text(encoding="utf-8"))


def placement(identifier: str, role: str, x: float, y: float, *refs: str) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, status="observed")}


def located(identifier: str, role: str, seed: dict[str, Any], name: str, *refs: str) -> dict[str, Any]:
	x, y = seed["objects"][name][:2]
	return {"status": "observed", "placements": [placement(identifier, role, x, y, *refs)]}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def referenced_objects() -> list[str]:
	"""The objects placed here and those the register's seeds name."""
	return sorted(set(SWITCH_OBJECTS.values()) | set(LAMP_OBJECTS.values()) | register.seed_objects())


def build_seed(candidates_path: Path, manifest_sha256: str) -> dict[str, Any]:
	"""Distil the extractor's candidates into the committed seed (needs the working-root extraction)."""
	candidates = json.loads(candidates_path.read_text(encoding="utf-8"))
	by_name = {f"{item['type']}.{item['name']}": item for item in candidates["objects"]}
	objects = {}
	for name in referenced_objects():
		item = by_name[name]
		objects[name] = [item["x"], item["y"], item["type"], item.get("source_path", f"gameitems/{item['type']}.{item['name']}.json")]
	return {
		"table_sha256": candidates["source"]["vpx_sha256"], "table_manifest_sha256": manifest_sha256, "bounds": candidates["bounds"],
		"normalization": {"helper": "pinmame_game_defs.spatial.extract_spatial_candidates", "x": "(raw_x - left) / (right - left)", "y": "(raw_y - top) / (bottom - top)", "vpxtool": candidates["source"]["vpxtool_version"]},
		"objects": dict(sorted(objects.items())),
	}



BUMPER_NOTE = "Spatial: placed on the pop bumper the manual's switch and coil location drawings put this device at. The retained table binds its rear Bumper1 to switch 32, Bumper2 to 31 and its front Bumper3 to 30, the reverse of the manual's order for the rear and front bumpers (switch 30 / coil Q11 is the rear 'top' bumper, 32 / Q9 the front 'bottom' bumper), so the placement follows the drawing and not the script."
SWITCH_NOTES: dict[int, str] = {
	1: "Spatial: projected onto the death post wall CPC; the up and down blade switches are part of the post assembly.",
	2: "Spatial: projected onto the death post wall CPC; the up and down blade switches are part of the post assembly.",
	30: BUMPER_NOTE, 31: BUMPER_NOTE, 32: BUMPER_NOTE,
	33: "Spatial: the table's LeftGateSwitch, the microswitch beside the ramp's exit gate, which the drawing shows at the same place. The gate itself, the table's LeftGate, hangs in the ramp to its left.",
	35: "Spatial: the table's CastleGuardsw wall, which stands where the drawing shows the hinge line of the flap.",
}
LAMP_NOTES: dict[int, str] = {
	61: "Spatial: the table lights both l61 (on the rear bumper) and l61a (on the front bumper) from lamp 61; the manual puts the white LED module on the bottom, front bumper, which is l61a, so l61a is the placement.",
}


def _append(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = (physical.get("notes", "") + " " + text).strip()


def attach(definition: dict[str, Any], seed: dict[str, Any]) -> None:
	"""Add the table placements and the not-applicable records to the definition's devices in place."""
	refs = (TABLE, MANUAL)
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if group == "pinmame.input.dip":
			device["spatial"] = not_applicable("dip_switch", MANUAL)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL)
		elif 1 <= address <= 64 and address in SWITCH_OBJECTS:
			device["spatial"] = located(f"placement.switch-{address}.sensor", "sensor", seed, SWITCH_OBJECTS[address], *refs, SCRIPT)
			if address in SWITCH_NOTES:
				_append(device, SWITCH_NOTES[address])
		elif 1 <= address <= 64:
			if address in NOT_APPLICABLE_SWITCH_ROLES:
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif address not in (83, 81):
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for device in definition["outputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if device["kind"] == "virtual":
			device["spatial"] = not_applicable("virtual", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL if group == "pinmame.output.lamp" else CORE)
		elif (group, address) in CABINET_OUTPUTS:
			device["roles"] = [CABINET_OUTPUTS[group, address]]
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.lamp" and address in LAMP_OBJECTS:
			device["spatial"] = located(f"placement.lamp-{address}.emitter", "emitter", seed, LAMP_OBJECTS[address], *refs, SCRIPT)
			if address in LAMP_NOTES:
				_append(device, LAMP_NOTES[address])
	for device in definition["displays"]:
		device["spatial"] = not_applicable("cabinet_or_service", MANUAL)


if __name__ == "__main__":
	import argparse
	import sys

	import build_external_evidence_manifest as manifest
	from pinmame_game_defs.jsonio import canonical_bytes

	parser = argparse.ArgumentParser(description="Write the committed spatial seed from the retained table extraction.")
	parser.add_argument("--vpx-root", required=True, type=Path, help="working-root vpx-sources/stern/family-guy-2007")
	parser.add_argument("--write", action="store_true", required=True)
	arguments = parser.parse_args()
	digest = manifest.write_manifest(arguments.vpx_root, "family-guy-2007")
	seed = build_seed(arguments.vpx_root / "analysis/spatial-candidates.json", digest)
	SEED_PATH.write_bytes(canonical_bytes(seed))
	print(f"wrote {SEED_PATH.relative_to(ROOT)} with {len(seed['objects'])} objects, extraction manifest {digest}")
