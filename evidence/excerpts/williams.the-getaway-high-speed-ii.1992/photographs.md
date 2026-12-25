# The Getaway: High Speed II — owner photographs

Read by eye from photographs that are retained but not redistributed.

## Pinside post 8353865, underside of a raised playfield (`pinside-underside-8353865/`)

The apron end is at the top of these pictures; left and right are as the player sees them.

`1-0896fa9d465b.jpg`, the lower third:

- Ball trough: microswitch bodies stand on the plate over the long trough slot and at its left end, near the
  right side of the picture. The lever of one microswitch turns into the slot near its closed end (about
  1378,468), the lever of the other from the opposite side (about 1452,510, second reading 1440,511).
- Left guide plate: a large bayonet socket with a diode, a dark and a red wire sits in the upper, outer
  hole (picture about 615,765). A small socket with yellow wires sits in the lower, inner hole (about
  700,695).
- Right guide plate: a large bayonet socket with a blue-grey wire sits in the upper, outer hole (about
  1410,750). A small socket with orange and white-orange wires sits in the lower, inner hole (about
  1315,690).
- Right of the lamp board, a small socket with brown and white-brown wires (about 1325,860).
- A wedge lamp lies across the Free Ride window (about 1050,695).

`3-41456cfb726f.jpg`, the upper half:

- Large bayonet sockets at the left edge (about 410,490) and at the right edge (about 1590,960, with a
  dark, a blue-violet and a red wire).
- Between the sockets, long runs are plain yellow from socket to socket, so most small sockets do not
  show which G.I. string feeds them.

## Owner photographs and posts (`owner-photographs-2026-12-24/`)

- `4309486-3459e4cc1836.jpg`, a whole underside with a new playfield: two like microswitches on opposite sides
  of the ball-trough slot, both with a yellow wire. One has a white-blue wire; its lever enters the slot at
  421,1673 (second reading 420,1673). The other has a white-violet wire; its lever enters at 350,1621 (350,1626).
  The straight rod of a separate leaf switch ends in the wide part of the slot at 296,1583 (both readings).
- `2619607-64e12a5e5bf8.jpg`, another machine's trough: the same two levers at 425,1632 (427,1632) and
  350,1567 (352,1571).
- `7927231-09bbff268cdd.jpeg` and `7974677-8249fc5df053.jpeg`, one machine from the front: a framed sign over the
  left ramp. Left lens yellow, printed SUPER CHARGER; right lens red, printed RED LINE MANIA.
- `2619607-c1864af503ec.jpg`, a whole underside. `2630434-ea003332abca.jpg` and `2630434-701219b36e92.jpg` show
  the same machine from above with one G.I. string dead, `2665687-36e2a847244b.jpg` with both working. The pictures
  overlap too little and the room light is too strong to give each bulb its string.

G.I. sockets, each read twice, the second time without sight of the first reading. Places are holes of the bare
playfield:

| Place | Wires on the lugs | Machines |
| --- | --- | --- |
| (0.6881, 0.8212), right guide plate | heavy orange, heavy white-orange | 8353865 and 2619607 |
| (0.0817, 0.4386), inside the left lane | heavy orange, thin yellow; heavy white-orange beside them | 8353865 |
| (0.6948, 0.7625), beside the lower lamp board | heavy brown, heavy white-brown | 8353865 |

At the other sockets the second reading found thin yellow wires only, or could not see the lugs. The yellow
wires run under the harness and could not be followed from socket to socket. In the rear left group of four
sockets the heavy pairs sit on different sockets on different machines.

Posts of the club topic, word for word (`posts.json`):

- 8844550: "The left flasher in the "supercharger" (speed loop) is in with "left ramp". Test menu, test flashers,
  #21. The middle flasher is test #18 labeled supercharger. And the right flasher is test #23 labeled flipper."
- 2765609, a flasher stuck on: "it appears to be #21 Left ramp flasher(s) but I have issues in 3 locations- The
  flasher under the Supercharger ramp The flasher in the upper left GI The far left flasher on the Supercharger".
- 3477075: "the center flasher which is referred to as "supercharger" in menu. This flasher blinks everytime the
  ball makes a SC loop."

## Multiball light show in gameplay videos (`gameplay-video-2026-12-24/`)

Four owners' machines at the moment multiball starts ("SHOOT THE SUPERCHARGER" on the display), where the ROM blinks
G.I. strings 1 and 2 against each other. The frames are retained with their media times.

| Name | Video | Seconds | Picture |
| --- | --- | --- | --- |
| machine-1 | https://www.youtube.com/watch?v=ifnWpgBrEN8 | 222.0-229.0 | from the player's end |
| machine-2 | https://www.youtube.com/watch?v=pobyDrpwGjc | 305.8-310.35 | two clip-on spotlights at the slingshots |
| machine-3 | https://www.youtube.com/watch?v=Kz7PDfH49fA | 185.6-191.4 | low, from the player's end |
| machine-4 | https://www.youtube.com/watch?v=vBFwToTjWy4 | 114.2-119.4 | from above |

