"""Recompute Maverick's observed placements from its exact retained VPX extraction.

Only script-linked physical objects with a stored centre are selected: triggers, gates, hit targets,
kickers, bumpers, plungers, lights, and the drag-point means of the drop target, slingshot and
deflector walls. The only primitives used are the G.I. bulbs that have no bulb mesh on their light, the two
spotlights at the rear left and the six flasher domes, whose stored position is the dome's centre; the light beside each dome is a lighting effect. Flasher sprites, duplicated G.I.
lights and other primitives are excluded.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

from build_external_evidence_manifest import check_manifest

ROOT = Path(__file__).resolve().parents[1]
TABLE_NAME = "Maverick (Data East 1994) VPW v1.3.vpx"
TABLE_SHA = "3f14937ca2f06ea9802e04aa192bb04848e16395b67460b71dbd85e6372ea027"
MANIFEST_SHA = "42e580a57bfeca622ecea65a91c293c1cb7e2b2a4f1c8f9395e407701d4d77a3"
SCRIPT_SHA = "684e97edb6c6e65e4769a38691b4e20808f2180456f2380cdc3d0b17f267eb8e"
WIDTH, HEIGHT = 952, 2162

SWITCH_OBJECTS = {
    15: "BallRelease", 30: "SW30", 31: "TopVUK", 41: "BumperTL", 42: "BumperB", 43: "BumperTR",
    51: "RightSlingShot", 59: "LeftSlingShot",
    **{n: f"sw{n}" for n in (16, *range(17, 30), *range(32, 41), 44, 45, 46, 47, 49, 50, 52, 53, 54, 55, 56, 57, 58, 60, 61, 62)},
}
BANKS = {"lower": range(17, 22), "center": range(22, 25), "upper": range(25, 30), "right": range(33, 37)}
COIL_OBJECTS = {
    2: ["BallRelease"], 3: ["SkillShot"], 9: ["diverterWall"], 12: ["sw45"], 14: ["TopVUK"], 15: ["Deflector_ON"],
    16: ["KickerRWc"], 17: ["BumperTL"], 18: ["BumperB"], 19: ["BumperTR"], 20: ["LeftSlingShot"],
    21: ["RightSlingShot"], 22: ["KickBack"],
}
# The coils act on a whole bank (or, for the autodrop, on its centre three targets); each is placed at the bank's mean.
BANK_COILS = {4: (26, 27, 28), 5: BANKS["upper"], 6: BANKS["center"], 7: BANKS["right"], 13: BANKS["lower"]}
FLASHERS = {
    25: ["Flasherbase1", "Flasherbase2", "L125", "L125a"], 26: ["Flasherbase6"], 27: ["L127a", "L127b"],
    28: ["Flasherbase5", "L128", "L128a"], 29: ["Flasherbase3", "Flasherbase4"], 30: ["L130"],
    32: ["l132", "l132a"],
}
# The two spotlights at the rear left, bulb and reflector: the script's G.I. routine switches their glowing texture.
SPOTLIGHTS = {"Primitive086": "Primitive084", "Primitive085": "Primitive21"}
# Lights with no modelled bulb and no callout arrow on them: they only corroborate the sockets measured on the drawing.
CORROBORATING_LIGHTS = ("L127", "L131")
# Lamp 9 is drawn only by the sprite F9 and 33-35 only by primitives; 13 and 36 are unused.
SINGLE_LAMPS = [n for n in range(1, 63) if n not in (9, 13, 33, 34, 35, 36, 37, 46, 55)]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(vpx_root: Path) -> dict:
    base = vpx_root / "data-east/maverick-1994"
    extraction = base / "extracted-vpxtool"
    if sha(base / TABLE_NAME) != TABLE_SHA:
        raise ValueError("Maverick retained VPX differs from the admitted source")
    if check_manifest(extraction, "mav_402") != MANIFEST_SHA or sha(extraction / "script.vbs") != SCRIPT_SHA:
        raise ValueError("Maverick extraction differs from the admitted source")
    objects = {}
    for path in (extraction / "gameitems").glob("*.json"):
        kind, data = next(iter(json.loads(path.read_text(encoding="utf-8")).items()))
        objects[data["name"].lower()] = (kind, data, path)
    game = json.loads((extraction / "gamedata.json").read_text(encoding="utf-8"))
    if tuple(game[n] for n in ("left", "top", "right", "bottom")) != (0, 0, WIDTH, HEIGHT):
        raise ValueError("Maverick table bounds changed")
    collections = {c["name"]: c["items"] for c in json.loads((extraction / "collections.json").read_text(encoding="utf-8"))}

    def raw(name):
        # VBScript names are case-insensitive, and this table's script and objects differ in case.
        kind, data, path = objects[name.lower()]
        if kind == "Primitive" and name.startswith("Flasherbase"):
            if not data["is_visible"] or not data["image"].startswith("dome"):
                raise ValueError(f"not a visible flasher dome: {name}")
            return kind, data, path, data["position"]["x"], data["position"]["y"], "stored position of the flasher dome"
        if kind in ("Flasher", "Primitive") or data.get("is_backglass"):
            raise ValueError(f"not a physical playfield anchor: {name}")
        if kind in ("Wall", "Ramp"):
            points = data["drag_points"]
            return (kind, data, path, sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points),
                    f"mean of the {kind.lower()}'s drag points")
        centre = data.get("center") or data.get("position")
        if centre is None:
            raise ValueError(f"no exact centre for {name}")
        return kind, data, path, centre["x"], centre["y"], "stored physical object centre/pivot"

    def bounded(name, x, y):
        if not (0 <= x <= WIDTH and 0 <= y <= HEIGHT):
            raise ValueError(f"out-of-bounds anchor: {name} ({x},{y})")
        return {"raw_x": x, "raw_y": y, "x": round(x / WIDTH, 6), "y": round(y / HEIGHT, 6)}

    def point(name):
        kind, data, path, x, y, method = raw(name)
        return {"object": data["name"], "type": kind, "path": path.relative_to(extraction).as_posix(), "sha256": sha(path),
                "method": method, **bounded(name, x, y)}

    def bank(numbers):
        members = [point(f"sw{n}") for n in numbers]
        x, y = (sum(m[k] for m in members) / len(members) for k in ("raw_x", "raw_y"))
        return {"object": "+".join(m["object"] for m in members), "type": "derived", "method": "mean of the bank's target wall centres",
                **bounded("bank", x, y)}

    placements = {f"switch.{n}": [point(name)] for n, name in SWITCH_OBJECTS.items()}
    placements.update({f"solenoid.{n}": [point(name) for name in names] for n, names in (COIL_OBJECTS | FLASHERS).items()})
    placements.update({f"solenoid.{n}": [bank(numbers)] for n, numbers in BANK_COILS.items()})
    placements.update({f"lamp.{n}": [point(f"l{n}")] for n in SINGLE_LAMPS})
    placements.update({f"lamp.{n}": [point(f"l{n}a"), point(f"l{n}b")] for n in (37, 46, 55)})
    # One placement per G.I. bulb. The collection stacks a second light within 6 units on some of them, so each cluster is
    # placed at the member that shows its own bulb mesh, or else at the visible primitive with the Bulb texture its first
    # light sits on. A cluster with neither is a lighting helper and fails the build.
    bulbs = [(data["position"]["x"], data["position"]["y"], data["name"], path) for kind, data, path in objects.values()
             if kind == "Primitive" and data.get("image") == "Bulb" and data.get("is_visible")]
    clusters = []
    for name in sorted(collections["GI"]):
        entry = point(name)
        for cluster in clusters:
            if math.dist((entry["raw_x"], entry["raw_y"]), (cluster[0]["raw_x"], cluster[0]["raw_y"])) <= 6:
                cluster.append(entry)
                break
        else:
            clusters.append([entry])
    sockets = []
    for cluster in clusters:
        shown = [entry for entry in cluster if objects[entry["object"].lower()][1]["show_bulb_mesh"]]
        entry = (shown or cluster)[0]
        if shown:
            entry["bulb"] = "the light's own bulb mesh"
        else:
            x, y, name, path = min(bulbs, key=lambda b: math.dist((entry["raw_x"], entry["raw_y"]), b[:2]))
            if math.dist((entry["raw_x"], entry["raw_y"]), (x, y)) > 6:
                raise ValueError(f"no modelled bulb at G.I. light {entry['object']}")
            entry = {"object": name, "type": "Primitive", "path": path.relative_to(extraction).as_posix(), "sha256": sha(path),
                     "method": "stored position of the bulb primitive", "bulb": "the bulb primitive", "light": entry["object"], **bounded(name, x, y)}
        sockets.append(entry)
    for bulb, reflector in SPOTLIGHTS.items():
        (kind, data, path), (_, holder, _) = objects[bulb.lower()], objects[reflector.lower()]
        if data["position"] != holder["position"] or not data["is_visible"] or data["image"] != "Spot-Glow-Off":
            raise ValueError(f"not a visible spotlight: {bulb}")
        sockets.append({"object": data["name"], "type": kind, "path": path.relative_to(extraction).as_posix(), "sha256": sha(path),
                        "method": "stored position of the spotlight primitive", "bulb": "the spotlight's glowing part",
                        "reflector": reflector, **bounded(bulb, data["position"]["x"], data["position"]["y"])})
    placements["solenoid.11"] = sockets
    return {"table_bounds": {"left": 0, "top": 0, "right": WIDTH, "bottom": HEIGHT},
            "table_sha256": TABLE_SHA, "script_sha256": SCRIPT_SHA, "manifest_sha256": MANIFEST_SHA,
            "placements": dict(sorted(placements.items(), key=lambda kv: (kv[0].split(".")[0], int(kv[0].split(".")[1])))),
            "mechanical_anchors": {name: point(name) for name in ("LeftFlipper", "RightFlipper", "URightFlipper", "Drain", "CapKicker1")},
            "corroborating_lights": {name: point(name) for name in CORROBORATING_LIGHTS},
            "omitted": ("Trough switches 11-14 and the lock-out coil 1 have no table object: a cvpmBallStack "
                        "(InitSw 0,14,13,12,11) stands in for them. Lamp 9 is drawn only by the Flasher sprite F9 and lamps "
                        "33-35 only by the primitives PrimL33-PrimL35. The table lights one of the four 2R sockets "
                        "(dome Flasherbase6) and one of the two 6R sockets (L130), and draws no bulb at the third 3R socket or the 7R socket. The knocker and the paddle wheel's motor and "
                        "relay board have no playfield object."),
            "rejected": ["All VPX Flasher objects (F9, F125-F132 and the Flasherflash, FlasherGI and FlasherSP sprites)",
                         "The other light of each G.I. cluster: one placement per modelled bulb, at the light that shows its bulb mesh or else at the bulb primitive",
                         "L127 and L131, glow lights without a bulb at the third 3R socket and the 7R socket, which the drawing locates",
                         "Flasherlight1-6, the lighting effects of the six flasher domes",
                         "L126, which no script statement drives, beside dome Flasherbase6",
                         "l25a, l26a and l27a, the second glow light of each bumper cap lamp",
                         "Other primitives (lit flasher domes, inserts PrimL12/33-35/52, the paddle wheel, diverter and deflector plates) and their position fields",
                         "The offset copies and primitives of each drop target (sw17offset, primsw17 and so on)"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vpx-root", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = (json.dumps(build(args.vpx_root), indent=2, sort_keys=True) + "\n").encode()
    path = ROOT / "tools/maverick_places.json"
    if args.check:
        if path.read_bytes().replace(b"\r\n", b"\n") != payload:
            raise ValueError("Maverick placements drifted")
    else:
        path.write_bytes(payload)


if __name__ == "__main__":
    main()
