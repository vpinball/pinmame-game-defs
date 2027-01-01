# Independence Day (Sega, 1996) spatial audit

- Independence Day (Sega 1996) 2.0.vpx: table `e8d49d0756467dbec0f6a44bbe7b8614765d6ccbd763cf7d77c5d48b330052a4`, script `6ddf6eee0033e7362f11cf6aeeabba393ca5d7883a452e7ff17e29b12713fc36`, 711-file extraction manifest `f81974c8309a418570d91a926d697b16fb54ecd772d97554f6d47ec5e451215b`.
- Manual `5ea12c12dac70ab082ea628a69f97ff989e84aa778e3a64e680a8f13a01741bf`.

The table has the bounds `left=0 top=0 right=952 bottom=2162`. Table coordinates are x/952 and y/2162, rounded to at most six places.

139 devices have 183 placements; 77 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part agrees with its check within 0.025 of the playfield and lies inside the controls of its page. The register is `tools/seeds/sega/independence-day-1996-register.json`, the tool `tools/independence_day_register.py`.

- **board:** The playfield picture of the retained table, a redraw of the board at 1:1 with every routed hole black inside a ring and every insert in its colour.
- **top:** A used playfield without its parts, from above. 76 controls; leaving each out in turn misses by at most 0.0092.
- **bare-under:** The underside of the same used playfield. 63 controls; leaving each out in turn misses by at most 0.0076.
- **under-a:** The underside of a complete machine, Pinside market ad 204175. 22 controls; leaving each out in turn misses by at most 0.0133.
- **under-b:** The underside of another complete machine, Pinside market ad for-sale-independence-day-23. 19 controls; leaving each out in turn misses by at most 0.0086.
- **front-a:** The front of a machine without its apron, Pinside club topic page 142. 14 controls; leaving each out in turn misses by at most 0.0025.
- **front-b:** The playfield of another machine without its apron and ramps, Pinside club topic page 145. 58 controls; leaving each out in turn misses by at most 0.0080.
- **under:** The drawing of the underside with every light board and socket (PDF 98, printed page 68). 54 controls; leaving each out in turn misses by at most 0.0097.
- **map:** The switch location map (PDF 7, printed page v). 36 controls; leaving each out in turn misses by at most 0.0118.
- **flash-map:** The flash lamp location map (PDF 36, printed page 22). 19 controls; leaving each out in turn misses by at most 0.0109.
- **parts-below:** The major assemblies below the playfield (PDF 86, printed page 56). 54 controls; leaving each out in turn misses by at most 0.0134.
- **ramps:** The ramps and troughs below the playfield (PDF 87, printed page 57). 64 controls; leaving each out in turn misses by at most 0.0120.

## Parts below the board

An assembly's own view shows where a switch or a lamp sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.

- **left-eos:** The left flipper assembly (PDF 70). The view fits within 0.0007. under-a shows the part 0.012 away.
- **right-eos:** The right flipper assembly (PDF 71). The view fits within 0.0007. under-a shows the part 0.014 away.
- **switch-52:** The alien motor base, top view (PDF 76, printed page 78). The view fits within 0.0008.
- **flash-28-ship:** The back panel with the ship bracket, top view (PDF 81, printed page 83). The view fits within 0.0018.
- **flash-29-ship:** The back panel with the ship bracket, top view (PDF 81, printed page 83). The view fits within 0.0018.
- **trough:** The side view of the four-ball trough (PDF 69, printed page 71)

Each of these parts rests on one drawing alone: `switch-43`, `switch-46`, `switch-52`, `flash-28-ship`, `flash-29-ship`. Their notes say so, and no source disagrees.

## Lamp above the board

The lamp `eyes` stands between the halves of the alien head. Four photographs of one machine put it at (0.472, 0.233), 37 table units above the board. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.003, all errors at once in the worst directions within 0.006. The middle between the table's two head halves lies 0.013 away.

## Promotion decision

author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.
