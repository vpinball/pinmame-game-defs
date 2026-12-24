# Theatre of Magic: G.I. sockets on the undersides of five more machines

Sellers' photographs from closed Pinside Market advertisements and frames of a filmed game, read on
2026-12-24. They are retained outside the repository at
`external:pinmame-review-artifacts/theatre-of-magic-1995/underside-photographs/` (external evidence
manifest SHA-256 `2deb9950793c8238f7cc69691306afb638e7fca3ffa3c110c4cd8bfbe4494d47`) and are not
redistributed here. `sources.json` there has each file's page and picture number. `212230_26` means
picture 26 of advertisement 212230. "String 3" is the printed string 03 (public G.I. 2, yellow),
"string 4" is 04 (public 3, green) and "string 5" is 05 (public 4, violet).

This excerpt settles most of the "readings that stay open" in `gi-lit-photographs.md` and replaces what
that excerpt says about the left lightning slot, `light8` and `Light.F27d`.

## Where the sockets are

The retained table's playfield picture (`PF.png`, 1943 x 5297) is a flat scan of a bare board with its
drilled holes, in the table's own frame. Four photographs of undersides are fitted to it by 15 to 41
controls each: other sockets over their holes, inserts, bolts and screws. The fits are in
`tools/seeds/bally/theatre-of-magic-1995-photo-register.json`. Offsets are distances in normalized units
between the hole and where the photograph puts the socket. The last column is the largest offset in a
separate reading of three of the photographs, made without the table or the expected places.

| Bulb | Hole x, y | Offsets by photograph | Table's object | Separate reading |
| --- | --- | --- | --- | --- |
| light018 | 0.714, 0.420 | 212230 0.0006, 221277 0.0008, 210925 0.0018, `af4a2484` 0.0012 | 0.0019 | 0.0009 |
| light020 | 0.552, 0.344 | 212230 0.0014, 221277 0.0029, 210925 0.0026, `af4a2484` 0.0012 | 0.0014 | 0.0006 |
| light2 | 0.694, 0.373 | 212230 0.0019, 221277 0.0017, 210925 0.0024, `af4a2484` 0.0015 | 0.0015 | 0.0018 |
| light20 | 0.739, 0.455 | 212230 0.0064, 221277 0.0031, 210925 0.0031 | 0.0182 | 0.0057 |
| light27 | 0.502, 0.222 | `af4a2484` 0.0027 | 0.0015 | not read |
| light002 | 0.179, 0.768 | 212230 0.0043 | 0.0006 | 0.0057 |
| light003 | 0.212, 0.803 | 212230 0.0028 | 0.0013 | 0.0048 |
| light010 | 0.148, 0.834 | 212230 0.0024 | 0.0014 | 0.0026 |
| light011 | 0.215, 0.851 | 212230 0.0016 | 0.0012 | 0.0020 |
| light8 | 0.063, 0.214 | 212230 0.0035, 221277 0.0082, 210925 0.0053, `af4a2484` 0.0015 | 0.0003 | 0.0072 |
| light24 | 0.184, 0.286 | 221277 0.0052, 210925 0.0063 | 0.0011 | 0.0064 |
| light25 | 0.271, 0.259 | 221277 0.0066, 210925 0.0057 | 0.0012 | not read |
| light004 | 0.692, 0.803 | 212230 0.0075 | 0.0030 | 0.0055 |
| light005 | 0.726, 0.768 | 212230 0.0019 | 0.0023 | 0.0010 |
| light012 | 0.691, 0.851 | 212230 0.0024 | 0.0005 | 0.0022 |
| light013 | 0.757, 0.834 | 212230 0.0043 | 0.0004 | 0.0045 |
| light13 | 0.870, 0.645 | 212230 0.0009 | 0.0012 | 0.0013 |
| light16 | 0.834, 0.687 | 212230 0.0018 | 0.0004 | 0.0020 |

`light20` is the only object that is not at its hole: the table draws it 0.018 to the right.

## The left lightning slot

