# Bally Indianapolis 500 (1995) - light shows and raised parts in gameplay videos

Files are under `indianapolis-500/gameplay-video-2026-12-24/` in the retained review artifacts: every frame of the stretches below with its media time, the harness run, and the readings of the raised parts.

| Name | Video | Seconds | View |
| --- | --- | --- | --- |
| machine-1 | https://www.youtube.com/watch?v=smp8QL8YEmw | 413.4-416.6, 420.5-424.2, 703.6-705.2, 733.0-735.0 | from straight above, whole playfield |
| machine-2 | https://www.youtube.com/watch?v=0JJ58ZBaBxo | 423.3-425.0, 667.2-668.75, 702.0-703.2 | from straight above, whole playfield |

## The light show

In the harness run of i500_11r the three playfield G.I. strings go dark one after the other. Moments at which each one starts to go dark:

| String | Harness run, 109-113 s | machine-1 | Harness run, 133 s | machine-2 |
| --- | --- | --- | --- | --- |
| public 0 | 109.720, again 111.032 | 413.811, again 415.156 | 133.395 | 667.462 |
| public 1 | 110.041, again 111.351 | 414.166, again 415.529 | 133.799 | 667.897 |
| public 2 | 110.342, again 111.666 | 414.471, again 415.846 | 134.104 | 668.226 |

The display shows a car race during the first and BONUS MULTIPLIER 4X during the second. The recordings give the moment at which the light has fallen to half. In the first show each string stays dark while the next one goes dark, and the round repeats after 1.31 s in the run and after 1.35 s in the recording. The order therefore says which light is public 0, 1 and 2. In the recording of machine-2 the light of public 2 also dips for 0.1 s at 667.52 s. The two sockets with a traced orange feed that serve as no reference confirm string 2 on both machines.

## Share of each string around each socket

The first three figures are the parts of the light around the socket that come from strings 1, 2 and 3 (public 0, 1 and 2). The last one is the part of that area the strings light clearly. A star marks a reading that is too weak or too mixed to count: it needs 0.75 for one string and 0.06 of the area. Computed by `tools/gi_video.py`; the flashers that fire during a show are fitted along with the strings.

