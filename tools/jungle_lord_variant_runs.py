"""Compact comparison of the retained Jungle Lord L-1 and New Tricks (2013) runs with the L-2 runs.

The same five scenarios were run on each ROM set. This tool reduces them to the coil order and to how
the five lamp addresses of the mini-field row behave, and pins the result in a seed.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
import jungle_lord_runtime_evidence as factory  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path("tools/seeds/williams/jungle-lord-1981-variant-runs.json")
VARIANTS = Path("williams.jungle-lord.1981/harness-variants")
VARIANTS_GAME = "jngld"
VARIANTS_MANIFEST_SHA = "99e0e981f0d9051909431a6c9db9d3772c1c4d5011b8ce97e7235d858fbaee98"
ROW = (24, 32, 38, 47, 48)
SCENARIOS = {"sol": "solenoid-test", "sw": "switch-test", "play": "gameplay", "multi": "multiball", "turn": "turnaround"}
GAMES = ("jngld_l2", "jngld_l1", "jngld_nt")
# Two lamps of one matrix pass are published up to about a tenth of a second apart.
STAGGER = 0.15


def read_run(review_root: Path, game: str, name: str) -> dict[str, Any]:
	path = review_root / factory.HARNESS / f"{name}.json" if game == "jngld_l2" else review_root / VARIANTS / f"{game}-{name}.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	if run["game"] != game or run["failure"] is not None:
		raise RuntimeError(f"unexpected run: {path}")
	return run


def coil_order(run: dict[str, Any]) -> list[int]:
	return [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"]]


def separate_time(run: dict[str, Any]) -> dict[str, Any]:
	"""How long the five addresses stay in different states, and which of them are lit in those stretches."""
	events = [event for event in run["events"] if event["event"] == "lamp" and event["number"] in ROW]
	end = max(event.get("time_s", 0) for event in run["events"])
	state = dict.fromkeys(ROW, False)
	stretches, since, lit_time = [], None, dict.fromkeys(ROW, 0.0)
	times = [event["time_s"] for event in events] + [end]
	for event, following in zip(events, times[1:]):
		state[event["number"]] = bool(event["state"])
		split = len(set(state.values())) > 1
		if split and since is None:
			since = event["time_s"]
			lit_time = dict.fromkeys(ROW, 0.0)
		if since is not None:
			for number in ROW:
				lit_time[number] += (following - event["time_s"]) if split and state[number] else 0.0
			if not split or following == end:
				stop = event["time_s"] if not split else end
				if stop - since > STAGGER:
					stretches.append({"from_s": round(since, 1), "seconds": round(stop - since, 1), "lit": [number for number in ROW if lit_time[number] > STAGGER]})
				since = None
	return {"stretches": stretches, "addresses_lit_while_others_dark": sorted({number for item in stretches for number in item["lit"]})}


def build(review_root: Path) -> dict[str, Any]:
	if check_manifest(review_root / VARIANTS, VARIANTS_GAME) != VARIANTS_MANIFEST_SHA:
		raise RuntimeError("variant run manifest absent or changed")
	comparison = {}
	for name, scenario in SCENARIOS.items():
		runs = {game: read_run(review_root, game, name) for game in GAMES}
		orders = {game: coil_order(run) for game, run in runs.items()}
		comparison[name] = {
			"scenario": f"tools/harness-scenarios/system-7/jungle-lord-{scenario}.json",
			"same_coil_order_as_l2": {game: orders[game] == orders["jngld_l2"] for game in GAMES[1:]},
			"coils": {game: {str(number): order.count(number) for number in sorted(set(order))} for game, order in orders.items()},
			"mini_field_row": {game: separate_time(run) for game, run in runs.items()},
		}
	return {"format": "jungle-lord-variant-runs", "version": 1, "row": list(ROW), "stagger_s": STAGGER, "manifest_sha256": VARIANTS_MANIFEST_SHA, "comparison": comparison}


def check(review_root: Path, root: Path = ROOT) -> None:
	if (root / OUTPUT).read_bytes() != canonical_bytes(build(review_root)):
		raise RuntimeError(f"variant runs drift: {OUTPUT}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--write", action="store_true")
	parser.add_argument("--review-root", type=Path, required=True)
	args = parser.parse_args()
	if args.write:
		(ROOT / OUTPUT).write_bytes(canonical_bytes(build(args.review_root)))
	check(args.review_root)
	print("Jungle Lord variant runs match their seed.")


if __name__ == "__main__":
	main()
