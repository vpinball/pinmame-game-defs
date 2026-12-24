# Twilight Zone: the playfield G.I. on production machines

Read from the retained folder `external:pinmame-review-artifacts/twilight-zone-1993/playfield-gi-2026-12-24/`, whose README
gives every file's address or origin. The pictures come from the Pinside topic
`imagine-if-you-will-a-twilight-zone-playfield-swap`: post 20 is the factory-wired underside of a production machine, post 77
the same harness on the new playfield, post 84 its gumball stack taken out, post 114 the finished machine. One picture of
another machine's underside comes from post 7991587. A second reader, who saw only the pictures and was told nothing about
the strings, the table or the coordinates, read the sockets and the wires at them (`socket-reads.json`).

## The openings of a bare playfield

A flat scan of a bare factory playfield (part tag 36-50020, 23.0 in wide, resized to 3454 x 6906 px) shows 36 dark openings
of a G.I. socket's size, 66 to 80 px or about half an inch. `find_holes.py` lists them without knowing the table. 28 hold a
G.I. socket: 24 lie under the retained 2.4.5 table's emitters and four more stand at the rear left. The other eight:

| Part | Centre, px | Size, px |
| --- | --- | --- |
| right ramp diverter shaft | (895.0, 1361.5) | 73 x 72 |
| upper left flipper shaft | (967.5, 2211.0) | 74 x 69 |
| upper right flipper shaft | (2745.0, 3676.0) | 73 x 73 |
| right slingshot, upper leaf-switch hole | (2409.5, 4879.5) | 74 x 72 |
| left slingshot, upper leaf-switch hole | (942.0, 4888.0) | 73 x 73 |
| right slingshot, lower leaf-switch hole | (2305.5, 5164.5) | 74 x 74 |
| left slingshot, lower leaf-switch hole | (1047.5, 5169.5) | 74 x 72 |
| trough, beyond the playfield's front edge line | (1786.0, 6810.5) | 75 x 72 |

An owner who looked under the main playfield counted the same 28 G.I. positions, and another places one more bulb on the top
layer of the gumball stack (`pinside-tz-gi-guide.md`).

## Which string each bulb is on

Page 3-33 of the manual gives string 01 (public 0) the brown and white-brown wires and string 05 (public 4) the violet and
white-violet ones. Each string reaches the playfield as that pair, soldered to a few sockets; from there thin plain yellow
jumpers run to the neighbours. The jumpers' colour names no string, so each bulb is followed back to a socket where a pair ends.

`1.9` is `gi.string-1.emitter.9`. "Feed": the string's own wires end on the socket. "Jumper": a jumper is followed to the
bulb in the next column. "Hidden join": a jumper runs that way, but the joint or part of the run cannot be seen.

