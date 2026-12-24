# The Party Zone (Bally 1991) — playfield general illumination sockets, their wires and their bulbs

Read from photographs in Pinside sale advertisements, retained under
`external:pinmame-review-artifacts/the-party-zone-1991/photographs` (`provenance.json` lists each file with its page,
time and SHA-256). A photograph is named here by its advertisement and picture number. The wires were read on ten
pictures of eight wired undersides, and the bulbs on the stripped playfield of advertisement 148078, by readers who
had the hole numbers but no table data; `reads/` keeps their notes.

The manual's wiring page (p. 3-9) names the harness wires, and the ROM's own T.6 test names the strings: Brown and
White-Brown are `GI 0 RED ILLUM.`, Orange and White-Orange `GI 1 LEFT PFLD ILLUM.`, Yellow and White-Yellow `GI 2 RT.
PFLD ILLUM.` Those wires are thick. A socket without a thick wire is fed from a neighbour by thin plain jumpers, whose
colour names no string. The red string carries red bulbs, so on a machine with its original bulbs the colour of the
glass tells string 0 from the other two.

"Hole" is the name that the bulb's hole carries in the photograph register
(`tools/seeds/bally/the-party-zone-1991-photo-register.json`); positions are there and in the definition. Four
published placement IDs carry the number of the string that the retained table had their bulb in: `gi.1.05`, `gi.1.06`
and `gi.2.06` are bulbs of string 0.

## One row per bulb