First dark moment of string 2, then of string 1: 79.602 s and 79.727 s in the harness run of gw_l5; 222.665 s and
222.790 s on machine-1; 186.117 s and 186.209 s on machine-3; 114.761 s and 114.891 s on machine-4. The recording
of machine-2 starts after the first blink.

Share of string 1 in the light around each socket hole, and the part of that area the two strings light clearly.
Computed by `tools/gi_video.py`; "open" means that the rule in the seed names no string.
Machine-3 takes no part in the last column: it reads the traced socket left-lane-middle as string 1 although string
2's wires end there. Machine-2 takes no part at the four slingshot sockets, which its spotlights light.

| Socket | Position | machine-1 | machine-2 | machine-3 | machine-4 | String |
| --- | --- | --- | --- | --- | --- | --- |
| jet-left | 0.3381, 0.2235 | 0.82 / 0.70 | 0.99 / 0.83 | 0.77 / 0.51 | 0.99 / 0.59 | 1 |
| jet-lower | 0.5134, 0.2733 | 0.92 / 0.91 | 0.01 / 0.35 | 0.09 / 0.61 | 0.12 / 0.13 | open |
| jet-right | 0.5242, 0.1816 | 0.86 / 0.98 | 0.99 / 0.96 | 0.47 / 0.27 | 0.97 / 0.75 | 1 |
| left-guide | 0.2139, 0.8213 | 0.97 / 0.08 | 0.94 / 0.27 | 0.85 / 0.45 | 0.70 / 0.30 | 1 |
| left-lane-front | 0.0822, 0.5372 | - | 0.04 / 0.39 | 0.10 / 0.32 | 0.16 / 0.65 | 2 |
| left-lane-inner | 0.1186, 0.4833 | - | 0.84 / 0.38 | 0.81 / 0.38 | 0.87 / 0.18 | 1 |
| left-lane-middle | 0.0817, 0.4386 | - | 0.00 / 0.53 | 0.85 / 0.31 | 0.26 / 0.55 | 2 |
| left-lane-rear | 0.0482, 0.3885 | - | 0.86 / 0.34 | 0.71 / 0.18 | 0.96 / 0.31 | 1 |
| left-orbit | 0.1528, 0.2783 | - | 0.00 / 0.30 | 0.02 / 0.26 | 0.14 / 0.30 | 2 |
| left-sling-lower | 0.2108, 0.7626 | 0.00 / 0.03 | 0.98 / 0.82 | 0.19 / 0.50 | 0.10 / 0.37 | open |
| left-sling-upper | 0.1729, 0.7015 | - | 0.94 / 0.38 | 0.82 / 0.26 | - | open |
| middle-bank | 0.4443, 0.2964 | 0.93 / 0.97 | 0.16 / 0.12 | 0.22 / 0.71 | 0.07 / 0.09 | open |
| ramp-sign | 0.2727, 0.3616 | - | - | 0.55 / 0.06 | 0.66 / 0.06 | open |
| rear-left-back | 0.2387, 0.1749 | - | 0.07 / 0.15 | - | 0.35 / 0.17 | open |
| rear-left-front | 0.2423, 0.228 | - | 0.79 / 0.24 | 0.54 / 0.46 | 0.52 / 0.07 | open |
| rear-left-inner | 0.2856, 0.1851 | - | 0.67 / 0.70 | 0.95 / 0.74 | 0.45 / 0.72 | open |
| rear-left-middle | 0.2492, 0.2052 | - | 0.65 / 0.34 | 0.54 / 0.52 | 0.41 / 0.55 | open |
| rear-right-1 | 0.6577, 0.1136 | 0.94 / 0.72 | 1.00 / 0.86 | 0.85 / 0.92 | 0.56 / 0.13 | 1 |
| rear-right-2 | 0.7057, 0.1066 | 0.64 / 0.59 | 0.96 / 0.80 | 0.91 / 0.47 | 0.74 / 0.31 | open |
| rear-right-3 | 0.7263, 0.1303 | 0.69 / 0.74 | 0.21 / 0.37 | 0.97 / 0.45 | 0.26 / 0.38 | open |
| rear-right-edge | 0.867, 0.1317 | 0.22 / 0.24 | - | 0.55 / 0.40 | 0.17 / 0.15 | open |
| rear-right-inner | 0.7325, 0.1765 | 0.66 / 0.37 | 0.11 / 0.21 | 0.92 / 0.52 | 0.36 / 0.08 | open |
| right-bank-front | 0.883, 0.6248 | 0.15 / 0.16 | 0.99 / 0.35 | 0.88 / 0.75 | 0.52 / 0.11 | open |
| right-bank-middle | 0.8737, 0.6005 | 0.15 / 0.34 | 0.96 / 0.37 | 0.78 / 0.41 | 0.35 / 0.14 | open |
| right-bank-rear | 0.8247, 0.5673 | 0.41 / 0.20 | 0.99 / 0.65 | 0.90 / 0.65 | 0.96 / 0.05 | open |
| right-edge-front | 0.9464, 0.422 | - | 0.49 / 0.19 | 0.61 / 0.07 | 0.37 / 0.08 | open |
| right-edge-rear | 0.9459, 0.3882 | - | 0.99 / 0.33 | 0.85 / 0.48 | 0.92 / 0.13 | 1 |
| right-guide | 0.6881, 0.8213 | 0.08 / 0.35 | 0.06 / 0.39 | 0.38 / 0.65 | 0.13 / 0.39 | 2 |
| right-ramp-front | 0.799, 0.2992 | 0.03 / 0.37 | 0.44 / 0.28 | 0.89 / 0.58 | 0.38 / 0.17 | 2 |
| right-ramp-rear | 0.8165, 0.2703 | 1.00 / 0.22 | 0.93 / 0.11 | 0.96 / 0.55 | 1.00 / 0.26 | 1 |
| right-sling-lower | 0.6948, 0.7625 | 0.84 / 0.43 | 1.00 / 0.74 | 0.98 / 0.85 | 0.99 / 0.22 | 1 |
| right-sling-upper | 0.7312, 0.7011 | 0.19 / 0.09 | 0.53 / 0.37 | 0.53 / 0.05 | 0.17 / 0.20 | 2 |

