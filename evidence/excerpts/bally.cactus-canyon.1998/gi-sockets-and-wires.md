# Cactus Canyon (Bally 1998): playfield general illumination sockets and their wires

Read from three photographs of wired undersides in Pinside sale advertisements, retained under
`external:pinmame-review-artifacts/cactus-canyon-1998/bare-board-and-photographs` (`provenance.json` lists each file with its
page, address and time). A photograph is named by its advertisement and picture number: `pinside-ad-146093-10.jpg`,
`pinside-ad-198580-16.jpg` and `pinside-ad-113701-4.jpg`. `reads/` holds enlarged crops of the feeds.

The manual's wiring page (printed 2-42, see `general-illumination.md`) names the string wires: string 1 white-brown
from J105-1, string 2 white-orange from J105-2, string 3 white-yellow from J105-3. These wires and their plain-coloured
partners are thick. From the socket where they end, thin jumpers, most of them yellow, run on to the next sockets; a jumper
names no string.

- **Left group: string 2.** The thick orange and white-orange pair ends at hole 34, and thick orange wires at hole 58, on
  both 146093 and 198580. Jumpers link hole 34 to 35, 40, 42 and 46, and hole 58 to 66, 74 and 76.
- **Right group: string 1.** The thick brown and white-brown pair ends at hole 36 on both pictures, and thick brown wires
  end at hole 59 on 198580. Jumpers link hole 36 to the sockets beside it and on to 45 and 49. The way from hole 59 to 65,
  75 and 77 passes under the metal rail and is seen only in part.
- **Rear group: string 3.** The white-yellow pair ends at the sockets of holes 1 and 8.
- No orange wire was seen at a right-hand socket and no brown one at a left-hand socket.

The retained table lights the left group with string 1 and the right group with string 2. Two of its lights, at
(0.126, 0.909) and (0.773, 0.910), stand under the apron where the bare board has no lamp hole; no underside shows a socket
there. Hole 37 carries a socket on 146093 but has no light in the table.

"Hole" is the name in the photograph register (`tools/seeds/bally/cactus-canyon-1998-photo-register.json`); positions are
normalized. A placement ID keeps the number of the string under which its bulb was first published.