| String | Hole | Placement | Place | Wires at the socket | Bulb on the stripped playfield | Underside photographs |
| ---: | ---: | --- | --- | --- | --- | --- |
| 0 | 2 | `gi.0.01` | Left rear corner, inner | Brown and White-Brown | red (148078-11, 201745-20) | 173190-41, 147520-17 |
| 0 | 5 | `gi.2.06` | Right rear corner, outer | Brown and White-Brown | red (201745-20) | 147520-17, 141072-27, 173190-41, 201745-20 |
| 0 | 12 | `gi.1.05` | Left edge, beside the dummy lane, front | No heavy wire made out | red (148078-11, 148078-27) | - |
| 0 | 13 | `gi.1.06` | Left of the left jet bumper, front | Covered by a leaf switch and its wires | red (148078-02, 148078-11, 148078-27) | - |
| 0 | 16 | `gi.0.02` | Left, beside the ramp entrance, rear | Jumpers only | red (148078-11, 148078-27, 148078-50) | 147520-17, 141072-27 |
| 0 | 17 | `gi.0.03` | Right of the right jet bumper | White-Brown | red (148078-03) | 173190-41, 201745-21 |
| 0 | 21 | `gi.0.04` | Behind the HA targets | Jumpers only | red (148078-03, 148078-05) | - |
| 0 | 25 | `gi.0.05` | Right, behind the lane guide, rear | One picture shows yellow wires at the holes 25 and 26 and does not separate them; the red bulb decides | red (148078-09) | 108223-17 |
| 0 | 29 | `gi.0.06` | Left, second of five | Brown and White-Brown | red (148078-27, 148078-46, 148078-50) | 201745-22, 173190-41 |
| 0 | 33 | `gi.0.07` | Right edge, middle, rear | Brown, looped past hole 35; a short link to hole 35 on one picture | hidden; a red and a white one peek out beside it | 147520-17 |
| 0 | 37 | `gi.0.08` | Left edge, beside the left bank | Jumpers only, to hole 40 | red (148078-46, 148078-50) | 173190-41, 149202-18 |
| 0 | 39 | `gi.0.09` | Right of the right bank | Jumpers only, to hole 41 | red (148078-09, 148078-23, 148078-46) | 147520-17, 141072-27, 173190-41, 149202-18, 127601-34 |
| 0 | 40 | `gi.0.10` | Left edge, in front of the left bank | Jumpers only, to hole 37; a thin wire that runs on towards hole 46 was read as a jumper on two pictures | red (148078-46) | 173190-41, 149202-18 |
| 0 | 41 | `gi.0.11` | Right edge, in front of the right bank, rear | Brown and White-Brown; jumpers leave to hole 39 | red (148078-09, 148078-23, 148078-46) | 173190-41, 108223-17, 127601-34, 141072-27, 201745-21 |
| 0 | 44 | `gi.0.12` | Left edge, behind the outlane, rear | Brown and White-Brown | hidden | 127601-34, 108223-17, 147520-17, 173190-41 |
| 0 | 47 | `gi.0.13` | Right, behind the return lane, inner | Brown pair on three pictures, jumpers only on the others | red (148078-09, 148078-23, 148078-41) | 147520-17, 201745-21, 127601-34 |
| 0 | 51 | `gi.0.14` | Right slingshot, rear, outer | Brown and White-Brown | red (148078-23, 148078-41, 148078-46) | 108223-17, 147520-17, 141072-27, 173190-41 |
| 0 | 52 | `gi.0.15` | Left slingshot, rear, outer | No wire read; the red bulb decides | red (148078-41, 148078-46) | - |
| 1 | 1 | `gi.1.07` | Left rear corner, outer | No wire read; the socket is behind a coil bracket | white (148078-11) | - |
| 1 | 6 | `gi.1.12` | Rear, left of lane B | Jumpers only, to hole 7 | hidden | 147520-17 |
| 1 | 7 | `gi.1.13` | Rear, between lanes B and O | Jumpers only, to hole 6 | white (148078-11, 148078-27) | 147520-17 |
| 1 | 10 | `gi.1.14` | Left of the left jet bumper, rear | No heavy wire made out | white (148078-02, 148078-11, 148078-27) | - |
| 1 | 11 | `gi.1.15` | Left edge, beside the dummy lane, rear | Covered by the harness on every picture | white (148078-11, 148078-27) | - |
| 1 | 18 | `gi.1.04` | Left, beside the ramp entrance, front | Covered by the harness | white (148078-11, 148078-27, 148078-50) | - |
| 1 | 27 | `gi.1.03` | Left edge, rearmost of five | Orange and White-Orange | white (148078-27, 148078-50) | 141072-27, 201745-22, 173190-41, 147520-17, 149202-18 |
| 1 | 32 | `gi.1.16` | Left edge, third of five | Jumpers only, to holes 27 and 36. One reading saw brown here on 127601-34 and 141072-27, where the brown pair of hole 29 crosses it; 201745-22, 173190-41 and 108223-17 show none | white (148078-27, 148078-46, 148078-50) | 201745-22, 173190-41, 108223-17 |
| 1 | 36 | `gi.1.02` | Left, behind the left bank | Jumpers only, to hole 32 | white (148078-46, 148078-50) | 201745-22, 173190-41 |
| 1 | 46 | `gi.1.01` | Left edge, behind the outlane, front | Orange and White-Orange | white (148078-41, 148078-46) | 127601-34, 147520-17, 201745-22, 108223-17 |
| 1 | 53 | `gi.1.17` | Left, between the outlane and the return lane | Orange on four machines | clear LED (148078-41, 148078-46) | 173190-41, 108223-17, 149202-18, 147520-17 |
| 1 | 55 | `gi.1.18` | Left slingshot, front, inner | Buried in the harness; a White-Orange wire crosses it | white (148078-41, 148078-46) | 127601-34 |
| 1 | 59 | `gi.1.19` | Left, behind the flipper, outer | Orange on the two machines that do not have it at hole 53; jumpers to hole 62 | clear LED (148078-41, 148078-46) | 141072-27, 127601-34 |
| 1 | 62 | `gi.1.20` | Left, behind the flipper, inner | Jumpers only, to hole 59 | empty hole (148078-41, 148078-46) | 201745-22, 108223-17, 127601-34 |
| 2 | 3 | `gi.2.12` | Right rear corner, inner | Yellow and White-Yellow | hidden | 141072-27, 173190-41, 147520-17 |
| 2 | 8 | `gi.2.13` | Rear, between lanes O and P | Jumpers only, to hole 9 | white (148078-27) | 147520-17, 141072-27, 173190-41 |
| 2 | 9 | `gi.2.14` | Rear, right of lane P | Yellow and White-Yellow; jumpers leave to hole 8 | white (148078-02, 148078-27) | 147520-17, 173190-41, 201745-20 |
| 2 | 14 | `gi.2.05` | Right of the popper hole, rear | Yellow | white (148078-03) | 173190-41, 127601-34, 141072-27 |
| 2 | 26 | `gi.2.04` | Right, behind the lane guide, front | Jumpers only; see hole 25 | white (148078-09) | 147520-17, 141072-27 |
| 2 | 28 | `gi.2.15` | Right edge, rear of the orbit guide | Jumpers only, to hole 35 | white (148078-09, 148078-46) | 149202-18, 108223-17 |
| 2 | 35 | `gi.2.03` | Right edge, middle, front | Yellow and White-Yellow | white (148078-09, 148078-23, 148078-46) | 147520-17, 127601-34, 201745-21 |
| 2 | 43 | `gi.2.02` | Right edge, in front of the right bank, inner | Yellow and White-Yellow | white (148078-09, 148078-23, 148078-46) | 141072-27, 173190-41, 127601-34 |
| 2 | 48 | `gi.2.01` | Right, behind the return lane, outer | Jumpers only | white (148078-09, 148078-23, 148078-41) | - |
| 2 | 54 | `gi.2.16` | Right, between the return lane and the outlane | Jumpers only, to hole 58 | clear LED (148078-23, 148078-41, 148078-46) | 147520-17, 173190-41, 201745-21, 108223-17, 149202-18, 127601-34 |
| 2 | 58 | `gi.2.17` | Right slingshot, front, inner | Yellow and White-Yellow; jumpers leave to holes 54 and 60 | white (148078-41, 148078-46) | 141072-27, 201745-21, 149202-18, 127601-34 |
| 2 | 60 | `gi.2.18` | Right, behind the flipper, outer | Jumpers only, to holes 58 and 61 | clear LED (148078-41, 148078-46) | 147520-17, 173190-41, 149202-18, 127601-34 |
| 2 | 61 | `gi.2.19` | Right, behind the flipper, inner | Jumpers only, to hole 60 | clear LED (148078-41, 148078-46) | 147520-17, 173190-41, 149202-18, 127601-34 |
| 1 | - | `gi.1.08` | Left bank, frontmost of four | Jumpers only, on a bracket behind the targets | white (148078-46) | 147520-17, 141072-27, 173190-41 |
| 1 | - | `gi.1.09` | Left bank, third | Jumpers only, on a bracket behind the targets | white (148078-46, -50) | 147520-17, 141072-27, 173190-41 |
| 1 | - | `gi.1.10` | Left bank, second | Jumpers only, on a bracket behind the targets | white (148078-46, -50) | 147520-17, 141072-27, 173190-41 |
| 1 | - | `gi.1.11` | Left bank, rearmost | Jumpers only, on a bracket behind the targets | white (148078-46, -50) | 147520-17, 141072-27, 173190-41 |
| 2 | - | `gi.2.07` | Right bank, frontmost of three | Jumpers only, on a bracket behind the targets | white (148078-09, -23, -46) | 147520-17, 141072-27, 173190-41 |
| 2 | - | `gi.2.08` | Right bank, middle | Jumpers only, on a bracket behind the targets | white (148078-09, -23, -46) | 147520-17, 141072-27, 173190-41 |
| 2 | - | `gi.2.09` | Right bank, rearmost | Jumpers only, on a bracket behind the targets | white (148078-09, -23, -46) | 147520-17, 141072-27, 173190-41 |
| 2 | - | `gi.2.10` | HA bank, front | Jumpers only, on a bracket behind the targets | white (148078-03, -05) | 147520-17 |
| 2 | - | `gi.2.11` | HA bank, rear | Jumpers only, on a bracket behind the targets | white (148078-03, -05) | 147520-17 |

