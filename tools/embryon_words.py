"""What each Embryon device is and does: notes for the definition, from the manual, the wiring sheets, photographs and the retained runs."""
from __future__ import annotations

SWITCH_NOTES = {
    1: "Four leaf contacts in parallel behind rebound rubbers: one near the rear, right of the top drop targets, and three along the right side. They score 10 points and drive no coil.",
    2: "Three star rollover buttons in the right lane that leads to the saucer, in parallel. Lamps 38, 22 and 6 light them from the rear to the front.",
    3: "A second contact on the right flipper button, wired to the playfield switch matrix. It does not drive a flipper: that is the button's own contact, public 82, and PinMAME does not copy 82 to 3, so a recreation has to close both. In the runs its closure fired the Flipsave flipper (20) while the feature ran, and nothing otherwise. The manual also lets the next player release a locked ball with this button; the runs, which are of one player, do not show that.",
    4: "The saucer at the end of the right lane. A ball that enters it while the lock is lit stays there and the ROM serves the second ball.",
    5: "Two contacts in parallel, one on each side of the outhole: a leaf on top of the wood at its left end and a blade over the opening at its right end. The second ball works one of them while the first ball lies on the outhole contact (8). A game starts with 5 and 8 closed, and the ROM serves the next ball when both balls are home.",
    6: "The cabinet sheet calls it CREDIT RESET. With a credit and both balls home it starts a game.",
    7: "Three tilt contacts: the plumb bob and the ball roll tilt in the cabinet, which the cabinet sheet draws side by side on its own two wires (13 at A4J3-2 and 27 at A4J3-15), and the panel tilt under the playfield, which has the wiring given here. The placement is that of the panel tilt, at the weight of its blade near the front right corner. It is measured on one machine; two others carry the switch at the same place.",
    8: "The switch below the left end of the outhole opening, which the ball on the outhole kicker works.",
    9: "On the coin door.", 10: "On the coin door.", 11: "On the coin door.",
    12: "The return lane at the left edge. A and B together light the Flipsave feature.", 13: "The return lane at the right. A and B together light the Flipsave feature.",
    14: "The right outlane. With Flipsave lit it starts the feature; otherwise the ball is lost. It always scores two bonus advances.", 15: "The left outlane. It always scores two bonus advances.",
    16: "Two contacts, one on the coin door and one in the cabinet, each with its own diode. A slam ends the game.",
    17: "Two contacts in series (wire 50 joins them): the normally open contact of the single drop target and the normally closed contact of the back target behind it. The circuit rests open. It closes when the drop target falls. A hit on the back target then opens it for a moment, and when it closes again the ROM fires the reset coil (1); the raised target opens it. Placement 1 is the drop target, placement 2 the back target.",
    18: "The spinner across the left lane. The opening of its switch stands to the right of the spinner's own middle, which the tables put at x 0.099, y 0.231.",
    19: "The middle one of the three lanes at the rear.",
    20: "The rear one of the top three drop targets.", 21: "The middle one of the top three drop targets.", 22: "The front one of the top three drop targets.",
    23: "The left one of the three lanes at the rear.", 24: "The right one of the three lanes at the rear.",
    25: "The rear one of the left three drop targets.", 26: "The middle one of the left three drop targets.", 27: "The front one of the left three drop targets.",
    28: "The target behind the captive ball at the left edge. The ball in play reaches that captive ball only while the left drop targets are down. A hit with all three down makes the ROM raise them (2).",
    29: "The rear right one of the four fixed targets in front of the center captive balls, two on each side of the point of the group.", 30: "The front right one of the four fixed targets in front of the center captive balls, two on each side of the point of the group.",
    31: "The front left one of the four fixed targets in front of the center captive balls, two on each side of the point of the group.", 32: "The rear left one of the four fixed targets in front of the center captive balls, two on each side of the point of the group.",
    33: "A leaf contact behind the right one of the two inside captive balls of the center group.", 34: "A leaf contact behind the left one of the two inside captive balls of the center group.",
    35: "Two leaf contacts in parallel behind the rubber, one on each side of the kicker.", 36: "Two leaf contacts in parallel behind the rubber, one on each side of the kicker.",
    37: "The ring switch of the bumper. The ROM fires coil 13.", 38: "The ring switch of the bumper. The ROM fires coil 12.",
    39: "The ring switch of the bumper. The ROM fires coil 11.", 40: "The ring switch of the bumper. The ROM fires coil 10.",
}
SWITCH_TYPES = {**{n: "leaf" for n in (1, 5, 33, 34, 35, 36)}, 3: "button", 6: "button", 7: "tilt", 16: "tilt"}
SWITCH_ROLES = {6: "cabinet.start", 3: "cabinet.right-flipper-button-contact", 9: "cabinet.coin.3", 10: "cabinet.coin.1", 11: "cabinet.coin.2", 16: "cabinet.slam-tilt", 7: "cabinet.tilt",
                82: "flipper.lower.right.button", 84: "flipper.lower.left.button", -7: "service.self-test", -6: "service.diagnostic", -5: "service.diagnostic"}