Photographs in the same folder:

- `2683397-546e5f3558f6.jpg`, a whole underside. Left of the jet bumpers the heavy orange pair goes to the front
  socket (0.2423, 0.2280), the heavy brown and white-brown to the rear one (0.2387, 0.1749). The hole at
  (0.867, 0.1317) is empty.
- `4309486-461cae92ea04.jpg`, another machine, whose parts were moved to a new playfield, so its wiring says nothing about
  production: orange and white-orange on the front socket, brown and white-brown on the inner one (0.2856, 0.1851), thin
  yellow on the other two.
- Post 8353865's machine: heavy brown on the front socket; heavy orange probably on the rear one.
- `2612526-dc8c7c416652.jpg`, a stripped playfield: a bulb stands in the middle of each jet bumper.

## Undersides in sale advertisements (`market-photographs-2026-12-25/`)

Nineteen machines, named by the number of the advertisement (3061442 is a forum post). `readings.json` holds the readings
made from crops with neutral names. A wire counts where no reading disagrees on its colour or its socket. "Probable" includes wires
that one reading gives and the other could not tell: 74312, the back socket on 41254 and the inner one on 72683.

The front socket of the group left of the jet bumpers (0.2423, 0.2280):

| Heavy wires | Clear | Probable |
| --- | --- | --- |
| brown (string 1) | 49763, 52393, 65185, 72683, 41254 and post 8353865 | 65351, 74239, 74312, 41176 |
| orange (string 2) | 3061442 | post 2683397 |

Not readable: 41747, 42997, 50656, 53389, 67029, 31473, and 69906, whose pair one reading calls orange-brown and the other
red-brown. The other three sockets of the group:

| Socket | String 1 | String 2 |
| --- | --- | --- |
| back (0.2387, 0.1749) | post 2683397 clear, 52393 probable | post 8353865 and 41254 probable |
| middle (0.2492, 0.2052) | 69906 probable | 49763 and post 8353865 probable |
| inner (0.2856, 0.1851) | 69906 probable | 49763 and 72683 probable |

On several machines a heavy white pair ends beside the middle socket; its lug may belong to the front socket, so it is
not counted.

Other sockets:

| Place | Heavy wires on the lugs | Machines |
| --- | --- | --- |
| (0.7990, 0.2992), in front of the right ramp | two white-orange, read twice | 49763, 64786, 65351 |
| (0.2108, 0.7626), left slingshot, lower bulb | orange and white-orange | 72683 |
| the same socket | brown | 41176 |

A yellow label "INSPECTED BY W. SEGARRA" is on 69906 (`69906-d33f7031aad9.jpg`) and on 41176 (`41176-63ad1fe78e89.jpg`),
"INSPECTED BY A. ROMERO" on 64786 (`64786-65d267d87316.jpg`).

## Pinside machine gallery (`pinside-gallery/`)

- `d38bc70e4e10.jpg`: the Supercharger with its cover folded open. Three yellow-wrapped coils stand in a
  row along the tray, each around the ball path. No motor or wheel is visible.
- `cfdb89570506.jpg`: a whole playfield. Three red domes stand in a row on the Supercharger cover, and the
  yellow traffic light stands at the right.
