#!/usr/bin/env python3
"""Carry parts from Monopoly assembly drawings onto the bottom view of PDF page 82.

That view draws the assemblies below the playfield as solid shapes. The trough switches and the end-of-stroke contacts
are hidden in them, but the assembly drawings show those parts together with edges the shapes share. Each flipper
registration fits a similarity (scale, turn and shift) over the corners of the mounting tabs. The trough drawing is a side view, so its
switches are carried along the trough's long axis only. Pixels are of the 300 dpi page scans.
"""

from __future__ import annotations

Point = tuple[float, float]

FLIPPERS: dict[str, dict] = {
	"left-flipper": {
		"from": "pdf-85",
		"controls": [
			((2115, 295), (1538.3, 901.7)), ((2115, 560), (1587.7, 915)), ((1050, 295), (1486.7, 1088.3)), ((1050, 560), (1536, 1101)), ((1217, 560), (1543.3, 1073.3)),
			((1050, 1363), (1674, 1140)), ((1050, 1625), (1721.7, 1154.3)), ((1217, 1363), (1680.7, 1112.3)), ((2115, 1363), (1725.7, 955)),
		],
		"parts": {83: (1843, 1115), "shaft": (1742, 1405)},
	},
	"right-flipper": {
		"from": "pdf-86",
		"controls": [
			((1519, 287), (2191.7, 1229.3)), ((1519, 554), (2147.7, 1208.3)), ((1352, 554), (2159.3, 1179)), ((1519, 1618), (1977.7, 1116)), ((1352, 1355), (2040, 1116.7)),
			((454, 554), (2239, 1036.7)),
		],
		"parts": {81: (728, 1110), "shaft": (830, 1398)},
	},
}

# PDF page 84, side view: the trough's left end, the start of the wider up-kicker section and the three switch rollers.
TROUGH_SIDE_VIEW = {"left end": 424.0, "up-kicker section": 1782.0, 11: 1352.0, 12: 1555.0, 13: 1760.0}
# PDF page 82: both corners of the trough's left end and the corner where the wider up-kicker section begins.
TROUGH_LEFT_END: tuple[Point, Point] = ((1953.0, 677.0), (1886.0, 793.3))
TROUGH_KICKER_SECTION: Point = (2257.0, 831.0)


def _similarity(controls: list[tuple[Point, Point]]) -> tuple[complex, complex]:
	source, target = [complex(*point) for point, _ in controls], [complex(*point) for _, point in controls]
	source_mean, target_mean = sum(source) / len(source), sum(target) / len(target)
	factor = sum((t - target_mean) * (s - source_mean).conjugate() for s, t in zip(source, target)) / sum(abs(s - source_mean) ** 2 for s in source)
	return factor, target_mean - factor * source_mean


def carried(name: str) -> dict[int | str, Point]:
	"""Every part of one flipper registration, at its pixel on PDF page 82."""
	factor, shift = _similarity(FLIPPERS[name]["controls"])
	result = {}
	for part, point in FLIPPERS[name]["parts"].items():
		value = factor * complex(*point) + shift
		result[part] = (round(value.real, 1), round(value.imag, 1))
	return result


def largest_left_out_residual(name: str) -> float:
	"""The largest distance in pixels between a tab corner and its place under the fit on the others."""
	controls, residuals = FLIPPERS[name]["controls"], []
	for index, (source, target) in enumerate(controls):
		factor, shift = _similarity(controls[:index] + controls[index + 1:])
		residuals.append(abs(factor * complex(*source) + shift - complex(*target)))
	return max(residuals)


def trough_switches() -> dict[int, Point]:
	"""The three roller switches on the long axis of the trough's shape on PDF page 82."""
	rear, front = (complex(*point) for point in TROUGH_LEFT_END)
	length = complex(*TROUGH_KICKER_SECTION) - rear
	scale = 1 / (TROUGH_SIDE_VIEW["up-kicker section"] - TROUGH_SIDE_VIEW["left end"])
	result = {}
	for switch in (11, 12, 13):
		value = (rear + front) / 2 + length * scale * (TROUGH_SIDE_VIEW[switch] - TROUGH_SIDE_VIEW["left end"])
		result[switch] = (round(value.real, 1), round(value.imag, 1))
	return result
