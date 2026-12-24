# Williams Johnny Mnemonic (1995) — general illumination sockets and their wires

Read from photographs of wired playfield undersides, retained under
`external:pinmame-review-artifacts/johnny-mnemonic/photographs` (`photos.json` lists each file with its
page, owner, time and SHA-256). Machine A is the topic "Johnny Mnemonic project" of `herbertbsharp`
(files `3931763`, `3931764`, `3931765`), machine B the playfield with its harness of `JIMAKOST`
(file `3253192`), machine C the topic "Better than new Johnny Mnemonic" of `EStroh` (file `4232238`).

The strings are told apart by their harness wires, which the manual's table names: Brown and White-Brown
are string 1, Orange and White-Orange string 2, Yellow and White-Yellow string 3, Green and White-Green
string 4. Harness wire is thick. A socket without harness wire is fed from its neighbour by a thin, plain
yellow jumper pair whatever its string is, so a jumper's colour names no string; its other end does.

"Blind" marks a separate reading pass over enlargements of single sockets in shuffled order, made
without their positions or strings (`reads/read_wires.json`). "Traced" marks a later pass over the same
photographs that followed the wires and knew the table's grouping.

## One row per bulb

| Bulb | String | Seen at the socket | Settled by |
| --- | --- | --- | --- |
| 1.1 | 1 | Brown on one lug, white on the other; jumpers leave | Blind, A |
| 1.2 | 1 | Jumper only, from 1.1 | Blind for the jumper; traced to its other end |
| 1.3 | 1 | White-Brown pair on one lug, brown at the other; the orange wires over it go on to 2.5 | Traced, A |
| 1.4 | 1 | Jumper only, from 1.11 | Blind for the jumper; traced to its other end |
| 1.5 | 1 | Brown pair on one lug | Blind, A, B and C |
| 1.6 | 1 | Brown pair on one lug | Blind, A, B and C |
| 1.7 | 1 | Brown | Traced, A and B |
| 1.8 | 1 | Two white wires with a dark grey or brown stripe; the other lug is hidden | Traced, B and C; see below |
| 1.9 | 1 | Brown, and White-Brown into the socket | Traced, A, B and C |
| 1.10 | 1 | Brown pair on the centre lug | Blind, A, B and C |
| 1.11 | 1 | Brown pair on one lug; jumpers leave | Blind, A, B and C |
| 2.1 | 2 | Jumper only, from 2.2 | Blind for the jumper; traced to its other end |
| 2.2 | 2 | Orange loop on one lug | Traced, A and C; see below |
| 2.3 | 2 | Orange on one lug, White-Orange on the other; jumpers leave | Traced, A, B and C; see below |
| 2.4 | 2 | Jumper only, from 2.3 | Blind for the jumper; traced to its other end |
| 2.5 | 2 | White-Orange pair on one lug, orange on the other | Blind, A, B and C |
| 2.6 | 2 | Orange pair on one lug, White-Orange on the other | Blind, A, B and C |
| 2.7 | 2 | Orange and White-Orange | Traced, A |
| 2.8 | 2 | Orange pair into the socket's hole; the joint is in shadow | Blind, B |
| 2.9 | 2 | Orange pair on one lug | Blind, B and C |
| 2.10 | 2 | Orange | Traced, B and C |
| 2.11 | 2 | In the right jet bumper; its leads leave the wood at the lamp stub | Traced, A |
| 3.1 | 3 | Yellow on one lug | Blind, A, B and C |
| 3.2 | 3 | Jumper only, from 3.1 | Blind for the jumper; traced to its other end |
| 3.3 | 3 | Yellow | Blind, A, B and C |
| 3.4 | 3 | Yellow pair on the centre lug | Blind, B |
| 3.5 | 3 | Thin jumper only, from its neighbour on string 3 | Blind for the jumper; traced to its other end |
| 3.6 | 3 | Yellow pair on one lug, White-Yellow pair on the other | Blind, A, B and C |
| 3.7 | 3 | Jumper only, from 3.8 | Blind for the jumper; traced to its other end |
| 3.8 | 3 | Yellow on one lug, White-Yellow pair on the other; jumpers leave | Blind, B and C |
| 3.9 | 3 | Yellow and White-Yellow loops go behind a bracket that hides the joint | Traced, B and C |
| 3.10 | 3 | Yellow pair on one lug | Blind, B |
| 3.11 | 3 | In the bottom jet bumper; its leads leave the wood at the lamp stub | Traced, A, B and C |
| 3.12 | 3 | In the left jet bumper; its leads leave the wood at the lamp stub | Traced, B and C |
| 4 | 4 | Not on the wood: the spotlight on the left ramp | Traced; see "String 4" |

- **2.2.** The blind pass read yellow with low confidence on machine B alone, where wires that go elsewhere
  cover the lug. The orange loop is soldered to it on machines A and C.
- **2.3.** The blind pass called its coloured wire brown when the socket was shown alone. Beside socket 1.1
  in the same photographs it is plainly another wire: 1.1's is dark brown (about 64, 50, 38 in RGB), this
  one orange (about 123, 78, 40), and its white return carries an orange stripe.
- **1.8.** The stripe is too small to name with certainty. It is neither orange nor yellow, and string 4's
  only pair is accounted for below, which leaves string 1. The retained table also puts this bulb on
  string 1.
- **Jet bumpers.** The retained table assigns the right one to string 2 and the bottom and left ones to
  string 3. The photographs show their lead stubs but do not settle their colours independently.

## String 4

- On machines A and B the thick Green and White-Green pair runs along the rear harness with the other
  strings and ends in its own two-pin connector beside the cable passage at x 0.20, y 0.36. No socket on
  the wood carries either colour, and the other green wires are thin switch-column wires.
- On machine B the other half of that connector holds a twisted red and yellow pair, which enters a black
  sleeve and goes up through the passage. On machine A a grey sleeve goes up there.
- Above the passage the left ramp carries one general illumination lamp, the spotlight aimed at the hand.
  On the machine of `D_Rock` (files `4603105` and `4603106`) its two leads, one red and one tan or yellow
  under blue light, follow the ramp's edge towards the passage.
- The stretch between the passage and the ramp's edge is hidden in every photograph.
- On the machine of `qbass187` (file `4231456`) somebody has rewired the lamp with thin black wires to the
  lugs beside the blue dome.
