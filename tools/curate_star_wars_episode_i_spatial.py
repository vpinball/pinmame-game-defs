from __future__ import annotations

import json
from pathlib import Path

from photo_fit import apply, distance, fit

# Every position is a measured point on one of the manual's location drawings, in pixels of the page's
# embedded 2551x3296 scan, divided by that drawing's own playfield frame.
PAGE_PIXELS = (2551, 3296)
FRAMES = {
	"upper-parts": (700.0, 592.0, 1837.0, 3005.0),
	"lamp-a": (628.5, 550.5, 1726.0, 2887.5),
	"lamp-b": (627.5, 612.5, 1754.0, 3005.0),
	"switches": (682.5, 611.0, 1713.0, 2808.0),
	"solenoids": (597.5, 873.5, 1558.0, 2921.0),
}

LAMP_A_PIXELS = {
	"15": (1247, 1250), "16": (1201, 1261.5), "17": (1142.5, 1260), "18": (1085.5, 1279),
	"25": (1205, 1195), "26": (1159.5, 1190.5), "27": (1109, 1199), "28": (1039.5, 1252.5),
	"35": (1188, 1130), "36": (1141.5, 1127.5), "37": (1054, 1187.5), "38": (1095.5, 1133.5),
	"41": (770.5, 1373.5), "42": (784.5, 1439), "43": (734.5, 1448.5), "44": (721.5, 1375),
	"45": (1127.5, 1495.5), "46": (1127.5, 1390.5), "47": (1127.5, 1706), "48": (1127.5, 1601),
	"51": (726.5, 1206.5), "52": (715, 1149), "53": (704.5, 1082), "54": (730, 1276),
	"55": (1373, 793.5), "56": (1294, 882), "57": (704, 996.5), "58": (829.5, 1281.5),
	"61": (1440, 1681), "62": (1443.5, 1738.5), "63": (1448.5, 1798),
	"64": (802.5, 1790.5), "65": (854.5, 1723), "66": (834, 1640.5),
	"71": (740.5, 2564), "72": (857.5, 2445), "73": (822, 2177.5), "74": (716.5, 1534),
	"75": (801.5, 845.5), "76": (1005.5, 888.5), "77": (1029.5, 765), "78": (1682.5, 897),
	"81": (1599.5, 2485), "82": (1393.5, 2444.5), "83": (1422, 2181), "84": (1637.5, 2104.5),
	"85": (1681, 1853), "86": (1549.5, 1704), "87": (1485, 1251), "88": (1448, 1109),
}
LAMP_B_PIXELS = {
	"11": (1271, 2147.5), "12": (1271, 2229), "13": (1225.5, 2322), "14": (1144, 2404.5),
	"15": (1313, 2077), "16": (1304, 1999), "17": (1573, 881.5), "18": (1361.5, 1298),
	"21": (1201.5, 2164.5), "22": (1143, 2239), "23": (1144, 2314.5), "24": (1089, 2404),
	"25": (1225.5, 2099), "26": (1180, 2093), "27": (1451.5, 1479), "28": (1558, 1650),
	"31": (1015, 2149), "32": (1013.5, 2228), "33": (1055.5, 2285.5), "34": (1072.5, 2344.5),
	"35": (972, 2077.5), "36": (980, 2001.5), "37": (1651.5, 2778), "38": (1610, 2782),
	"41": (1084, 2165), "44": (1554, 1605), "45": (1107.5, 2093), "46": (1060.5, 2100),
	"47": (1143, 2759.5), "48": (938, 2523),
	"51": (930.5, 1297.5), "52": (861.5, 1471), "53": (1423, 1589), "54": (711.5, 1565),
	"55": (852.5, 2065), "56": (1430, 2064), "57": (1342.5, 2522), "58": (1144, 2493),
	"71": (899, 2763.5), "72": (755.5, 2487), "73": (865.5, 2361.5), "74": (708, 2010),
	"75": (679.5, 1786), "76": (681.5, 1447.5), "77": (694, 772.5), "78": (943.5, 829.5),
	"81": (1290, 837.5), "82": (1654, 745), "83": (1652.5, 1106), "84": (1650, 1562.5),
	"85": (1704, 1662), "86": (1555, 2039), "87": (1419, 2359), "88": (1521.5, 2488),
}
# Beam optos are measured at both ends; the placement is the middle of the beam.
OPTO_BEAM_ENDS = {
	46: ((847.5, 1002), (1009, 988)),
	47: ((1312, 994), (1462, 1016)),
	58: ((1032, 1127), (1296, 1127)),
}
SWITCH_PIXELS = {
	15: (946, 1079), 16: (733.5, 2223.5), 17: (1485, 2156), 18: (1654, 2553.5),
	21: (844, 1118), 25: (1380, 1086.5), 26: (808.5, 2153.5), 27: (1560, 2225), 28: (1584, 1759.5),
	31: (1494, 1647), 32: (1493.5, 1703), 33: (1501, 1759.5),
	34: (790, 1619.5), 35: (785, 1674.5), 36: (774, 1729.5), 37: (871, 1298), 38: (1432.5, 1408),
	41: (1547.5, 2527), 42: (1477.5, 2553.5), 43: (1409, 2588.5), 44: (1344, 2621), 45: (1266, 2658.5),
	51: (1167.5, 948.5), 53: (1037.5, 1178), 54: (1288.5, 1179), 55: (1093.5, 914), 56: (1249, 921.5), 57: (1167.5, 1056.5),
	63: (1620.5, 1066.5), 64: (1487.5, 1271), 65: (1618.5, 1485.5),
	66: (1548.5, 860), 67: (755, 882.5), 68: (755.5, 1030),
	**{address: tuple((a + b) / 2 for a, b in zip(*ends)) for address, ends in OPTO_BEAM_ENDS.items()},
}
# The switch drawing's 61 and 62 callouts end on the kicker-arm slots.
SLINGSHOT_ARM_PIXELS = {61: (910, 2172.5), 62: (1389, 2177)}
# The two contacts of each slingshot stand in holes on either side of that slot. The drawing leaves them out, so they
# are measured on photographs 66955 and 28125, each fitted to the drawing frame; the placement is the mean of both.
PHOTOGRAPHS = json.loads((Path(__file__).resolve().parent / "seeds/williams/star-wars-episode-i-1999-photograph-fits.json").read_text(encoding="utf-8"))["photographs"]


