# NBA Fastbreak: the light at the general-illumination sockets

Files are under `nba-fastbreak-1997/strings-and-holes/` in the retained review artifacts.

| Name | Video | Seconds | View |
| --- | --- | --- | --- |
| `strings-1-2` | https://www.youtube.com/watch?v=CyfIf55X7B4 | 942-1083, five dips of the light | from above, whole playfield |
| `strings-1-3` | the same video and machine | lit 754-762, dim 765-776 | the same |
| `blackout` | https://www.youtube.com/watch?v=ECpnUQGpZW4, another machine | 153-155 | from above, whole playfield |

## What the ROM does

One harness run of nbaf_31 plays on pseudo-random switch closures (`play-scenario.json`, 804 actions) and lists the brightness of public GI 0 to 4 (`play-gi-levels.json`, 8 is full). Only two groups ever dim: public 0 and 1 together, to level 4 or 5 for 1.3 to 7.5 s, and public 0, 1 and 2 together, for about 5.7 s near the start of a game and in short flickers. Public 0 and 1 never part, and public 3 and 4 stay at 8.

In `strings-1-2` a part of the lights dims and the rest stays; in `strings-1-3` the rest dims too, except the slingshot and inlane lights. In `blackout` all lights but those go out.

## Figures

Each cell gives the light at the socket when lit (1 is saturated), the share of it left when dim, and the share left in a ring around the socket. The ring counts where the socket itself is saturated (0.90 or more). A share of 0.93 or less counts as dimmed, 0.96 or more as steady. Computed by `tools/nba_fastbreak_gi.py`.

