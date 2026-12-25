"""Spatial placements for the Stern Shrek (2008) definition.

The table models the rollover triggers and the stand-up targets themselves, so those switches take the normalized stored centres of the
retained table's objects (``tools/seeds/stern/shrek-2008-spatial.json``, produced by
``pinmame_game_defs.spatial.extract_spatial_candidates`` from the exact retained table). They stay ``observed`` until the
factory-drawing callout check agrees with them. Every other part is measured by ``shrek_register.py``.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

from shrek_devices import CORE, MANUAL, SCRIPT, TABLE, provenance

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools/seeds/stern/shrek-2008-spatial.json"

# switch -> table object
SWITCH_OBJECTS: dict[int, str] = {
	3: "HitTarget.sw3", 4: "HitTarget.sw4", 5: "HitTarget.sw5", 6: "Trigger.sw6", 7: "Trigger.sw7", 8: "HitTarget.sw8", 10: "HitTarget.sw10",
	23: "Trigger.sw23", 24: "Trigger.sw24", 25: "Trigger.sw25", 28: "Trigger.sw28", 29: "Trigger.sw29",
	40: "Trigger.sw40", 41: "HitTarget.sw41", 42: "HitTarget.sw42", 43: "HitTarget.sw43", 48: "Trigger.sw48", 57: "Trigger.sw57",
}
# lamp -> the light the retained script binds to it, which the notes and the tests compare the measured places with
LAMP_OBJECTS: dict[int, tuple[str, ...]] = {
	**{n: (f"Light.l{n}",) for n in range(3, 59)}, 61: ("Light.l61", "Light.l61a"),
	**{n: (f"Light.l{n}",) for n in (62, 63, 64, 65, 66, 67, 68, 70)}, 69: ("Primitive.CenterPost",),
}
# mini-playfield name LEDs: public lamp -> the table's LED object lying on the same printed letter
LED_OBJECTS: dict[int, str] = {
	84: "Light.LED18", 83: "Light.LED19", 82: "Light.LED20", 81: "Light.LED21", 97: "Light.LED22",
	98: "Light.LED6", 99: "Light.LED7", 100: "Light.LED8",
	125: "Light.LED1", 124: "Light.LED2", 123: "Light.LED3", 122: "Light.LED4", 121: "Light.LED5",
	114: "Light.LED9", 89: "Light.LED10", 90: "Light.LED11", 91: "Light.LED12", 92: "Light.LED13",
	108: "Light.LED14", 107: "Light.LED15", 106: "Light.LED16", 105: "Light.LED17",
}
CABINET_SWITCHES = {15, 16}
CABINET_COILS = {24}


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
	from shrek_register import seed_objects

	names: set[str] = set(SWITCH_OBJECTS.values()) | set(LED_OBJECTS.values()) | seed_objects()
	for spec in LAMP_OBJECTS.values():
		names.update(spec)
	# drawing-fit controls, the table's back-panel parts and the other objects the notes and the report name
	names.update({"Plunger.Plunger", "Kicker.Drain", "Gate.LeftGate", "Spinner.sw39", "Trigger.sw52", "Trigger.sw53", "Primitive.CastleGuardP", "Primitive.MirrorP", "Primitive.RightSpinnerP"})
	names.update(f"Primitive.bulbcover{n}" for n in range(1, 11))
	return sorted(names)


def check_register(register: dict[str, Any]) -> dict[str, Any]:
	"""Build the seed body from a table register, without its manifest digest.

	Refuses a register that lacks an object the seed references, a referenced row without numeric
	coordinates, or missing source and bounds fields; ``write_seed`` calls it before anything is sealed or written.
	"""
	names = {f"{item['type']}.{item['name']}" for item in register["objects"]}
	missing = sorted(set(referenced_objects()) - names)
	if missing:
		raise KeyError(f"the table register lacks {', '.join(missing)}")
	seed = seed_from_register(register, "")
	numbers = [value for row in seed["objects"].values() for value in row[:2]] + [seed["bounds"][side] for side in ("left", "top", "right", "bottom")]
	if not all(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) for value in numbers):
		raise ValueError("the table register has a non-numeric coordinate or bound")
	if not all(isinstance(value, str) and value for value in (seed["table_sha256"], seed["normalization"]["vpxtool"])):
		raise ValueError("the table register lacks its table digest or vpxtool version")
	return seed


def write_seed(vpx_root: Path) -> str:
	"""Write the committed seed from the retained extraction under ``vpx_root``; never reseals that extraction.

	The extraction must match its manifest, and the manifest must be the one the committed seed pins:
	changed evidence belongs in a successor directory. Only a first write, with no committed seed and no
	manifest yet, seals the directory.
	"""
	import build_external_evidence_manifest as manifest
	from pinmame_game_defs.jsonio import canonical_bytes

	pinned = json.loads(SEED_PATH.read_text(encoding="utf-8"))["table_manifest_sha256"] if SEED_PATH.is_file() else None
	register = json.loads((vpx_root / "analysis/spatial-candidates.json").read_text(encoding="utf-8"))
	seed = check_register(register)
	if pinned is None and not (vpx_root / manifest.MANIFEST_FILENAME).exists():
		digest = manifest.write_manifest(vpx_root, "shrek-2008")
	else:
		try:
			digest = manifest.check_manifest(vpx_root, "shrek-2008")
		except ValueError as error:
			raise RuntimeError(f"the retained extraction under {vpx_root} does not match its manifest: {error}") from error
		if pinned is not None and digest != pinned:
			raise RuntimeError(f"the extraction manifest {digest} is not the {pinned} the committed seed pins; put changed evidence in a successor directory")
	seed["table_manifest_sha256"] = digest
	SEED_PATH.write_bytes(canonical_bytes(seed))
	return digest


def build_seed(register_path: Path, manifest_sha256: str) -> dict[str, Any]:
	"""Distil the extractor's register into the committed seed (needs the working-root extraction)."""
	return seed_from_register(json.loads(register_path.read_text(encoding="utf-8")), manifest_sha256)


