"""Where Embryon's playfield devices stand: openings of a scanned original playfield, each checked on photographs of real machines.

``tools/seeds/bally/embryon-1981-photo-register.json`` holds every point. Its frame is the scan of an original, bare playfield that both retained
tables use as their playfield picture, so a point on the scan is a table coordinate. A second copy of the same scan keeps the colors of the inserts,
which the tables cut out. Nine photographs of three machines, from above and from below, are fitted to the scan by crisp parts and confirm each
opening. Parts that stand in no opening of their own (the contacts beside the outhole, the two inside targets, three lamp sockets and the panel
tilt) are measured on one photograph and confirmed on another.
"""
from __future__ import annotations

import json
from pathlib import Path

import playfield_register

SEED_PATH = Path("tools/seeds/bally/embryon-1981-photo-register.json")
PINSIDE = "by-machine/bally.embryon.1981/pinside"
PINSIDE_MANIFEST_SHA256 = "30709d1b951270bc2b1c3486d4e6fee7461cd3f0aa0ac17fbe63283e595c7eec"
LIBRARY_SCAN = "by-machine/bally.embryon.1981/library-scan"
LIBRARY_SCAN_MANIFEST_SHA256 = "24b507a320ab7ef530a584836719be5625ddf2aa2a1cd315b7f9d38ad5edd0f2"
TOPIC = "https://pinside.com/pinball/forum/topic/"
RESTORATION = "1981-bally-embryon-restoration-dis-assembly-re-assembly-clearcoating-etc"
BUMPERS = "embryon-tech-pop-bumper-madness"
SHOP = "embryon-a-light-40-hour-shop-job"
# page or picture -> (retained file, SHA-256, topic, post, when it was fetched, what it shows)
PINSIDE_PHOTOS = {
    "top": ("a-top-2013201-2.jpg", "437d0d97", RESTORATION, "2013201", "2026-12-24T23:39:43Z", "the first machine's playfield from above, its plastics off"),
    "top-left": ("a-top-left-2013201-4.jpg", "ed9974f5", RESTORATION, "2013201", "2026-12-24T23:39:47Z", "the same playfield from above, seen from the left"),
    "lit": ("a-lit-2054438-8.jpg", "18b97d1e", RESTORATION, "2054438", "2026-12-24T23:39:50Z", "the front of the same playfield from above with its lamps lit"),
    "underside": ("a-underside-2013201-3.jpg", "9fbe5e82", RESTORATION, "2013201", "2026-12-24T23:39:45Z", "the whole underside of the same playfield, complete with its harness and mechanisms"),
    "underside-front": ("a-underside-front-2022927-94.jpg", "4241636c", BUMPERS, "2022927", "2026-12-24T23:40:05Z", "the front third of the same underside"),
    "underside-middle": ("a-underside-middle-2022927-95.jpg", "7b2f587c", BUMPERS, "2022927", "2026-12-24T23:40:08Z", "the middle third of the same underside"),
    "underside-rear": ("a-underside-rear-2022927-96.jpg", "8cb363f7", BUMPERS, "2022927", "2026-12-24T23:40:11Z", "the rear third of the same underside"),
    "second-underside": ("b-underside-lit-1547979-35.jpg", "c9b8b770", SHOP, "1547979", "2026-12-24T23:40:02Z", "the underside of a second machine with its lamps lit"),
}
SCAN_SOURCE = "vpx.embryon.modern-geometry"
LIBRARY_SOURCE = "scan.embryon.library"
IPDB_SOURCE = "photo.embryon.third-underside"
PAGE_WORDS = {
    "underside-front": "a photograph of the front of the underside", "underside-middle": "a photograph of the middle of the underside",
    "underside-rear": "a photograph of the rear of the underside", "lit": "a photograph of the lit front from above",
}

