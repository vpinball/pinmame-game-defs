# Bram Stoker's Dracula — production playfields: flasher 19, lamp 17 and the general-illumination strings

What photographs of production machines, a scan of a bare factory playfield and owners' fault reports show
about three questions the manual leaves open or answers wrongly: how many playfield bulbs flasher 19 has, where
lamp 17's two bulbs stand, and which playfield bulbs each general-illumination string feeds. The files stay external, under the working
root's `review-artifacts/dracula/`. Copyright stays with the photographers, posters and the scan's owner;
rights are `NOASSERTION`.

## Files

`production-playfields-2026-12-24/` (`manifest.json` SHA-256
`15a5fec16cfb9c289918b5b4071eadad0c1dcad306022ce6a7c607adac026111`), whose README gives each picture's post
and URL:

| File | What it is |
| --- | --- |
| `bsd-swap-post007`, `-post022-*` | Pinside topic "Documenting a BSD playfield swap", first machine: the factory playfield before stripping, from above and below |
| `bsd-swap-post023-*` | the same playfield stripped, both sides |
| `bsd-swap-post032-*` | the new playfield, both sides, with only the lamp and G.I. harness fitted and the brown G.I. wires not yet in |
| `bsd-swap-post038-*`, `-post039-*` | the same a little later, with the rear G.I. sockets fitted and their yellow jumpers in; post 38 from both sides |
| `bsd-swap-post051-*`, `-post053-*`, `-post079-*` | later stages; post 53 shows the brown feed at the rear left |
| `second-machine-8853278-*` | another owner's fully wired underside, whole and its rear part |
| `third-machine-7991634-underside` | a third owner's fully wired underside |
| `bumper-thread-*` | two owners' photographs of the jet bumpers' lamp wiring and one's drawing of it |
| `measure_lamp17.py`, `lamp17-*.json` | the measurement of lamp 17's two bulbs, its pixels and its result |
| `wire-colour-reads.json`, `socket-reads.json`, `strut-and-opening-reads.json` | a second reader's readings of wires, sockets and empty openings, made from the pictures alone |
| `owner-reports.json` | the posts quoted below, with topic and post number |

`playfield-scan/` (`manifest.json` SHA-256 `e1fb8727f5dd09a94ac586df3b0ed2a8f924de8fd3dd6d37bcc3c173d9bc2bc4`):
a flat 2700x6000 px scan of a stripped factory playfield, and the output of a script that lists its openings
without using any table or machine data. The scan has the playfield's own proportions, so a pixel divided by
its size is a playfield coordinate. The openings the G.I. bulbs shine through are 59-66 px across, flasher
openings about 100 px.

## Flasher 19 has a playfield bulb at each 3-bank

- The bare playfield has a round opening of 104x106 px behind each 3-bank, at pixels (167.5, 2683.5)
  and (1417.5, 2147.5), 0.002 and 0.0034 normalized from the retained table's two lights. That is the size of
  flasher 20's, 21's and 24's openings, and larger than any G.I. bulb's.
- With only the lamp and G.I. harness fitted (post 32) both openings are empty, as is flasher 24's
  (Asylum), while every lamp and G.I. socket beside them is in place. What belongs there is on the third
  harness, the coil and flasher harness.
- Before stripping (post 22) the left opening carries a bracketed bayonet socket like the Asylum flasher's,
  with red leads, and a black wire with an orange trace runs towards those leads; black-orange is flasher 19's
  drive wire on the manual's 3-8 table. The solder joint itself is hidden behind a clip.
- From above (post 7) the middle opening holds a large replacement LED behind the middle 3-bank, not the factory
  bulb; its base is hidden.

So flasher 19 lights three bulbs, two on the playfield and House in the backbox, as the 2-45 drawing's two
callouts and the retained table's two lights have it. The `(1) #89` of the 3-8 table and the tech chart
counts one too few; the photographs settle the number and places, and the bulb type stays the table's.

## Lamp 17 has two bulbs under the Dracula Face insert

