# No Good Gofers: light shows in gameplay videos

Files are under `no-good-gofers-1997/gameplay-video-2026-12-24/` in the retained review artifacts: every frame of the stretches below with its media time, and the harness run.

| Name | Video | Seconds | Machine |
| --- | --- | --- | --- |
| machine-1 | https://www.youtube.com/watch?v=5K3xxqLil-c | 241.4-245.8, 288.6-293.4, 416.6-421.2 | filament bulbs |
| machine-2 | https://www.youtube.com/watch?v=hczyQXjJo20 | 691.5-693.8, 734.9-736.0, 741.7-743.8 | LED G.I. |
| machine-3 | https://www.youtube.com/watch?v=Y6QkeMoLobw | 250.4-254.0 | LED G.I., filament bulbs in the flasher domes |
| machine-4 | https://www.youtube.com/watch?v=_hohHUVe3iE | 833.0-838.0 | filament bulbs, display in the picture |

## The jackpot show

In the harness run of ngg_13 at 747-751 s the display writes JACKPOT, one letter at a time, and one G.I. string goes dark for each letter. Public 0 goes dark for J, C, P and T, public 1 for A, K and O.

| Letter | Harness run | String | machine-1 | machine-3 | machine-4 |
| --- | --- | --- | --- | --- | --- |
| J | 747.698 | public 0 | 289.333 right | 250.581 right | 834.055 right |
| A | 748.122 | public 1 | 289.765 left | 251.099 left | 834.491 left |
| C | 748.532 | public 0 | 290.196 right | 251.622 right | 834.924 right |
| K | 748.980 | public 1 | 290.599 left | 251.943 left | 835.315 left |
| P | 749.554 | public 0 | 290.997 right | 252.376 right | 835.717 right |
| O | 749.815 | public 1 | 291.400 left | 252.772 left | 836.070 left |
| T | 750.333 | public 0 | 291.830 right | 253.221 right | 836.516 right |

"Left" and "right" say which slingshot goes dark. The display of machine-4 is in the picture: it shows J alone while the right side is dark at 834.1 s, JA while the left side is dark at 834.6 s, and JAC while the right side is dark again. The ROM therefore puts public 0 on the right side and public 1 on the left. The recordings of machine-2 hold faster shows whose order cannot be matched to the run, so its sign rests on the five sockets with readable wires, which it reads as wired.

## Share of string 1 around each socket

The first figure is the part of the light around the socket that comes from string 1 (public 0), the second the part of that area the strings light clearly. A star marks a reading that is too weak or too mixed to count. Computed by `tools/gi_video.py`; the flashers that fire during a show are fitted along with the strings.