SWITCH_PLACES: dict[int, tuple[str, ...]] = {
    1: ("rebound-rear", "rebound-right-rear", "rebound-right-middle", "rebound-right-front"), 2: ("button-top", "button-middle", "button-bottom"),
    4: ("saucer",), 5: ("outhole-left", "outhole-right"), 7: ("tilt-blade",), 8: ("outhole-switch",),
    12: ("slot-a",), 13: ("slot-b",), 14: ("slot-right-outlane",), 15: ("slot-left-outlane",), 17: ("single-drop-slot", "back-target-slot"),
    18: ("spinner-hole",), 19: ("slot-centre",), 20: ("target-top-rear",), 21: ("target-top-middle",), 22: ("target-top-front",),
    23: ("slot-1",), 24: ("slot-2",), 25: ("target-left-rear",), 26: ("target-left-middle",), 27: ("target-left-front",), 28: ("left-target-slot",),
    29: ("upper-target-right",), 30: ("lower-target-right",), 31: ("lower-target-left",), 32: ("upper-target-left",),
    33: ("inside-right",), 34: ("inside-left",), 35: ("sling-right-rear", "sling-right-front"), 36: ("sling-left-rear", "sling-left-front"),
    37: ("bumper-right-bottom",), 38: ("bumper-right-top",), 39: ("bumper-left-bottom",), 40: ("bumper-left-top",),
}
COIL_PLACES: dict[int, tuple[str, ...]] = {
    1: ("single-drop-slot",), 2: ("target-left-middle",), 3: ("target-top-middle",), 4: ("saucer",), 5: ("outhole",),
    10: ("bumper-left-top",), 11: ("bumper-left-bottom",), 12: ("bumper-right-top",), 13: ("bumper-right-bottom",),
    14: ("sling-left-kicker",), 15: ("sling-right-kicker",), 20: ("flipsave-shaft",), 46: ("flipper-right", "flipper-upper"), 48: ("flipper-left",),
}
# Lamps that do not stand under an insert of their own number.
LAMP_PLACES: dict[int, tuple[str, ...]] = {
    6: ("button-bottom",), 22: ("button-middle",), 38: ("button-top",), 54: ("saucer-arrow",), 113: ("spinner-arrow",),
    12: ("bumper-right-bottom",), 28: ("bumper-right-top",), 44: ("bumper-left-bottom",), 60: ("bumper-left-top",),
    56: ("flash-left", "flash-right", "flash-rear", "flash-front", "flasher-control"), 59: ("credit-hole",), 70: ("captive-lamp-right",),
    86: ("captive-lamp-left", "captive-lamp-centre"), 87: ("shield-left", "shield-right"), 103: ("release-rear", "release-front"),
    119: ("lamp-119", "lamp-119-flipsave"),
}
GI_PLACES = (*(f"gi-{number}" for number in range(1, 29)), "sling-left-rear", "sling-left-front", "sling-right-rear", "sling-right-front")

WORDS = {
    **{name: "the opening through which its leaf contact works" for name in ("rebound-rear", "rebound-right-rear", "rebound-right-middle", "rebound-right-front")},
    **{name: "the opening of its star button" for name in ("button-top", "button-middle", "button-bottom")},
    **{name: "its slot in the lane" for name in ("slot-a", "slot-b", "slot-1", "slot-2", "slot-centre", "slot-left-outlane", "slot-right-outlane")},
    **{f"target-{bank}-{part}": "its third of the bank's slot" for bank in ("top", "left") for part in ("rear", "middle", "front")},
    **{f"bumper-{name}": "the middle of the bumper's opening" for name in ("left-top", "left-bottom", "right-top", "right-bottom")},
    **{f"sling-{side}-{end}": f"the {end} one of the two slots beside the kicker, which holds a leaf switch and a lighting bulb" for side in ("left", "right") for end in ("rear", "front")},
    **{f"sling-{side}-kicker": "the opening of the kicker's arm" for side in ("left", "right")},
    **{name: "the opening of the flipper's shaft" for name in ("flipper-left", "flipper-right", "flipper-upper", "flipsave-shaft")},
    **{name: "the slot of the target" for name in ("single-drop-slot", "back-target-slot", "left-target-slot", "upper-target-left", "upper-target-right", "lower-target-left", "lower-target-right")},
    **{name: "its round opening" for name in ("flash-left", "flash-right", "flash-rear", "flash-front", "shield-left", "shield-right", *(f"gi-{number}" for number in range(1, 29)))},
    "saucer": "the saucer", "spinner-hole": "the opening through which the spinner's wire works the switch", "outhole": "the opening of the outhole kicker",
    "credit-hole": "the opening it lights in the apron", "release-rear": "the rear one of its two openings under the apron", "release-front": "the front one of its two openings under the apron",
    "lamp-119": "the opening of the insert before the right outlane", "lamp-119-flipsave": "the flipper-shaped insert under the Flipsave flipper",
    "captive-lamp-left": "its socket", "captive-lamp-centre": "its socket", "captive-lamp-right": "its socket", "flasher-control": "its loose socket beside the flasher board",
    "inside-left": "its leaf contact", "inside-right": "its leaf contact", "outhole-left": "the contact on top of the wood, where its wire leaves it", "outhole-right": "the blade over the opening",
    "outhole-switch": "the switch under the left end of the opening", "tilt-blade": "the weight of its blade under the wood",
}