def seed_from_register(register: dict[str, Any], manifest_sha256: str) -> dict[str, Any]:
	by_name = {f"{item['type']}.{item['name']}": item for item in register["objects"]}
	objects = {}
	for name in referenced_objects():
		item = by_name[name]
		objects[name] = [item["x"], item["y"], item["type"], item.get("source_path", f"gameitems/{item['type']}.{item['name']}.json")]
	return {
		"table_sha256": register["source"]["vpx_sha256"], "table_manifest_sha256": manifest_sha256, "bounds": register["bounds"],
		"normalization": {"helper": "pinmame_game_defs.spatial.extract_spatial_candidates", "x": "(raw_x - left) / (right - left)", "y": "(raw_y - top) / (bottom - top)", "vpxtool": register["source"]["vpxtool_version"]},
		"objects": dict(sorted(objects.items())),
	}


def attach(definition: dict[str, Any], seed: dict[str, Any]) -> None:
	"""Place the rollovers and the stand-up targets, and mark in place every device that has no position on the playfield."""
	refs = (TABLE, MANUAL)
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if group == "pinmame.input.dip":
			device["spatial"] = not_applicable("dip_switch", MANUAL)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL)
		elif address in SWITCH_OBJECTS:
			device["spatial"] = located(f"placement.switch-{address}.sensor", "sensor", seed, SWITCH_OBJECTS[address], *refs, SCRIPT)
		elif address in CABINET_SWITCHES or not 1 <= address <= 64 and address not in (81, 83):
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for device in definition["outputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if device["kind"] == "virtual":
			device["spatial"] = not_applicable("virtual", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL if group == "pinmame.output.lamp" else CORE)
		elif group == "physical.output.ticket" or group == "pinmame.output.solenoid" and address in CABINET_COILS or group == "pinmame.output.lamp" and address in (1, 2):
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for display in definition["displays"]:
		# the 128x32 DMD sits in the backbox (backbox parts list), and PinMAME publishes it as the game's display
		display["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Write the committed spatial seed from the retained table extraction.")
	parser.add_argument("--vpx-root", required=True, type=Path, help="working-root vpx-sources/stern/shrek-2008")
	parser.add_argument("--write", action="store_true", required=True)
	arguments = parser.parse_args()
	digest = write_seed(arguments.vpx_root)
	print(f"wrote {SEED_PATH.relative_to(ROOT)} with {len(json.loads(SEED_PATH.read_text(encoding='utf-8'))['objects'])} objects, extraction manifest {digest}")