The second machine, the third machine and the swapped playfield (post 79) each show two bracketed sockets over
the starburst insert, joined by jumpers. `measure_lamp17.py` registers the stripped underside (post 23) through 25
G.I. openings of the scan (largest residual 0.003), takes from it the outlines of the starburst and moon inserts and
the row of small inserts above them, and registers each finished machine's picture to those (largest residual
0.0032):

| Machine | Left bulb | Right bulb |
| --- | --- | --- |
| second | (0.6344, 0.5482) | (0.6657, 0.5454) |
| third | (0.6307, 0.5467) | (0.6916, 0.5392) |
| post 79 | (0.6372, 0.5411) | (0.6844, 0.5415) |
| mean, as placed | (0.634, 0.545) | (0.681, 0.542) |

Every bulb lies inside the insert's outline (centre (0.6596, 0.5444), radius 0.0546 in x). The second reader found
the same two bulbs within about 15 px. The brackets are bent by hand, which is why the machines differ.

## Which bulbs each G.I. string feeds

The ROM's own G.I. test pairs public 0 with the brown and white-brown wires, public 1 with orange and
white-orange, public 2 with yellow and white-yellow (`evidence/runtime/wpc-fliptronic/dracula-drac_l1-gi-test.json`).
The manual's 3-8 table prints one colour per string, the striped one: Wht-Brn, Wht-Org and Wht-Yel for its strings
01, 02 and 03. Each string reaches the playfield as a heavy pair in those colours, soldered to a few sockets, from
which thin plain yellow jumpers run on to the neighbours. The jumpers' colour says nothing about the string, so
each bulb below is followed back to a socket where a heavy pair ends.

- **Brown, 16 bulbs, the rear and the right wall down to the middle.** It has two feeds. Post 53 shows two brown wires
  and a white-brown one at the rear left; on the factory playfield (post 22, right edge) a brown wire and a white
  one with a brown band end on the socket beside lamp 16's round insert, and jumpers go from there to the two
  right-wall sockets behind it and the two in front. At post 32, before the brown wires went in, the four
  other sockets of that group already hang on their jumpers with no heavy wire on them, the fifth is mostly under the
  harness, and the seven rear openings the picture shows from below are empty (six bulbs' and the one that stays
  empty, below).
- **Orange, 10 bulbs, the left wall down to the left 3-bank, the middle 3-bank and the jet bumpers.** Post 32 shows
  orange and white-orange soldered beside the right jet bumper, at the upper of the two sockets on the left wall above
  the left 3-bank, and behind the middle 3-bank.
- **Yellow, 14 bulbs, the slingshots, lower lanes and lower side walls.** Post 32 shows yellow and white-yellow
  soldered at the right inlane, at the lowest right-wall socket and at the left-wall socket below the left 3-bank,
  running into the left inlane's group of three, and hanging at the moon insert beside the "Dracula" logo, where
  post 79 shows the socket on its bracket.

### Bulb by bulb

String and placement number as in the definition (`1.9` is `gi.string-1.emitter.9`). "Feed": the string's heavy
pair ends on the socket. "Jumper": a jumper is followed to the bulb in the next column. "Hidden join": a jumper runs that
way but the joint, or part of the run, cannot be seen, and something else has to put the bulb on the string.
"Circuit": owners name the wires on the bulb, but not the socket they come from. An opening that is empty before the
brown wires went in agrees with brown but proves nothing alone: the moon insert's yellow pair hung loose then too.

