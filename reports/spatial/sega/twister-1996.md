# Twister (Sega, 1996) spatial audit

- Twister (1996).vpx: table `cb20ff753b5eedfd27890eb66c00573600d321a6cd7287d1c368aa9a79c5d55f`, script `4f1d8ba120fde6383e7714cae46271da2d215cfa0d11e531c9eada1bd21293bf`, 611-file extraction manifest `140f36437a787867a07557734917b5d29ea43defd60d1bbedc40adf1366f5201`.
- Manual `d89a6870351e55852338fbc4ce614a447185bdf92e6e18348bd0080acc015506`.

The table has the bounds `left=0 top=0 right=952 bottom=2100`. Table coordinates are x/952 and y/2100, rounded to at most six places.

133 devices have 183 placements; 83 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part agrees with its check within 0.03 of the playfield and lies inside the controls of its page. The manual's drawings are 150 dpi scans on which one pixel is 0.003 of the playfield and a line is two pixels wide, and the photograph of the bare playfield is 208 pixels wide, so 0.03 is a reading error of about six pixels. The register is `tools/seeds/sega/twister-1996-register.json`, the tool `tools/twister_register.py`.

- **board:** The playfield picture of the retained table, which shows the bare board with every routed hole and every insert.
- **top:** A playfield from new old stock without its parts, from above, Pinside ad wtb-twister-nos-playfield; its front end, beyond the flippers, is bent by up to 0.04 by the lens, so nothing there is measured on it. 133 controls; leaving each out in turn misses by at most 0.0203.
- **under:** The underside of a complete machine, Pinside's gallery of the game. 41 controls; leaving each out in turn misses by at most 0.0172.
- **sockets:** The drawing of the underside with every light board and socket (PDF 78). 22 controls; leaving each out in turn misses by at most 0.0062.
- **switch-map:** The switch location map (PDF 35, printed page 21). 26 controls; leaving each out in turn misses by at most 0.0182.
- **assemblies:** The major assemblies (PDF 70, printed page 56). 34 controls; leaving each out in turn misses by at most 0.0129.
- **flash-map:** The coil and flash lamp location maps (PDF 9, printed page vii), the flash lamp map. 31 controls; leaving each out in turn misses by at most 0.0178.

## Parts on an assembly

An assembly's own view shows where a switch or a lamp sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.

- **left-eos:** The left flipper assembly (PDF 86, printed page 72). The view fits within 0.0009. under shows the part 0.018 away.
- **right-eos:** The right flipper assembly (PDF 87, printed page 73). The view fits within 0.0004. under shows the part 0.020 away.
- **l17:** The ball lock canister from above (PDF 92, printed page 78). The view fits within 0.0014. The table's l17b lies 0.019 away.
- **l18:** The ball lock canister from above (PDF 92, printed page 78). The view fits within 0.0014. The table's l18b lies 0.018 away.
- **l19:** The ball lock canister from above (PDF 92, printed page 78). The view fits within 0.0014. The table's l19b lies 0.015 away.
- **l20:** The ball lock canister from above (PDF 92, printed page 78). The view fits within 0.0014. The table's l20b lies 0.010 away.
- **l21:** The ball lock canister from above (PDF 92, printed page 78). The view fits within 0.0014. The table's l21b lies 0.016 away.
- **trough:** The side view of the five-ball trough (PDF 85, printed page 71)
- **lock:** The side view of the six assemblies in the upper left corner (PDF 93, printed page 79)

These parts rest on one drawing alone: `flash-26-ramp`. Their notes say so, and no source disagrees.

## Lamps above the board

Photographs settle their places: the lines of sight of each lamp meet above the board.

- **l4:** The green LED in the sensor ball, at (0.755, 0.263), 243 table units above the board, by 2 photographs of one machine. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.008, all errors at once in the worst directions within 0.021. switch-map has it 0.019 away.
- **l5:** The red LED in the sensor ball, at (0.81, 0.267), 244 table units above the board, by 2 photographs of one machine. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.011, all errors at once in the worst directions within 0.017. switch-map has it 0.019 away.
- **gi-spot-rear:** The rear spot lamp on the bracket at the right side, at (0.874, 0.504), 192 table units above the board, by 2 photographs of one machine. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.002, all errors at once in the worst directions within 0.006. assemblies has it 0.008 away. Photographs of a second machine put it 0.020 away.
- **gi-spot-front:** The front spot lamp on the bracket at the right side, at (0.861, 0.528), 192 table units above the board, by 2 photographs of one machine. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.002, all errors at once in the worst directions within 0.005. assemblies has it 0.007 away. Photographs of a second machine put it 0.015 away.
- **flash-29-front:** The flash lamp on the plastic over the targets 30 and 31, at (0.917, 0.5), 121 table units above the board, by 3 photographs of 3 machines. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.007, all errors at once in the worst directions within 0.030. The object S129b of the table has it 0.007 away.

## Promotion decision

author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.
