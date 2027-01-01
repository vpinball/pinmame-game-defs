#!/usr/bin/env python3
"""Build a Bally Vidiot game's compact runtime evidence from its retained raw harness runs.

These games show everything on a video monitor, so the claims read the retained screens.  Every
screen a run captured is kept beside it as a PNG whose pixels must match the digest in the run.  The
text on it is read with the seed's glyph table, which holds a digest per 8 by 10 character cell and
no character shapes.  A run that differs from its digest or does not show a claim stops the build.

    python tools/byvp_runtime_summary.py --seed tools/seeds/bally/<game>-runtime.json --runs <runs> [--check]

``--pack <runs>`` turns the harness's PPM screens into those PNG files.  LibPinMAME reports the
rotated monitor as 256 by 192 and delivers rows of 192 pixels, which the PPM header does not say.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import re
import sys
from pathlib import Path, PureWindowsPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes  # noqa: E402
from by35_runtime_summary import ClaimError, _observations, _require, check_step, coils_on, step_windows  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402

SCENARIO_DIR = "tools/harness-scenarios/byvp"
WIDTH, HEIGHT = 192, 256
CELL_WIDTH, CELL_HEIGHT, FIRST_LINE, LINE_STEP = 8, 10, 3, 8
SCORE_LINE = 19
SELF_TEST = -7


def cells(pixels: bytes, top: int) -> list[bytes]:
    rows = []
    for column in range(WIDTH // CELL_WIDTH):
        bits = bytearray()
        for y in range(top, top + CELL_HEIGHT):
            value = 0
            for x in range(column * CELL_WIDTH, (column + 1) * CELL_WIDTH):
                start = (y * WIDTH + x) * 3
                value = value * 2 + (pixels[start:start + 3] != b"\0\0\0")
            bits.append(value)
        rows.append(bytes(bits))
    return rows


def read_line(pixels: bytes, top: int, glyphs: dict[str, str]) -> str:
    text = "".join(" " if not any(cell) else glyphs.get(hashlib.sha256(cell).hexdigest()[:12], "?") for cell in cells(pixels, top))
    return re.sub(r"\s+", " ", text).strip()


def read_screen(pixels: bytes, glyphs: dict[str, str]) -> dict[int, str]:
    lines = {top: read_line(pixels, top, glyphs) for top in range(FIRST_LINE, HEIGHT - CELL_HEIGHT, LINE_STEP)}
    return {top: text for top, text in lines.items() if text.strip("? ")}


class Screens:
    """The screens of one run by step label, each checked against the run's pixel digest."""

    def __init__(self, name: str, run: dict[str, Any], folder: Path, glyphs: dict[str, str]) -> None:
        self.name, self.folder, self.glyphs = name, folder, glyphs
        self.entries = {item["label"]: item["displays"][0] for item in run["snapshots"] if item["displays"]}
        self.cache: dict[str, dict[int, str]] = {}

    def read(self, label: str) -> dict[int, str]:
        if label not in self.cache:
            _require(label in self.entries, f"{self.name}: no screen at {label!r}")
            entry = self.entries[label]
            path = self.folder / (PureWindowsPath(entry["artifact"]).stem + ".png")
            _require(path.is_file(), f"{self.name}: the screen at {label!r} is missing")
            pixels = load_pixels(path)
            _require(hashlib.sha256(pixels).hexdigest() == entry["pixel_sha256"], f"{self.name}: the screen at {label!r} differs from the run")
            self.cache[label] = read_screen(pixels, self.glyphs)
        return self.cache[label]


def load_pixels(path: Path) -> bytes:
    from PIL import Image

    image = Image.open(path).convert("RGB")
    _require(image.size == (WIDTH, HEIGHT), f"{path.name} is not {WIDTH} by {HEIGHT}")
    return image.tobytes()


def pack(runs: Path) -> int:
    from PIL import Image

    count = 0
    for source in sorted(runs.rglob("*.ppm")):
        pixels = source.read_bytes()[-WIDTH * HEIGHT * 3:]
        stream = io.BytesIO()
        Image.frombytes("RGB", (WIDTH, HEIGHT), pixels).save(stream, "PNG", optimize=True)
        target = source.with_suffix(".png")
        target.write_bytes(stream.getvalue())
        _require(load_pixels(target) == pixels, f"{target.name} did not keep its pixels")
        source.unlink()
        count += 1
    return count


