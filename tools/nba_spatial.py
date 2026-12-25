"""Spatial placements for the Stern NBA (2009) definition.

``nba_register`` measures the places; this module says which device each measured place belongs to. A placement's status is the
one the measurement earned, and a device is ``validated`` only when all of its placements are. The committed spatial seed
(``tools/seeds/stern/nba-2009-spatial.json``) holds the normalized stored centres of the retained table's objects that the
measurement checks against.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import nba_devices as dev
import nba_register
from nba_devices import CORE, MANUAL, provenance

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools/seeds/stern/nba-2009-spatial.json"

# device address -> names of the measured places, one per physical part
SWITCHES: dict[int, tuple[str, ...]] = {
	**{n: (f"target-{n}",) for n in (1, 2, 3, 4, 5, 6, 7, 11, 12, 13, 47)}, **{n: (f"S{n}",) for n in (14, 24, 25, 28, 29, 36)}, **{n: (f"trough-{n}",) for n in (18, 19, 20)},
	8: ("gate-8",), 9: ("eject-right",), 10: ("captive",), 21: ("trough-optos",), 22: ("trough-optos",), 23: ("lane-23",), 26: ("left-rear", "left-front"), 27: ("right-rear", "right-front"),
	30: ("bumper-top",), 31: ("bumper-left",), 32: ("bumper-right",), 33: ("opto-33",), 34: ("hoop",), 35: ("eject-left",), 37: ("gate-37",),
}
COILS: dict[int, tuple[str, ...]] = {
	1: ("trough-coil",), 2: ("lane-23",), 3: ("magnet",), 4: ("eject-left",), 5: ("diverter-5",), 6: ("disk",), 7: ("target-12",), 9: ("bumper-top",), 10: ("bumper-left",), 11: ("bumper-right",),
	12: ("post-12",), 15: ("flipper-left",), 16: ("flipper-right",), 17: ("sling-left",), 18: ("sling-right",), 20: ("eject-right",), 21: ("post-21",),
}
FLASHERS: dict[int, tuple[str, ...]] = {
	13: ("flash-13-1", "flash-13-2"), 14: ("flash-14-front", "flash-14-rear"), 19: ("flash-19-1", "flash-19-2", "flash-19-3"), 23: ("amber-left",), 25: ("flash-25",), 26: ("flash-26",), 27: ("flash-27",),
	28: ("flash-28",), 29: ("amber-right",), 30: ("flash-30",), 31: ("flash-31",), 32: ("red-left", "red-right"),
}
LAMPS: dict[int, tuple[str, ...]] = {
	**{n: (f"L{n}",) for n in dev.LAMPS if n not in (1, 2)}, 36: ("finals-left", "finals-right"), 60: ("bumper-top",), 61: ("bumper-left",), 62: ("bumper-right",),
}
GI = tuple(f"gi-{n}" for n in range(34)) + tuple(f"gi-panel-{n}" for n in range(1, 8)) + ("spotlight-left", "spotlight-right")
CABINET_COILS = {8, 24}
INTERNAL_COILS = {22}
# a placement short of the number of lamps the device has
SHORT = {31: "the other two of its three lamps are not placed"}
SWITCH_WORDS = {
	21: "The two trough optos share one place, because no source separates them.", 22: "The two trough optos share one place, because no source separates them.",
	26: "One placement for each of the slingshot's two blade switches.", 27: "One placement for each of the slingshot's two blade switches.",
}
COIL_WORDS = {
	2: "Placed at the ball's rest in the shooter lane, where the plunger arm strikes.", 4: "Placed at the eject hole.", 7: "Placed at the middle target, which is the middle of the bank the coil resets.", 20: "Placed at the eject hole.",
	9: "Placed at the bumper's centre.", 10: "Placed at the bumper's centre.", 11: "Placed at the bumper's centre.", 15: "Placed at the flipper's shaft.", 16: "Placed at the flipper's shaft.",
}
LAMP_WORDS = {60: "The bulb is under the bumper's cap.", 61: "The bulb is under the bumper's cap.", 62: "The bulb is under the bumper's cap."}


def load_seed() -> dict[str, Any]:
	return json.loads(SEED_PATH.read_text(encoding="utf-8"))


def objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item[0], item[1]) for name, item in seed["objects"].items()}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def referenced_objects() -> list[str]:
	return sorted(nba_register.load_json(ROOT / nba_register.REGISTER_SEED)["objects"])


def build_seed(register_path: Path, manifest_sha256: str) -> dict[str, Any]:
	"""Distil the extractor's register into the committed seed (needs the working-root extraction)."""
	register = json.loads(register_path.read_text(encoding="utf-8"))
	by_name = {f"{item['type']}.{item['name']}": item for item in register["objects"]}
	objects = {}
	for name in referenced_objects():
		item = by_name[name]
		objects[name] = [item["x"], item["y"], item["type"], item.get("source_path", f"gameitems/{item['type']}.{item['name']}.json")]
	return {
		"table_sha256": register["source"]["vpx_sha256"], "table_manifest_sha256": manifest_sha256, "bounds": register["bounds"],
		"normalization": {"helper": "pinmame_game_defs.spatial.extract_spatial_candidates", "x": "(raw_x - left) / (right - left)", "y": "(raw_y - top) / (bottom - top)"},
		"objects": dict(sorted(objects.items())),
	}


