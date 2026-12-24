"""Name the general-illumination string of each socket from footage of a ROM light show.

Some light shows blink two strings against each other. In a recording of the show every spot on the
playfield follows the string of the bulb that lights it. Two reference areas give the two brightness
series, a least-squares fit gives every pixel's share of each, and a plane homography through printed
inserts tells which socket the pixel is nearest to. `measure` needs numpy and the retained frames;
`decide` works on the committed readings alone.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, Sequence

import photo_fit

CUT_SECONDS = 0.5  # A longer step between two frames joins two moments of a recording.


def onsets(times: Sequence[float], series: Sequence[float]) -> list[tuple[float, int]]:
	"""Half-level crossings of a 0..1 series with their direction: 1 lit, 0 dark."""
	found: list[tuple[float, int]] = []
	for (t0, a), (t1, b) in zip(zip(times, series), list(zip(times, series))[1:]):
		if (a < 0.5) != (b < 0.5) and t1 - t0 < CUT_SECONDS:
			found.append((round(t0 + (t1 - t0) * (0.5 - a) / (b - a), 3), int(b >= 0.5)))
	return found


def level(linear: Any, box: Sequence[int]) -> Any:
	"""Brightness of one area over the frames, scaled so that dark is near 0 and lit near 1."""
	import numpy as np

	x0, y0, x1, y1 = box
	values = linear[:, y0:y1, x0:x1].mean(axis=(1, 2, 3))
	low, high = np.percentile(values, 5), np.percentile(values, 92)
	return (values - low) / (high - low)


def crossings(boxes: dict[str, Sequence[int]], frames_path: Path) -> dict[str, list[list[float]]]:
	"""When each named area of a clip crosses half level."""
	import numpy as np

	with np.load(frames_path) as stored:
		times, linear = stored["times"], (stored["frames"].astype(np.float32) / 255.0) ** 2.2
	return {name: [list(item) for item in onsets(times.tolist(), level(linear, box).tolist())] for name, box in sorted(boxes.items())}


def two_bulbs_on_one_circuit(led: list[list[float]], filament: list[list[float]], within: float) -> bool:
	"""Whether an LED and a filament bulb fire together, from the half-level crossings of the area each one lights.

	They light at the same moments. The filament glows on after every pulse, so its area goes dark later. The light of
	a single bulb would leave both areas at once.
	"""
	def moments(steps: list[list[float]], state: int) -> list[float]:
		return [time for time, lit in steps if lit == state]

	started, ended = moments(filament, 1), moments(filament, 0)
	if len(started) < 2 or len(started) != len(ended) or any(end < start for start, end in zip(started, ended)):
		return False
	pulses = moments(led, 1)
	return (
		all(any(abs(pulse - start) <= within for pulse in pulses) for start in started)
		and all(any(start - within <= pulse <= end for start, end in zip(started, ended)) for pulse in pulses)
		and all(end - max((dark for dark in moments(led, 0) if dark < end), default=end) > within for end in ended)
	)


def measure(seed: dict[str, Any], clip: dict[str, Any], frames_path: Path) -> dict[str, Any]:
	"""One clip's readings: when each reference crosses half level and every socket's string-1 share.

	Flashers that fire during the show get a reference area each under `flashers`. A pixel then counts by what the
	two strings explain beyond those.
	"""
	import numpy as np

	rule = seed["rule"]
	with np.load(frames_path) as stored:
		times, frames = stored["times"], stored["frames"]
	linear = (frames.astype(np.float32) / 255.0) ** 2.2
	flashers = clip.get("flashers", {})
	references = [level(linear, box) for box in (
		clip["references"]["string_2"], clip["references"]["string_1"], *(flashers[name] for name in sorted(flashers))
	)]
	start, end = clip["fit_window"]
	chosen = (times > start) & (times < end)
	design = np.stack([np.ones(int(chosen.sum())), *(series[chosen] for series in references)], axis=1)
	light = linear[chosen].mean(axis=3)
	height, width = light.shape[1:]
	samples = light.reshape(len(light), -1)
	fitted = np.linalg.pinv(design) @ samples
	without = samples.mean(axis=0)
	if flashers:
		others = np.delete(design, (1, 2), axis=1)
		without = others @ (np.linalg.pinv(others) @ samples)
	spread = ((samples - without) ** 2).sum(axis=0).clip(1e-9)
	explained = 1.0 - ((samples - design @ fitted) ** 2).sum(axis=0) / spread
	second, first = np.maximum(fitted[1], 0.0), np.maximum(fitted[2], 0.0)

	# Pixels are counted from the middle of the picture, where the playfield's horizon cannot lie.
	a, b, c, d, e, f, g, h, i = photo_fit.fit([
		((item["pixel"][0] - width / 2, item["pixel"][1] - height / 2), item["xy"]) for item in clip["controls"]
	])
	v, u = np.mgrid[0:height, 0:width]
	u, v = (u.ravel() - width / 2) / photo_fit.PIXEL_SCALE, (v.ravel() - height / 2) / photo_fit.PIXEL_SCALE
	scale = g * u + h * v + i
	board = seed["board_inches"]
	x, y = (a * u + b * v + c) / scale * board[0], (d * u + e * v + f) / scale * board[1]
	names = sorted(seed["sockets"])
	away = np.stack([np.hypot(x - seed["sockets"][name]["xy"][0] * board[0], y - seed["sockets"][name]["xy"][1] * board[1]) for name in names])
	nearest, reach = away.argmin(axis=0), away.min(axis=0)
	lit = (explained > rule["explained"]) & (first + second > rule["amplitude"] * clip["full_scale"])
	readings = {}
	for index, name in enumerate(names):
		own = (nearest == index) & (reach < rule["reach_inches"])
		used = own & lit
		if not own.any() or used.sum() < rule["pixels"]:
			continue
		readings[name] = {
			"string_1_share": round(float(first[used].sum() / (first + second)[used].sum()), 2),
			"coverage": round(float(used.sum() / own.sum()), 2),
		}
	return {
		"crossings": {
			name: [list(item) for item in onsets(times.tolist(), series.tolist())][:12]
			for name, series in zip(("string_2", "string_1"), references)
		},
		"readings": readings,
	}


def string_of(seed: dict[str, Any], reading: dict[str, Any] | None) -> int | None:
	"""The string a reading names, or None where the two strings mix or too little of the area is resolved."""
	rule = seed["rule"]
	if reading is None or reading["coverage"] < rule["coverage"]:
		return None
	if reading["string_1_share"] >= 1 - rule["margin"]:
		return 1
	return 2 if reading["string_1_share"] <= rule["margin"] else None


def reads_traced_sockets(seed: dict[str, Any], clip: dict[str, Any]) -> bool:
	"""Whether a clip gives every traced socket it resolves the string its wires show, and resolves one."""
	found = [
		(string_of(seed, clip["measured"]["readings"].get(name)), socket["traced"])
		for name, socket in seed["sockets"].items() if socket.get("traced")
	]
	resolved = [(string, traced) for string, traced in found if string is not None]
	return bool(resolved) and all(string == traced for string, traced in resolved)


def decide(seed: dict[str, Any], sockets: Iterable[str] | None = None) -> dict[str, dict[str, Any]]:
	"""Per socket: the string, or None unless two machines, or one and a traced wire, agree and none dissents."""
	result: dict[str, dict[str, Any]] = {}
	sound = {clip_id: clip for clip_id, clip in seed["clips"].items() if reads_traced_sockets(seed, clip)}
	for name in sorted(seed["sockets"] if sockets is None else sockets):
		socket = seed["sockets"][name]
		votes = {}
		for clip_id, clip in sound.items():
			if name in clip.get("excluded", {}).get("sockets", []):
				continue
			string = string_of(seed, clip["measured"]["readings"].get(name))
			if string is not None:
				votes[clip_id] = string
		traced = socket.get("traced")
		voices = list(votes.values()) + ([traced] if traced else [])
		settled = len(voices) >= 2 and bool(votes) and len(set(voices)) == 1 and not socket.get("varies")
		result[name] = {"string": voices[0] if settled else None, "clips": votes, "traced": traced}
	return result