| Socket | Position | machine-1 | machine-2 | Wire | String |
| --- | --- | --- | --- | --- | --- |
| `gi.string-1.emitter.1` | 0.219, 0.064 | 0.00 / 1.00 / 0.00, 0.31 | 0.84 / 0.12 / 0.04, 0.45 |  | open |
| `gi.string-1.emitter.2` | 0.076, 0.113 | 0.91 / 0.08 / 0.02, 0.32 | 0.92 / 0.06 / 0.02, 0.46 |  | 1 |
| `gi.string-1.emitter.3` | 0.393, 0.108 | 0.44 / 0.56 / 0.00, 0.88 * | 0.68 / 0.30 / 0.02, 0.55 * |  | open |
| `gi.string-1.emitter.4` | 0.114, 0.271 | 0.94 / 0.02 / 0.04, 0.93 | - |  | open |
| `gi.string-1.emitter.7` | 0.124, 0.087 | - | 0.84 / 0.06 / 0.10, 0.51 |  | open |
| `gi.string-1.emitter.8` | 0.406, 0.153 | 0.74 / 0.26 / 0.00, 0.62 * | 0.90 / 0.08 / 0.02, 0.53 |  | open |
| `gi.string-1.emitter.9` | 0.196, 0.303 | 0.89 / 0.10 / 0.01, 0.98 | 0.79 / 0.21 / 0.00, 0.03 * |  | open |
| `gi.string-1.emitter.10` | 0.128, 0.356 | 0.95 / 0.03 / 0.01, 0.92 | 0.82 / 0.17 / 0.01, 0.03 * |  | open |
| `gi.string-1.emitter.11` | 0.291, 0.375 | 0.83 / 0.16 / 0.00, 0.71 | 0.86 / 0.12 / 0.03, 0.27 |  | 1 |
| `gi.string-1.emitter.12` | 0.166, 0.422 | 0.87 / 0.13 / 0.00, 0.63 | 0.94 / 0.05 / 0.01, 0.34 |  | 1 |
| `gi.string-1.emitter.13` | 0.045, 0.459 | 0.91 / 0.07 / 0.02, 0.75 | 0.96 / 0.02 / 0.02, 0.19 |  | 1 |
| `gi.string-2.emitter.4` | 0.590, 0.126 | 0.09 / 0.90 / 0.02, 0.97 | 0.04 / 0.90 / 0.06, 0.92 |  | 2 |
| `gi.string-2.emitter.5` | 0.866, 0.126 | 0.05 / 0.91 / 0.03, 0.80 | 0.12 / 0.85 / 0.03, 0.72 |  | 2 |
| `gi.string-2.emitter.6` | 0.774, 0.126 | 0.07 / 0.92 / 0.01, 0.92 | 0.15 / 0.84 / 0.02, 0.85 |  | 2 |
| `gi.string-2.emitter.7` | 0.682, 0.126 | 0.12 / 0.86 / 0.02, 0.90 | 0.18 / 0.81 / 0.01, 0.86 |  | 2 |
| `gi.string-2.emitter.8` | 0.723, 0.347 | 0.12 / 0.86 / 0.02, 0.50 | 0.00 / 0.92 / 0.08, 0.28 |  | 2 |
| `gi.string-2.emitter.10` | 0.859, 0.410 | 0.08 / 0.89 / 0.03, 0.84 | 0.08 / 0.88 / 0.05, 0.73 | string 2 | 2 |
| `gi.string-2.emitter.12` | 0.929, 0.027 | 0.03 / 0.96 / 0.01, 0.97 | 0.00 / 0.93 / 0.07, 0.96 |  | 2 |
| `gi.string-2.emitter.13` | 0.522, 0.134 | 0.34 / 0.66 / 0.01, 0.92 * | 0.20 / 0.70 / 0.09, 0.41 * |  | open |
| `gi.string-2.emitter.14` | 0.568, 0.151 | 0.34 / 0.63 / 0.03, 0.58 * | 0.13 / 0.83 / 0.04, 0.47 |  | open |
| `gi.string-2.emitter.15` | 0.663, 0.264 | 0.23 / 0.75 / 0.02, 0.25 † | 0.18 / 0.82 / 0.01, 0.73 |  | open |
| `gi.string-2.emitter.16` | 0.815, 0.352 | 0.09 / 0.89 / 0.02, 0.92 | 0.00 / 0.93 / 0.07, 0.63 |  | 2 |
| `gi.string-2.emitter.17` | 0.958, 0.458 | 0.05 / 0.92 / 0.04, 0.83 | 0.05 / 0.89 / 0.06, 0.59 | string 2 | 2 |
| `gi.string-2.emitter.18` | 0.929, 0.501 | 0.07 / 0.87 / 0.06, 0.75 | 0.10 / 0.75 / 0.15, 0.53 | string 2 | 2 |
| `gi.string-3.emitter.1` | 0.051, 0.562 | 0.09 / 0.01 / 0.90, 0.33 | 0.00 / 0.09 / 0.90, 0.26 |  | 3 |
| `gi.string-3.emitter.3` | 0.071, 0.656 | 0.23 / 0.01 / 0.77, 0.29 | 0.02 / 0.10 / 0.88, 0.33 |  | 3 |
| `gi.string-3.emitter.4` | 0.224, 0.816 | 0.01 / 0.00 / 0.98, 0.63 | 0.01 / 0.16 / 0.82, 0.80 |  | 3 |
| `gi.string-3.emitter.5` | 0.148, 0.856 | 0.02 / 0.01 / 0.97, 0.83 | 0.00 / 0.15 / 0.85, 0.95 |  | 3 |
| `gi.string-3.emitter.6` | 0.216, 0.878 | 0.01 / 0.01 / 0.98, 0.77 | 0.00 / 0.15 / 0.85, 0.92 |  | 3 |
| `gi.string-3.emitter.7` | 0.189, 0.775 | 0.01 / 0.01 / 0.98, 0.83 | 0.04 / 0.08 / 0.89, 0.80 |  | 3 |
| `gi.string-3.emitter.8` | 0.725, 0.775 | 0.04 / 0.00 / 0.96, 0.78 | 0.04 / 0.12 / 0.84, 0.16 |  | 3 |
| `gi.string-3.emitter.9` | 0.764, 0.856 | 0.04 / 0.00 / 0.96, 0.64 | 0.01 / 0.09 / 0.90, 0.90 |  | 3 |
| `gi.string-3.emitter.10` | 0.689, 0.816 | 0.03 / 0.00 / 0.97, 0.76 | 0.01 / 0.12 / 0.87, 0.77 |  | 3 |
| `gi.string-3.emitter.11` | 0.697, 0.878 | 0.04 / 0.00 / 0.96, 0.78 | 0.01 / 0.12 / 0.88, 0.88 |  | 3 |
| `gi.string-3.emitter.20` | 0.087, 0.614 | 0.27 / 0.00 / 0.73, 0.03 * | 0.00 / 0.04 / 0.96, 0.02 * |  | open |
| `gi.string-3.emitter.22` | 0.865, 0.618 | 0.09 / 0.00 / 0.90, 0.72 | 0.05 / 0.18 / 0.77, 0.82 |  | 3 |
| `gi.string-3.emitter.26` | 0.852, 0.666 | 0.05 / 0.00 / 0.95, 0.76 | 0.02 / 0.15 / 0.83, 0.57 |  | 3 |