def page_source(page: str) -> str:
    return {"playfield-scan": SCAN_SOURCE, "library-scan": LIBRARY_SOURCE, "third-underside": IPDB_SOURCE}.get(page, f"photo.embryon.{page}")


class Board:
    """The measured openings and the words that say how each was measured."""

    def __init__(self, root: Path) -> None:
        self.seed = json.loads((root / SEED_PATH).read_text(encoding="utf-8"))
        self.register = playfield_register.evaluate(self.seed, {})
        self.positions = self.register["positions"]
        self.used: dict[str, list[str]] = {}
        scans = {"playfield-scan", "library-scan"}
        for name, found in self.positions.items():
            if found["page"] not in scans and not found["enclosed"] and "extrapolation" not in found:
                raise ValueError(f"{name}: measured on a photograph outside its controls")
            if not any(check["page"] not in scans for check in found["checks"]):
                raise ValueError(f"{name}: no photograph confirms it")

    def on_scan_only(self) -> list[str]:
        """Openings read on the scan whose photographs lack controls all around them."""
        return sorted(name for name, found in self.positions.items() if not found["enclosed"] and "extrapolation" not in found)

    def sources(self, name: str) -> list[str]:
        found = self.positions[name]
        return list(dict.fromkeys(page_source(page) for page in (found["page"], *(check["page"] for check in found["checks"]))))

    def sentence(self, name: str) -> str:
        found = self.positions[name]
        scan = found["page"] in ("playfield-scan", "library-scan")
        pages = {check["page"] for check in found["checks"]}
        machines = {self.seed["pages"][page]["board"] for page in pages | ({found["page"]} - {"playfield-scan", "library-scan"})}
        worst = max(check["offset"] for check in found["checks"])
        where = "the scan of an original playfield" if scan else PAGE_WORDS[found["page"]]
        text = (f"{WORDS.get(name, 'the opening of its insert')}, read on {where}; {len(pages)} {'other ' if not scan else ''}photograph{'s' if len(pages) > 1 else ''} "
                f"{'of ' + str(len(machines)) + ' machines ' if len(machines) > 1 else ''}put{'s' if len(pages) == 1 else ''} it within {worst:.3f}")
        if "extrapolation" in found:
            text += f". The controls do not surround it on any photograph, but two of different machines agree within {found['extrapolation']['disagreement']:.3f} there"
        elif not found["enclosed"]:
            text += ". The controls of these photographs do not surround it, so the position rests on the scan"
        return text

    def place(self, device: dict, names: tuple[str, ...], role: str, prov, identifiers: list[str] | None = None, *refs: str) -> None:
        placements = []
        for index, name in enumerate(names):
            found = self.positions[name]
            identifier = identifiers[index] if identifiers else f"placement.{device['id']}-{index + 1}"
            self.used.setdefault(name, []).append(identifier)
            placements.append({"id": identifier, "role": role, "space": "playfield", "x": found["x"], "y": found["y"],
                               "provenance": prov(*dict.fromkeys((*self.sources(name), *refs)), status="validated")})
        device["spatial"] = {"status": "validated", "placements": placements}
        numbered = len(names) > 1
        words = " ".join((f"Placement {index + 1}: " if numbered else "Position: ") + self.sentence(name) + "." for index, name in enumerate(names))
        physical = device.setdefault("physical", {})
        physical["notes"] = f"{physical['notes']} {words}" if "notes" in physical else words