| Bulb | Basis | From | Seen on | What it shows |
| --- | --- | --- | --- | --- |
| 1.9 | feed, joint hidden |  | post 53, post 79 | Two brown wires end on this socket's lugs. A white wire with a brown band comes down with them; it leaves the post 53 picture before its lug. Beside it: a socket of the dead string carries two brown and two white-brown wires, a feed that runs on (post 6202021); the rear chain taps into brown and white-brown under the left ramp (post 6457902). |
| 1.10 | hidden join | 1.9 | post 53, post 79 | A yellow jumper pair runs from emitter 10 over the coil bracket to emitter 9; its far end is behind the brown wires. Beside it: its opening is empty at post 32 from above, before the brown wires went in; the only heavy pair in the rear left corner is the brown one; with the brown pair dead, the bulbs at the back left of the left ramp, the mystery hole and the lane guides are out as one chain of yellow wire (post 6457902). |
| 1.12 | hidden join | 1.10 | post 79 | Yellow jumpers run from emitter 10 into the loops between emitters 12 and 13; the joints are under the loops. Beside it: its opening is empty at post 32 from above, before the brown wires went in; the only heavy pair in the rear left corner is the brown one; with the brown pair dead, the bulbs at the back left of the left ramp, the mystery hole and the lane guides are out as one chain of yellow wire (post 6457902). |
| 1.13 | hidden join | 1.12 | post 79, post 53 | Several yellow loops join emitters 12 and 13; which lug each ends on is hidden. Beside it: the only heavy pair in the rear left corner is the brown one; with the brown pair dead, the bulbs at the back left of the left ramp, the mystery hole and the lane guides are out as one chain of yellow wire (post 6457902). |
| 1.11 | jumper | 1.12 | post 22, post 79 | Both of emitter 11's yellow jumpers arc over the wood to emitter 12. |
| 1.14 | hidden join | 1.13 | post 79 | First of the four top-lane guide bulbs; its yellow jumpers run under the harness. Beside it: its opening is empty at post 32 from below, before the brown wires went in; with the brown string out, the four rollover lane guides are dark (posts 6196434 and 6196544). |
| 1.15 | hidden join | 1.14 | post 79 | Second lane-guide bulb; the yellow jumper pair towards emitter 14 runs under the harness clip. Beside it: its opening is empty at post 32 from below, before the brown wires went in; with the brown string out, the four rollover lane guides are dark (posts 6196434 and 6196544). |
| 1.16 | jumper | 1.15 | post 79 | A yellow jumper joins the two middle lane-guide bulbs. Beside it: its opening is empty at post 32 from below, before the brown wires went in; with the brown string out, the four rollover lane guides are dark (posts 6196434 and 6196544). |
| 1.17 | hidden join | 1.16 | post 79 | Fourth lane-guide bulb; its yellow jumper comes out from behind the harness clip at emitter 16. Beside it: its opening is empty at post 32 from below, before the brown wires went in; with the brown string out, the four rollover lane guides are dark (posts 6196434 and 6196544). |
| 1.18 | hidden join | 1.17 | post 38, post 39 | Its socket stands wired at post 38: thin yellow jumpers run from its lugs up into the harness, where no joint can be followed. Beside it: its opening is empty at post 32 from below, before the brown wires went in; its opening is empty at post 32 from above, before the brown wires went in; with the brown string out, the G.I. under the coffin is dark (posts 6196434 and 6196544). |
| 1.19 | hidden join | 1.18 | post 38, post 39 | Its socket stands wired at post 38: thin yellow jumpers run from its lugs up into the harness, where no joint can be followed. Beside it: its opening is empty at post 32 from below, before the brown wires went in; its opening is empty at post 32 from above, before the brown wires went in; with the brown string out, the G.I. under the coffin is dark (posts 6196434 and 6196544). |
| 1.23 | feed |  | post 22, second machine | A brown wire ends on one lug and a white wire with a brown band on the other, the single feed. At post 32 its place is mostly under the harness; the orange pairs beside it run on to emitter 18 of string 2. |
| 1.22 | hidden join | 1.23 | post 22 | A yellow jumper leaves each of its lugs and passes behind a flat strut 50 px wide. Two come out on the other side: one ends on emitter 23's right lug beside the pale striped wire, the other goes up into the harness, from which a yellow wire comes down to emitter 23's left lug. Beside it: the readings at the strut's edges, below; no G.I. bulb stands behind the strut, and neither jumper goes to the flasher bracket beyond it. |
| 1.21 | jumper | 1.22 | post 22 | Yellow jumper to emitter 22's rear lug. |
| 1.24 | jumper | 1.23 | post 22 | A yellow jumper from emitter 23's brown lug runs along the lamp board to this socket. |
| 1.25 | jumper | 1.24 | post 22 | Two yellow loops join the pair. |
| 2.2 | feed |  | post 22, post 32 | Two orange wires on one lug and two white-orange ones on the other. |
| 2.1 | jumper | 2.2 | post 22 | Two yellow jumpers, one per lug. |
| 2.22 | hidden join | 2.1 | post 22, post 32 | Two yellow jumpers run on from emitter 1 to the left 3-bank and end behind a bracket. Beside it: the left 3-bank's, jet bumpers' and middle 3-bank's G.I. go dark together (posts 1622503 and 2817996). |
| 2.21 | jumper | 2.22 | post 32 | Yellow jumpers join the left 3-bank's two sockets. Beside it: the left 3-bank's, jet bumpers' and middle 3-bank's G.I. go dark together (posts 1622503 and 2817996). |
| 2.18 | feed |  | post 32, post 38 | Two orange wires on one lug and two white-orange ones on the other. |
| 2.24 | feed |  | post 32, post 38 | Orange and white-orange end here, behind the middle 3-bank. |
| 2.23 | jumper | 2.24 | post 32 | Yellow loop to emitter 24. |
| 2.25 | circuit |  | bumper thread | Jet-bumper bulb. Which socket its wires come from is not shown. Beside it: orange and white-orange feed the jet bumpers' bulbs (posts 6542947 and 6543498); the left 3-bank's, jet bumpers' and middle 3-bank's G.I. go dark together (posts 1622503 and 2817996). |
| 2.26 | circuit |  | bumper thread | Jet-bumper bulb. Which socket its wires come from is not shown. Beside it: orange and white-orange feed the jet bumpers' bulbs (posts 6542947 and 6543498); the left 3-bank's, jet bumpers' and middle 3-bank's G.I. go dark together (posts 1622503 and 2817996). |
| 2.27 | circuit |  | bumper thread | Jet-bumper bulb. Which socket its wires come from is not shown. Beside it: orange and white-orange feed the jet bumpers' bulbs (posts 6542947 and 6543498); the left 3-bank's, jet bumpers' and middle 3-bank's G.I. go dark together (posts 1622503 and 2817996). |
| 3.1 | feed |  | post 32 | Yellow and white-yellow end here. |
| 3.9 | feed |  | post 32 | Yellow and white-yellow end here. |
| 3.8 | jumper | 3.9 | post 32 | Yellow jumper up the right wall. |
| 3.7 | jumper | 3.8 | post 32 | Yellow jumper up the right wall. |
| 3.6 | jumper | 3.7 | post 32 | Yellow jumper up the right wall. |
| 3.17 | feed |  | post 32 | Yellow and white-yellow end here. |
| 3.16 | jumper | 3.17 | post 32 | Yellow jumper. |
| 3.18 | jumper | 3.17 | post 32 | Yellow jumper. |
| 3.15 | jumper | 3.16 | post 32 | Yellow jumper. |
| 3.10 | feed, joint hidden |  | post 79, post 32 | The heavy yellow and white-yellow pair that hangs loose here at post 32 runs to the bracketed socket at the moon insert at post 79; which wire takes which lug is unclear. Beside it: no other heavy pair reaches the moon insert in either picture. |
| 3.13 | feed, joint hidden |  | post 32, third machine | The heavy yellow and white-yellow pair ends in this group of three sockets; the joint is under slack loops, so which of the three takes it is not certain. Beside it: with the brown string out the lower playfield stays lit (post 6196434); no wire of another colour enters the group. |
| 3.12 | jumper | 3.13 | post 32 | Yellow jumper. |
| 3.14 | hidden join | 3.13 | post 32 | Two yellow jumpers run up from its lugs and end under the slack loops over emitter 13. Beside it: with the brown string out the lower playfield stays lit (post 6196434); no wire of another colour enters the group. |
| 3.11 | jumper | 3.12 | post 32 | Yellow jumper. |

