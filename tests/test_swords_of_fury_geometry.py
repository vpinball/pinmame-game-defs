"""Recompute every seeded anchor from the exact retained extraction."""
import json
import os
import unittest
from pathlib import Path

from pinmame_game_defs.spatial import extract_spatial_candidates

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional retained VPX root is absent")
class SwordsOfFuryGeometryTests(unittest.TestCase):
	def test_all_anchors_recompute_from_gameitems_not_from_the_transcription(self):
		base = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "williams/swords-of-fury-1988/primary"
		candidates = extract_spatial_candidates(base / "extracted", base / "Swords of Fury (Williams 1988).vpx", "git:v0.33.3")
		objects = {item["name"].casefold(): item for item in candidates["objects"]}
		definition = json.loads((ROOT / "tools/seeds/williams/swords-of-fury-1988.json").read_bytes())
		# Positions measured on photographs are recomputed by the curator; these meshes have their origin at the table's corner.
		register = json.loads((ROOT / "tools/seeds/williams/swords-of-fury-1988-photo-register.json").read_bytes())
		cameras = json.loads((ROOT / "tools/seeds/williams/swords-of-fury-1988-photo-cameras.json").read_bytes())
		measured = {name for name in register["positions"] if not name.startswith("lamp-")} | {"solenoid-9.socket", "lamp-37.bulb"}
		baked = {"solenoid-32.baked-glow": cameras["baked_glow"]["baked-glow.32"]}
		crossed = {"lamp-38.l38": "l39", "lamp-39.l39": "l38"}
		checked = 0
		for device in definition["inputs"] + definition["outputs"]:
			for point in device.get("spatial", {}).get("placements", []):
				with self.subTest(placement=point["id"]):
					if point["id"] in measured:
						continue
					name = crossed.get(point["id"], point["id"].split(".")[-1])
					if point["id"] in baked:
						obj = baked[point["id"]]
					elif "ramplamp" in name or "droplamp" in name:
						obj = self._mesh_centre(base / "extracted/gameitems", name)
					else:
						obj = objects[name]
					self.assertEqual((obj["x"], obj["y"]), (point["x"], point["y"]))
					checked += 1
		self.assertGreater(checked, 60)

	def _mesh_centre(self, folder, name):
		item = json.loads((folder / f"Primitive.{name}.json").read_bytes())["Primitive"]
		size = item["size"]["x"]
		vertices = [line.split()[1:3] for line in (folder / f"Primitive.{name}.obj").read_text(encoding="utf-8").splitlines() if line.startswith("v ")]
		middle = lambda axis: (min(float(v[axis]) for v in vertices) + max(float(v[axis]) for v in vertices)) / 2 * size
		return {"x": round(middle(0) / 952.9412, 6), "y": round(middle(1) / 1976.471, 6)}