| Socket | Position | machine-1 | machine-2 | machine-3 | machine-4 | Wire | String |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `output.gi-0-left-side-string.emitter.1` | 0.7353, 0.8155 | 0.97 / 0.94 | 0.97 / 0.66 | 0.99 / 0.91 | 0.96 / 0.86 |  | 1 |
| `output.gi-0-left-side-string.emitter.2` | 0.7923, 0.7980 | 0.96 / 1.00 | 0.98 / 0.85 | 0.99 / 0.93 | 0.96 / 0.97 |  | 1 |
| `output.gi-0-left-side-string.emitter.3` | 0.7225, 0.7614 | 0.95 / 0.96 | 0.97 / 0.92 | 0.99 / 0.97 | 0.96 / 0.83 |  | 1 |
| `output.gi-0-left-side-string.emitter.4` | 0.8826, 0.6232 | 0.94 / 0.58 | 0.93 / 0.61 | 0.90 / 0.27 | 0.97 / 0.07 | string 1 | 1 |
| `output.gi-0-left-side-string.emitter.5` | 0.8911, 0.5730 | 0.95 / 0.77 | 0.95 / 0.55 | 0.94 / 0.38 | 1.00 / 0.01 * |  | 1 |
| `output.gi-0-left-side-string.emitter.6` | 0.8279, 0.0460 | 0.93 / 0.26 | 0.99 / 0.26 | 0.99 / 0.16 | 0.99 / 0.31 |  | 1 |
| `output.gi-0-left-side-string.emitter.7` | 0.8856, 0.0613 | 0.94 / 0.16 | 0.99 / 0.42 | 1.00 / 0.12 | 0.99 / 0.43 |  | 1 |
| `output.gi-0-left-side-string.emitter.8` | 0.9369, 0.0786 | 0.94 / 0.12 | 0.99 / 0.08 | - | 0.99 / 0.02 * |  | 1 |
| `output.gi-0-left-side-string.emitter.9` | 0.9398, 0.2992 | 0.97 / 0.32 | 0.95 / 0.44 | 0.99 / 0.18 | 0.99 / 0.08 | string 1 | 1 |
| `output.gi-0-left-side-string.emitter.10` | 0.9432, 0.4582 | 0.95 / 0.86 | 0.91 / 0.51 | 0.99 / 0.54 | 0.99 / 0.54 | string 1 | 1 |
| `output.gi-1-right-side-string.emitter.1` | 0.1607, 0.7853 | 0.01 / 0.92 | 0.01 / 0.88 | 0.01 / 0.83 | 0.02 / 0.77 |  | 2 |
| `output.gi-1-right-side-string.emitter.2` | 0.2357, 0.8079 | 0.01 / 0.92 | 0.01 / 0.86 | 0.01 / 0.85 | 0.01 / 0.89 |  | 2 |
| `output.gi-1-right-side-string.emitter.3` | 0.2733, 0.7618 | 0.09 / 0.92 | 0.02 / 0.86 | 0.04 / 0.93 | 0.03 / 0.63 |  | 2 |
| `output.gi-1-right-side-string.emitter.4` | 0.0468, 0.6550 | - | 0.05 / 0.43 | 0.24 / 0.05 * | - | string 2 | 2 |
| `output.gi-1-right-side-string.emitter.5` | 0.2094, 0.1365 | 0.03 / 0.11 | 0.01 / 0.85 | 0.09 / 0.59 | 0.04 / 0.28 | string 2 | 2 |
| `output.gi-1-right-side-string.emitter.6` | 0.2666, 0.1893 | 0.01 / 0.74 | 0.01 / 0.79 | 0.13 / 0.17 | 0.03 / 0.63 |  | 2 |
| `output.gi-1-right-side-string.emitter.7` | 0.0931, 0.2170 | 0.02 / 0.09 | 0.02 / 0.24 | 0.11 / 0.06 | 0.04 / 0.02 * |  | 2 |
| `output.gi-1-right-side-string.emitter.8` | 0.0737, 0.1498 | - | 0.01 / 0.68 | 0.15 / 0.09 | 0.06 / 0.01 * |  | 2 |
| `output.gi-1-right-side-string.emitter.9` | 0.1275, 0.0603 | 0.05 / 0.05 * | 0.01 / 0.45 | 0.14 / 0.11 | 0.05 / 0.09 |  | 2 |
| `output.gi-1-right-side-string.emitter.10` | 0.1380, 0.0241 | - | 0.00 / 0.52 | - | 0.03 / 0.19 |  | 2 |
| `output.gi-1-right-side-string.emitter.11` | 0.2783, 0.0343 | 0.02 / 0.21 | 0.00 / 0.22 | 0.04 / 0.13 | 0.04 / 0.08 |  | 2 |
| `output.gi-1-right-side-string.emitter.12` | 0.3625, 0.0317 | 0.04 / 0.06 | 0.02 / 0.26 | 0.02 / 0.26 | 0.05 / 0.04 * |  | 2 |
| `output.gi-1-right-side-string.emitter.13` | 0.3345, 0.3130 | 0.01 / 0.82 | 0.02 / 0.82 | 0.02 / 0.79 | 0.03 / 0.50 |  | 2 |
| `output.gi-1-right-side-string.emitter.14` | 0.3673, 0.3350 | 0.03 / 0.94 | 0.04 / 0.56 | 0.05 / 0.50 | 0.02 / 0.57 |  | 2 |
| `output.gi-1-right-side-string.emitter.15` | 0.3016, 0.3521 | 0.00 / 0.58 | 0.03 / 0.54 | 0.07 / 0.57 | 0.04 / 0.43 |  | 2 |

The wires are those of the underside photograph: brown pairs (string 1) and orange pairs (string 2). None of the four machines contradicts one of them.

With each limit of the rule varied on its own (amplitude 0.1-0.3, explained part 0.2-0.45, reach 1.2-2.2 inches, 8 or 15 pixels) no socket changes its string. Only `output.gi-0-left-side-string.emitter.8`, in the right rear corner under the plastics, loses its second reading for some values; the weaker readings there are string 1 or mixed, never string 2.

## Flasher circuit 21

machine-3 has an LED in the socket under the plastic behind the K-I-C-K targets and a filament bulb in the clear dome on the right ramp. Half-level moments of the two areas:

| Dome lights | Plastic lights | Plastic dark | Dome dark |
| --- | --- | --- | --- |
| 250.462 | 250.463 | 251.062 | 251.159 |
| 251.380 | 251.383 | 251.574 | 251.668 |
| 251.687 | 251.703 | 251.906 | 252.026 |
| 252.339 | 252.318 | 252.743 | 252.849 |
| 253.139 | 253.114 | 253.179, again from 253.265 to 253.429 | 253.556 |

Both light within one frame of each other every time, and the light under the plastic is gone about 0.1 s before the filament in the dome has faded. One bulb lighting both places would leave both together.