`tools/seeds/williams/bram-stoker-s-dracula-1993-gi-traces.json` holds these rows with the pixel of every socket
and empty opening read in the pictures. The curator registers each picture through its other readings and controls
and refuses a reading that does not fall on its own bulb, and a bulb whose jumpers do not lead to a feed of its own
string.

`wire-colour-reads.json` and `socket-reads.json`: a second reader who saw only the pictures, and was told nothing
about the strings, read the feed colours at the feeds of posts 22, 32, 38, 53 and 79, the sockets and the empty
openings. The solid brown wire at bulb 1.23 was read with high confidence, its striped partner with low.

### The two jumpers of bulb 1.22 behind the strut

On the factory playfield (post 22, right edge) both of 1.22's jumpers pass behind a flat metal strut on their way to the
brown feed at 1.23. The second reader measured them at the strut's two edges, 50 px apart:

| Jumper | From | At the left edge | At the right edge | Ends |
| --- | --- | --- | --- | --- |
| upper | 1.22's upper lug | (743, 1065) | (793, 1076) | 1.23's right lug (1045, 1119) |
| lower | 1.22's lower lug | (743, 1116) | (793, 1096) | in the harness near (860, 1005) |

Two wires go in and two come out at the same heights. That they run through unbroken is inferred from this and from the
absence of any socket behind the strut. Which is which behind the strut
is inferred from their slopes and does not matter: one lug of 1.22 is joined to 1.23's right lug either way, where the pale
striped wire ends, and each G.I. string has a striped wire of its own. A yellow wire from the harness ends on 1.23's brown
lug, where the second jumper is expected; that part of its run is hidden.