| Socket | `strings-1-2` | `strings-1-3` | `blackout` | Follows |
| --- | --- | --- | --- | --- |
| `gi.string-1.emitter.9` | 0.81 / 0.62 / 0.61 | 0.81 / 0.89 / 0.86 | 0.64 / 0.31 / 0.25 | 1 or 2 |
| `gi.string-1.emitter.10` | 0.71 / 0.94 / 0.82 | 0.44 / 0.76 / 0.78 | 0.71 / 0.00 / 0.01 | open |
| `gi.string-1.emitter.11` | 0.43 / 0.58 / 0.63 | 0.43 / 0.84 / 0.85 | 0.68 / 0.07 / 0.31 | 1 or 2 |
| `gi.string-1.emitter.12` | 0.44 / 0.50 / 0.59 | 0.45 / 0.78 / 0.85 | 0.52 / 0.27 / 0.35 | 1 or 2 |
| `gi.string-1.emitter.13` | 0.26 / 0.46 / 0.43 | 0.27 / 0.75 / 0.75 | 0.60 / 0.05 / 0.07 | 1 or 2 |
| `gi.string-1.emitter.14` | 0.50 / 0.50 / 0.48 | 0.51 / 0.87 / 0.83 | 0.57 / 0.13 / 0.19 | 1 or 2 |
| `gi.string-1.emitter.15` | 0.28 / 0.38 / 0.43 | 0.28 / 0.77 / 0.77 | 0.66 / 0.11 / 0.16 | 1 or 2 |
| `gi.string-1.emitter.16` | 0.33 / 0.45 / 0.39 | 0.33 / 0.82 / 0.78 | 0.60 / 0.00 / 0.05 | 1 or 2 |
| `gi.string-1.emitter.17` | 0.36 / 0.39 / 0.63 | 0.36 / 0.74 / 0.90 | 0.52 / 0.20 / 0.14 | 1 or 2 |
| `gi.string-1.emitter.18` | 0.97 / 0.95 / 0.51 | 0.97 / 1.00 / 0.85 | 0.97 / 0.12 / 0.20 | 1 or 2 |
| `gi.string-1.emitter.19` | 0.07 / 0.87 / 0.90 | 0.06 / 0.60 / 0.66 | 0.69 / 0.12 / 0.22 | 1 or 2 |
| `gi.string-2.emitter.1` | 0.66 / 0.62 / 0.60 | 0.66 / 0.90 / 0.92 | 0.45 / 0.43 / 0.53 | 1 or 2 |
| `gi.string-2.emitter.2` | 0.62 / 0.45 / 0.57 | 0.64 / 0.80 / 0.86 | 0.44 / 0.11 / 0.18 | 1 or 2 |
| `gi.string-2.emitter.7` | 0.78 / 0.75 / 0.58 | 0.77 / 0.93 / 0.85 | 0.94 / 0.20 / 0.24 | 1 or 2 |
| `gi.string-2.emitter.10` | 0.90 / 0.84 / 0.82 | 0.89 / 0.95 / 0.93 | 0.94 / 0.05 / 0.13 | 1 or 2 |
| `gi.string-3.emitter.9` | 0.96 / 1.00 / 0.98 | 0.96 / 0.98 / 0.93 | 0.68 / 0.22 / 0.18 | 3 |
| `gi.string-3.emitter.10` | 0.45 / 1.03 / 1.01 | 0.46 / 0.87 / 0.88 | 0.59 / 0.30 / 0.52 | 3 |
| `gi.string-3.emitter.11` | 0.54 / 1.00 / 1.00 | 0.57 / 0.88 / 0.91 | 0.40 / 0.22 / 0.21 | 3 |
| `gi.string-3.emitter.12` | 0.53 / 1.00 / 0.99 | 0.53 / 0.88 / 0.86 | 0.14 / 0.61 / 0.30 | 3 |
| `gi.string-3.emitter.13` | 0.34 / 0.97 / 0.95 | 0.34 / 0.82 / 0.75 | 0.69 / 0.26 / 0.21 | 3 |
| `gi.string-3.emitter.14` | 0.94 / 1.00 / 1.00 | 0.94 / 0.91 / 0.90 | 0.78 / 0.04 / 0.03 | 3 |
| `gi.string-3.emitter.15` | 0.78 / 1.00 / 1.00 | 0.78 / 0.84 / 0.93 | 0.97 / 0.08 / 0.10 | 3 |
| `gi.string-4.emitter.1` | 0.98 / 1.00 / 1.00 | 0.98 / 1.00 / 1.00 | 0.61 / 1.63 / 1.76 | 4 or 5 |
| `gi.string-4.emitter.2` | 0.89 / 1.00 / 1.00 | 0.89 / 1.00 / 0.99 | 0.60 / 1.55 / 1.54 | 4 or 5 |
| `gi.string-4.emitter.3` | 0.83 / 1.00 / 1.00 | 0.83 / 1.00 / 1.00 | 0.71 / 1.32 / 1.95 | 4 or 5 |
| `gi.string-4.emitter.4` | 0.98 / 1.00 / 1.00 | 0.98 / 1.00 / 1.00 | 0.97 / 1.02 / 1.28 | 4 or 5 |
| `gi.string-4.emitter.5` | 0.98 / 1.00 / 1.00 | 0.98 / 1.00 / 1.00 | 0.70 / 1.42 / 1.43 | 4 or 5 |
| `gi.string-4.emitter.6` | 0.98 / 1.00 / 1.00 | 0.98 / 1.00 / 1.00 | 0.97 / 1.03 / 1.31 | 4 or 5 |
| `gi.string-4.emitter.7` | 0.89 / 1.00 / 1.00 | 0.89 / 1.00 / 1.00 | 0.66 / 1.50 / 1.54 | 4 or 5 |
| `gi.string-4.emitter.8` | 0.76 / 1.00 / 1.00 | 0.76 / 1.00 / 0.99 | 0.45 / 1.92 / 2.05 | 4 or 5 |

`gi.string-1.emitter.10` is open because its own light hardly changes beside a brighter lamp, although the ring around it dims. Some slingshot and inlane sockets are brighter in the blackout, probably because the camera adjusts its exposure.

Searched without use: https://www.youtube.com/watch?v=4BOGGzdDBjE (95-836 s) and https://www.youtube.com/watch?v=RJcaGjQC5xI (336-684 s), where hands, glare or a small picture hide the sockets.