def solenoid_numbers(name: str, run: dict[str, Any], screens: Screens, prefix: str) -> dict[int, int]:
    """Displayed number for each coil: every sampled screen shows the coil that fired last before it."""
    pulses = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1]
    pairs: dict[int, set[int]] = {}
    for item in run["snapshots"]:
        if not item["label"].startswith(prefix):
            continue
        fired = [(time, number) for time, number in pulses if time < item["time_s"]]
        following = [number for time, number in pulses if item["time_s"] <= time < item["time_s"] + 0.2]
        if following or item["time_s"] - fired[-1][0] < 0.05:
            continue
        shown = list(screens.read(item["label"]).values())
        position = shown.index("SOLENOID TEST")
        pairs.setdefault(int(shown[position + 1]), set()).add(fired[-1][1])
    _require(all(len(coils) == 1 for coils in pairs.values()), f"{name}: a number showed for more than one coil: {pairs}")
    return {shown: next(iter(coils)) for shown, coils in sorted(pairs.items())}


def check_switch_test(name: str, screens: Screens, claim: dict[str, Any]) -> None:
    expected = dict(claim["buttons"])
    for number in claim["shown"]:
        expected |= {f"switch {number} closed": str(number), f"switch {number} open": "0"}
    for label, text in expected.items():
        lines = list(screens.read(label).values())
        shown = lines[lines.index("SWITCH TEST") + 1]
        _require(shown == text, f"{name}: the switch test showed {shown} at {label!r}, not {text}")
    for direction in claim["joystick"]:
        lines = list(screens.read(f"joystick {direction}").values())
        _require(lines[-1] == direction.upper(), f"{name}: the joystick test did not show {direction}")
        _require("JOYSTICK TEST" == list(screens.read(f"joystick {direction} released").values())[-1], f"{name}: {direction} stayed on the screen")


def check_screen(name: str, screens: Screens, claim: dict[str, Any]) -> None:
    label = claim["step"]
    lines = screens.read(label)
    if "score" in claim:
        shown = lines.get(SCORE_LINE, "").split(" ")
        _require(shown[0] == str(claim["score"]), f"{name}: {label!r} shows a score of {shown[0]}, not {claim['score']}")
    for text in claim.get("screen", []):
        _require(any(text in line for line in lines.values()), f"{name}: {label!r} does not show {text!r}: {list(lines.values())}")
    for text in claim.get("not_on_screen", []):
        _require(not any(text in line for line in lines.values()), f"{name}: {label!r} shows {text!r}")


def load_runs(seed: dict[str, Any], runs: Path) -> dict[str, dict[str, Any]]:
    loaded = {}
    for name, entry in seed["runs"].items():
        path = runs / entry["file"]
        _require(path.is_file(), f"run {name} is missing: {path}")
        _require(file_sha256(path) == entry["sha256"], f"run {name} differs from its pinned digest")
        run = load_json(path)
        _require(run["failure"] is None and run["library_sha256"] == seed["library_sha256"] and run["game"] == entry["driver"] and run["handle_mechanics"] == 0,
                 f"run {name} is not a clean run of {entry['driver']} on the pinned library")
        _require(run["scenario"]["sha256"] == file_sha256(ROOT / SCENARIO_DIR / entry["scenario"]), f"run {name} used another scenario than {entry['scenario']}")
        banks = run.get("option_switch_banks", {}).get("set")
        _require(banks == entry.get("option_switch_banks"), f"run {name} had the option switches {banks}")
        loaded[name] = run
    return loaded


