# High Roller Casino (Stern, 2001) spatial audit

- High Roller Casino (Stern 2001) 1.1.vpx: table `872f07548d778883ff4d5938267a4f9a52e1462834cebe70f944e71b50d42c8c`, script `33a2906eed28de23e95ca9cfe5c8cdebf12f517a62888013a875121cfc07aff7`, 943-file extraction manifest `4a8423d3d55ff8ad2d51c4927b46cec8d83465c5851b361f5796fb069f5f740b`.
- Manual `c1a000690acfb075ba19b6fe1a2989d3a82f943903325c5a5fb0da1130874449`.

The table has the bounds `left=0 top=0 right=952 bottom=2115`. Table coordinates are x/952 and y/2115, rounded to at most six places.

150 devices have 193 placements; 67 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part with a check agrees with it within 0.025 of the playfield. The parts without one are named below. The register is `tools/seeds/stern/high-roller-casino-2001-register.json`, the tool `tools/high_roller_casino_register.py`.

- **second:** Market ad 159265, photograph 25: the stripped bare board of another machine, upper side. 42 controls; leaving each out in turn misses by at most 0.0109.
- **under:** Manual PDF 109 (printed page 95), the playfield from below, with every lamp socket, switch and coil. 44 controls; leaving each out in turn misses by at most 0.0144.
- **bare:** Manual PDF 70 (printed page 56), the bare board drawn for the rubber parts. 29 controls; leaving each out in turn misses by at most 0.0068.
- **map:** Manual PDF 69 (printed page 55), the location map of the parts above the playfield. 31 controls; leaving each out in turn misses by at most 0.0062.
- **coils:** Manual PDF 33 (printed page 19), coil and flash lamp locations. 29 controls; leaving each out in turn misses by at most 0.0062.
- **rear:** Market ad 151370, photograph 5: the underside of the playfield. 28 controls; leaving each out in turn misses by at most 0.0133.
- **front:** Market ad 211242, photograph 7: the front half of the underside of the playfield. 13 controls; leaving each out in turn misses by at most 0.0204.
- **board:** Playfield picture of the table: a scan of a bare production board whose covered places were filled from photographs.

## Parts below the board

An assembly's own view shows where a switch or a coil sits in it. These views were laid on the drawing of the whole playfield by a similarity through points that both show.

- **left-eos:** Manual PDF 82 (printed page 68), left flipper assembly 500-5944-11 from below. The view fits within 0.0019. front shows the part 0.012 away.
- **right-eos:** Manual PDF 83 (printed page 69), right flipper assembly 500-5944-02 from below. The view fits within 0.0024. front shows the part 0.015 away.
- **drop-17:** Manual PDF 86 (printed page 72), 4-bank drop target assembly 500-6345-24-65 from above. The view fits within 0.0002. `H sw17` stands 0.004 away.
- **drop-18:** Manual PDF 86 (printed page 72), 4-bank drop target assembly 500-6345-24-65 from above. The view fits within 0.0002. `H sw18` stands 0.002 away.
- **drop-19:** Manual PDF 86 (printed page 72), 4-bank drop target assembly 500-6345-24-65 from above. The view fits within 0.0002. `H sw19` stands 0.001 away.
- **drop-20:** Manual PDF 86 (printed page 72), 4-bank drop target assembly 500-6345-24-65 from above. The view fits within 0.0002. `H sw20` stands 0.004 away.
- **coil-3:** Manual PDF 86 (printed page 72), 4-bank drop target assembly 500-6345-24-65 from above. The view fits within 0.0002. The photograph `rear` shows it 0.030 away, because the assembly hangs deep below the board; that is not a check.
- **coil-25:** Manual PDF 94 (printed page 80), main plastic ramp 515-7118-00R-65 from above. The view fits within 0.0013.

A side view gives the share of the way between two points that the board or the drawing of the underside shows.

- **trough:** Manual PDF 81 (printed page 67), 4-ball trough assembly 500-6318-24 from the side. It places `trough-11`, `trough-12`, `trough-13`, `trough-up-kicker`. Checks: trough-up-kicker 0.006 from `under`; body of switch 11 0.012 from `front`; body of switch 12 0.014 from `front`.
- **ramp-left:** Manual PDF 98 (printed page 84), the slot machine and the lifting ramp from the side. It places `home-left`. Checks: home-left 0.019 from `rear`.
- **ramp-right:** Manual PDF 98 (printed page 84), the slot machine and the lifting ramp from the side. It places `home-right`. Checks: home-right 0.009 from `rear`.
- **housing:** Manual PDF 98 (printed page 84), the slot machine and the lifting ramp from the side. It places `slot-opto-front`, `slot-opto-rear`, `slot-display`. Its check is the housing's two rear holes in the board, which the same line meets within 0.002.
- **handle:** Manual PDF 98 (printed page 84), the slot machine and the lifting ramp from the side. It places `coil-5`. Checks: coil-5 0.005 from `coils`.

These parts rest on one drawing alone: `coil-25`, `coil-3`, `post-centre`, `post-left`, `post-right`. `coil-3` resets the drop targets and `coil-25` moves the left ramp's diverter. The three posts are options for the United Kingdom, and no photographed machine has them.

## Parts on the ramps

Photographs of 8 machines show the ramps. `tools/seeds/stern/high-roller-casino-2001-cameras.json` holds their controls and reads; each photograph was solved as a camera, and a part seen in several of them was placed by their rays.

- **gate-39:** 2 photographs, 0.281, 0.052, 115 units up; 0.009 from `drawn:gate-39`.
- **switch-53:** 3 photographs, 0.623, 0.170, 150 units up; 0.021 from `drawn:switch-53`.
- **gate-36:** 3 photographs, 0.313, 0.038, 264 units up; 0.003 from `H sw36`.
- **gate-40:** 6 photographs, 0.039, 0.136, 208 units up; 0.014 from `drawn:gate-40`.
- **wheel:** 5 photographs, 0.778, 0.113, 177 units up; 0.011 from `H RF1`.
- **switch-37:** 3 photographs, x 0.528, y 0.006, 178 units up.

## Lamps above the board

Four red domes, two spotlights, a bulb in a riveted socket, two bulbs on the lane guides and the ten lamps of the back panel stand above the board. `tools/seeds/stern/high-roller-casino-2001-aimed-lamps.json` keeps what photographs of several machines show of them.

## Promotion decision

author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.
