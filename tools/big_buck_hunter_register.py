"""Places of the devices of Stern Big Buck Hunter Pro (2010) for ``sam_placements``.

The register holds the manual's drawings of the playfield from above and from below (PDF pages 31 and 32), the undersides of
three machines and four photographs from above; eight photographs of five machines place the parts that stand above the board.
"""

from __future__ import annotations

from big_buck_hunter_devices import CAMERAS, LAMP_NAMES, MANUAL, PHOTOS, REGISTER, STEM, TABLE
from sam_placements import Layout

UNDERSIDE, TOP = "the manual's drawing of the underside (PDF page 32)", "the manual's drawing of the top (PDF page 31)"
PANEL = "the manual's drawing of the back panel (PDF page 25) alone shows it"
LANE, TARGET, BUMPER, INSERT = "The place is the lane's slot that the switch's wire comes up through.", "The place is the target.", "The place is the bumper's centre.", "The place is the insert this lamp lights from below."
SLING = "The first place is the front switch, the second the rear one."
SLING_COIL = "The place is the middle between the slingshot's two switches, where the kicker arm strikes."
TROUGH = "The place is that of the ball this switch reports, counted from the left end of the trough."
LOADED = "The place is that of the ball at the up-kicker."
MOTOR = "The place is the motor's unit at the right end of the lead screw."
FLIPPER, EOS = "The place is the flipper's shaft.", "The contact sits on the flipper's base below the playfield; the place is a projection onto the flipper's shaft."
ELK = "The place is the shaft that turns the Elk's platform."
RAM = "The place is the front end of the Ram's slot in the playfield, where the Ram meets the ball."
DOME, SOCKET = "The place is the lamp's dome.", "The place is the lamp's socket."