def fit_photograph(photograph: dict[str, object]) -> tuple[dict[int, list[tuple[float, float]]], dict[str, float]]:
	"""Slingshot contacts of one picture in drawing coordinates, and how well its controls agree."""
	pairs = [(control["pixel"], control["drawing"]) for control in photograph["controls"]]
	homography = fit(pairs)
	errors = [distance(apply(homography, pixel), known) for pixel, known in pairs]
	contacts = {
		int(address): [tuple(round(value, 4) for value in apply(homography, pixel)) for pixel in pixels]
		for address, pixels in photograph["slingshot_contacts"].items()
	}
	return contacts, {"points": len(errors), "mean_error": round(sum(errors) / len(errors), 4), "max_error": round(max(errors), 4)}


PHOTOGRAPH_FITS = {photograph["picture"]: fit_photograph(photograph) for photograph in PHOTOGRAPHS}
SLINGSHOT_CONTACTS = {address: tuple(zip(*(contacts[address] for contacts, _ in PHOTOGRAPH_FITS.values()))) for address in (61, 62)}
# Placements that a photograph decides, because the drawing is silent or wrong there.
PHOTOGRAPHED = {("switch", 61), ("switch", 62), ("lamp", "37B"), ("lamp", "77A"), ("driver", 39), ("driver", 40)}
# Placements where the mark in the ROM's own lamp test decides between two places on the drawing.
# The opening that lamp 37B lights is known, the seat of its bulb is not.
OBSERVED_ONLY = {("lamp", "37B")}
LAMP_TEST_MARKED = {("lamp", "37B"), ("lamp", "77A")}
SOLENOID_PIXELS = {
	1: [(772.5, 1515)], 2: [(839, 1310)], 3: [(839, 1310)], 4: [(1217, 1923.5)],
	6: [(1246, 1316.5)], 7: [(1246, 1316.5)], 8: [(1040, 1188.5)], 9: [(1432, 2633)],
	10: [(806.5, 2331.5)], 11: [(1256, 2330)], 12: [(1470, 1295.5)], 13: [(1346, 1487.5)], 14: [(1469, 1687.5)],
	15: [(724, 1032.5), (1341, 1005)], 16: [(1294.5, 1616)], 17: [(820.5, 2096)], 18: [(1237, 2088.5)],
	21: [(1509, 1020)], 22: [(694, 2437.5)], 23: [(1367.5, 2437.5)],
	33: [(1197, 2576)], 34: [(1197, 2576)], 35: [(869, 2576)], 36: [(869, 2576)],
	37: [(1040.5, 1288.5)], 38: [(1040.5, 1288.5)], 39: [(873, 1541)], 40: [(1200, 1541)],
}
# The back panel is drawn turned flat above the playfield at the same scale. Across comes from that inset;
# the depth of the six domes is the middle of their fronts in the plan view. Flasher 24 has its socket behind the panel
# and its bulb in a slot of it, so its depth is the middle of the panel's thickness.
BACK_PANEL_DEPTH = 960.0
BACK_PANEL_SLOT_DEPTH = 933.5
BACK_PANEL_X = {19: 1361, 20: 1452, 24: 1048, 25: 1362, 26: 736, 27: 647, 28: 734}
SOLENOID_PIXELS |= {driver: [(x, BACK_PANEL_SLOT_DEPTH if driver == 24 else BACK_PANEL_DEPTH)] for driver, x in BACK_PANEL_X.items()}
# Lit tube of the neon saber on the upper-playfield parts drawing: end cap to hilt.
NEON_TUBE_ENDS = ((1712.5, 726), (1706.5, 2177))
NEON_PIXELS = tuple((a + b) / 2 for a, b in zip(*NEON_TUBE_ENDS))
AFTERMARKET_TROUGH_STEPS = {48: 1, 52: 2}