† Exactly on the limit; a small change of the rule loses it, so it is not counted.

The references stand at string 1's emitter 10 (machine-1) and 12 (machine-2), string 2's emitter 17 and string 3's emitter 7. The stretch of machine-2 at 423.3-425.0 s is not used: strings 2 and 3 dim together there (correlation 0.82; at most 0.61 in every stretch used), and the fit cannot tell them apart.

With each limit of the rule varied on its own (amplitude 0.1-0.3, explained part 0.2-0.45, reach 1.2-2.2 inches, 8 or 15 pixels, margin 0.2-0.3) no counted reading changes to another string. Three sockets lose one of their two readings for one or two of the nine values: string 2's emitter 18, which also has its wire, and string 3's emitters 3 and 22.

## Raised parts

Each picture has a camera solved from 30 to 33 points of the playfield: patches of its artwork, lane slots and lane inserts. "overview" is photograph 475e1b47bf78 and "lit" is dc4bd49e22a2 of `playfield-photographs.md`; "video" is a picture from machine-1's recording. They show three machines. A separate reader who saw only the pictures read the bulbs, the gate and the bumper caps; the curator read the hub.

| Part | Pictures | Position | Height in inches | Largest miss in pixels | Result |
| --- | --- | --- | --- | --- | --- |
| right jet bumper, top of its cap | overview, lit | 0.833, 0.217 | 2.7 | 4.9 | 0.008 from Bumper Bumper2 |
| front jet bumper, top of its cap | overview, lit | 0.727, 0.311 | 3.0 | 2.5 | 0.014 from Bumper Bumper3 |
| ramp gate, axle | overview, lit | 0.804, 0.370 | 3.0 | 12.1 | 0.024 from Trigger sw75 |
| race track, middle of the hub ring | overview, lit, video | 0.735, 0.086 | 5.6 | 15.2 | confirmed |
| left fixture, left bulb | overview, video | 0.437, 0.186 | 4.7 | 1.2 | confirmed |
| left fixture, right bulb | overview, lit, video | 0.511, 0.193 | 6.7 | 48.5 | open: the sockets swivel, and the pictures miss one place by more than the limit of 20 pixels |
| right fixture, left bulb | overview, lit, video | 0.876, 0.218 | 5.8 | 6.3 | open: the controls do not enclose it |
| right fixture, right bulb | overview, lit, video | 0.937, 0.187 | 5.8 | 6.5 | open: the controls do not enclose it |

The bumper caps and the gate test the cameras: they were not used to solve them, and they come out within 0.03 of the table's bumpers and of its trigger for switch 75. The handbook's callout 18 ends 0.021 from the hub.