# The lamps whose place carries the name of the insert with another capital in the retained table.
CAPITAL = {16, 17, 18, 19, 20, 45, 46, 47}
PLAN = {
	("switch", 1): ("sensor", ("Primitive.Buck",), "The contact travels with the Buck; the place is the retained table's Buck near the home end of its track."),
	("switch", 5): ("sensor", ("Gate.sw5",), "The gate hangs across the ramp's entrance."), ("switch", 14): ("sensor", ("Gate.sw14",), "The gate hangs at the ramp's exit."),
	("switch", 6): ("sensor", ("Trigger.sw6",), LANE), ("switch", 13): ("sensor", ("Trigger.sw13",), LANE), ("switch", 23): ("sensor", ("Trigger.sw23",), LANE),
	**{("switch", n): ("sensor", (f"sw{n}",), LANE) for n in (7, 8, 9, 24, 25, 28, 29, 33)}, **{("switch", n): ("sensor", (f"sw{n}",), TARGET) for n in (10, 36, 38, 39)},
	("switch", 18): ("sensor", ("ball1",), TROUGH), ("switch", 19): ("sensor", ("ball2",), TROUGH), ("switch", 20): ("sensor", ("ball3",), TROUGH), ("switch", 21): ("sensor", ("ball4",), TROUGH), ("switch", 22): ("sensor", ("ball4",), LOADED + " The jam beam crosses above it."),
	("switch", 26): ("sensor", ("slingLf", "slingLr"), SLING), ("switch", 27): ("sensor", ("slingRf", "slingRr"), SLING),
	**{("switch", n): ("sensor", (f"Bumper{n - 29}",), BUMPER) for n in (30, 31, 32)},
	("switch", 34): ("sensor", ("ramslot",), RAM + " The beam crosses there."), ("switch", 35): ("sensor", ("HitTarget.sw35",), TARGET), ("switch", 43): ("sensor", ("Trigger.sw43",), "The beam crosses the Bird shot here."),
	**{("switch", n): ("sensor", ("motor",), MOTOR) for n in (37, 45)},
	("switch", 40): ("sensor", ("HitTarget.sw40",), TARGET), ("switch", 41): ("sensor", ("jugslot",), TARGET), ("switch", 42): ("sensor", ("HitTarget.sw42",), TARGET),
	("switch", 44): ("sensor", ("spinner",), "The place is the middle of the spinner's plate. The retained table has its spinner .039 away, outside what the photographs allow."),
	("switch", 71): ("sensor", ("sw71",), "The place is the switch."), ("switch", 72): ("sensor", ("sw72",), "The place is the switch."),
	("switch", 81): ("sensor", ("flipper-right",), EOS), ("switch", 83): ("sensor", ("flipper-left",), EOS), ("switch", 85): ("sensor", ("Elk",), "The contact sits on the Elk's mechanism below the playfield. " + ELK),
	("solenoid", 1): ("effect", ("ball4",), LOADED), ("solenoid", 2): ("effect", ("Plunger.Plunger",), "The place is the retained table's plunger, which stands for the launcher."),
	("solenoid", 3): ("effect", ("motor",), MOTOR), ("solenoid", 4): ("effect", ("motor",), MOTOR),
	("solenoid", 5): ("effect", ("relay-1", "relay-2"), "The drawing shows two relay assemblies 190-5007-00 (item 2, quantity 2). Nothing says which of them this output drives, or whether it drives both, so both have a place."),
	("solenoid", 7): ("effect", ("post7",), "The place is the post."), ("solenoid", 23): ("effect", ("post23",), "The place is the post."),
	**{("solenoid", n): ("effect", (f"Bumper{n - 8}",), BUMPER) for n in (9, 10, 11)},
	("solenoid", 12): ("effect", ("ramslot",), RAM), ("solenoid", 14): ("effect", ("Elk",), ELK), ("solenoid", 15): ("effect", ("flipper-left",), FLIPPER), ("solenoid", 16): ("effect", ("flipper-right",), FLIPPER),
	("solenoid", 17): ("effect", ("sling-left",), SLING_COIL), ("solenoid", 18): ("effect", ("sling-right",), SLING_COIL),
	("solenoid", 19): ("emitter", ("x19a", "x19b"), "The places are the two sockets."), ("solenoid", 20): ("emitter", ("dome20",), DOME), ("solenoid", 21): ("emitter", ("x21",), SOCKET), ("solenoid", 22): ("emitter", ("dome-22",), DOME),
	("solenoid", 25): ("emitter", ("x25",), SOCKET), ("solenoid", 26): ("emitter", ("deer-blind",), "The place is the middle of the hut's roof; the lamp inside it was not seen."), ("solenoid", 27): ("emitter", ("x27",), SOCKET),
	("solenoid", 29): ("emitter", ("dome29",), DOME), ("solenoid", 31): ("emitter", ("dome-31",), DOME), ("solenoid", 32): ("emitter", ("dome-32",), DOME),
	**{("lamp", n): ("emitter", (f"{'L' if n in CAPITAL else 'l'}{n}",), INSERT) for n in LAMP_NAMES},
	**{("lamp", n): ("emitter", ("Primitive.Primitive19",), "The four figures stand one above the other, so all four have the place of the retained table's figures.") for n in (27, 28, 29, 30)},
	**{("lamp", n): ("emitter", (f"Bumper{n - 59}",), BUMPER) for n in (60, 61, 62)},
}
GI = {**{n: f"g{n}" for n in range(1, 32)}, 32: "reflL", 33: "reflR", **{33 + n: f"panel-{n}" for n in range(1, 6)}}
LAYOUT = Layout(
	stem=STEM, driver="bbh_160", manual=MANUAL, table=TABLE, photos=PHOTOS, register=REGISTER, cameras=CAMERAS,
	pages={"artwork": "the table's flat picture of the playfield", "underside": UNDERSIDE, "top": TOP, **{f"machine-{n}": f"the underside of machine {n}" for n in (1, 2, 3)}, **{f"above-{n}": f"photograph {n} of a playfield from above" for n in (1, 2, 3, 4)}},
	plan=PLAN, gi=GI, cabinet_coils=frozenset({8, 24}), numbered=frozenset({("solenoid", 25), ("solenoid", 27)}),
	gi_text="Placements 1 to 31 are the sockets in the playfield, 32 and 33 the reflector lamps on the left and right slingshot's plastic, and 34 to 38 the lamps of the back panel from left to right, whose y is the rear edge. That all of them are general illumination follows from the ROM's tests, which name no other lamp for them.",
	given={f"panel-{n}": (x, 0.0, (MANUAL,), PANEL) for n, x in enumerate((0.055, 0.252, 0.499, 0.745, 0.939), start=1)},
	middles={"sling-left": ("slingLf", "slingLr"), "sling-right": ("slingRf", "slingRr"), "deer-blind": ("deer-blind-left", "deer-blind-right")},
)
