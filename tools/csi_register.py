"""Places of the devices of Stern CSI: Crime Scene Investigation (2008) for ``sam_placements``.

The register holds the manual's drawings of the playfield from above and from below (PDF pages 6 and 7) and four photographs
of the undersides of two machines. No photograph is solved as a camera, so the camera seed is empty.
"""

from __future__ import annotations

from csi_devices import CAMERAS, INSERTS, MANUAL, PHOTOS, REGISTER, STEM, TABLE
from sam_placements import Layout

UNDERSIDE, TOP = "the manual's drawing of the underside (PDF page 7)", "the manual's drawing of the top (PDF page 6)"
PANEL = "the manual's drawing of the top (PDF page 6) gives its x along the back panel, and nothing else shows it"
LANE, TARGET, BUMPER, INSERT = "The place is the lane's slot that the switch's wire comes up through.", "The place is the target.", "The place is the bumper's centre.", "The place is the insert this lamp lights from below."
SLING_COIL = "The place is where the slingshot's kicker arm strikes."
TROUGH = "The place is that of the ball this switch reports, counted from the left end of the trough."
LOADED = "The place is that of the ball at the up-kicker."
FLIPPER, EOS = "The place is the flipper's shaft.", "The contact sits on the flipper's base below the playfield; the place is a projection onto the flipper's shaft."
SPINNER, EYE = "The place is the middle of the spinner's plate.", "The place is the eye of the skull."
SKULL = "The mechanism sits below the playfield; the place is a projection onto the skull."
BILLBOARD = "The place is the amber light hat over the spinner's billboard."
DOME, SOCKETS = "The place is the lamp's dome.", "The places are the two sockets."
HOLE = "The place is the middle of the opening below which the sockets sit, not the bulb."
TOY = "No source shows its socket; the place is the light that the retained table draws for it."
LENS = "The place is the LED board in the lens of the microscope, which carries all three LEDs."