| Printed string | Hole | Placement | Position | Place | Wires at the socket | Socket seen on |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | 67 | `gi.string-2.emitter.1` | 0.691, 0.764 | Right slingshot, front inner | Thin jumpers | 113701-4, 146093-10 |
| 1 | 77 | `gi.string-2.emitter.2` | 0.698, 0.824 | Right slingshot, front | Thin jumpers | 146093-10, 198580-16 |
| 1 | 59 | `gi.string-2.emitter.3` | 0.720, 0.723 | Right slingshot, rear | Brown on 198580; yellow jumpers leave | 113701-4, 146093-10, 198580-16 |
| 1 | 75 | `gi.string-2.emitter.4` | 0.772, 0.802 | Right, between return lane and slingshot | Thin jumpers | 198580-16 |
| 1 | 39 | `gi.string-2.emitter.6` | 0.846, 0.501 | Right, behind the right standups | Thin jumpers | 113701-4 |
| 1 | 36 | `gi.string-2.emitter.7` | 0.854, 0.458 | Right, beside the right ramp, rear | Brown and white-brown on 146093 and 198580; yellow jumpers leave | 113701-4, 198580-16 |
| 1 | 41 | `gi.string-2.emitter.8` | 0.873, 0.536 | Right, between the right standups | Thin jumpers | 198580-16 |
| 1 | 83a | `gi.string-2.emitter.9` | 0.889, 0.419 | Right edge, beside the right loop | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 1 | 65 | `gi.string-2.emitter.10` | 0.894, 0.762 | Right outlane, top | Thin jumpers | 146093-10 |
| 1 | 49 | `gi.string-2.emitter.11` | 0.894, 0.670 | Right edge, behind the outlane | Thin jumpers | 146093-10, 198580-16 |
| 1 | 45 | `gi.string-2.emitter.12` | 0.895, 0.593 | Right edge, in front of the standups | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 1 | 37 | `gi.string-1.emitter.11` | 0.955, 0.476 | Right edge, under the train rail | Thin jumpers | 146093-10 |
| 2 | 34 | `gi.string-1.emitter.1` | 0.064, 0.401 | Left edge, behind the combo insert | Orange and white-orange on 146093 and 198580; yellow jumpers leave | 146093-10 |
| 2 | 46 | `gi.string-1.emitter.2` | 0.068, 0.607 | Left edge, behind the outlane | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 2 | 35 | `gi.string-1.emitter.3` | 0.096, 0.454 | Left edge, beside the left loop | Thin jumpers | 113701-4, 146093-10 |
| 2 | 42 | `gi.string-1.emitter.4` | 0.115, 0.560 | Left, beside the left standups | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 2 | 40 | `gi.string-1.emitter.6` | 0.129, 0.504 | Left, behind the left standups | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 2 | 74 | `gi.string-1.emitter.7` | 0.138, 0.802 | Left, between return lane and slingshot | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 2 | 58 | `gi.string-1.emitter.8` | 0.187, 0.722 | Left slingshot, rear | Orange on 146093 and 198580; yellow jumpers leave | 146093-10, 198580-16 |
| 2 | 76 | `gi.string-1.emitter.9` | 0.212, 0.824 | Left slingshot, front | Thin jumpers | 146093-10 |
| 2 | 66 | `gi.string-1.emitter.10` | 0.216, 0.764 | Left slingshot, front inner | Thin jumpers | 113701-4, 146093-10 |
| 3 | 8 | `gi.string-3.emitter.1` | 0.115, 0.100 | Rear left, beside the left loop gate | White-yellow and yellow on 146093 | 146093-10 |
| 3 | 0 | `gi.string-3.emitter.2` | 0.135, 0.009 | Left rear corner | Thin jumpers | 113701-4 |
| 3 | 14 | `gi.string-3.emitter.3` | 0.133, 0.125 | Rear left, in front of hole 8 | No underside shows it | - |
| 3 | 28 | `gi.string-3.emitter.4` | 0.133, 0.256 | Left loop, outer | Thin jumpers | 146093-10, 198580-16 |
| 3 | 27 | `gi.string-3.emitter.6` | 0.202, 0.251 | Left loop, inner | Thin jumpers | 113701-4, 146093-10, 198580-16 |
| 3 | 5 | `gi.string-3.emitter.7` | 0.230, 0.063 | Rear, first lane post | Covered by the lane switch and its wires | 113701-4 |
| 3 | 6 | `gi.string-3.emitter.8` | 0.327, 0.064 | Rear, second lane post | No underside shows it | - |
| 3 | 19 | `gi.string-3.emitter.10` | 0.423, 0.179 | Behind the mine, under the center ramp | Covered by the main harness | 113701-4 |
| 3 | 13 | `gi.string-3.emitter.11` | 0.476, 0.124 | Rear, left of the saloon | No underside shows it | - |
| 3 | 1 | `gi.string-3.emitter.12` | 0.767, 0.021 | Rear, right of the saloon | White-yellow and yellow on 146093 | 113701-4, 146093-10, 198580-16 |
| 3 | 4 | `gi.string-3.emitter.13` | 0.852, 0.047 | Rear, right ramp | Thin jumpers | 113701-4, 146093-10 |
| 3 | 7 | `gi.string-3.emitter.14` | 0.922, 0.076 | Right rear corner | Thin jumpers | 113701-4, 146093-10 |
| 3 | 23 | `gi.string-3.emitter.15` | 0.925, 0.219 | Right edge, beside the reed switch | Thin jumpers | 146093-10, 198580-16 |
| 3 | 15 | `gi.string-3.emitter.16` | 0.934, 0.127 | Right edge, rear | Thin jumpers | 113701-4, 146093-10, 198580-16 |

Holes 6, 13 and 14 are lamp holes of the bare board in which no underside shows a socket: a gate coil, the harness and the
jet bumper brackets cover them. From above, pictures of two machines (105034-9 and
both of 70375) show light in the post at hole 6.

The two jet bumpers carry a #555 bulb each (printed 2-18). Their sockets sit on the bumper bodies, and no picture shows
their wires.

## Not placed

The back panel assembly A-22301 lists seven sockets A-17826 with bulbs (printed 2-32) that light the panel from behind.
Pictures of lit machines show the glow of some of them, but not the same number on every picture, and none shows the panel's
back.
