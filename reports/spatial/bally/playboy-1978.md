# Playboy (Bally 1978) spatial blockers

Coverage: **partial**; missing `mechanism_behavior`, `spatial_placement`.

No table geometry has been retained for this machine. The known-working script pinned in `vpxtable_scripts` (`Playboy (Bally 1978).vbs`, HiRez00 and Apophis, 2023) gives the runtime bindings, but its table is not in the evidence roots, so there are no objects to normalize and no placement in the record.

Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (27 cabinet_or_service, 32 dip_switch, 35 unused, 2 virtual).

## The blocker

These 78 used playfield devices have no position. The manual's Figure V numbers the switches and solenoids on a drawing but has no lamp locations, and a drawing alone gives no table coordinates. Completing the record needs a known-working Playboy table retained with its extraction manifest, its switch, coil and lamp objects placed (lamps on bulb lights, or a documented projection), and a callout check of the switch and coil placements against Figure V with `tools/drawing_callouts.py`.

- `switch.drop-target-a-top`
- `switch.drop-target-b`
- `switch.drop-target-c`
- `switch.drop-target-d`
- `switch.drop-target-e-bottom`
- `switch.outhole`
- `switch.5-key-red-target`
- `switch.4-top-key-rollover`
- `switch.3-top-key-rollover`
- `switch.2-top-key-rollover`
- `switch.1-top-key-rollover`
- `switch.right-outlane`
- `switch.left-outlane`
- `switch.left-and-right-flipper-feeder-lanes`
- `switch.september-playmate-target`
- `switch.july-playmate-target`
- `switch.january-playmate-target`
- `switch.may-playmate-target`
- `switch.march-playmate-target`
- `switch.arrow-rollover-button`
- `switch.right-lane-rollover`
- `switch.playboy-grotto-rollover`
- `switch.drop-target-rebound`
- `switch.right-slingshot`
- `switch.left-slingshot`
- `switch.bottom-thumper-bumper`
- `switch.right-thumper-bumper`
- `switch.left-thumper-bumper`
- `lamp.bonus-1k`
- `lamp.bonus-5k`
- `lamp.bonus-9k`
- `lamp.1-key-lane`
- `lamp.5-key-target`
- `lamp.grotto-1`
- `lamp.grotto-5`
- `lamp.march-target`
- `lamp.september-target`
- `lamp.bonus-2k`
- `lamp.bonus-6k`
- `lamp.bonus-10k`
- `lamp.2-key-lane`
- `lamp.grotto-25k`
- `lamp.grotto-2`
- `lamp.5x-bonus`
- `lamp.may-target`
- `lamp.rollover-button`
- `lamp.bonus-3k`
- `lamp.bonus-7k`
- `lamp.bonus-20k`
- `lamp.3-key-lane`
- `lamp.5000-arrow`
- `lamp.grotto-3`
- `lamp.3x-bonus`
- `lamp.january-target`
- `lamp.special-arrow`
- `lamp.same-player-shoots-again`
- `lamp.right-outlane`
- `lamp.bonus-4k`
- `lamp.bonus-8k`
- `lamp.5-keys-special`
- `lamp.4-key-lane`
- `lamp.drop-target-special`
- `lamp.grotto-4`
- `lamp.2x-bonus`
- `lamp.july-target`
- `lamp.extra-ball-arrow`
- `lamp.credit-indicator`
- `lamp.left-outlane`
- `device.outhole-kicker`
- `device.playboy-grotto-kicker`
- `device.left-thumper-bumper`
- `device.right-thumper-bumper`
- `device.bottom-thumper-bumper`
- `device.left-slingshot`
- `device.drop-target-reset`
- `device.right-slingshot`
- `device.right-flipper`
- `device.left-flipper`