| Bulb | Basis | From | Seen on | What it shows |
| --- | --- | --- | --- | --- |
| 1.1 | jumper | 1.3 | post 77 (190), post 20 (050) | One of the two jumpers that run down from emitter 3 ends here; another joins it to emitter 2. |
| 1.2 | jumper | 1.1 | post 77 (190), post 20 (050) | A jumper loops between the two neighbouring sockets. |
| 1.3 | feed, joint hidden |  | post 77 (190) | A brown wire comes from the harness to the upper-left lug; its striped partner cannot be made out. Beside it: brown is the solid colour of string 1 alone, and every other wire at the socket is a plain yellow jumper to emitters 1 and 2. |
| 1.4 | feed |  | post 20 (052) | A thin brown wire ends on the right lug (read with medium confidence) and a pale wire, possibly with a brown stripe, on the lower lug (medium to low), both from the harness. |
| 1.5 | jumper, joint hidden | 1.4 | post 20 (052) | The jumpers of emitters 4 and 5 meet in one cluster between the two sockets, an inch apart. Beside it: the brown pair at emitter 4 is the only heavy G.I. pair at these three sockets; both retained tables light it with the left-hand string. |
| 1.6 | jumper, joint hidden | 1.4 | post 20 (052), post 77 (188) | A jumper pair, one from each lug, runs from emitter 6 into the cluster at emitters 4 and 5. Beside it: the brown pair at emitter 4 is the only heavy G.I. pair at these three sockets; both retained tables light it with the left-hand string. |
| 1.7 | hidden join | 1.11 | post 77 (187), post 77 (186) | One jumper leaves its right lug and goes behind the top harness towards emitter 11; the joint is hidden. Beside it: the brown and white-brown pair at emitter 11 is the only heavy G.I. pair in this corner; no jumper from another string comes near: the nearest socket of the other string stands beyond the flippers. |
| 1.8 | jumper | 1.9 | post 77 (187), post 77 (186) | Two jumpers join its lugs to those of emitter 9. |
| 1.9 | jumper | 1.10 | post 77 (187), post 77 (186) | A jumper runs from the upper lug down and left to emitter 10. |
| 1.10 | jumper | 1.11 | post 77 (187), post 20 (049) | Two jumpers from each lug lead left to emitter 11 and on. |
| 1.11 | feed |  | post 77 (187), post 20 (049), post 77 (186) | A pale wire with a brown stripe ends on the lower lug and goes into the harness; a thin brown wire from the harness appears to end at the socket too (read with low confidence). |
| 1.12 | jumper | 1.6 | post 77 (188) | Two long jumpers come down from emitter 6; they end in the knot at this socket. |
| 1.13 | jumper | 1.12 | post 77 (188) | A jumper runs from its lower-left lug to emitter 12. |
| 1.14 | jumper | 1.13 | post 77 (188) | Two jumpers run to emitter 13. |
| 1.15 | jumper | 1.14 | post 77 (188) | Two jumpers run to emitter 14 and nowhere else: the end of the chain. |
| 1.16 | feed, joint hidden |  | post 84 (205), post 84 (206), post 77 (188) | Its black socket between the middle and top plastics has a brown and a pale wire of its own, which leave the stack in a two-pin connector; the playfield side of that connector, with a brown wire, waits at the opening in front of the stack. Beside it: brown is the solid colour of string 1 alone; neither the bulb's own wires nor the waiting connector shows violet, the other playfield string's colour. |
| 5.1 | hidden join | 5.3 | post 20 (047), second machine | The jumpers of emitters 1 and 11 form one bunch that runs towards emitter 3; the joint is under the harness. Beside it: emitter 3 is the nearest feed and has jumpers leading into the same harness; both retained tables light it with the right-hand string. |
| 5.2 | hidden join | 5.3 | post 20 (058) | Of its two jumpers one runs up past emitter 3 into the harness and one goes behind a metal bar; the joints are hidden. Beside it: emitter 3 is the only other socket at this harness branch, a violet wire ends on it and its own jumpers go into the same harness; both retained tables light it with the right-hand string. |
| 5.3 | feed, joint hidden |  | post 20 (058) | A violet wire reaches the left lug (read with low to medium confidence); one jumper from each lug goes into the harness. Beside it: of the G.I. strings only 5 has violet, and a lamp socket takes no other circuit's wire; both retained tables light it with the right-hand string. |
| 5.4 | jumper | 5.5 | post 20 (053), post 20 (057) | A jumper runs from its lower lug to emitter 5. |
| 5.5 | jumper | 5.6 | post 20 (053), post 20 (057) | A jumper arches from its lower lug to emitter 6. |
| 5.6 | jumper | 5.7 | post 20 (053), post 20 (057) | A jumper joins the two neighbouring sockets. |
| 5.7 | feed |  | post 20 (055), post 20 (057), post 20 (053) | Pairs of violet and white-violet wires come from the harness to its lower lug. |
| 5.8 | jumper | 5.7 | post 20 (055), post 20 (057) | Two jumpers run down from emitter 8 to the row at the rear edge. |
| 5.9 | jumper | 5.8 | post 20 (057) | A jumper runs from under the white connector down to emitter 8. |
| 5.10 | hidden join | 5.13 | post 77 (186), post 20 (046) | Emitter 13 carries a second jumper pair, which runs behind the harness strut to where emitter 10 sits; its lugs are hidden. Beside it: no other G.I. socket lies behind the strut or within its reach; both retained tables light it with the right-hand string. |
| 5.11 | hidden join | 5.1 | post 20 (047), second machine | One wire from each lug joins the bunch of emitter 1. Beside it: the two sockets stand an inch apart and share the bunch; the retained 2.4.5 table lights it with the right-hand string; the 2020 table has no light there. |
| 5.12 | feed |  | post 20 (046), post 77 (186) | A violet wire ends on the upper lug (read with medium confidence) and a pale one on the lower lug (medium to low), both from the harness. |
| 5.13 | jumper | 5.12 | post 77 (186), post 20 (046) | Two big jumper loops join the two sockets. |

`tools/seeds/bally/twilight-zone-1993-gi-traces.json` holds these rows with the pixels read.

## The bulb in the gumball stack

Pictures 205 and 206 show a black lamp socket between the stack's middle and top plastics, with its bulb. The stack is a
pile of three clear plastics: 31-1765-26 at the bottom, a middle one with the same holes, and 31-1765-3 on top.
`locate_gumball_bulb.py` solves the cameras of four pictures (204, 206, 207 and 275) against flat scans of these plastics.
Pictures 206 and 275 show the bulb, from two directions. It stands at (461.5, 354.9) in the lower
plastic's frame of 150 px to the inch, 1.8 in above it. The lower plastic's front spacer hole (617.75, 1037.25)
stands on the playfield post at (559, 1082) of the scan, which puts the bulb at (0.1166, 0.0579) of the playfield. The middle
plastic's right spacer hole then falls about 10 px from the other post, near (334, 500). Most readings return within 10 px,
the worst within 38; leaving any one out moves the bulb by at most 0.004.

## The street lamp on the mini-playfield

Picture 278 (post 114) shows the lit machine from the front. The underside of the stock street lamp's hood is mirrored in the
plastic below it, with two separate bulbs. The second reader found both bulb shapes with high confidence and called the
upper one lit (high) and the lower one probably dark (low to medium); something unclear at the right edge kept them from
excluding a third. An owner ("Only two in the 'upper playfield', in the street lamp") and a vendor's kit ("2 Warm Flex 555s
(Street light)") count two.
