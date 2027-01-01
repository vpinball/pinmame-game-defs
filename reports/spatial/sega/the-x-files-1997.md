# The X Files (Sega, 1997) spatial audit

- The X Files (Sega 1997).vpx: table `62b85c78ba0e02c1ab474e440559cb06026713d7129ae19769ad924750f1e990`, script `73be59842588e40cae9c3ab77e979d9ae385e39bd6761df00aabf75c209188de`, 1242-file extraction manifest `1549950b71055e818963a6c978ca8237860ff6d4fb824b3a08fdcd473ac79513`.
- Manual `f9815ae8f5e5ee4e2a7410d40183468af464a49eed78bbb898044d33d8575df7`.

The table has the bounds `left=0 top=0 right=1024 bottom=2325`. Table coordinates are x/1024 and y/2325, rounded to at most six places.

138 devices have 192 placements; 78 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part agrees with its check within 0.025 of the playfield and lies inside the controls of its page. The register is `tools/seeds/sega/the-x-files-1997-register.json`, the tool `tools/the_x_files_register.py`.

- **second:** HobbyGuy's post 9379757, last photograph: the stripped bare board of a machine under restoration, upper side. 41 controls; leaving each out in turn misses by at most 0.0057.
- **fitted:** dawasa's post 3886001: a board with its lamps, switches and targets fitted and its plastics and ramps off. 21 controls; leaving each out in turn misses by at most 0.0072.
- **under:** Manual PDF 82 (printed page 68), the playfield from below, with every lamp, switch and coil. 26 controls; leaving each out in turn misses by at most 0.0120.
- **map:** Manual PDF 35 (printed page 21), switch locations. The inserts, domes and gates were read on PDF 36, which prints the same art with other numbers on it, and carried over by matching the two pages; the corners of the board, the targets and the insert of lamp 60 were read here. 32 controls; leaving each out in turn misses by at most 0.0083.
- **coils:** Manual PDF 37 (printed page 23), coil locations. The inserts among its controls were carried over from the same art on PDF 36; the corners were read here. 32 controls; leaving each out in turn misses by at most 0.0085.
- **flippers-a:** Market ad 164821: the underside of the playfield, front half. 7 controls; leaving each out in turn misses by at most 0.0254.
- **flippers-b:** Market ad 205776: the underside of the playfield, whole. 9 controls; leaving each out in turn misses by at most 0.0216.
- **board:** Playfield picture of Hanibal's table: a scan of a bare production board (500-5546-01, revised 2.20.97), whose routed holes are transparent.

## Parts below the board

An assembly's own view shows where a switch or a coil sits in it. These views were laid on the drawing of the whole playfield by a similarity through points that both show.

- **switch-39:** Manual PDF 97 (printed page 83), shooter lane under-trough 500-6194 from above. The view fits within 0.0006.
- **switch-42:** Manual PDF 97 (printed page 83), trap door under-trough 500-6195 from above. The view fits within 0.0022. flippers-b shows the part 0.012 away.
- **flash-23:** Manual PDF 97 (printed page 83), trap door under-trough 500-6195 from above. The view fits within 0.0022. flippers-b shows the part 0.007 away.
- **switch-41:** Manual PDF 96 (printed page 82), plastic under-trough 500-6160 from above. The view fits within 0.0013. flippers-b shows the part 0.014 away.
- **coil-18:** Manual PDF 93 (printed page 79), left plastic ramp exit 515-6629 from above, with coil and diverter 515-6725. The view fits within 0.0014.
- **trough:** Manual PDF 85 (printed page 71), 4-ball trough assembly 500-6119-14 from the side.

These parts rest on one drawing alone: `switch-39`, `coil-18`.

## Lamps above the board

The two spotlights, the two lamps of the alien's cylinder and the two domes on the file cabinet stand above the board. `tools/seeds/sega/the-x-files-1997-aimed-lamps.json` keeps what photographs of several machines show of them.

## Promotion decision

author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.
