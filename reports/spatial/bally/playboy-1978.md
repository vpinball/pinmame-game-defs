# Playboy (Bally 1978) spatial blockers

Coverage: **partial**; missing `mechanism_behavior`, `spatial_placement`.

The coordinate source is the retained `Playboy (Bally 1978).vpx` (HiRez00 and Apophis, version 5.0, saved 2025-08-27) at SHA-256 `fe8d6199fbeaf1b5ed7673e3420897fa2a7d2776f53898e2f5cc0daa473eb8f6`, bounds `left=0 top=0 right=952 bottom=1980.3`, so every coordinate is x/952 and y/1980.3 rounded to six places. It was extracted with vpxtool into `extracted-vpxtool` (1,525 files, 74,890,868 bytes), whose `manifest.json` has the canonical digest `5fc91e7d76757343856a7c843d809b584b907f16f4d28cae6d843a1553102a69`. Its embedded script equals the pinned known-working script except for whitespace.

Placements by status: 54 observed, 25 validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (27 cabinet_or_service, 32 dip_switch, 35 unused, 2 virtual).

## Evidence decisions

- Switch placements are the objects the script binds. Coil placements are the parts each coil drives: the outhole kicker on the Drain kicker (the script serves the ball from BallRelease instead), the Grotto kicker on sw32, the bumper coils on their bumpers (empty callbacks) and the slingshot coils on their slingshot walls (no callbacks): those five table objects kick the ball themselves as VPX collision objects; their script events pulse the switches and play sounds, and the slingshot events also correct the ball's velocity and animate the arms.
- Both are checked against the manual's Figure V with `tools/drawing_callouts.py`: 22 of 26 checked placements land within 0.07 normalized of their own callout under both the control fit (three bumper rings and two flipper pivots) and the leave-one-out callout fit. Figure V prints switch numbers in circles and solenoid self-test numbers in squares, so the two are read by separate readers and checked as two pages of one render.
- The flipper coils are placed on the flipper pivots, which are controls of the solenoid page; each is validated by its own leave-one-out offset, since Figure V prints only the K1 relay's 11 beside the flippers.
- Switch 8 shares the Drain kicker with the outhole kicker (square 01) and switch 38 shares Bumper1 with the bottom bumper coil (square 06); each takes the decision of that coil's own callout, since Figure V prints 08 in the bottom strip about 120 render pixels below and 80 right of square 01 and 38 beside the bottom bumper ring, where neither checks the switch.
- The script crosses two bumper handlers: Bumper2_Hit, the upper right bumper, pulses 38 and Bumper1_Hit, the bottom bumper, pulses 39. Figure V, the playfield sheet and the ROM's responses (coil 11 for 38, coil 10 for 39) place 38 at the bottom and 39 at the upper right, so the placements follow the machine and the defect is stated on both switches.
- Switch 24's two parallel contacts are the left and right inlane triggers sw24 and sw24a, one placement each.
- Lamps are placed at the Lights the script's Set Lights lines bind. Each is a bulb light under its insert with no bulb mesh, so its point is the insert's position, not a measured socket; lamp 25's light is under the star rollover button of switch 30 and lamp 59's under the apron credit window, where the table's creditlight_prim draws it; the manual has no lamp location drawing, so they stay observed.

## Blockers

- The lamp placements: no drawing or other evidence independent of the table checks them.
- The five Playmate targets 25-29: Figure V prints their numbers beside the lamp inserts, the targets being the dashes on the scalloped left wall, so no callout checks them.
- The #5 key target 17: Figure V prints 17 beside the #5 key lamp insert below the bottom bumper and draws the target as a separate rectangle above it, so no callout checks it.
- Drop target C (3): Figure V prints 03 in the column beside the bank, but a lamp insert's empty circle touches it between the number and the third target block, so the read does not identify the target.
- The right lane rollover 31: Figure V prints 31 beside the curved wall, about 155 render pixels below the lane's rollover slot and with no leader, so no callout checks it.
- The drop target reset: a projection, kept observed.
- `device.outhole-kicker.effect` (callout 01: 0.102 normalized under the worse fit).
- `device.right-slingshot.effect` (callout 08: 0.083 normalized under the worse fit).
- `switch.drop-target-rebound.sensor` (callout 33: 0.089 normalized under the worse fit).
- `switch.playboy-grotto-rollover.sensor` (callout 32: 0.108 normalized under the worse fit).

Resolution path: Register retained underside photographs of a real Playboy playfield, or a factory underside drawing, to the table's bumpers and flippers and read the lamp socket centres and the drop target reset coil's position from them; the IPDB underside photo retained as manuals/by-machine/bally.playboy.1978/ipdb-1823/image-22.jpg, which shows the sockets, the bumper coils and the drop target bank's coil, is a starting point. Registered top-side photographs settle the Playmate targets, the #5 key target, drop target C, the right lane rollover 31, whose slot the retained IPDB playfield photo ipdb-1823/image-27.jpg shows, and the switch and coil placements whose callouts land beyond the limit.

## Objects not used

The table excerpt `evidence/excerpts/bally.playboy.1978/vpx-table.md` lists them: the Grotto's visible wire rollover Trigger001 (sound only), the flipper helpers, the BallRelease kicker, the G.I. and back glass player lights, and the drop and stand-up target animation parts.

## Unvalidated placements

- `device.drop-target-reset.effect`
- `device.outhole-kicker.effect`
- `device.right-slingshot.effect`
- `lamp.1-key-lane.emitter`
- `lamp.2-key-lane.emitter`
- `lamp.2x-bonus.emitter`
- `lamp.3-key-lane.emitter`
- `lamp.3x-bonus.emitter`
- `lamp.4-key-lane.emitter`
- `lamp.5-key-target.emitter`
- `lamp.5-keys-special.emitter`
- `lamp.5000-arrow.emitter`
- `lamp.5x-bonus.emitter`
- `lamp.bonus-10k.emitter`
- `lamp.bonus-1k.emitter`
- `lamp.bonus-20k.emitter`
- `lamp.bonus-2k.emitter`
- `lamp.bonus-3k.emitter`
- `lamp.bonus-4k.emitter`
- `lamp.bonus-5k.emitter`
- `lamp.bonus-6k.emitter`
- `lamp.bonus-7k.emitter`
- `lamp.bonus-8k.emitter`
- `lamp.bonus-9k.emitter`
- `lamp.credit-indicator.emitter`
- `lamp.drop-target-special.emitter`
- `lamp.extra-ball-arrow.emitter`
- `lamp.grotto-1.emitter`
- `lamp.grotto-2.emitter`
- `lamp.grotto-25k.emitter`
- `lamp.grotto-3.emitter`
- `lamp.grotto-4.emitter`
- `lamp.grotto-5.emitter`
- `lamp.january-target.emitter`
- `lamp.july-target.emitter`
- `lamp.left-outlane.emitter`
- `lamp.march-target.emitter`
- `lamp.may-target.emitter`
- `lamp.right-outlane.emitter`
- `lamp.rollover-button.emitter`
- `lamp.same-player-shoots-again.emitter`
- `lamp.september-target.emitter`
- `lamp.special-arrow.emitter`
- `switch.5-key-red-target.sensor`
- `switch.drop-target-c.sensor`
- `switch.drop-target-rebound.sensor`
- `switch.january-playmate-target.sensor`
- `switch.july-playmate-target.sensor`
- `switch.march-playmate-target.sensor`
- `switch.may-playmate-target.sensor`
- `switch.outhole.sensor`
- `switch.playboy-grotto-rollover.sensor`
- `switch.right-lane-rollover.sensor`
- `switch.september-playmate-target.sensor`