def photo_sources(root: Path) -> list[dict]:
    """The source records of the photographs and of the second copy of the scan."""
    seed = json.loads((root / SEED_PATH).read_text(encoding="utf-8"))
    records = []
    for page, (name, digest, topic, post, fetched, words) in PINSIDE_PHOTOS.items():
        image = seed["pages"][page]["image"]
        if image["path"] != f"{PINSIDE}/{name}" or not image["sha256"].startswith(digest):
            raise ValueError(f"{page}: not the retained photograph")
        records.append({"id": page_source(page), "kind": "human_review", "uri": f"{TOPIC}{topic}#post-{post}", "sha256": image["sha256"], "original_filename": name, "acquired_at": fetched,
                        "attribution": "Pinside contributor", "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed",
                        "locator": f"Photograph in post {post}: {words}. Retained as external:pinmame-manuals/{PINSIDE}/{name}. Its pixel reads and its fit are in {SEED_PATH.as_posix()}."})
    third = seed["pages"]["third-underside"]["image"]
    records.append({"id": IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/images/783/image-13.jpg", "acquired_at": "2026-11-06T18:12:25Z", "source_id": "783", "sha256": third["sha256"], "original_filename": Path(third["path"]).name,
                    "attribution": "Internet Pinball Database contributor", "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed",
                    "locator": f"Photograph on IPDB's page of Embryon: the underside of a third machine. Retained as external:pinmame-manuals/{third['path']}. Its pixel reads and its fit are in {SEED_PATH.as_posix()}."})
    scan = seed["pages"]["library-scan"]["image"]
    records.append({"id": LIBRARY_SOURCE, "kind": "human_review", "uri": f"external:pinmame-manuals/{scan['path']}", "sha256": scan["sha256"], "original_filename": Path(scan["path"]).name,
                    "acquired_at": "2026-12-25T00:22:30Z", "attribution": "Embryon playfield resource collection; the scan's author is not named", "license": "NOASSERTION",
                    "rights": "Rights not asserted; retained locally for curation and not redistributed",
                    "locator": "Flat scan of an original bare playfield at 2006 x 3150 pixels with its inserts in color. The tables' own playfield picture is this scan, enlarged and with some inserts cut out: 23 matched features coincide without an offset."})
    return records


# Objects of the older retained table -> the measured opening, and why a distance above 0.01 is no contradiction.
TABLE_OBJECTS = {
    "Trigger.sw2a": "button-top", "Trigger.sw2b": "button-middle", "Trigger.sw2c": "button-bottom", "Kicker.sw4": "saucer",
    "Trigger.sw12": "slot-a", "Trigger.sw13": "slot-b", "Trigger.sw14": "slot-right-outlane", "Trigger.sw15": "slot-left-outlane",
    "Trigger.sw19": "slot-centre", "Trigger.sw23": "slot-1", "Trigger.sw24": "slot-2", "Spinner.sw18": "spinner-hole",
    "Wall.t17": "single-drop-slot", "Wall.t17x": "back-target-slot", "Wall.t20": "target-top-rear", "Wall.t21": "target-top-middle", "Wall.t22": "target-top-front",
    "Wall.t25": "target-left-rear", "Wall.t26": "target-left-middle", "Wall.t27": "target-left-front", "Wall.t28": "left-target-slot",
    "Wall.t29": "upper-target-right", "Wall.t30": "lower-target-right", "Wall.t31": "lower-target-left", "Wall.t32": "upper-target-left",
    "Wall.t33": "inside-right", "Wall.t34": "inside-left", "Bumper.Bumper1": "bumper-left-top", "Bumper.Bumper2": "bumper-left-bottom",
    "Bumper.Bumper3": "bumper-right-top", "Bumper.Bumper4": "bumper-right-bottom", "Wall.LeftSlingshot": "sling-left-kicker", "Wall.RightSlingshot": "sling-right-kicker",
    "Flipper.LeftFlipper": "flipper-left", "Flipper.RightFlipper": "flipper-right", "Flipper.RightUFlipper": "flipper-upper", "Flipper.RightLFlipper": "flipsave-shaft",
}
TABLE_REASONS = {
    "Spinner.sw18": "the table's point is the middle of the spinner, the measured one the opening of its switch",
    "Wall.t17x": "the table's point is on the face of the target", "Wall.t29": "the table's point is on the face of the target", "Wall.t32": "the table's point is on the face of the target",
    "Wall.LeftSlingshot": "the table's point is the middle of the rubber", "Wall.RightSlingshot": "the table's point is the middle of the rubber",
}


