"""Name the general-illumination strings of NBA Fastbreak's sockets from two filmed machines and traced wires.

The ROM dims strings 1 and 2 together after some shots while string 3 stays lit, dims strings 1 to 3 together at the
start of a game, and never dims strings 4 and 5. Two moments of one machine's video show the first two states, and a
blackout on a second machine shows which sockets hang on strings 1 to 3 at all. Strings 1 and 2 always move together,
so only the feed wires at the sockets tell them apart.

``measure`` needs numpy and the retained frames; ``decide`` works on the committed figures alone.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import photo_fit

FORMAT = "pinmame-nba-fastbreak-gi"
Point = tuple[float, float]
# A place this bright when lit is saturated, so the light around it is compared instead.
SATURATED = 0.9
# Light left when the string of a place is dim, and light left when another string is.
DIM, STEADY = 0.93, 0.96


def _placed(seed: dict[str, Any], clip: str, lamps: dict[str, Point]) -> list[tuple[Point, Point]]:
	return [(lamps[name], (pixel[0], pixel[1])) for name, pixel in seed["clips"][clip]["controls"].items()]


def largest_miss(seed: dict[str, Any], clip: str, lamps: dict[str, Point]) -> float:
	"""The largest leave-one-out miss of a clip's insert controls, in its pixels."""
	return max(photo_fit.leave_one_out(_placed(seed, clip, lamps)))


def measure(seed: dict[str, Any], clip: str, frames: Path, lamps: dict[str, Point], sockets: dict[str, Point]) -> dict[str, list[float]]:
	"""Per socket: the light on it when lit, and the share left when dim on the socket and in a ring around it."""
	import numpy as np

	radius = seed["clips"][clip]["radius"]
	with np.load(frames) as stored:
		lit, dim = (np.median(((stored[name].astype(np.float32) / 255.0) ** 2.2).mean(3), axis=0) for name in ("lit", "dim"))
	fitted = photo_fit.fit(_placed(seed, clip, lamps))
	rows, columns = np.ogrid[: lit.shape[0], : lit.shape[1]]
	result = {}
	for name, point in sockets.items():
		x, y = photo_fit.apply(fitted, point)
		away = np.hypot(columns - x, rows - y)
		spot, ring = away <= radius, (away > 1.6 * radius) & (away < 2.6 * radius)
		result[name] = [round(float(value), 2) for value in (lit[spot].mean(), dim[spot].mean() / lit[spot].mean(), dim[ring].mean() / lit[ring].mean())]
	return result


def share(figures: list[float]) -> float:
	"""The share of a socket's light that is left, read around it where the socket itself is saturated."""
	lit, spot, ring = figures
	return ring if lit >= SATURATED else spot


def light(seed: dict[str, Any], name: str) -> str:
	"""What the light shows: ``1 or 2``, ``3``, ``4 or 5`` or ``open``."""
	figures = seed["sockets"][name]["light"]
	first, all_three, blackout = (share(figures[clip]) for clip in ("strings-1-2", "strings-1-3", "blackout"))
	if blackout > DIM and first >= STEADY and all_three >= STEADY:
		return "4 or 5"
	if blackout > DIM:
		return "open"
	if first <= DIM:
		return "1 or 2"
	return "3" if all_three <= DIM and first >= STEADY else "open"


def feed(seed: dict[str, Any], name: str, seen: frozenset[str] = frozenset()) -> int | None:
	"""The string whose feed both readings found at the socket, or at the socket both readings follow its jumpers to."""
	wire = seed["sockets"][name].get("wire")
	if wire is None or name in seen:
		return None
	if "jumper_to" in wire:
		return feed(seed, wire["jumper_to"], seen | {name}) if wire["agreed"] else None
	return wire["string"] if wire["agreed"] else None


def decide(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Per socket: what light and wire show, and whether they settle its string.

	The wires were photographed on one machine, whose original harness moved to a new playfield. They settle a string only
	where the light of another machine agrees. Light alone settles none.
	"""
	if seed.get("format") != FORMAT:
		raise ValueError("not an NBA Fastbreak general-illumination seed")
	result = {}
	for name, socket in seed["sockets"].items():
		shown, wired = light(seed, name), feed(seed, name)
		if wired is not None and shown not in {"1 or 2" if wired in (1, 2) else str(wired), "open"}:
			raise ValueError(f"{name}: its wire is string {wired}, but its light follows {shown}")
		if wired is not None and socket["string"] != wired:
			raise ValueError(f"{name}: it is listed on string {socket['string']}, but its wire is string {wired}")
		if shown != "open" and str(socket["string"]) not in shown:
			raise ValueError(f"{name}: it is listed on string {socket['string']}, but its light follows {shown}")
		result[name] = {"string": socket["string"], "emitter": socket["emitter"], "light": shown, "wire": wired, "settled": wired is not None and shown != "open"}
	used = [(item["string"], item["emitter"]) for item in result.values()]
	if len(used) != len(set(used)):
		raise ValueError("two sockets share a placement number")
	return result
