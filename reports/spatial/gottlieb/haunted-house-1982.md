# Haunted House spatial evidence

Status: **partial**. Coordinates use global player view, x left to right and y rear to apron.

130 placements, 111 of them validated. Exact object coordinates and source hashes are in the companion JSON.

## Projection policy

- **cellar:** The cellar's places are given in the player's view of the whole table. A ball in the cellar rolls the other way.
- **actuators:** Relay and coil placements mark the effect at the hole, bank or opening, not the winding.
- **troughs:** Switches 6, 16, 26 and 36 keep the table's ball-path triggers.

## Remaining blockers

- 19 placements are observed: trough switches 6, 16, 26 and 36, targets 5 and 25, 12 sockets of the general illumination and the Monster Bonus display. The section Unresolved gives the reason and the way to settle each.

## Method

The retained table's main and attic pictures each cover the whole table, so they are the frame of those levels. Its cellar picture is a frame of its own; the table lays it on a rectangle that leans 11 degrees, and the report carries the cellar's places over to the player's view by that rectangle. The hole of the cellar up-kicker then lies 0.005 of the width and 0.01 of the length from the square hole in the main board above it. Every photograph is fitted to its level's picture by a homography through parts visible in both. A part is measured on one page and has to come out within 0.02 on another; controls near the part are left out of the fit that checks it. A placement is `validated` when a page whose controls surround it confirms it, or when photographs of two boards agree beyond their controls and predict held-out controls at twice that distance, and only when the pages show two boards; the table's picture counts as one. For the five cellar drop targets, two photographs of one board and the table's own objects agree.

Outlines of inserts and round holes were traced by program: the circle with the strongest edge within 8 units of the place where a first fit of the picture puts the part, used only when its edge is strong and, for a hole, when its size is right. Pieces of the artwork are patches of the table's picture found again on the photographs by normalized cross-correlation. Slots, cut-outs, targets and bulbs were read by eye by an independent reader, who was given cropped pictures with neutral names and a description of the part and saw no name, table or definition data; the plates of the cellar bank and three lamp sockets were read by a second reader in the same way.

Every read was projected onto the table's picture and compared there with the other pages. 29 crops show the part not at all or not clearly and give no read. The reads from a third old underside (advertisement 81594) are kept but not used, because its controls were found to sit on the wrong parts.

