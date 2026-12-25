"""Compare the name tables of six Demolition Man game ROMs: three production sets, the home set and two prototypes.

The tables are WPC name tables as ``black_rose_rom_names.name_table`` reads them. The tool finds the English coil, flasher,
general-illumination, switch and lamp tables of each U6 ROM by the name of a known entry and writes the LX-4 lists with every entry
whose text differs in another set.
"""

from __future__ import annotations

import argparse
import hashlib
import zipfile
from pathlib import Path

from pinmame_game_defs.jsonio import write_text

from black_rose_rom_names import name_table

ROOT = Path(__file__).resolve().parents[1]
EXCERPT_PATH = ROOT / "evidence/excerpts/williams.demolition-man.1994/rom-name-tables.md"
REFERENCE = "dm_lx4"
# driver -> (archive SHA-256, U6 member)
SETS = {
	"dm_lx4": ("63759f135cb709df5908c8014b851822ba09fd16a9e6858d9e39d7255c7364f9", "dman_lx4.rom"),
	"dm_lx3": ("a9cfd2265ca25833e0d586ae1027d228758a6b566ae7128f029bdb8d4be33746", "dman_lx3.rom"),
	"dm_la1": ("07a784a03a2ed6e9e94f823421e35670e7fcb2b4ccc9030d029471e41df29e14", "dman_la1.rom"),
	"dm_h6": ("02f58088ce73d8b93e233024f05c9adf31dd6afc1059509d7401c217429f76e8", "dman_h6.rom"),
	"dm_px5": ("79893e366e8e47f216cca9f2a344c226fa5ab0c73d9b866627242583f35fac72", "dman_px5.rom"),
	"dm_pa2": ("1c34f36fd99f3a2261edd5be1d5e1d5b6658c3f58262545c0cfc71b48fba4490", "u6-pa2.rom"),
}
# table -> (known entry, its index)
TABLES = {
	"Coils (T.4)": (b"BALL RELEASE", 1),
	"Flashers (T.5)": (b"CLAW FLASHER", 1),
	"General illumination (T.6)": (b"BACK PANEL", 1),
	"Switches": (b"INVALID SW. NUMBER", 0),
	"Lamps": (b"BALL SAVE", 8),
}


def read(rom_directory: Path) -> dict[str, dict[str, object]]:
	sets: dict[str, dict[str, object]] = {}
	for driver, (archive_sha256, member) in SETS.items():
		archive = rom_directory / f"{driver}.zip"
		if hashlib.sha256(archive.read_bytes()).hexdigest() != archive_sha256:
			raise ValueError(f"unexpected ROM archive: {archive}")
		with zipfile.ZipFile(archive) as stream:
			rom = stream.read(member)
		sets[driver] = {
			"sha256": hashlib.sha256(rom).hexdigest(),
			"tables": {title: name_table(rom, known, index) for title, (known, index) in TABLES.items()},
		}
	return sets


def render(sets: dict[str, dict[str, object]]) -> str:
	lines = [
		"# Demolition Man: name tables of six game ROMs",
		"",
		"Decoded by `tools/demolition_man_rom_names.py` from the user-authorized local ROM archives; no ROM bytes are reproduced. Each",
		"table is a counted list of pointers to zero-terminated strings; the first English table of each kind is read.",
		"",
		"| Set | ROM archive SHA-256 | U6 member | Member SHA-256 |",
		"| --- | --- | --- | --- |",
	]
	lines += [f"| {driver} | `{SETS[driver][0]}` | {SETS[driver][1]} | `{item['sha256']}` |" for driver, item in sets.items()]
	for title, names in sets[REFERENCE]["tables"].items():
		lines += ["", f"## {title}", "", f"{len(names)} entries. The LX-4 text, by entry:", ""]
		lines.append("; ".join(f"{index} {name}" for index, name in enumerate(names)))
		lines.append("")
		for driver, item in sets.items():
			other = item["tables"][title]
			if other == names or driver == REFERENCE:
				continue
			if len(other) != len(names):
				raise ValueError(f"{title}: {driver} has a table of another length")
			lines.append(f"{driver} differs: " + "; ".join(f"{index} {name}" for index, name in enumerate(other) if name != names[index]))
		if lines[-1] == "":
			lines.append("The other five sets hold the same text in every entry.")
	return "\n".join(lines) + "\n"


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-path", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = render(read(args.rom_path))
	if not args.check:
		write_text(EXCERPT_PATH, text)
	elif EXCERPT_PATH.read_text(encoding="utf-8") != text:
		raise SystemExit(f"drift: {EXCERPT_PATH}")


if __name__ == "__main__":
	main()