## What decides the harder ones

- **String 0 against the others** rests on the red glass, seen for 16 of its 18 bulbs (hole 5 only on another machine,
  201745), and on brown wires at nine sockets. Holes 33 and 44 show no bulb; both have brown wires.
- **String 1 against string 2.** A white bulb is on string 1 on the left side and on string 2 on the right side. Heavy
  orange wires were seen only at holes 27, 46, 53 and 59, all on the left, and heavy yellow ones only at 3, 9, 14, 35,
  43 and 58, from the rear lanes to the right side; every jumper that was followed stays on its side.
- **Holes 1, 10, 11, 18 and 55** show a white bulb and no readable wire. They lie among the left string's bulbs, and
  the retained table puts 1, 18 and 55 on the left string too. It draws 10 and 11 with the red lights, against their glass.
- **Holes 6 and 7**, behind the rear lanes, are joined by a jumper, and no picture shows a wire from them to another socket.
  The retained table puts both on the left string and their neighbours 8 and 9, which have the yellow pair, on the right one.
  This is the weakest part of the grouping.
- **Target banks.** The bank sockets hang on brackets and carry jumpers only. The banks stand beside bulbs of the left
  string (left bank) and of the right string (right and HA banks), and the retained table groups them the same way.
- **Two harness variants.** The orange pair ends at hole 53 on four machines and at hole 59 on two; both are string 1.

## Flash-lamp sockets among them

Seven larger holes carry a big socket with a red or white-red wire: 15 and 38 (flasher 27), 34 and 42 (flasher 26), 31
and 45 (flasher 22) and 23 (flasher 19a). They are part A-8798-B, of which the parts list prints seven. Hole 4 is an empty
cable hole on the stripped playfield, and no socket was seen behind the two 80-unit openings 19 and 20; the retained
table draws flasher lights at 4 and 20.

## The count

The factory parts list prints 54 of part A-11905, "socket & #44 bulb assy". The boards have 45 lamp-socket holes and the
target banks nine sockets on brackets: 54, eighteen to a string.
