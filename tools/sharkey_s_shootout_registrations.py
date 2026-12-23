#!/usr/bin/env python3
"""Carry parts from Sharkey's Shootout assembly drawings onto the playfield location drawings.

A playfield drawing often covers a small part with its own number box, while the assembly drawing shows the part and
the mounting holes or edges both drawings share. Each registration fits a similarity (scale, turn and shift, with a
mirror where one drawing is seen from above and the other from below) over those shared features and carries the part
across. Pixels are of the retained renders: PDF pages 80, 81, 83, 84 and 90 at 130 dpi, all other pages at 200 dpi.
"""

from __future__ import annotations

from typing import Any

import drawing_callouts

Point = tuple[float, float]

REGISTRATIONS: dict[str, dict[str, Any]] = {
	"mystery-ball-optos": {
		"from": "pdf-93", "to": "pdf-31-coils", "mirrored": False,
		"controls": [
			("stand-up bulb 2A", (1413, 378), (659.5, 277.5)), ("lay-down bulb 2B", (999, 494.5), (684.5, 377.5)), ("magnet core plug 5", (1275, 608), (713, 310)),
			("board corner", (1177, 353), (649, 335)), ("board corner", (1335, 353), (649, 297)), ("board corner", (1333, 723), (739, 295)),
			("board corner", (1175, 723), (739, 335)), ("board corner", (1066, 617), (714, 361)), ("board corner", (1067, 461), (674, 361)),
		],
		"parts": {33: (1255, 421), 34: (1138, 538), 35: (1255, 653), 36: (1371, 537)},
	},
	"left-flipper-below": {
		"from": "pdf-80", "to": "pdf-66", "mirrored": False,
		"controls": [
			("mounting hole", (885, 652), (1046.7, 375.3)), ("mounting hole", (885, 710), (1060.5, 384.7)), ("mounting hole", (479, 657), (981, 467)),
			("mounting hole", (479, 714), (994.5, 475.8)), ("mounting hole", (485, 252), (890, 404)), ("mounting hole", (485, 192), (876, 394)), ("mounting hole", (891, 252), (955, 312)),
		],
		"parts": {83: (797, 520), "shaft": (752, 648)},
	},
	"right-flipper-below": {
		"from": "pdf-81", "to": "pdf-66", "mirrored": False,
		"controls": [
			("mounting hole", (235, 652), (1273.8, 372)), ("mounting hole", (235, 710), (1258.7, 365)), ("mounting hole", (653, 650), (1222, 471)),
			("mounting hole", (653, 708), (1207, 464)), ("mounting hole", (237, 250), (1372.5, 423.3)), ("mounting hole", (237, 188), (1387.2, 431.2)),
		],
		"parts": {81: (326, 518), "shaft": (370, 642)},
	},
	"left-flipper-above": {
		"from": "pdf-80", "to": "pdf-29", "mirrored": True,
		"controls": [
			("mounting tab corner", (457, 163), (242.6, 1318.5)), ("mounting tab corner", (457, 281), (267.5, 1302.3)), ("mounting tab corner", (454, 625), (339.4, 1254.1)),
			("mounting tab corner", (454, 742), (364.5, 1238)), ("mounting tab corner", (921, 166), (307.9, 1412.8)),
		],
		"parts": {83: (797, 520), "shaft": (752, 648)},
	},
	"right-flipper-above": {
		"from": "pdf-81", "to": "pdf-29", "mirrored": True,
		"controls": [
			("mounting tab corner", (668, 742), (543.1, 1256.6)), ("mounting tab corner", (668, 625), (568.2, 1244.4)),
			("mounting tab corner", (207, 742), (595.1, 1357.6)), ("mounting tab corner", (207, 625), (620.2, 1344.2)),
		],
		"parts": {81: (326, 518), "shaft": (370, 642)},
	},
	"trough-below": {
		"from": "pdf-29", "to": "pdf-66", "mirrored": True,
		"controls": [
			("rear corner of the trough's left end", (515, 1447), (1170, 247.5)), ("front corner of the trough's left end", (533, 1480), (1192.5, 210.8)),
			("left end of the exit slot", (717, 1353), (1395.5, 360.8)), ("right end of the exit slot", (746, 1346), (1426, 367.5)),
		],
		"parts": {11: (645, 1402), 12: (675, 1382), 13: (704, 1368)},
	},
}


def _similarity(controls: list[tuple[str, Point, Point]], mirrored: bool) -> tuple[complex, complex]:
	source = [_complex(point, mirrored) for _, point, _ in controls]
	target = [complex(*point) for _, _, point in controls]
	source_mean, target_mean = sum(source) / len(source), sum(target) / len(target)
	factor = sum((t - target_mean) * (s - source_mean).conjugate() for s, t in zip(source, target)) / sum(abs(s - source_mean) ** 2 for s in source)
	return factor, target_mean - factor * source_mean