def check_claims(seed: dict[str, Any], loaded: dict[str, dict[str, Any]], runs: Path) -> dict[int, int]:
    screens = {name: Screens(name, run, runs / Path(seed["runs"][name]["file"]).stem, seed["glyphs"]) for name, run in loaded.items()}
    pairs = {int(number): public for number, public in seed["solenoid_test"]["pairs"].items()}
    for name in seed["solenoid_test"]["runs"]:
        found = solenoid_numbers(name, loaded[name], screens[name], seed["solenoid_test"]["samples"])
        _require(found == dict(sorted(pairs.items())), f"{name}: the solenoid test pairs {found}")
    for name in seed["switch_test"]["runs"]:
        check_switch_test(name, screens[name], seed["switch_test"])
    for name, run in loaded.items():
        early = sorted(set(coils_on(run, 0.0, seed["power_on"]["until_s"])))
        _require(early == seed["power_on"]["coils"], f"{name}: the power-on pulse drove {early}")
        if name not in seed["solenoid_test"]["runs"] and name not in seed["test_runs"]:
            fired = set(coils_on(run)) & set(seed["idle_in_play"])
            _require(not fired, f"{name}: drove {sorted(fired)}, which the definition calls idle")
    for claim in seed["steps"]:
        for name in claim["runs"]:
            check_step(name, loaded[name], {key: value for key, value in claim.items() if key != "score"})
            check_screen(name, screens[name], claim)
            if "first_coil_within_s" in claim:
                start, end = step_windows(loaded[name])[claim["step"]]
                first = next(e["time_s"] for e in loaded[name]["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["number"] == claim["coils"][0] and start <= e["time_s"] < end)
                _require(first - start <= claim["first_coil_within_s"], f"{name}: {claim['step']!r} fired its first coil after {first - start:.2f} s")
    return pairs


def _raw_run(seed: dict[str, Any], name: str, run: dict[str, Any]) -> dict[str, Any]:
    entry = seed["runs"][name]
    return {
        "name": name,
        "sha256": entry["sha256"],
        "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == SELF_TEST),
        "nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
        "snapshot_count": len(run["snapshots"]),
        "retained_from": f"{seed['retained_root']}/{entry['file']}",
        "scenario_path": f"{SCENARIO_DIR}/{entry['scenario']}",
        "scenario_sha256": run["scenario"]["sha256"],
        "action_count": run["scenario"]["action_count"],
    }


def build(seed_path: Path, runs: Path) -> dict[str, Any]:
    seed = load_json(seed_path)
    loaded = load_runs(seed, runs)
    pairs = check_claims(seed, loaded, runs)
    lamps = sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "lamp"})
    manifest = build_manifest(runs, seed["game"])
    others = ", ".join(f"{driver} {entry['rom_archive_sha256']}" for driver, entry in sorted(seed["drivers"].items()) if driver != seed["game"])
    return {
        "driver_ids": sorted(seed["drivers"]),
        "extractor": {"id": "tools/byvp_runtime_summary.py", "version": 1},
        "format": "pinmame-machine-evidence",
        "machine_ids": [seed["machine_id"]],
        "mechanisms": [],
        "outputs": [],
        "recreation_notes": [],
        "runtime": {
            "command_template": (
                "python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
                f"--scenario {SCENARIO_DIR}/<scenario>.json --dmd-dir <external-run> --output <external-run.json>. ROM archives of the other drivers, SHA-256: {others}. "
                f"Every closure is a host stimulus. A run whose claims name option_switch_banks was started with tools/frontier_dip_harness.py and those banks. The claims each run is checked against are in {seed_path.resolve().relative_to(ROOT).as_posix()} (SHA-256 {file_sha256(seed_path)})."
            ),
            "emulator": {"binary": "pinmame64.dll", "built_from_revision": seed["pinmame_revision"], "sha256": seed["library_sha256"]},
            "game": seed["game"],
            "observations": {
                "display_indices_seen": sorted({e["index"] for run in loaded.values() for e in run["events"] if e["event"] == "display_available"}),
                "lamp_addresses_seen": lamps,
                "lamp_decoder_holes_not_seen": sorted(set(range(1, 65)) - set(lamps)),
                "named_action_observations": [item for name in seed["observed_runs"] for item in _observations(name, loaded[name])],
                "physical_service_solenoid_to_public": {str(number): public for number, public in pairs.items()},
                "runs": {name: {"note": entry["note"]} for name, entry in seed["runs"].items()},
                "solenoid_addresses_seen": sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "solenoid"}),
            },
            "raw_runs": [_raw_run(seed, name, run) for name, run in loaded.items()],
            "rom_archive_sha256": seed["drivers"][seed["game"]]["rom_archive_sha256"],
        },
        "source": {
            "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
            "kind": "runtime_scenario",
            "license": "NOASSERTION",
            "manifest_algorithm": (
                "source.sha256 is the SHA-256 of the directory's manifest.json, built by tools/build_external_evidence_manifest.py over every other file below source.path, the captured screens included. "
                "Individual run hashes are in runtime.raw_runs."
            ),
            "path": seed["retained_root"],
            "quality": "validated",
            "repository": "https://github.com/vpinball/pinmame",
            "revision": seed["pinmame_revision"],
            "sha256": hashlib.sha256(manifest_bytes(manifest) + b"\n").hexdigest(),
        },
        "states": [],
        "switches": [],
        "version": 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", type=Path, help="turn the PPM screens below this directory into PNG files and stop")
    parser.add_argument("--seed", type=Path)
    parser.add_argument("--runs", type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the committed summary and never write")
    args = parser.parse_args()
    if args.pack:
        print(f"packed {pack(args.pack)} screens")
        return 0
    if not args.seed or not args.runs:
        parser.error("--seed and --runs are required")
    output = ROOT / load_json(args.seed)["output"]
    try:
        content = canonical_bytes(build(args.seed, args.runs))
    except ClaimError as error:
        print(str(error), file=sys.stderr)
        return 1
    if args.check:
        if not output.is_file() or output.read_bytes() != content:
            print(f"runtime summary drift: {output.name}", file=sys.stderr)
            return 1
        print(f"{output.name} matches the retained runs")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(content)
    print(f"wrote {output.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
