# Which special lamp belongs to which star target

Five runs of the original ROM (`stars`) in the pinned LibPinMAME build, each from a fresh state. Scenarios: `tools/harness-scenarios/stern/stars-special-20.json` to `-24.json`. The traces are retained as `stars-1978/placement-2026-12-25/special-award/special-NN.json`; `tools/curate_stars.py --verify-evidence` reads this table back out of them.

Each run starts a game, takes the ball out of the outhole and hits the five star targets once, in the order 24, 23, 22, 21, 20. Then it hits one target seven times. The manual says the lit special moves with every 500-point score, and that hitting the target beside it pays the special.

## Stars

The first ball starts with lamp 6 lit. The other stars light one by one:

| Target hit | 24 | 23 | 22 | 21 | 20 |
| --- | --- | --- | --- | --- | --- |
| Lamp that lights | none; 6 is already lit | 38 | 7 | 22 | 54 |

Lamp 1 lights together with 54, when the five stars are complete.

## Special

The lamp moves in the order 1, 17, 33, 49, 2 and back to 1, one step per hit. The special is paid as a burst of the fourth chime (coil 4, ten pulses).

| Target hit seven times | Special lamp lit when the burst comes | Hits that pay |
| ---: | ---: | --- |
| 24 | 1 | 1 and 6 |
| 23 | 17 | 2 and 7 |
| 22 | 33 | 3 |
| 21 | 49 | 4 |
| 20 | 2 | 5 |

A hit on any other lamp gives no burst. After a paid hit the lamp stands still once and then moves on by two steps, so the period stays five hits.