def _complex(point: Point, mirrored: bool) -> complex:
	return complex(point[0], -point[1] if mirrored else point[1])


def carried(name: str) -> dict[int | str, Point]:
	"""Every part of one registration, at its pixel on the target drawing."""
	registration = REGISTRATIONS[name]
	factor, shift = _similarity(registration["controls"], registration["mirrored"])
	result = {}
	for part, point in registration["parts"].items():
		value = factor * _complex(point, registration["mirrored"]) + shift
		result[part] = (round(value.real, 1), round(value.imag, 1))
	return result


def largest_left_out_residual(name: str) -> float:
	"""The largest distance in target pixels between a control and its place under the fit on the others."""
	registration = REGISTRATIONS[name]
	controls, residuals = registration["controls"], []
	for index, (_, source, target) in enumerate(controls):
		factor, shift = _similarity(controls[:index] + controls[index + 1:], registration["mirrored"])
		residuals.append(abs(factor * _complex(source, registration["mirrored"]) + shift - complex(*target)))
	return max(residuals)


# The slingshot assembly drawing (PDF page 84) is a side view: along its x axis lie the outer wall of the bracket, the
# coil axis, the open edge and the blade switch stack (item 7). Page 66 looks at the same bracket from below, beside
# the number boxes that cover the two switches of each slingshot.
SLINGSHOT_SIDE_VIEW = {"outer wall": 765.0, "coil axis": 827.0, "open edge": 857.0, "blade stack": 672.0}
# On page 66: the coil axis and two corners of the bracket's open edge, front first.
SLINGSHOT_BRACKETS: dict[int, dict[str, Point]] = {
	59: {"coil axis": (1033, 604), "edge front": (1053, 581), "edge rear": (1034, 634), "outer wall front": (1019, 571), "outer wall rear": (1003, 621)},
	62: {"coil axis": (1235.5, 597.5), "edge front": (1219, 574), "edge rear": (1237, 631), "outer wall front": (1250, 564), "outer wall rear": (1267, 617.5)},
}
# IPDB photograph image-13.jpg (480x640) shows both assemblies from below. The controls lie flat on the playfield.
SLINGSHOT_PHOTO_CONTROLS: list[tuple[str, Point, Point]] = [
	("left flipper bracket screw", (133, 281), (981, 467)), ("left flipper bracket screw", (143, 288), (994.5, 475.8)),
	("right flipper bracket screw", (310, 280), (1207, 464)), ("right flipper bracket screw", (321, 287), (1222, 471)),
	("centre lamp plate corner", (228, 261), (1101, 437)), ("right lamp plate corner", (352, 294), (1262, 478)), ("right lamp plate corner", (352, 321), (1262, 516)),
	("right lamp socket screw", (320, 332), (1213, 526)), ("centre lamp socket screw", (256, 294), (1138, 482)), ("arrow plate tip", (254, 457), (1137, 686)),
	("rear left lamp socket screw", (162, 457), (1016, 687)), ("rear right lamp socket screw", (350, 461), (1256, 688)),
]
# The brass-coloured stacks seen in the photograph; wires hide the rear one of the right slingshot.
SLINGSHOT_PHOTO_STACKS: dict[tuple[int, str], Point] = {(59, "front"): (136, 343), (59, "rear"): (116, 397), (62, "front"): (374, 345)}
SLINGSHOT_PHOTO_AXES: dict[int, Point] = {59: (157, 389), 62: (344, 384)}
# Page 84 again: the stack ends about a third of the way from the mounting flange down to the bracket's face.
SLINGSHOT_STACK_DEPTH = (462 - 357) / (673 - 357)


def _foot(point: complex, first: complex, second: complex) -> complex:
	direction = (second - first) / abs(second - first)
	return first + direction * ((point - first) * direction.conjugate()).real


def slingshot_photo_stacks() -> dict[tuple[int, str], Point]:
	"""The stacks seen in the photograph, at their pixels on page 66.

	The bracket hangs well below the playfield, so the camera sees it shifted; the coil axis measures that shift and a
	stack takes the share of it that its own depth calls for.
	"""
	fit = drawing_callouts.fit([(source, target) for _, source, target in SLINGSHOT_PHOTO_CONTROLS])
	result = {}
	for (switch, end), pixel in SLINGSHOT_PHOTO_STACKS.items():
		shift = complex(*SLINGSHOT_BRACKETS[switch]["coil axis"]) - complex(*drawing_callouts.apply(fit, SLINGSHOT_PHOTO_AXES[switch]))
		value = complex(*drawing_callouts.apply(fit, pixel)) + SLINGSHOT_STACK_DEPTH * shift
		result[(switch, end)] = (round(value.real, 1), round(value.imag, 1))
	return result