| Level | Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |
| --- | --- | --- | --- | ---: | ---: | ---: |
| main | `aC` | an old attic board, fitted | board of advertisement 81594 | 42 | 0.0062 | 0.007 |
| main | `aE` | the wired underside of the old attic board | old board of topic bumpnthump05-s-50 | 12 | 0.0046 | 0.0054 |
| main | `aT1` | the old attic board from above, plastics removed | old board of topic haunted-house-playfield-swap | 47 | 0.0067 | 0.0072 |
| main | `aT10` | the old attic board, plastics removed | old board of topic bumpnthump05-s-50 | 53 | 0.0036 | 0.0038 |
| main | `aT2` | the bare new attic board | new board of topic haunted-house-playfield-swap | 55 | 0.0035 | 0.004 |
| main | `aT4` | a bare attic board | board of post 8186401 | 48 | 0.0056 | 0.0075 |
| main | `aT5` | a used bare attic board | board of advertisement 96840 | 40 | 0.0026 | 0.0029 |
| main | `aT9` | the new attic board, fitted | new board of topic haunted-house-playfield-swap | 41 | 0.0069 | 0.0077 |
| main | `attic` | the table's attic picture, drawn over the whole table | the board that the table draws | frame | - | - |
| main | `mD1` | the front half of the wired underside of the new main board | new board of topic haunted-house-playfield-swap | 18 | 0.0024 | 0.0031 |
| main | `mD2` | the rear half of the wired underside of the new main board | new board of topic haunted-house-playfield-swap | 30 | 0.0041 | 0.0045 |
| main | `mG` | the wired underside of an old main board, cellar lit | machine of IPDB photograph 59173 | 10 | 0.002 | 0.0229 |
| main | `mT1` | a bare new main board from above | new board of topic haunted-house-playfield-swap | 79 | 0.0038 | 0.004 |
| main | `mT10` | the same main board from above, partly fitted | new board of topic haunted-house-playfield-swap | 74 | 0.0062 | 0.0065 |
| main | `mT2` | a bare new main board from above | new board of topic haunted-house-playfields-restoration-kruzman-hep-s-style | 86 | 0.0048 | 0.005 |
| main | `mT8` | the rear part of the old main board from above, attic removed | old board of topic bumpnthump05-s-50 | 54 | 0.007 | 0.0093 |
| main | `mT9` | the old main board from above, still fitted | old board of topic bumpnthump05-s-50 | 62 | 0.0065 | 0.0079 |
| main | `mU1` | the bare underside of the new main board | new board of topic haunted-house-playfield-swap | 42 | 0.0029 | 0.0034 |
| main | `mU2` | the bare underside of another new main board | new board of post 4612107 | 31 | 0.0029 | 0.0037 |
| main | `mU4` | the wired underside of an old main board | board of advertisement 199403 | 22 | 0.0043 | 0.0052 |
| main | `main` | the table's main playfield picture | the board that the table draws | frame | - | - |
| cellar | `cD0` | the wired underside of the old cellar board | old board of topic haunted-house-playfield-swap | 19 | 0.0056 | 0.0069 |
| cellar | `cD2` | the wired underside of the new cellar board | new board of topic haunted-house-playfield-swap | 17 | 0.005 | 0.0077 |
| cellar | `cT10` | a cellar board, fitted | board of topic bumpnthump05-s-50 | 41 | 0.0062 | 0.0077 |
| cellar | `cT11` | the same cellar board during assembly | board of topic bumpnthump05-s-50 | 49 | 0.0064 | 0.007 |
| cellar | `cT3` | the new cellar board, fitted | new board of topic haunted-house-playfield-swap | 32 | 0.0067 | 0.0078 |
| cellar | `cT4` | a bare cellar board | board of post 8146160 | 53 | 0.0057 | 0.0063 |
| cellar | `cT5` | a bare cellar board | board of post 8156985 | 46 | 0.0051 | 0.006 |
| cellar | `cU` | the bare underside of a new cellar board | new board of post 4612107 | 23 | 0.0049 | 0.0073 |
| cellar | `cellar` | the table's cellar picture | the board that the table draws | frame | - | - |

## Placements beyond the controls