def _append(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = (physical.get("notes", "") + " " + text).strip()


def _place(device: dict[str, Any], prefix: str, role: str, names: tuple[str, ...], positions: dict[str, Any], words: str = "", short: str = "") -> None:
	"""One placement per measured part, and one sentence per distinct reason in the device's note."""
	placements, texts = [], []
	for index, name in enumerate(names):
		item = positions[name]
		identifier = f"{prefix}.{role}" + (f"-{index + 1}" if len(names) > 1 else "")
		placements.append({"id": identifier, "role": role, "space": "playfield", "x": item["x"], "y": item["y"], "provenance": provenance(*item["sources"], dev.REGISTER, status=item["status"])})
		texts.append(item["text"])
	complete = not short and all(item["provenance"]["status"] == "validated" for item in placements)
	device["spatial"] = {"status": "validated" if complete else "observed", "placements": placements}
	if len(names) <= 3:
		reasons = [text if len(set(texts)) == 1 else f"({index + 1}) {text}" for index, text in enumerate(dict.fromkeys(texts))]
		_append(device, "Spatial: " + " ".join(reason[0].upper() + reason[1:] + "." if not reason.startswith("(") else reason + "." for reason in reasons))
	if short:
		_append(device, short[0].upper() + short[1:] + ".")
	if words:
		_append(device, words)


def attach(definition: dict[str, Any], positions: dict[str, Any]) -> dict[str, int]:
	"""Add spatial records to the definition's devices in place; returns counts for the report."""
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		if device["binding"]["group"] == "pinmame.input.dip":
			device["spatial"] = not_applicable("dip_switch", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", CORE)
		elif address in SWITCHES:
			_place(device, f"placement.switch-{address}", "sensor", SWITCHES[address], positions, SWITCH_WORDS.get(address, ""))
		elif address in (83, 81):
			device["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		else:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for device in definition["outputs"]:
		address, group = device["binding"]["device"], device["binding"]["group"]
		if device["kind"] == "virtual":
			device["spatial"] = not_applicable("virtual", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", CORE)
		elif group == "pinmame.output.solenoid" and address in COILS:
			_place(device, f"placement.coil-{address}", "effect", COILS[address], positions, COIL_WORDS.get(address, ""))
		elif group == "pinmame.output.solenoid" and address in FLASHERS:
			_place(device, f"placement.flasher-{address}", "emitter", FLASHERS[address], positions, short=SHORT.get(address, ""))
		elif group == "pinmame.output.solenoid" and address in CABINET_COILS:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.solenoid" and address in INTERNAL_COILS:
			device["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		elif group == "pinmame.output.lamp" and address in LAMPS:
			_place(device, f"placement.lamp-{address}", "emitter", LAMPS[address], positions, LAMP_WORDS.get(address, ""))
		elif group == "pinmame.output.lamp":
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif device["kind"] == "gi":
			_place(device, "placement.gi", "emitter", GI, positions)
		else:
			raise ValueError(f"{device['id']}: no spatial record")
	counts = {"validated": 0, "observed": 0, "not_applicable": 0}
	for device in definition["inputs"] + definition["outputs"]:
		counts[device["spatial"]["status"]] += 1
	return counts


if __name__ == "__main__":
	import argparse

	import build_external_evidence_manifest as manifest
	from pinmame_game_defs.jsonio import canonical_bytes

	parser = argparse.ArgumentParser(description="Write the committed spatial seed from the retained table extraction.")
	parser.add_argument("--vpx-root", required=True, type=Path, help="working-root vpx-sources/stern/nba-2009")
	parser.add_argument("--write", action="store_true", required=True)
	arguments = parser.parse_args()
	digest = manifest.check_manifest(arguments.vpx_root, "nba-2009")
	seed = build_seed(arguments.vpx_root / "analysis/spatial-candidates.json", digest)
	SEED_PATH.write_bytes(canonical_bytes(seed))
	print(f"wrote {SEED_PATH.relative_to(ROOT)} with {len(seed['objects'])} objects, extraction manifest {digest}")
