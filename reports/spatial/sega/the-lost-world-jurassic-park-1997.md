# The Lost World: Jurassic Park (Sega, 1997) spatial audit

- The Lost World Jurassic Park (Sega 1997) Bigus MOD 2.0.vpx: table `d3e840a45f2ea18e050dbf69a06b8f82d724bd58d968859fc6506659b40d64b3`, script `a0651cd822590cb81df8050978d7434ceae520088cf1306ba194dea4f65b8fe8`, 874-file extraction manifest `7562d7ab0dec8f4274cb631e6d76c4fd4bce4b87bf33ea8deb28458148ecc29c`.
- Manual `979e225df45ac6f5cbda400ab2719b056c198b2dc1b2c1a5d74337a7a0f12dbb`.

The table has the bounds `left=0 top=0 right=1000 bottom=2000`. Table coordinates are x/1000 and y/2000, rounded to at most six places.

124 devices have 166 placements; 92 devices have a controlled `not_applicable` record. Each device's note says how its place was found.

## Pages

Every measured part agrees with its check within 0.03 of the playfield and lies inside the controls of its page. The manual's drawings are 100 dpi scans on which one pixel is 0.003 of the playfield and a line is two pixels wide, so 0.03 is a reading error of about ten pixels; the parts of one bank stand further apart than that. The register is `tools/seeds/sega/the-lost-world-jurassic-park-1997-register.json`, the tool `tools/the_lost_world_register.py`.

- **board:** The playfield picture of the retained table with the lamps off, which shows the bare board with its routed holes and its inserts.
- **top:** A playfield with most of its parts off, from above, Pinside's club topic of the game. 51 controls; leaving each out in turn misses by at most 0.0079.
- **under:** The underside of a playfield with its parts on, from below, Pinside ad 168003. 20 controls; leaving each out in turn misses by at most 0.0234.
- **sockets:** The drawing of the underside with every socket and board (PDF 83, printed page 68). 53 controls; leaving each out in turn misses by at most 0.0209.
- **switch-map:** The switch location map (PDF 36, printed page 21). 21 controls; leaving each out in turn misses by at most 0.0181.
- **coil-map:** The coil location map (PDF 38, printed page 23). 36 controls; leaving each out in turn misses by at most 0.0279.
- **flash-map:** The flash lamp location map (PDF 37, printed page 22). 24 controls; leaving each out in turn misses by at most 0.0161.
- **lamp-map:** The lamp location map (PDF 42, printed page 27). 43 controls; leaving each out in turn misses by at most 0.0223.

## Parts on an assembly

An assembly's own view shows where a switch sits in it. These views were laid on a drawing of the whole playfield by a similarity through points that both show.

- **left-eos:** The left flipper assembly (PDF 87, printed page 72). The view fits within 0.0018. The photograph of an underside shows the part 0.004 away.
- **right-eos:** The right flipper assembly (PDF 88, printed page 73). The view fits within 0.0013. The photograph of an underside shows the part 0.008 away.
- **trough:** The side view of the four-ball trough (PDF 86, printed page 71)

These parts rest on one drawing alone: `snagger-motor`, `snagger-relay`, `snagger-home`, `snagger-down`. Their notes say so, and no source disagrees.

## Parts above the board

Photographs settle their places: the lines of sight of each part meet above the board.

- **gate-37:** The hanging wire of the inner loop's gate, at (0.157, 0.293), 103 table units above the board, by 4 photographs of 4 machines. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.004, all errors at once in the worst directions within 0.017. The switch location map (PDF 36) has it 0.012 away.
- **spinner-33:** The left spinner, at (0.074, 0.371), 73 table units above the board, by 4 photographs of 4 machines. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.009, all errors at once in the worst directions within 0.018. The object LeftSpinner of the table has it 0.002 away.
- **spinner-34:** The right spinner, at (0.893, 0.361), 79 table units above the board, by 5 photographs of 5 machines. Every mixture of two readers' points and of the lenses that the controls allow stays within 0.018, all errors at once in the worst directions within 0.028. The object RightSpinner of the table has it 0.013 away.

## Objects of the table that stand elsewhere

These objects of the table lie farther than the limit from the measured place of their part, so they check nothing.

- **F102:** 0.036 from `flash-26`.
- **F107:** 0.042 from `flash-31`.
- **L103:** 0.033 from `flash-27-front`.
- **Light6:** 0.036 from `l6`.
- **Light7:** 0.041 from `l7`.
- **Spinner5:** 0.074 from `gate-37`.

## Promotion decision

author_ready: every used or optional playfield device has a validated placement, and every other device has a controlled not-applicable record.