- `lamp.attic-double-scoring.placement-2`: extrapolated from photographs of two boards that agree within 0.0028 (aT1: 0.0002 beyond its controls, 2 controls held out over 0.0234, worst error 0.0013; aT10: 0 beyond its controls, largest leave-one-out error 0.0038).
- `coil.cellar-hole.placement-1`: extrapolated from photographs of two boards that agree within 0.0035 (cT4: 0.0456 beyond its controls, 11 controls held out over 0.0947, worst error 0.0049; cT11: 0.0751 beyond its controls, 13 controls held out over 0.1562, worst error 0.0072).
- `switch.attic-1-drop-target.placement-1`: extrapolated from photographs of two boards that agree within 0.0087 (aT9: 0.025 beyond its controls, 5 controls held out over 0.0531, worst error 0.0046; aT10: 0 beyond its controls, largest leave-one-out error 0.0038).
- `switch.attic-2-drop-target.placement-1`: extrapolated from photographs of two boards that agree within 0.0052 (aT9: 0.0057 beyond its controls, 2 controls held out over 0.0362, worst error 0.0048; aT10: 0 beyond its controls, largest leave-one-out error 0.0038).
- `switch.attic-3-drop-target.placement-1`: extrapolated from photographs of two boards that agree within 0.005 (aT9: 0.0022 beyond its controls, 2 controls held out over 0.0362, worst error 0.0048; aT10: 0 beyond its controls, largest leave-one-out error 0.0038).
- `switch.cellar-hole.placement-1`: extrapolated from photographs of two boards that agree within 0.0035 (cT4: 0.0456 beyond its controls, 11 controls held out over 0.0947, worst error 0.0049; cT11: 0.0751 beyond its controls, 13 controls held out over 0.1562, worst error 0.0072).
- `virtual.gi-0.attic-4`: extrapolated from photographs of two boards that agree within 0.0167 (aT1: 0.0085 beyond its controls, 2 controls held out over 0.0177, worst error 0.0012; aC: 0.0199 beyond its controls, 4 controls held out over 0.0509, worst error 0.0055).
- `virtual.gi-0.cellar-4`: extrapolated from photographs of two boards that agree within 0.0042 (cT4: 0.0413 beyond its controls, 11 controls held out over 0.0864, worst error 0.0044; cT11: 0.0489 beyond its controls, 8 controls held out over 0.1181, worst error 0.0042).
- `virtual.gi-0.cellar-5`: extrapolated from photographs of two boards that agree within 0.005 (cT4: 0.0011 beyond its controls, 2 controls held out over 0.0426, worst error 0.0032; cT11: 0.0527 beyond its controls, 9 controls held out over 0.1088, worst error 0.005).
- `virtual.gi-0.cellar-9`: extrapolated from photographs of two boards that agree within 0.008 (cD2: 0.097 beyond its controls, 2 controls held out over 0.2697, worst error 0.006; cD0: 0.0339 beyond its controls, 2 controls held out over 0.1687, worst error 0.0028).

## Unresolved

- `virtual.gi-0.attic-1`: one photograph of one board shows it. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.attic-2`: one photograph of one board shows it. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.attic-3`: one photograph of one board shows it. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.attic-5`: photographs of different boards put it up to 0.0224 apart, more than 0.02. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.cellar-7`: photographs of different boards put it up to 0.0222 apart, more than 0.02. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-1`: a photograph of another board agrees within 0.0107, but shows it outside its controls and misses held-out controls there by more than 0.02. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-2`: photographs of different boards put it up to 0.0276 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-3`: photographs of different boards put it up to 0.0291 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-4`: photographs of different boards put it up to 0.0317 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-5`: photographs of different boards put it up to 0.027 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-7`: photographs of different boards put it up to 0.0232 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `virtual.gi-0.window-8`: photographs of different boards put it up to 0.0258 apart, more than 0.02; the bulb hangs below the board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-1-trough.placement-1`: the switch hangs on a ball trough some way below the board; the undersides show it from different sides and put it at different places, and cameras fitted to one machine's photographs move it by more than the limit when the lens varies; the place is the ball-path trigger of the table. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-2-trough.placement-1`: the switch hangs on a ball trough some way below the board; the undersides show it from different sides and put it at different places, and cameras fitted to one machine's photographs move it by more than the limit when the lens varies; the place is the ball-path trigger of the table. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-roll-down-target-trough.placement-1`: the switch hangs on a ball trough some way below the board; the undersides show it from different sides and put it at different places, and cameras fitted to one machine's photographs move it by more than the limit when the lens varies; the place is the ball-path trigger of the table. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-trap-door-trough.placement-1`: the switch hangs on a ball trough some way below the board; the undersides show it from different sides and put it at different places, and cameras fitted to one machine's photographs move it by more than the limit when the lens varies; the place is the ball-path trigger of the table. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-3-target.placement-1`: the target stands in an opening of the board and only one photograph shows its contacts; the place is the table's. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.main-5-top-kicking-target.placement-1`: the target stands behind the rear edge of the board and only one photograph shows it; the place is the table's. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `display.monster-bonus.drawing-projection`: the factory drawing shows the display, but its fit rests on one drawing and one photograph of one board. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