# The lamps that the register measured, by place; the others have only the retained table's light.
MEASURED = frozenset({3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 19, 22, 23, 24, 25, 26, 27, 28, 29, 36, 37, 38, 40, 42, 44, 45, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 63, 66, 67, 68, 69, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80})
PLAN = {
	**{("switch", n): ("sensor", (f"sw{n}",), TARGET) for n in (1, 41, 44, 45, 49)}, **{("switch", n): ("sensor", (f"HitTarget.sw{n}",), TARGET) for n in (2, 3, 4)},
	("switch", 5): ("sensor", ("lane-sw5",), LANE), ("switch", 6): ("sensor", ("lane-sw6",), LANE), ("switch", 25): ("sensor", ("sw25",), LANE), ("switch", 28): ("sensor", ("sw28",), LANE), ("switch", 51): ("sensor", ("slot-sw51",), LANE),
	**{("switch", n): ("sensor", (f"Trigger.Sw{n}",), LANE) for n in (14, 24, 29, 39)}, ("switch", 23): ("sensor", ("Trigger.swplunger",), "The place is the retained table's trigger for a ball in the shooter lane."),
	("switch", 7): ("sensor", ("Spinner.Sw7",), SPINNER), ("switch", 38): ("sensor", ("Spinner.Sw38",), SPINNER),
	("switch", 8): ("sensor", ("Kicker.Sw8",), EYE), ("switch", 9): ("sensor", ("Kicker.Sw9",), EYE), **{("switch", n): ("sensor", ("Primitive.SkullP",), SKULL) for n in (10, 11, 12)},
	**{("switch", 22 - n): ("sensor", (f"ball-{n}",), TROUGH) for n in (1, 2, 3, 4)}, ("switch", 22): ("sensor", ("ball-1",), LOADED + " The jam beam crosses above it."),
	("switch", 26): ("sensor", ("sling-left-front", "sling-left-rear"), "The first place is the front switch, the second the rear one."), ("switch", 27): ("sensor", ("Wall.RightSlingShot", "Wall.RightSlingShot"), "The slingshot's two switches stand one on each side of this place; nothing shows them one by one, so both have the same place."),
	("switch", 30): ("sensor", ("Bumper.Bumper1",), BUMPER), ("switch", 31): ("sensor", ("bumper-right",), BUMPER), ("switch", 32): ("sensor", ("bumper-left",), BUMPER),
	("switch", 33): ("sensor", ("opto-sw33",), "The beam crosses the centrifuge's entrance here."), ("switch", 34): ("sensor", ("Trigger.Sw34",), "The place is the retained table's trigger in the ring of the centrifuge."),
	("switch", 35): ("sensor", ("scoop",), "The place is the saucer's hole."), ("switch", 36): ("sensor", ("vuk",), "The place is the hole."), ("switch", 37): ("sensor", ("Gate.Sw37",), "The beam crosses the upper end of the ramp."),
	("switch", 40): ("sensor", ("magnet",), "The beam crosses the loop at the magnet; the place is a projection onto the magnet."),
	("switch", 81): ("sensor", ("Flipper.RightFlipper",), EOS), ("switch", 83): ("sensor", ("Flipper.LeftFlipper",), EOS), ("switch", 87): ("sensor", ("flipper-upper",), EOS),
	("solenoid", 1): ("effect", ("ball-1",), LOADED), ("solenoid", 2): ("effect", ("Plunger.Plunger",), "The place is the retained table's plunger, which stands for the launcher."), ("solenoid", 3): ("effect", ("magnet",), "The place is the magnet's core."),
	("solenoid", 4): ("effect", ("scoop",), "The place is the saucer's hole."), ("solenoid", 13): ("effect", ("vuk",), "The place is the hole."),
	("solenoid", 5): ("effect", ("post-left",), "The place is the post."), ("solenoid", 30): ("effect", ("post-right",), "The place is the post."), ("solenoid", 12): ("effect", ("post-centre",), "The place is the post."),
	("solenoid", 6): ("effect", ("motor",), "The place is the motor's shaft, the centre of the disk."),
	("solenoid", 27): ("effect", ("relay-2c",), "The place is the relay lettered 2c; the letters suggest that it is the centrifuge's and 2s the skull's."), ("solenoid", 32): ("effect", ("relay-2s",), "The place is the relay lettered 2s; the letters suggest that it is the skull's and 2c the centrifuge's."),
	("solenoid", 7): ("effect", ("HitTarget.sw3",), "The place is the middle target of the bank."), ("solenoid", 29): ("effect", ("Primitive.SkullP",), SKULL),
	("solenoid", 9): ("effect", ("Bumper.Bumper1",), BUMPER), ("solenoid", 10): ("effect", ("bumper-right",), BUMPER), ("solenoid", 11): ("effect", ("bumper-left",), BUMPER),
	("solenoid", 14): ("effect", ("flipper-upper",), FLIPPER), ("solenoid", 15): ("effect", ("Flipper.LeftFlipper",), FLIPPER), ("solenoid", 16): ("effect", ("Flipper.RightFlipper",), FLIPPER),
	("solenoid", 17): ("effect", ("sling-left",), SLING_COIL), ("solenoid", 18): ("effect", ("Wall.RightSlingShot",), SLING_COIL),
	("solenoid", 19): ("emitter", ("dome-left", "dome-right"), "The places are the two domes."), ("solenoid", 20): ("emitter", ("x20a", "x21a"), HOLE), ("solenoid", 21): ("emitter", ("x21b", "x21c", "dome-skull"), "The first two places are sockets below the playfield, the third is the red dome."),
	("solenoid", 22): ("emitter", ("x22a", "x22b", "Light.f122"), "The first two places are sockets below the playfield, the third stands for the photographer's figure, whose place no source shows: it is the retained table's light for this output."), ("solenoid", 23): ("emitter", ("dome-panel-left", "dome-panel-right"), "The places are the two domes."),
	("solenoid", 25): ("emitter", ("bullet",), "No source shows its socket; the place is the bullet."), ("solenoid", 26): ("emitter", ("hat-left",), BILLBOARD), ("solenoid", 31): ("emitter", ("hat-right",), BILLBOARD), ("solenoid", 28): ("emitter", ("x395",), HOLE),
	**{("lamp", n): ("emitter", (f"l{n}" if n in MEASURED else f"Light.l{n}",), INSERT) for n in INSERTS},
	("lamp", 20): ("emitter", ("Primitive.l20",), "The place is the lamp's cover on the billboard, as the retained table draws it."), ("lamp", 21): ("emitter", ("Primitive.l21",), "The place is the lamp's cover on the billboard, as the retained table draws it."),
	("lamp", 31): ("emitter", ("Light.L31",), TOY), ("lamp", 32): ("emitter", ("Light.L32",), TOY), ("lamp", 33): ("emitter", ("Light.L33",), TOY), ("lamp", 46): ("emitter", ("bullet",), "The place is the bullet."),
	("lamp", 60): ("emitter", ("Bumper.Bumper1",), BUMPER), ("lamp", 61): ("emitter", ("bumper-right",), BUMPER), ("lamp", 62): ("emitter", ("bumper-left",), BUMPER),
	**{("lamp", n): ("emitter", ("scope-board",), LENS) for n in (86, 87, 88)},
}
SOCKETS_BELOW = ("sl1", "sl2", "sr1", "sr2", "gL1", "gL2", "gL3", "gL4", "gR1", "gR2", "gS1", "gS2", "gM1", "gM2", "gUL1", "gUL2", "gC1", "gC2", "gC3", "gC4", "gUR1", "gUR2", "b193")
REFLECTORS = ("reflector-sling-left", "reflector-sling-right", "reflector-scope", "reflector-rear-1", "reflector-rear-2")
GI = dict(enumerate((*SOCKETS_BELOW, *REFLECTORS, *(f"panel-{n}" for n in range(1, 11))), start=1))
LAYOUT = Layout(
	stem=STEM, driver="csi_240", manual=MANUAL, table=TABLE, photos=PHOTOS, register=REGISTER, cameras=CAMERAS,
	pages={"underside": UNDERSIDE, "top": TOP, "front-1": "the front half of machine 1's underside", "rear-1": "the rear half of machine 1's underside", "front-2": "the front half of machine 2's underside", "rear-2": "the rear half of machine 2's underside"},
	plan=PLAN, gi=GI, cabinet_coils=frozenset({8, 24}), numbered=frozenset(),
	gi_text="Placements 1 to 23 are the sockets in the playfield, the first four of them at the slingshots; 24 to 28 the reflector lamps on the plastics, and 29 to 38 the lamps of the back panel from left to right, whose y is the rear edge. That these sockets belong to the general illumination follows from the ROM's tests, which name no other lamp for them, so the number of them is no count from a chart.",
	given={
		**{f"panel-{n}": (x, 0.0, (MANUAL,), PANEL) for n, x in enumerate((0.176, 0.266, 0.359, 0.449, 0.541, 0.631, 0.723, 0.812, 0.901, 0.990), start=1)},
		"dome-panel-left": (0.255, 0.0, (MANUAL,), PANEL), "dome-panel-right": (0.889, 0.0, (MANUAL,), PANEL),
	},
	middles={"sling-left": ("sling-left-front", "sling-left-rear")},
)
