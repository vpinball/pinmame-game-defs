"""Drop the bulky part of retained vpxtool extractions, and put it back when it is needed.

The .vpx rebuilds meshes, textures and sounds byte for byte, so they need not stay on disk once a game has landed.
prune extracts the table again, compares every file it would drop, writes <extraction>.pruned.json beside the
extraction and only then deletes. Scripts, JSON and notes always stay. restore reads that record, extracts the table,
checks every file against its recorded SHA-256 and puts it back. A test that recomputes an extraction manifest needs
the extraction whole.
"""
import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.workspace import resolve_working_root

KEPT = {".json", ".vbs", ".txt", ".md", ".sha256", ".csv", ".tsv", ".xml", ".py", ".log"}
FORMAT = "pinmame-pruned-vpx-extraction"


def sha256(path):
	with path.open("rb") as stream:
		return hashlib.file_digest(stream, "sha256").hexdigest()


def record_path(extraction):
	return extraction.with_name(extraction.name + ".pruned.json")


def extractions(folder):
	"""Every vpxtool output folder at or below the given one."""
	found = []
	for path, folders, files in os.walk(folder):
		if "gamedata.json" in files:
			found.append(Path(path))
			folders.clear()
	return sorted(found)


def files_below(folder):
	return {path.relative_to(folder).as_posix(): path for path in folder.rglob("*") if path.is_file()}


def extract(table, folder):
	subprocess.run(["vpxtool", "extract", "-f", "-o", str(folder), str(table)], check=True, capture_output=True, stdin=subprocess.DEVNULL)
	return files_below(folder)


def candidate_tables(root, extraction):
	"""The tables of the same game, those nearest to the extraction first."""
	game = root.joinpath(*extraction.relative_to(root).parts[:2])
	tables = [path for path in game.rglob("*") if path.suffix.lower() == ".vpx" and path.is_file()]
	return sorted(tables, key=lambda path: (-len(os.path.commonpath([path, extraction])), path.as_posix()))


def prune(root, extraction):
	record = record_path(extraction)
	if record.exists():
		return "already pruned", 0
	present = files_below(extraction)
	bulky = {name: path for name, path in present.items() if path.suffix.lower() not in KEPT}
	if not bulky:
		return "nothing to drop", 0
	reason = "no .vpx of this game is retained"
	for table in candidate_tables(root, extraction):
		with tempfile.TemporaryDirectory(dir=root, prefix=".extract-") as scratch:
			try:
				fresh = extract(table, Path(scratch) / "table")
			except subprocess.CalledProcessError:
				reason = f"vpxtool cannot read {table.name}"
				continue
			digests = {}
			for name, path in bulky.items():
				if name not in fresh or fresh[name].stat().st_size != path.stat().st_size:
					break
				digests[name] = sha256(path)
				if sha256(fresh[name]) != digests[name]:
					break
			else:
				files = [{"path": name, "sha256": digests[name], "size": bulky[name].stat().st_size} for name in sorted(bulky)]
				content = {"format": FORMAT, "version": 1, "source": table.relative_to(root).as_posix(), "source_sha256": sha256(table), "files": files}
				record.write_bytes((json.dumps(content, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
				for path in bulky.values():
					path.unlink()
				return "pruned", sum(entry["size"] for entry in files)
		reason = f"no retained .vpx rebuilds it exactly (first difference with {table.name}: {name})"
	return f"kept whole: {reason}", 0


def restore(root, extraction):
	record = record_path(extraction)
	if not record.exists():
		return "already whole", 0
	content = json.loads(record.read_text(encoding="utf-8"))
	table = root / content["source"]
	if sha256(table) != content["source_sha256"]:
		raise ValueError(f"{table} is not the table that was pruned")
	with tempfile.TemporaryDirectory(dir=root, prefix=".extract-") as scratch:
		fresh = extract(table, Path(scratch) / "table")
		for entry in content["files"]:
			if entry["path"] not in fresh or sha256(fresh[entry["path"]]) != entry["sha256"]:
				raise ValueError(f"{table} no longer rebuilds {entry['path']}; use the vpxtool version the record of this game names")
		for entry in content["files"]:
			target = extraction / entry["path"]
			target.parent.mkdir(parents=True, exist_ok=True)
			shutil.move(fresh[entry["path"]], target)
	record.unlink()
	return "restored", sum(entry["size"] for entry in content["files"])


def used_by(root, tests):
	"""The game folders whose slug a test file, or a tool it names, mentions."""
	tools = {path.stem: path for path in (ROOT / "tools").glob("*.py")}
	pending, seen, words = [ROOT / "tests" / f"{Path(name).stem}.py" for name in tests], set(), set()
	while pending:
		path = pending.pop()
		if path in seen or not path.is_file():
			continue
		seen.add(path)
		text = path.read_text(encoding="utf-8")
		words |= set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text))
		pending += [tools[name] for name in set(re.findall(r"\w+", text)) & tools.keys()]
	return [game for maker in sorted(root.iterdir()) if maker.is_dir() for game in sorted(maker.iterdir()) if game.is_dir() and game.name in words]


def main():
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("action", choices=("list", "prune", "restore"))
	parser.add_argument("folders", nargs="*", help="<manufacturer>/<machine-slug>, or a folder below it")
	parser.add_argument("--all", action="store_true", help="every retained game")
	parser.add_argument("--used-by", nargs="+", default=[], metavar="TEST", help="the games these test files read")
	parser.add_argument("--root", type=Path, help="the vpx-sources folder, when it is not the one below the working root")
	parser.add_argument("--jobs", type=int, default=4)
	arguments = parser.parse_args()
	root = (arguments.root or resolve_working_root(ROOT, required=True) / "vpx-sources").resolve()
	folders = [root] if arguments.all else [root / name for name in arguments.folders] + used_by(root, arguments.used_by)
	missing = [str(folder) for folder in folders if not folder.is_dir()]
	if missing or not folders and not arguments.used_by:
		parser.error(f"no such folder: {', '.join(missing)}" if missing else "name a game, or pass --all or --used-by")
	found = sorted({extraction for folder in folders for extraction in extractions(folder)})
	if arguments.action == "list":
		for extraction in found:
			print("pruned" if record_path(extraction).exists() else "whole ", extraction.relative_to(root).as_posix())
		return 0
	work, failed, total = prune if arguments.action == "prune" else restore, 0, 0
	with concurrent.futures.ThreadPoolExecutor(arguments.jobs) as pool:
		jobs = {pool.submit(work, root, extraction): extraction for extraction in found}
		for job in concurrent.futures.as_completed(jobs):
			try:
				outcome, size = job.result()
			except (OSError, ValueError, subprocess.CalledProcessError) as error:
				outcome, size, failed = f"FAILED: {error}", 0, failed + 1
			total += size
			print(f"{jobs[job].relative_to(root).as_posix()}: {outcome}", flush=True)
	print(f"{len(found)} extractions, {total / 2**30:.1f} GB {'dropped' if arguments.action == 'prune' else 'restored'}, {failed} failed")
	return bool(failed)


if __name__ == "__main__":
	sys.exit(main())