def table_distances(board: Board, geometry: dict, bulbs: dict) -> dict[str, float]:
    """Distance of each table object from the measured opening, in the normalized frame."""
    width, height = geometry["bounds"]["right"], geometry["bounds"]["bottom"]

    def distance(x: float, y: float, name: str) -> float:
        found = board.positions[name]
        return ((x - found["x"]) ** 2 + (y - found["y"]) ** 2) ** .5

    result = {name: distance(x / width, y / height, TABLE_OBJECTS[name]) for name, (x, y) in geometry["objects"].items() if name in TABLE_OBJECTS}
    for row in bulbs["bulbs"]:
        x, y = ((low + high) / 2 for low, high in list(zip(*row["bounds"]))[:2])
        names = LAMP_PLACES.get(row["output"], (f"lamp-{row['output']}",))
        result[row["object"]] = min(distance(x / width, y / height, name) for name in names)
    return result


def report_tables(board: Board, geometry: dict, bulbs: dict) -> dict[str, str]:
    """The tables of the spatial report, computed from the register."""
    pages = ["| Page | Machine | Picture | Controls | Largest residual | Largest error of a left-out control |", "|---|---|---|---:|---:|---:|"]
    machines = {"scan": "scanned board", "a": "first machine", "b": "second machine", "c": "third machine"}
    for name, page in board.register["pages"].items():
        source = board.seed["pages"][name]
        if "residual_max" not in page:
            continue
        pages.append(f"| {name} | {machines[source['board']]} | {Path(source['image']['path']).name} | {page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f} |")
    positions = ["| Position | x | y | Read on | Confirmed on (distance) | Placements |", "|---|---:|---:|---|---|---|"]
    for name, found in board.positions.items():
        checks = ", ".join(f"{check['page']} {check['offset']:.4f}" for check in found["checks"])
        positions.append(f"| {name} | {found['x']:.3f} | {found['y']:.3f} | {found['page']} | {checks} | {', '.join(board.used.get(name, ['-']))} |")
    distances = table_distances(board, geometry, bulbs)
    far = {name: value for name, value in distances.items() if value > .01}
    if set(far) != set(TABLE_REASONS):
        raise ValueError(f"Table objects away from their opening changed: {sorted(set(far) ^ set(TABLE_REASONS))}")
    table = ["| Table object | Position | Distance | Reason |", "|---|---|---:|---|"]
    table += [f"| {name} | {TABLE_OBJECTS[name]} | {value:.4f} | {TABLE_REASONS[name]} |" for name, value in sorted(far.items())]
    near = [value for name, value in distances.items() if name not in far]
    outside = ["| Position | Photograph | Beyond its controls | Controls left out | Distance they prove | Their largest error | The two photographs apart |", "|---|---|---:|---:|---:|---:|---:|"]
    for name, found in board.positions.items():
        for page, value in found.get("extrapolation", {"pages": {}})["pages"].items():
            outside.append(f"| {name} | {page} | {value['beyond_hull']:.4f} | {value['held_out']} | {value['hold_out_distance']:.4f} | {value['worst_held_out_error']:.4f} | {found['extrapolation']['disagreement']:.4f} |")
    return {"PAGES": "\n".join(pages), "POSITIONS": "\n".join(positions), "TABLE": "\n".join(table),
            "NEAR": f"{len(near)} of {len(distances)}", "NEAR_LARGEST": f"{max(near):.4f}", "SCAN_ONLY": ", ".join(board.on_scan_only()), "EXTRAPOLATED": "\n".join(outside)}
