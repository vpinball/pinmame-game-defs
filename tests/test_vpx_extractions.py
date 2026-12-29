import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import vpx_extractions as tool

TABLE = {"gamedata.json": b"{}", "script.vbs": b"' script", "gameitems/Wall.Bumper.json": b"{}", "meshes/ramp.obj": b"v 1 2 3", "images/playfield.png": b"\x89PNG"}


def write(folder, files):
	for name, content in files.items():
		path = folder / name
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(content)


class VpxExtractionsTest(unittest.TestCase):
	def setUp(self):
		scratch = tempfile.TemporaryDirectory()
		self.addCleanup(scratch.cleanup)
		self.root = Path(scratch.name).resolve()
		self.game = self.root / "maker" / "some-game-1980"
		self.extraction = self.game / "extracted-vpxtool"
		write(self.extraction, {**TABLE, "manifest.json": b"pinned"})
		write(self.game, {"table.vpx": b"the table"})
		self.rebuilt = dict(TABLE)

		def extract(table, folder):
			write(folder, self.rebuilt)
			return tool.files_below(folder)
		mock = patch.object(tool, "extract", extract)
		mock.start()
		self.addCleanup(mock.stop)

	def content(self):
		return {name: path.read_bytes() for name, path in tool.files_below(self.extraction).items()}

	def test_prune_drops_only_bulky_files_and_restore_brings_back_the_same_bytes(self):
		before = self.content()
		self.assertEqual(tool.prune(self.root, self.extraction), ("pruned", 11))
		self.assertEqual(set(self.content()), {"gamedata.json", "script.vbs", "gameitems/Wall.Bumper.json", "manifest.json"})
		self.assertEqual(tool.prune(self.root, self.extraction)[0], "already pruned")
		self.assertEqual(tool.restore(self.root, self.extraction), ("restored", 11))
		self.assertEqual(self.content(), before)
		self.assertEqual({path.name for path in self.game.iterdir()}, {"extracted-vpxtool", "table.vpx"})
		self.assertEqual({path.name for path in self.root.iterdir()}, {"maker"})

	def test_an_extraction_the_table_does_not_rebuild_stays_whole(self):
		before = self.content()
		for change in ({"meshes/ramp.obj": b"v 1 2 4"}, {"meshes/ramp.obj": b"longer than before"}):
			self.rebuilt = {**TABLE, **change}
			self.assertIn("kept whole", tool.prune(self.root, self.extraction)[0])
		self.rebuilt = {name: content for name, content in TABLE.items() if name != "images/playfield.png"}
		self.assertIn("kept whole", tool.prune(self.root, self.extraction)[0])
		self.rebuilt = dict(TABLE)
		write(self.extraction, {"own-render.png": b"not from the table"})
		self.assertIn("own-render.png", tool.prune(self.root, self.extraction)[0])
		(self.extraction / "own-render.png").unlink()
		(self.game / "table.vpx").unlink()
		self.assertIn("no .vpx", tool.prune(self.root, self.extraction)[0])
		self.assertEqual(self.content(), before)

	def test_restore_refuses_another_table_or_other_bytes(self):
		tool.prune(self.root, self.extraction)
		pruned = self.content()
		self.rebuilt = {**TABLE, "meshes/ramp.obj": b"v 9 9 9"}
		with self.assertRaisesRegex(ValueError, "no longer rebuilds"):
			tool.restore(self.root, self.extraction)
		write(self.game, {"table.vpx": b"another table"})
		with self.assertRaisesRegex(ValueError, "not the table"):
			tool.restore(self.root, self.extraction)
		self.assertEqual(self.content(), pruned)
		self.assertTrue(tool.record_path(self.extraction).exists())

	def test_a_test_file_names_its_games(self):
		games = [self.root / "bally" / name for name in ("viking-1979", "xenon-1980")]
		for game in games:
			game.mkdir(parents=True)
		self.assertEqual(tool.used_by(self.root, ["tests/test_viking.py"]), games[:1])

	def test_the_games_are_found_behind_a_file_name_and_a_tool_loaded_by_its_path(self):
		games = [self.root / "stern" / name for name in ("ripley-s-believe-it-or-not-2004", "stars-1978", "stars-and-more-1979")]
		for game in games:
			game.mkdir(parents=True)
		self.assertEqual(tool.used_by(self.root, ["test_ripleys.py"]), games[:1])
		self.assertEqual(tool.used_by(self.root, ["test_stars.py"]), games[1:2])


if __name__ == "__main__":
	unittest.main()
