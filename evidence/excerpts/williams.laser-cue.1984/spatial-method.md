# Laser Cue (Williams, 1984) — Spatial Method and Retained Table

- Retained table: `Laser Cue (Williams 1984) 3.0.2.vpx` by UnclePaulie, downloaded from https://vpuniverse.com/files/file/12912-laser-cue-williams-1984/, SHA-256 `8f8ed8818b1a6bcb7f730cfab61223e0e4a6eff56653701515fdce3dac8339f2`, 259293184 bytes.
- Extraction: `vpxtool git:v0.33.3` into `extracted-vpxtool`, 3292 files, 318899548 bytes, canonical manifest SHA-256 `71677d425b03a92fa512c125dee9129a03359a95bdf60bf58dbbe6700804e5ce`.
- Embedded `script.vbs` SHA-256 `b6d50648b4599317e67a88e83c5e1f941dd44e781bc1d350dcdcc5bc9d719fdb`.
- Table bounds (`gamedata.json`): left `0`, top `0`, right `952.941`, bottom `1976.471`.
- Every placement is `observed`: one reading of one retained table. The manual has no location drawings, so no callout check was possible.

Switches (31 devices):

- 9: center of the `Drain` kicker. 10, 11, 12, 28-31: trigger centers. 17, 18, 19: bumper centers `Bumper1`, `Bumper2`, `Bumper3`. 24: spinner center.
- 20-23, 25-27, 38-40: standup `HitTarget` positions. 33-37: drop-target primitives `sw33p`-`sw37p`.
- 15, 16, 42: leaf-switch models `LeafSensor_15`, `LeafSensor_16`, `LeafSensor_42`.
- 41: projected onto the kicker-arm model `Sling2`, between the slingshot's two leaf-switch models `LeafSwitchSling_001` and `LeafSwitchSling_002`, whose positions the spatial report lists separately. A gallery photograph shows a leaf-switch opening on both sides of the kicker arm. No source shows which leaf is wired to matrix switch 41 and which to the direct circuit of solenoid 17; the table's single slingshot handler pulses 41 for both.

Solenoids (11 devices):

- 1 is projected onto `Drain`; 2-6 onto the drop target each raises; 7 onto the centroid of the five targets it drops; 18, 19, 20 onto the bumpers `Bumper3`, `Bumper2`, `Bumper1`. 17 uses the kicker-arm model `Sling2`.

Lamps (58 devices, 7-64):

- Each uses the table's modelled bulb primitive `bulbNN` below its insert. The light `lNN` that `vpmMapLights` binds to the same number, through its `TimerInterval`, lies within 0.5 VPX units of that bulb for all 58.

Not placed:

- Switch 32, Playfield Tilt: no table object, and no drawing.
- Solenoid 14, Bell: the table only plays a sound, and the manual gives wiring and part number but no location.

Listed in the report but not bound to an address: the 28 G.I. bulb primitives `Bulb_Prim_001`-`Bulb_Prim_028` and the four flipper pivots.