### An opening without a bulb at the rear right

The scan has one more opening of a G.I. bulb's size at the rear right, at pixel (1958.5, 464.5), and the retained table draws
a light over it. It holds no bulb. At post 38 the two sockets beside it, 1.18 and 1.19, are fitted and wired, and this
opening is empty wood from below; from above, two bulbs stand in their openings and nothing in this one. At post 39 it is
still empty from below. The second reader read the opening as empty in all three, with high confidence from above and medium
from below. No loose socket hangs near it. In the finished machines a mechanism covers the place from below, and the
picture of the factory playfield from above (post 7) is too blurred there to decide.

### Owners' reports

Quoted from `owner-reports.json` as posted:

> GI is out, I believe an entire string; the 4 rollover lane guides, the gi under the coffin, and the gi
> under the end of the shooter ramp. [...] Lower GI (flipper area) works good.
> — post 6196434

> The GI that is out appears to get power from a brown wire, and white wire with brown spots
> — post 6196544, the same owner

> [...] the double ganged string with the two brown and the two white with brown dots wires. [...] the socket that it
> is single gang wired with brown and white with brown dots wires.
> — post 6202021

> I have a whole row of lights out in the back of the playfield. This is the row that lights up the back left of the
> left ramp, the mystery hole, and the 3 lane guides above the jets. [...] while most of the chain is all yellow GI wire,
> it does tap into brown and white/brown
> — post 6457902

> the left bank, pops, and middle bank GI are out after installing LED's.
> — post 1622503

> Shorted something out and now my pop bumper lights, left bank lights and center bank lights are out. I
> blew the F109 fuse
> — post 2817996

> In Dracula, for pop bumpers, connect the orange, and the white/orange wires (18 AWG).
> — post 6543498

Those are the brown string with its double and its single feed, and the orange one at the bumpers and both
3-banks, with the lower playfield on neither. None names the right wall.

### What this corrects

The manual's 3-8 table names string 01 "Lower Playfield", 02 "Upper Playfield" and 03 "Center Playfield". The
harness puts the lower playfield on 03 and the rear and upper right wall on 01. The retained table's script follows the
manual's names: it lights its lower collection (`GIBOT`) from public 0, all of the upper one (`GITOP`) from
public 1 and the middle one (`GIMID`) from public 2, and has no light for the bumpers' bulbs. Its lights do stand on real
openings: 35 of the 38 are bulbs within 0.0065 normalized of a hole the script found, two more shine through the
3-bank's slot and the moon insert, and the last stands over the empty opening above. Each other round hole of that size in
the list is a flipper shaft or one of four ringed slingshot holes that are empty in post 32 (the scan is cut off below the
flippers, and the script lists dark round openings only).
