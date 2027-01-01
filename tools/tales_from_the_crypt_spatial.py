"""Tales from the Crypt (Data East 1993): the placements that a photo register measures, laid over those of the retained table."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "data-east.tales-from-the-crypt.1993"
SCAN = "vpx-table.tales-from-the-crypt-bigus-mod-1-3"
PHOTOS = "photos.tales-from-the-crypt-owners"
MANUAL = f"manual.{MACHINE_ID}"
FOLDER = Path(MACHINE_ID) / "photos-20270101"
FOLDER_MANIFEST = "5bb4f27cd44b2a532ab354838d9d8515dd5cd75aa63e02fb5f80f39c7b6734e7"

# The table's emitters 1, 2, 9 and 17 stand where the board has no illumination socket; 25 is a socket that the table lacks.
ILLUMINATION = (3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25)
NOT_A_SOCKET = (1, 2, 9, 17)
PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	("switch", 24): "orbit-slot", ("switch", 33): "tombstone-opening", ("switch", 36): "tombstone-opening", ("switch", 37): "tombstone-opening",
	("solenoid", 5): "scoop", ("solenoid", 11): tuple(f"gi-{n}" for n in ILLUMINATION), ("solenoid", 15): "tombstone-opening",
	("solenoid", 25): ("flash-1r-left", "flash-1r-right"), ("solenoid", 26): "flash-2r-right",
}
IDS: dict[placements.Key, tuple[str, ...]] = {
	("switch", 24): ("switch.left-top-orbit.sensor",), ("switch", 33): ("switch.tombstone-up-limit.sensor",), ("switch", 36): ("switch.tombstone-down-limit.sensor",),
	("switch", 37): ("switch.tombstone-score.sensor",), ("solenoid", 5): ("coil.scoop.effect",), ("solenoid", 11): tuple(f"gi.general-illumination.emitter.{n}" for n in ILLUMINATION),
	("solenoid", 15): ("motor.tombstone-motor.effect",), ("solenoid", 25): ("flasher.1r.effect.1", "flasher.1r.effect.2"), ("solenoid", 26): ("flasher.2r.effect.2",),
}
_TOMB = "the opening in the board through which the tombstone rises"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 24): "the slot in the board in which the rollover's wire stands", ("switch", 37): f"{_TOMB}; the ball strikes the target there",
	("switch", 33): f"{_TOMB}; the limit switch is on the motor's cam below it", ("switch", 36): f"{_TOMB}; the limit switch is on the motor's cam below it",
	("solenoid", 5): "the scoop's opening in the board; the coil hangs below", ("solenoid", 15): f"{_TOMB}; the motor is below it. The part that the drawing numbers 15 is the relay board 520-5010-00 on the right of the underside",
	("solenoid", 11): "the holes of the illumination sockets in the board; the relay is on the power supply board",
	("solenoid", 25): "the upper round lobe of the left target bank's opening and the large hole behind the right target bank, in which the two flash lamps stand",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Tales from the Crypt (Data East 1993)", driver="tftc_400", definition=Path("machines/partial/data-east/tales-from-the-crypt-1993.json"),
	geometry=Path("tools/seeds/data-east/tales-from-the-crypt-1993-geometry.json"), geometry_sha256="d033e8429cc7e07e5babceff8ad486e4d4c7cb0ea93b274388d6b72653240273",
	register=Path("tools/seeds/data-east/tales-from-the-crypt-1993-photo-register.json"), register_sha256="ccdcb94b235eeb944a73c6b59285ebd20f89d50fc2db9b9d8cd3a621f0c89e18",
	table=placements.Table(source=SCAN, folder=Path("data-east/tales-from-the-crypt/bigus-1.3"), filename="Tales from the Crypt (Data East 1993)_Bigus(MOD)1.3.vpx", sha256="8ddfdbd89f5f93872810dd68b2bc9f7372a58b8b3a6da781267a8f15bf3a1d9f",
		size=67989504, manifest_sha256="79676801bfa88d3d985a85c06256592a70b8a856e17667dd468f04ea3184f16f", file_count=544, byte_count=96128596, script_sha256="c2012cf6bc151466ce8e46de52b0212f8f9279f1e7ff436a2085b6b6d98cf456", extracted="extracted"),
	page_sources={"/frame-playfield-picture": SCAN, "/pinside_": PHOTOS}, picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST),), plan=PLAN, projections=PROJECTIONS,
	extra_sources={key: (PHOTOS, MANUAL) for key in PLAN}, roles={("solenoid", 11): "emitter"}, published_ids=IDS,
)


def apply(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""Put the measured placements in the table's stead and return their rows."""
	devices, rows = placements.devices_by_key(definition), placements.rows(GAME, definition, root)
	illumination = devices["solenoid", 11]["spatial"]["placements"]
	dropped = {f"gi.general-illumination.emitter.{n}" for n in NOT_A_SOCKET}
	if {item["id"] for item in illumination} != {f"gi.general-illumination.emitter.{n}" for n in range(1, 25)}:
		raise RuntimeError("the table's illumination emitters changed")
	devices["solenoid", 11]["spatial"]["placements"] = [item for item in illumination if item["id"] not in dropped]
	noted = set()
	for row in rows:
		key = row["group"], row["address"]
		device = devices[key]
		spatial = device.setdefault("spatial", {"status": row["status"], "placements": []})
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		old = next((i for i, item in enumerate(spatial["placements"]) if item["id"] == entry["id"]), None)
		if old is None:
			spatial["placements"].append(entry)
		else:
			spatial["placements"][old] = entry
		# The drawing check said that the table's place stays observed; the measured place stands now.
		for name in ("this placement", f"placement {entry['id']}"):
			device["physical"]["notes"] = device["physical"]["notes"].replace(f", so {name} stays observed.", f"; photographs of the board give {'the place' if name == 'this placement' else entry['id']} instead.")
		if "projection" in row and key not in noted:
			device["physical"]["notes"] += f" Position: {row['projection']}."
			noted.add(key)
		if "extrapolation" in row:
			device["physical"]["notes"] += f" {entry['id']} is {placements.extrapolation_note(row['extrapolation'])}."
		spatial["status"] = "validated" if all(item["provenance"]["status"] == "validated" for item in spatial["placements"]) else "observed"
	return rows


def report(rows: list[dict[str, Any]], root: Path) -> dict[str, Any]:
	geometry, seed = placements.read_seeds(GAME, root)
	known = placements.positions(GAME, root)
	return {
		"seeds": {GAME.geometry.as_posix(): GAME.geometry_sha256, GAME.register.as_posix(): GAME.register_sha256}, "picture_folders": {FOLDER.as_posix(): FOLDER_MANIFEST},
		"frame": {"table": SCAN, "bounds": geometry["bounds"], "transformation": geometry["transformation"]}, "read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"], "limit": seed["limit"],
		"pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], "locator": seed["pages"][key]["locator"], **values} for key, values in known["register"]["pages"].items()},
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())}, "placements": rows,
		"withdrawn_placements": [f"gi.general-illumination.emitter.{n}" for n in NOT_A_SOCKET],
	}


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