COIL_NOTES = {
    1: "Raises the single drop target at the right. The ROM fires it when a hit on the back target is over. The placement is the slot of the target, not the coil, which hangs under the playfield beside it.",
    2: "Raises the left three drop targets. The bank stays down when its last target falls; the ROM raises it when the captive target behind it (28) is hit. The placement is the middle target's part of the slot, not the coil.",
    3: "Raises the top three drop targets as soon as the last one has fallen. The placement is the middle target's part of the slot, not the coil.",
    4: "Kicks a locked ball out of the saucer. With a ball in it the back target of the single drop target fires this coil.",
    5: "Kicks the ball on the outhole contact into the shooter lane.",
    6: "Screwed to the cabinet, not to the playfield.",
    10: "Fired by its own ring switch (40). Dead after a tilt.", 11: "Fired by its own ring switch (39). Dead after a tilt.",
    12: "Fired by its own ring switch (38). Dead after a tilt.", 13: "Fired by its own ring switch (37). Dead after a tilt.",
    14: "Fired by its own two leaf contacts (36). The placement is the opening of the kicker's arm.", 15: "Fired by its own two leaf contacts (35). The placement is the opening of the kicker's arm.",
    18: "On the coin door. The ROM holds it energized during play and drops it for a moment at a serve. The newer retained table uses this address for its lighting; the machine's lighting has no driver.",
    19: "The relay on the solenoid driver board in the back box. Its contacts pass the two flipper buttons to the flipper coils. It is up during play and drops with a tilt. The newer retained table uses this address for its lighting; the machine's lighting has no driver.",
    20: "The Flipsave flipper below the right outlane, a small bat that throws a lost ball back. Lanes A and B light the feature, the right outlane (14) starts it, and for about five seconds the right button's matrix contact (3) fires this coil. It has one winding and hangs on the ROM's continuous driver, not on the flipper relay.",
    46: "Two coils, the lower right flipper (placement 1) and the upper right one (placement 2). The right button (82) feeds the lower one through the flipper relay (19); the upper one is fed from the same line through a normally open contact (wire 85) that the lower flipper closes, so it follows it and has no output of its own. Each coil has a power and a hold winding. PinMAME raises 45 and 46 together while the button is held; neither reports a winding or the end-of-stroke contact.",
    48: "The left button (84) feeds the coil through the flipper relay (19). It has a power and a hold winding. PinMAME raises 47 and 48 together while the button is held; neither reports a winding or the end-of-stroke contact.",
}
COIL_ROLES = {6: "cabinet.knocker", 18: "cabinet.coin-lockout", 19: "internal.flipper-enable", 46: "flipper.lower.right", 48: "flipper.lower.left"}
MEMORY = "ON: a lit {0} comes back on the next ball. OFF: it does not."
DIP_NOTES = {
    6: "ON: completing the top targets collects the lit feature at once. OFF: the first completion only makes its light flash, the second collects it.",
    7: MEMORY.format("bonus value"), 8: MEMORY.format("bonus multiplier"), 14: MEMORY.format("lane arrow"), 15: MEMORY.format("value of the back target"), 16: MEMORY.format("value of the left captive target"),
    21: "ON: a hit on an inside target lights two outside target lamps. OFF: one.", 22: MEMORY.format("outside target lamp"), 23: MEMORY.format("lane 1 or 2"), 24: MEMORY.format("lane A or B"),
    25: "With 26 it sets the most credits: both OFF 10, 25 ON 15, 26 ON 25, both ON 40.", 26: "With 25 it sets the most credits: both OFF 10, 25 ON 15, 26 ON 25, both ON 40.",
    27: "ON: the credits are displayed. OFF: they are not.", 28: "ON: the match feature runs at the end of a game. OFF: it does not.",
    29: "ON: a player collects every replay earned. OFF: one replay per game.", 30: "ON: the voice says \"Activate Embryon.\" between games. OFF: no voice.",
    31: "With 32 it sets the balls per game: both OFF 3, 31 ON 5, 32 ON 4, both ON 2.", 32: "With 31 it sets the balls per game: both OFF 3, 31 ON 5, 32 ON 4, both ON 2.",
}
SAME_BOARD = "Same declaration as embryon but for the player displays, so the switches, coils and lamps have the same addresses."
GAMEPLAY = "One gameplay run of it, with the same switch changes as embryon, fired the same coils in every step"
VARIANT_NOTES = {
    "embryon": "The production ROM set and the reference for this definition. Pinned by35games.c declares GEN_BY35, six-digit player displays (dispBy6), FLIP_SW(FLIP_L), eight extra lamp columns for the auxiliary lamp driver and the Squawk & Talk sound board (SNDBRD_BY61B).",
    "embryona": f"A free-play revision: the game ROM U2 is the production one and the program ROM U6 is the generic free-play ROM 7526fn. PinMAME declares seven-digit player displays for it. {SAME_BOARD} {GAMEPLAY}. Free play needs option switches 25 and 26 ON.",
    "embryonb": f"A conversion for seven-digit player displays; both program ROMs differ from the production set. {SAME_BOARD} {GAMEPLAY}.",
    "embryonc": f"A conversion for seven-digit player displays with program changes of its own; both ROMs differ from the production set. {SAME_BOARD} {GAMEPLAY}, with one difference in time: a locked ball leaves the saucer about 4 s after the back target was hit, not after a third of a second.",
    "embryond": f"The successor of embryonc: the same game ROM U2 with another program ROM U6. {SAME_BOARD} {GAMEPLAY}, with one difference in time: a locked ball leaves the saucer about 4.7 s after the back target was hit, not after a third of a second.",
    "embryone": f"A later conversion for seven-digit player displays. {SAME_BOARD} Its ROMs were not available: no run and no reading of the program cover it, so whether its rules differ is not known here.",
}
MECHANISMS = [
    ("trough", "Two-ball outhole and trough", "kicker", ["solenoid.5"], ["switch.8", "switch.5"],
     "There is no trough switch row: both balls lie at the outhole. The first rests on the outhole contact (8), the second against the contacts beside it (5). Coil 5 kicks the first into the shooter lane and the second rolls down onto 8. A game starts with 5 and 8 closed. When a ball drains while the other one is still in play or in the saucer the ROM waits; it serves the next ball when both are home. A ball that locks in the saucer makes it serve the second ball at once."),
    ("saucer", "Lock saucer", "kicker", ["solenoid.4"], ["switch.4"],
     "A kick-out hole at the rear end of the right lane, behind the three star buttons. Spelling EMBRYON lights it (54). A ball that enters it then stays, the ROM serves the second ball, and the light at the single drop target flashes. A hit on that target's back target kicks the locked ball out for two-ball play: a third of a second later in the production ROM, about four seconds later in embryonc and embryond. By the manual, when the ball in play drains and another player is up, that player gets the locked ball by pressing the right flipper button, which the lamp under the apron (103) announces; no run covers this. A table must keep the ball in the hole until coil 4 fires."),
    ("top-bank", "Top three drop targets", "drop_target_bank", ["solenoid.3"], ["switch.20", "switch.21", "switch.22"],
     "Three drop targets in one slot near the rear. Each stays down; coil 3 raises all three as soon as the last has fallen. A light moves over the features beside them, and completing the bank collects the lit one, at once or at the second completion (option switch S6)."),
    ("left-bank", "Left three drop targets", "drop_target_bank", ["solenoid.2"], ["switch.25", "switch.26", "switch.27", "switch.28"],
     "Three drop targets in one slot in front of a captive ball at the left edge. They stay down after the last has fallen and so open the way to that ball. When it hits its target (28), coil 2 raises the bank."),
    ("single-drop", "Single drop target and back target", "drop_target_bank", ["solenoid.1"], ["switch.17"],
     "A drop target at the right in front of another captive ball with its back target. Both contacts share switch 17 in series. Up: open. Down: closed. The captive ball's hit on the back target opens the circuit for a moment; when it closes again the ROM pulses coil 1 and the target rises, which opens it. The retained tables write the switch on and off and raise the target themselves, which is a shortcut."),
    ("captive-balls", "Captive balls", "other", [], ["switch.17", "switch.28", "switch.33", "switch.34"],
     "Five balls that never leave their places, besides the two in play. One stands behind the left drop targets and works 28, one behind the single drop target and works the back target of 17. The other three are in the center group: the ball in play strikes the one at the front point, and it passes the blow to two inside balls side by side, which work 34 at the left and 33 at the right. A straight hit moves both, which gives two letters and a flash of the four bulbs of lamp 56."),
    ("center-targets", "Outside targets of the center group", "other", [], ["switch.29", "switch.30", "switch.31", "switch.32"],
     "Four fixed targets in the two front walls of the center group, which meet in a point. Their lamps are 115 (rear left), 99 (front left), 67 (rear right) and 83 (front right). With all four made, every hit on an inside target gives a letter of EMBRYON."),
    ("flippers", "Three flippers behind the flipper relay", "other", ["solenoid.19", "solenoid.46", "solenoid.48"], ["switch.82", "switch.84"],
     "Two lower flippers and an upper right one. The buttons switch the coils directly through the relay 19, which the ROM raises for play and drops at a tilt. The upper right flipper is fed through a contact on the lower right one and follows it."),
    ("flipsave", "Flipsave flipper", "other", ["solenoid.20"], ["switch.14", "switch.3", "switch.12", "switch.13"],
     "A fourth, short flipper below the right outlane. Lanes A and B light it (119). A ball that rolls down the right outlane starts the feature: the light flashes and for about five seconds the right flipper button fires the bat, which can throw the ball back into play. The ROM reads the button on matrix switch 3 and fires coil 20 itself."),
    ("thumper-bumpers", "Four thumper bumpers", "other", ["solenoid.10", "solenoid.11", "solenoid.12", "solenoid.13"], ["switch.40", "switch.39", "switch.38", "switch.37"],
     "Two at the left and two in the middle of the rear half. Each ring switch makes the ROM fire its own coil: 40 fires 10, 39 fires 11, 38 fires 12 and 37 fires 13. Each cap has its own lamp (60, 44, 28, 12)."),
    ("slingshots", "Two slingshots", "other", ["solenoid.14", "solenoid.15"], ["switch.36", "switch.35"],
     "The pair above the lower flippers, each with two leaf contacts behind its rubber: 36 makes the ROM fire the left coil (14), 35 the right (15). Each contact shares its slot with a bulb of the general illumination."),
    ("spinner", "Spinner", "other", [], ["switch.18"], "A spinner across the left lane. An arrow lamp stands in front of it (113)."),
    ("rebounds", "Rebound contacts", "other", [], ["switch.1"], "Four leaf contacts behind rubbers, all on one address."),
    ("star-buttons", "Star rollover buttons", "other", [], ["switch.2"], "Three buttons in the lane to the saucer, all on one address, each with its own lamp (38, 22, 6)."),
]