def slingshot_stacks() -> dict[tuple[int, str], Point]:
	"""The four blade switch stacks on page 66.

	Page 84 gives their distance from the coil axis. Along the bracket both assemblies carry their two stacks on either
	side of that axis, at half the spacing the photograph shows on the left one.
	"""
	seen = slingshot_photo_stacks()
	half = abs(complex(*seen[(59, "rear")]) - complex(*seen[(59, "front")])) / 2
	result = {}
	for switch, bracket in SLINGSHOT_BRACKETS.items():
		axis, front, rear, wall_front, wall_rear = (complex(*bracket[name]) for name in ("coil axis", "edge front", "edge rear", "outer wall front", "outer wall rear"))
		inner, outer = _foot(axis, front, rear), _foot(axis, wall_front, wall_rear)
		view = SLINGSHOT_SIDE_VIEW
		scale = abs(inner - outer) / (view["open edge"] - view["outer wall"])
		centre = axis + (outer - inner) / abs(outer - inner) * scale * (view["coil axis"] - view["blade stack"])
		along = (rear - front) / abs(rear - front)
		for end, sign in (("front", -1), ("rear", 1)):
			value = centre + sign * half * along
			result[(switch, end)] = (round(value.real, 1), round(value.imag, 1))
	return result


# The assembled bumper on PDF page 83 is a side view: along its x axis lie the blade switch stack (item 18), the shaft
# and the two screws that hold the coil bracket to the playfield. Page 66 looks at the three bumpers from below.
BUMPER_SIDE_VIEW = {"blade stack": 739.0, "shaft": 880.0, "left screw": 811.0, "right screw": 950.0}
# On page 66: the shaft, the pair of bracket screws drawn beside it, and the third screw opposite the switch.
BUMPERS: dict[int, dict[str, Point]] = {
	49: {"shaft": (1029.5, 1321), "left screw": (994, 1335), "right screw": (1065, 1335), "third screw": (1029.5, 1359)},
	50: {"shaft": (1174.5, 1324.5), "left screw": (1139, 1339), "right screw": (1209, 1339), "third screw": (1173.5, 1363)},
	51: {"shaft": (1109, 1185), "left screw": (1104, 1223), "right screw": (1140, 1163), "third screw": (1143.5, 1205)},
}
# Page 66 shows the stacks too, partly under the boxes F; these are the middles of the drawn bodies.
BUMPER_DRAWN_STACKS: dict[int, Point] = {49: (1030.5, 1250), 50: (1175, 1253), 51: (1045, 1150.5)}


def bumper_stacks() -> dict[int, Point]:
	"""The blade switch stack of each bumper on page 66, at the distance from the shaft that page 83 shows."""
	view = BUMPER_SIDE_VIEW
	ratio = (view["shaft"] - view["blade stack"]) / (view["right screw"] - view["left screw"])
	result = {}
	for switch, bumper in BUMPERS.items():
		shaft, left, right, third = (complex(*bumper[name]) for name in ("shaft", "left screw", "right screw", "third screw"))
		value = shaft + (shaft - third) / abs(shaft - third) * ratio * abs(right - left)
		result[switch] = (round(value.real, 1), round(value.imag, 1))
	return result


# The Super VUK on PDF page 90 is a side view: along its x axis lie the micro switch (item 3, middle between its two screws),
# the plunger axis and the tips of the two mounting flanges. Page 66 shows the same flanges and the housing from below.
SUPER_VUK_SIDE_VIEW = {"switch": 371.5, "axis": 530.0, "left flange": 383.0, "right flange": 681.0}
SUPER_VUK: dict[str, Point] = {"axis": (1272.5, 1429), "left flange": (1231, 1448), "right flange": (1317, 1432)}
# Middle of the switch and its bracket where they stick out of the housing on page 66; box G covers the rest.
SUPER_VUK_DRAWN_SWITCH: Point = (1232.5, 1425.5)


def super_vuk_switch() -> Point:
	"""The Super VUK's switch on page 66, at the distance from the plunger axis that page 90 shows."""
	view = SUPER_VUK_SIDE_VIEW
	ratio = (view["axis"] - view["switch"]) / (view["right flange"] - view["left flange"])
	axis, left, right = (complex(*SUPER_VUK[name]) for name in ("axis", "left flange", "right flange"))
	value = axis + (left - right) * ratio
	return round(value.real, 1), round(value.imag, 1)