A lay-down socket with a bulb lies under the slot's insert. The photographs put the bulb's head at
0.136, 0.422 (`212230_26`), 0.0026 from that place in `221277_13` and 0.0101 in `af4a2484`. Two thick
green and two thick white-green wires are soldered to its lugs (`212230_26`, `221277_13`,
`217054_19`). It is a G.I. bulb of string 4 that the table does not have. The separate reading found
the same lay-down socket in two photographs, with green and white-green wires.

## Wires at the sockets

Thick two-wire feeds carry the string's colours. Thin yellow pairs join neighbouring sockets.

| Bulb | What the photographs show | String |
| --- | --- | --- |
| light20, light018, light2 | one jumper pair after the other, light20 to light018 to light2 (`210925_5`, `212230_26`); the first pair goes on under the solenoid bracket towards light016 (`212230_26`) | 3 |
| light020 | jumper pair towards light34 and light32 (`211613_13`) | 3 |
| light27 | jumper pair to light28 (`221277_13`, `210925_5`) | 3 |
| light010 | thick green and white-green on the lugs, with the jumper pairs (`211613_16`, `212230_26`) | 4 |
| light011, light003 | jumper pairs from light010 (`211613_16`) | 4 |
| light002 | jumper pair from light003 (`211613_16`) | 4 |
| light24 | thick green and white-green soldered on, with a jumper pair (`221277_13`, `210925_5`) | 4 |
| light25 | the jumper pair from light24 (`221277_13`, `210925_5`) | 4 |
| light8 | only thin jumper wires; its string comes from the film below | 4 |
| light013 | thick violet and white-violet on a lug, with the jumper pairs (`211613_16`, `212230_26`) | 5 |
| light012, light004 | jumper pairs from light013 (`211613_16`) | 5 |
| light005 | jumper pair from light004 (`211613_16`) | 5 |
| light13, light16 | thick violet and white-violet soldered on, with a jumper pair between them (`221277_12`, `212230_26`) | 5 |

The green and white-green wires beside light004 and light005 go to the two leaf switches of the right
slingshot. They explain the earlier green reading there. In the separate reading the feed of light24,
the lightning slot and light010 is green, and light16 has white-violet wires; at light013 it names red
and white, where the enlarged picture shows a violet and white-violet pair and a red wire that only
passes.

`light18` has a drilled hole on the bare board exactly at the table's object, but the harness covers
that corner in every photograph, so no socket was seen there.

## A filmed game

"Theatre of Magic Pinball Gameplay" by PAPApinball (https://www.youtube.com/watch?v=PMYdwfq8mng) shows
the whole playfield from above. Frames at these times are retained (`video-frames-1.jpg` to
`video-frames-3.jpg`).

| Time (s) | Rear left corner with light8 and light18, left side, left slingshot, left curtain | Right side and slingshot | Jets, lane guides, right loop |
| --- | --- | --- | --- |
| 118.50, 140.67, 354.80, 460.40 | lit | lit | lit |
| 120.15, 121.87 | dark | lit | lit |
| 92.30, 456.20, 457.00 | dark | dark | dark |

So the rear left corner lights with string 4. At 120.15 s the white dome right of the trunk (solenoid 28)
also flashes, and at 453.60 s the blue dome at the left (solenoid 25); neither lights the corner.

With the left side lit, a bulb also shines at the left edge beside the ring magnet (118.50 s), and it is
dark at 120.15 s. `211613_27` and `211613_28` show it from above. A camera fitted to each of the three
views puts it near x 0.012, y 0.41, about 100 table units above the board, but the three lines of sight
miss each other by up to 10 pixels, and its mount is hidden. It is not the table's `light009`, and it is
not placed.

## Flashlamp sockets

- `Light.F27d`, solenoid 27: a bulb in a lay-down socket under the right lightning insert, at 0.867, 0.372
  in `210925_5`, 0.0079 from there in `212230_26` and 0.0055 from the table's object. The separate
  reading found it 0.0009 away in `210925_5`.
- `Light.f26d`, solenoid 26: `210925_5` shows a lay-down tubular socket whose bulb head is at pixel 422, 2311, about
  0.03 to the left of the table's object. The separate reading put it at the same pixel. The harness hides the
  bulb in the other photographs, so the place has no second check.
