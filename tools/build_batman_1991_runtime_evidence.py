"""Derive the ROM evidence of Batman (Data East 1991) from the retained runs of four ROM sets.

Names come from the held frames of the 128x16 display, read with the fonts of ``data_east_dmd16_1991_harness``, never from
a switch value read back after a host write. Every reading has to be the same in both walks of a ROM set and in all three
English sets; the German set has played games only. Of a step of the game run, the coils are kept that came on in that
step of all eight runs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any
import zipfile

from build_external_evidence_manifest import check_manifest
import data_east_dmd16_1991_harness  # noqa: F401  It adds this game's glyphs to the font.
from data_east_dmd16_harness import HEIGHT, WIDTH, read_rows
from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "data-east.batman.1991"
FOLDER = f"{MACHINE_ID}/runs-20270101"
FOLDER_MANIFEST = "73950a5aba42671a755d2a2d209f726deb66c69023722006cf75f838991b2259"
SCENARIOS = {
	"walk": ("tools/harness-scenarios/data-east/btmn-service-walk.json", "aee8f03da868b497dc6928ef4eaecdbe0fa0cf26bb2dfdc8724619609d187079"),
	"game": ("tools/harness-scenarios/data-east/btmn-game.json", "1c14dc24251d062d1944664006158ece599a1fed285aa43bcb03ded93e4aad5d"),
}
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RUNS = {
	"btmn_103": {
		"103-game-1": "fe4e2002513dac033f92c4971e465081cbdbeb30ffb03427d3687e5938a542dd", "103-game-2": "9be3b6926b2ce3a19dc1359eb52073afd78cfb3f228a566fa53a11df5b8d60ac", "103-walk-1": "3842e9519c3098ca4509de9d43484d763ed80ccfe4bd1bc8c23834dd1cc43720", "103-walk-2": "27ebbcd9dcd17a077956fa796d9da0621ff5b8d6bacfc2ba000f959bcce2bda8",
	},
	"btmn_101": {
		"101-game-1": "7d7f86d0011ed349e415dbf2a44f08ec7f5487cd37cc7ec65be4037c238dedb1", "101-game-2": "45051cb3cae23784ecb3a2f8b34f45d896e2af96d609d36121693b043f91f5b2", "101-walk-1": "09bd274c8955d5469d18a58535fcec629cd836de7ff9e01378e1e24688db4376", "101-walk-2": "89aa4c603803f51a714bb5b758eff7c069b758a57ffdd77c7aec0cfce2b9a5d7",
	},
	"btmn_106": {
		"106-game-1": "e7f82bff8c00ed9db8015cc3deb4ce561a155b1d35f8c1bef2e90bf74df78d8d", "106-game-2": "5b6f75bc3d3ca8a8ec3a32a1f7a3f21abb9c09ddc5c158ff0fecaf35c7465669", "106-walk-1": "a6e45063bbc4e76ecfdabc68cce48f75d7794cc75fbbf3c6541271318398714b", "106-walk-2": "33350fc606e53cde7baa3c8f84c5395e61caf87c8bf30fe1d5933bb177539068",
	},
	"btmn_g13": {
		"g13-game-1": "efed071ffff548ce3ebb0336e293b14afe22321e38279a1f0acfd84ae92b237b", "g13-game-2": "319ec90ce4b64d33c214116b109569bd7fae6a142ed61177c001d4cbd0aacf0b",
	},
}
ROMS = {
	"btmn_103": ("006f85424eab1079a8dfdb729c317909f3c1eb1594bdc18c8587c98bc40d328c", {"batcpub5.103": (16384, "0f2d6c396324fbf116309a872cf95d9a05446cea"), "batcpuc5.103": (32768, "41b159c9e4ca523b37f0b893e57f166c85e812e9"), "batdsp.102": (131072, "ba7d78c933f6709b3db4efcca5e7bb9099074550"), "batman.u17": (262144, "333d88033428705cbd0a40d70d938c0021bb0015"), "batman.u21": (131072, "facf993db2ce240c9e825ca9a21ac65a0fbba188"), "batman.u7": (32768, "28f814ea73f8eefd1bb5499a599e67a6850c92c0")}),
	"btmn_101": ("105153ead1ff127cf80a8214e4349c888ea857a19d0e01a22ae2fa639c55dfed", {"batcpub5.101": (32768, "2c24cab4cc5f1e05539d2843a49b4b1a8d507630"), "batcpuc5.101": (32768, "daf1e1297975b9b577c796d50b973885f925508e"), "batdsp.102": (131072, "ba7d78c933f6709b3db4efcca5e7bb9099074550"), "batman.u17": (262144, "333d88033428705cbd0a40d70d938c0021bb0015"), "batman.u21": (131072, "facf993db2ce240c9e825ca9a21ac65a0fbba188"), "batman.u7": (32768, "28f814ea73f8eefd1bb5499a599e67a6850c92c0")}),
	"btmn_106": ("40f8980abe0c2609d28662a46dd4650e2172e8eea8196c209c6bf1ef29222a19", {"batman.u7": (32768, "28f814ea73f8eefd1bb5499a599e67a6850c92c0"), "batman.u21": (131072, "facf993db2ce240c9e825ca9a21ac65a0fbba188"), "batman.u17": (262144, "333d88033428705cbd0a40d70d938c0021bb0015"), "batdsp.106": (131072, "ba7d78c933f6709b3db4efcca5e7bb9099074550"), "c5_a106.256": (32768, "430ac436bd1c8841950986af80747285a7d25942"), "b5_a106.128": (16384, "587be4fd18ad730e675e720923e00d1775a4560e")}),
	"btmn_g13": ("f3e0383dcc809b349d3388b6f14789b9ae903dfe7eecaafc4560459473b1a2bd", {"bat_dspg.104": (131072, "88facfad2e74dd44b71fd19df685a4c2378d26de"), "batbcpug.103": (16384, "0f2d6c396324fbf116309a872cf95d9a05446cea"), "batccpug.103": (32768, "729dab10fee708a18b7be5a2b9b904aa211b233a"), "batman.u17": (262144, "333d88033428705cbd0a40d70d938c0021bb0015"), "batman.u21": (131072, "facf993db2ce240c9e825ca9a21ac65a0fbba188"), "batman.u7": (32768, "28f814ea73f8eefd1bb5499a599e67a6850c92c0")}),
}
OUTPUTS = {driver: Path(f"evidence/runtime/data-east/batman-1991-{driver.replace('_', '-')}.json") for driver in RUNS}
# The Coil Test's own order; each A drive is followed by the B drive behind the same transistor, and it wraps after the last.
COILS = {**{f"{n}{side}": n + 24 * (side == "B") for n in range(1, 9) for side in "AB"}, **{str(n): n for n in (9, *range(11, 23))}}
# The screens of the Museum Motor Test, read by eye because the upper row is set too high for the font reader. Output 16 is on in each.
MOTOR = {
	"both limit switches open": ("MUSEUM MOTOR UP OFF", "MUSEUM MOTOR DOWN OFF", "9379329a7ebec59d8e7b2d26c66c1dda5af2bc43b2c9f9ea6b5e83cf79846fd8"), "switch 50 closed": ("MUSEUM MOTOR UP ON", "MUSEUM MOTOR DOWN OFF", "98f7ec4a1278d030c922bbfa50c722ad1c4b9bb0f8501dd71aabd2f143787acf"), "switch 51 closed": ("MUSEUM MOTOR UP OFF", "MUSEUM MOTOR DOWN ON", "34576554129dbaac1e5abb3049ebfe0b747545dc2ddfe9eff102eea1d7e0e190"),
}
# The ticket dispenser's step switches nothing on.
SILENT = {15}
# The light shows use the flash drives and both relays all the time, so that only these tell what a step fires.
ACTUATORS = frozenset({*range(1, 9), *range(16, 24), *range(45, 49)})
FLIPPERS = {15: 84, 16: 82}


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def digits(text: str) -> str:
	return text.replace("O", "0")


def frame(run: dict[str, Any], folder: Path, label: str) -> dict[str, Any]:
	"""The two rows of text of a snapshot, whose picture has to be the one that the run recorded."""
	[shot] = [item for item in run["snapshots"] if item["label"] == label]
	[shown] = shot["displays"]
	content = (folder / "dmd" / re.split(r"[\\/]", shown["artifact"])[-1]).read_bytes()
	head = b"P5\n%d %d\n255\n" % (WIDTH, HEIGHT)
	if not content.startswith(head) or len(content) != len(head) + WIDTH * HEIGHT:
		raise ValueError(f"{label}: not a 128x16 picture")
	name, code = read_rows(content[len(head):], 255)
	return {"name": name, "code": code, "pixel_sha256": hashlib.sha256(content[len(head):]).hexdigest(), "active_lamps": shot["active_lamps"], "on": shot["active_solenoids"]}


def motor(run: dict[str, Any], folder: Path) -> list[dict[str, Any]]:
	"""The three screens of the Museum Motor Test, whose pictures have to be the ones that were read."""
	out, steps = [], {step["label"]: step for step in run["steps"]}
	for state, (upper, lower, pixels) in MOTOR.items():
		label = f"hold Start in the Museum Motor Test, {state}"
		[shot] = [item for item in run["snapshots"] if item["label"] == label + " (held)"]
		content = (folder / "dmd" / re.split(r"[\\/]", shot["displays"][0]["artifact"])[-1]).read_bytes()
		on = {entry["number"] for entry in steps[label]["transitions"]["solenoids"] if 1 in entry["states"]}
		if hashlib.sha256(content[-WIDTH * HEIGHT:]).hexdigest() != pixels or on != {16}:
			raise ValueError(f"the Museum Motor Test shows something else with {state}")
		out.append({"label": f"museum motor test, {state}", "display_index": 0, "pixel_sha256": pixels, "interpreted_text": f"{upper} | {lower}", "active_solenoid_addresses": shot["active_solenoids"]})
	return out


def walk(run: dict[str, Any], folder: Path) -> dict[str, dict[int, dict[str, Any]]]:
	"""The names and wire codes of the three tests, by public address."""
	steps = {step["label"]: step for step in run["steps"]}
	out: dict[str, dict[int, dict[str, Any]]] = {"switch_test": {}, "lamp_test": {}, "coil_test": {}}

	def keep(test: str, number: int, item: dict[str, Any], heading: str, kept: bool = False) -> None:
		if not item["name"].startswith(heading):
			raise ValueError(f"{test} {number}: another screen")
		item = {"name": item["name"].removeprefix("COIL:" if kept else heading).strip(), "code": item["code"], "pixel_sha256": item["pixel_sha256"], "on": item["on"]}
		if out[test].setdefault(number, item) != item:
			raise ValueError(f"{test} {number}: two readings differ")

	for number in range(1, 65):
		label = f"hold the {'left' if number == 15 else 'right'} flipper key in Switch Test" if number in FLIPPERS else f"close matrix switch {number} in Switch Test"
		item = frame(run, folder, label + " (held)")
		if steps[label]["switch"] != FLIPPERS.get(number, number):
			raise ValueError(f"another switch was pulsed: {label}")
		if int(digits(item["code"][-2:])) != number:
			raise ValueError(f"switch {number}: the display names another switch")
		keep("switch_test", number, item, "SW:")
	for step in range(1, 65):
		item = frame(run, folder, f"Start step {step} in the Lamp Test")
		number = int(digits(item["code"][-2:]))
		if item["active_lamps"] != [number]:
			raise ValueError(f"lamp {number}: the test does not light it alone")
		keep("lamp_test", number, item, "LAMP:")
	for step in range(1, 31):
		label = f"hold Start on Coil Test step {step}"
		item = frame(run, folder, label + " (held)")
		number = COILS[digits(item["code"].rsplit(" #", 1)[1]).lstrip("0")]
		on = {entry["number"] for entry in steps[label]["transitions"]["solenoids"] if 1 in entry["states"]}
		if on - {10} != (set() if number in SILENT else {number}) or (number > 24 or number in (9, 12, 13, 14)) != (10 in on):
			raise ValueError(f"coil {number}: the test switched {sorted(on)} on")
		# A short pulse may be over when the held frame is taken, so what came on during the step counts.
		item["on"] = sorted(on)
		keep("coil_test", number, item, next((kind for kind in ("COIL:", "FLASH:", "RELAY:", "MOTOR:") if item["name"].startswith(kind)), "COIL:"), kept=True)
	if sorted(out["lamp_test"]) != list(range(1, 65)) or sorted(out["coil_test"]) != sorted(COILS.values()):
		raise ValueError("a test was not stepped through completely")
	return {test: dict(sorted(items.items())) for test, items in out.items()}


def game(run: dict[str, Any]) -> list[tuple[str, int | None, list[int]]]:
	"""Each step of a game run: its label, the switch the host moved, and the coils that came on."""
	return [(step["label"], step.get("switch"), sorted({entry["number"] for entry in (step.get("transitions") or {}).get("solenoids", []) if 1 in entry["states"]} & ACTUATORS)) for step in run["steps"]]


def load(review_root: Path, driver: str, name: str) -> dict[str, Any]:
	path = review_root / FOLDER / name / "run.json"
	scenario = SCENARIOS[name.split("-")[1]]
	if digest(path) != RUNS[driver][name]:
		raise ValueError(f"run changed: {name}")
	run = json.loads(path.read_bytes())
	if (run["failure"], run["game"], run["library_sha256"], run["scenario"]["sha256"], run["handle_mechanics"], run["switch_converter"]) != (None, driver, LIBRARY, scenario[1], 0, "sequential"):
		raise ValueError(f"run of another kind: {name}")
	if run["initial_switches"] or run["pulses"] or any(event["event"] == "key" for event in run["events"]):
		raise ValueError(f"run with other inputs: {name}")
	return run


def check_roms(driver: str, library: Path) -> None:
	archive, members = ROMS[driver]
	path = library / f"{driver}.zip"
	if digest(path) != archive:
		raise ValueError(f"another ROM archive: {path.name}")
	with zipfile.ZipFile(path) as package:
		if {item.filename: (item.file_size, hashlib.sha1(package.read(item)).hexdigest()) for item in package.infolist()} != members:
			raise ValueError(f"other ROM files: {path.name}")


def snapshots(readings: dict[str, dict[int, dict[str, Any]]]) -> list[dict[str, Any]]:
	return [{"label": f"{test.replace('_', ' ')}, address {number}", "display_index": 0, "pixel_sha256": item["pixel_sha256"], "interpreted_text": f"{item['name']} | {item['code']}", "active_solenoid_addresses": item["on"]} for test, items in readings.items() for number, item in items.items()]


def sometimes(games: dict[str, list[tuple[str, int | None, list[int]]]], number: int) -> list[str]:
	"""The runs and steps in which a coil came on that did not come on in every run."""
	return [f"{name} at '{label}'" for name, steps in games.items() for label, _, on in steps if number in on]


def document(driver: str, runs: dict[str, dict[str, Any]], readings: dict[str, dict[int, dict[str, Any]]] | None, motor_test: list[dict[str, Any]], steps: list[tuple[str, int | None, list[int]]], diverter: list[str]) -> dict[str, Any]:
	scenarios = {name: SCENARIOS[name.split("-")[1]] for name in runs}
	walks, (game_name, second_game) = [name for name in runs if "-walk-" in name], [name for name in runs if "-game-" in name]
	tests = [
		("Museum Motor Test: Start turns the bar's motor while the display shows the two limit switches", [3, 50, 51]),
		("Switch Test: every switch held closed once; with none closed the test shows NONE", sorted({*range(1, 15), *range(17, 65), 82, 84})),
		("Lamp Test: every lamp lit alone while the display names it", [3]),
		("Coil Test: every drive fired with the Start button while the display names it", [3, 82]),
	]
	named = [{"label": label, "input_kind": "switch", "input_address": inputs[0], "host_stimulus_switch_addresses": inputs, "observed_switch_addresses": [], "result": "observed"} for label, inputs in tests]
	played = [{"label": label, "input_kind": "switch", "input_address": switch, "host_stimulus_switch_addresses": [switch], "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} if switch is not None else
		{"label": label, "input_kind": "key", "input_name": "none, the run waits", "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} for label, switch, on in steps]
	observed: dict[str, Any] = {}
	if walks:
		observed[walks[0]] = {
			"diagnostic_checkpoints": [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in runs[walks[0]]["steps"] if step["type"] == "pulse_until_display"],
			"named_action_observations": named,
			"limitation": "A switch value that the host writes is stimulus, not an observation. The readings are the diagnostic snapshots, each the retained frame of the held probe, the upper row before the bar and the lower row after it. The ROM's font has one glyph for O and 0, read as O. "
				"The three screens of the Museum Motor Test were read by eye. An output that a test switches is named by the ROM, which says nothing about quantity, place or polarity.",
		}
		observed[walks[1]] = {"note": f"Every name and wire code is the same as in {walks[0]}."}
	observed[game_name] = {"named_action_observations": played, "limitation": "Listed are the coils, the game-on signal 23 and the flipper states 45-48 that came on in this step of all eight game runs, two of each ROM set. The light shows use the flash drives and both relays all the time; the raw runs hold every transition. "
		"The host plays the balls by moving the ball switches, so that the order of the closures is the scenario's, and only the ROM's answers are observed. Output 22, the ramp diverter, is not in the list because it did not come on in every run. It came on in " + "; ".join(diverter) + "."
		+ ("" if walks else " The service texts of this set are German; its tests were not walked through.")}
	observed[second_game] = {"note": f"The same steps as {game_name}, whose list names the coils that came on in both and in the six runs of the other ROM sets."}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_batman_1991_runtime_evidence.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"external:pinmame-review-artifacts/{FOLDER}", "sha256": FOLDER_MANIFEST,
			"manifest_algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Recorded with the pinned PinMAME and the ROM archives of the project's ROM library. ROM bytes are not included."},
		"driver_ids": [driver], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": driver, "rom_archive_sha256": ROMS[driver][0], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY, "built_from_revision": REVISION},
			"raw_runs": [{"name": name, "sha256": RUNS[driver][name], "scenario_path": scenarios[name][0], "scenario_sha256": scenarios[name][1], "action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"],
				"self_test_pulses": sum(step["pulses"] for step in run["steps"] if step["type"] == "pulse_until_display"), "nvram_initialization": "a new, empty state directory", "boot_wait_s": 6.0, "snapshot_count": len(run["snapshots"]),
				"retained_from": f"{FOLDER}/{name}/run.json"} for name, run in runs.items()],
			"command_template": "python -B tools/data_east_dmd16_1991_harness.py --library <pinned pinmame64.dll> --game " + driver + " --rom-path <ROM library> --work-dir <new state directory> --scenario <scenario_path> --boot-wait 6 --output <run.json>",
			"observations": {"service_language": "English" if walks else "German", "diagnostic_snapshots": motor_test + (snapshots(readings) if readings else []), "runs": observed},
		},
	}


def build(review_root: Path, rom_library: Path | None) -> dict[str, dict[str, Any]]:
	if check_manifest(review_root / FOLDER, "btmn_103") != FOLDER_MANIFEST:
		raise ValueError("the folder of the runs changed")
	for path, value in SCENARIOS.values():
		if digest(ROOT / path) != value:
			raise ValueError(f"scenario changed: {path}")
	runs = {driver: {name: load(review_root, driver, name) for name in names} for driver, names in RUNS.items()}
	if rom_library is not None:
		for driver in ROMS:
			check_roms(driver, rom_library)
	walks, motors = {}, {}
	for driver, group in runs.items():
		read = [(walk(run, review_root / FOLDER / name), motor(run, review_root / FOLDER / name)) for name, run in group.items() if "-walk-" in name]
		motors[driver] = read[0][1] if read else []
		walks[driver] = read[0][0] if read else None
		if any(item != {**other[test][number], "pixel_sha256": item["pixel_sha256"], "on": item["on"]} for other, _ in read for test, items in walks["btmn_103"].items() for number, item in items.items()):
			raise ValueError(f"the walks of {driver} name an address in another way")
	games = {name: game(run) for group in runs.values() for name, run in group.items() if "-game-" in name}
	first = next(iter(games.values()))
	if any([step[:2] for step in item] != [step[:2] for step in first] for item in games.values()):
		raise ValueError("the runs disagree")
	played = [(steps[0][0], steps[0][1], sorted(set.intersection(*(set(step[2]) for step in steps)))) for steps in zip(*games.values())]
	diverter = sometimes(games, 22)
	return {driver: document(driver, group, walks[driver], motors[driver], played, diverter) for driver, group in runs.items()}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("review_root", type=Path)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	library = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
	for driver, data in build(args.review_root, Path(library) if library else None).items():
		path, content = ROOT / OUTPUTS[driver], canonical_bytes(data)
		if not args.check:
			path.write_bytes(content)
		elif path.read_bytes() != content:
			raise SystemExit(f"{OUTPUTS[driver]} differs from the retained runs")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