def normalize(frame: str, point: tuple[float, float]) -> tuple[float, float]:
	left, top, right, bottom = FRAMES[frame]
	x, y = (point[0] - left) / (right - left), (point[1] - top) / (bottom - top)
	if not (0 <= x <= 1 and 0 <= y <= 1):
		raise ValueError(f"{frame} point {point} lies outside its playfield frame")
	return round(x, 3), round(y, 3)


def aftermarket_trough_pixels(steps: int) -> tuple[float, float]:
	"""Continue the four factory ball positions at their mean spacing."""
	first, last = SWITCH_PIXELS[42], SWITCH_PIXELS[45]
	return tuple(end + (end - start) / 3 * steps for start, end in zip(first, last))


SWITCH_POSITIONS = {address: [normalize("switches", point)] for address, point in SWITCH_PIXELS.items()}
SWITCH_POSITIONS |= {
	address: [tuple(round(sum(axis) / len(axis), 3) for axis in zip(*readings)) for readings in contacts]
	for address, contacts in SLINGSHOT_CONTACTS.items()
}
AFTERMARKET_SWITCH_POSITIONS = {address: normalize("switches", aftermarket_trough_pixels(steps)) for address, steps in AFTERMARKET_TROUGH_STEPS.items()}
SOLENOID_POSITIONS = {driver: [normalize("solenoids", point) for point in points] for driver, points in SOLENOID_PIXELS.items()}
SOLENOID_POSITIONS[41] = [normalize("upper-parts", NEON_PIXELS)]
LAMP_POSITIONS = {
	**{f"{cell}A": normalize("lamp-a", point) for cell, point in LAMP_A_PIXELS.items()},
	**{f"{cell}B": normalize("lamp-b", point) for cell, point in LAMP_B_PIXELS.items()},
}


def locate(device: dict[str, object], role: str, positions: list[tuple[float, float]], source_refs: list[str], status: str = "validated") -> None:
	device["spatial"] = {
		"status": status,
		"placements": [
			{
				"id": f"{device['id']}.{role}" + (f"-{index}" if len(positions) > 1 else ""),
				"role": role,
				"space": "playfield",
				"x": x,
				"y": y,
				"provenance": {"status": status, "source_refs": source_refs},
			}
			for index, (x, y) in enumerate(positions, 1)
		],
	}


def manual_address(device: dict[str, object]) -> str:
	return next(alias["value"] for alias in device["aliases"] if alias["namespace"] == "manual.address")


def apply_spatial(inputs: list[dict[str, object]], outputs: list[dict[str, object]], drawing_refs: list[str], photo_source: str, service_source: str, aftermarket_source: str) -> None:
	"""Give every device either its measured placement or keep the disposition the curator already set."""
	pending = {"switch": set(SWITCH_POSITIONS) | set(AFTERMARKET_SWITCH_POSITIONS), "driver": set(SOLENOID_POSITIONS), "lamp": set(LAMP_POSITIONS)}
	for device in inputs + outputs:
		group = str(device["binding"]["group"])
		if group == "pinmame.input.switch":
			key: object = int(device["binding"]["device"])
			kind, positions = "switch", None
			if key in SWITCH_POSITIONS:
				positions, refs = SWITCH_POSITIONS[key], drawing_refs
			elif key in AFTERMARKET_SWITCH_POSITIONS:
				positions, refs = [AFTERMARKET_SWITCH_POSITIONS[key]], [*drawing_refs, aftermarket_source]
			role = "sensor"
		elif group == "pinmame.output.solenoid":
			key = int(manual_address(device))
			kind = "driver"
			positions, refs = SOLENOID_POSITIONS.get(key), drawing_refs
			role = "emitter" if device["kind"] in {"flasher", "lamp"} else "effect"
		else:
			key = manual_address(device)
			kind = "lamp"
			positions, refs = [LAMP_POSITIONS[key]] if key in LAMP_POSITIONS else None, drawing_refs
			role = "emitter"
		if positions is None:
			if "spatial" not in device:
				raise ValueError(f"{device['id']} has no spatial disposition")
			continue
		if "spatial" in device:
			raise ValueError(f"{device['id']} has both a placement and a not-applicable disposition")
		pending[kind].remove(key)
		if (kind, key) in PHOTOGRAPHED:
			refs = [*refs, photo_source]
		if (kind, key) in LAMP_TEST_MARKED:
			refs = [*refs, service_source]
		locate(device, role, positions, list(refs), "observed" if (kind, key) in OBSERVED_ONLY else "validated")
	if any(pending.values()):
		raise ValueError(f"placements without a device: {pending}")
