# Tales of the Arabian Nights (Williams, 1996) spatial review

Status: author_ready. Every switch, solenoid, lamp and general illumination bulb on the playfield is located and validated.

The matching source is the retained known-working `Tales of the Arabian Nights (Williams 1996).vpx` at SHA-256 `487375925e6f44998cd416b6d28983f08144d2bfe7a1432ac9ad16af7b23fec0`. The retained `vpxtool git:v0.33.3` extraction produced the embedded script at SHA-256 `c4a742f2188c9e3dcba70a7717d5b8985bbd1d913cc05c17df3b2f9d341b876b`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=2164`, and every canonical coordinate is x/952 and y/2164 (not 2162) rounded to at most six fractional places.

## Evidence decisions

- The embedded VPX script is the runtime address and causality authority; the Williams operations manual is the physical inventory, quantity, polarity, and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry.
- The retained manual PDF carries a genuine OCR text layer, but `pdftotext -layout` badly garbles the multi-column switch/solenoid/lamp tables. Every printed table used here was re-verified visually against the 300 dpi rendered pages and transcribed into `external:pinmame-review-artifacts/tales-of-the-arabian-nights-1996/manual-transcription.md`.
- Two switches (31, 42) and two mechanism-driven switches (56, 57) have no dedicated playfield trigger object because the retained script sets their public state directly from another mechanism's continuous position (trough ball-release event, Genie figure rock angle, Spinning Lamp Unit disc rotation) rather than from a discrete Hit event. Those addresses are explicit documented projections onto the real table object that carries the underlying mechanism state.
- G.I. classification: printed page 2-40 enters the G.I. rows' connectors under the wrong location columns (strings 1-3 `J106` under Backbox, strings 4-5 `J105` under Playfield) while the same rows print the #44 bulb under Playfield and the #555 bulb under Backbox. The manual's own Power Driver Board A-20028 connector list (printed 3-26) names `J106-1..3`/`J106-7..9` "G.I. to playfield" and `J105-5/6`/`J105-10/11` "G.I. to insert panel", so GI addresses 0-2 are the dimmable playfield strings and GI addresses 3-4 the always-on backbox insert-panel strings (address 4 also feeding the coin door through `J104`). GI 3-4 carry controlled `cabinet_or_service` records. The former conflict over GI address 2 is withdrawn: the retained script's playfield dimming on that address agrees with the machine.
- This retained table is smaller and older than the VPW mods used for several other curated WPC games (944 files, no VPW authorship). It renders all playfield G.I. from address 2 through lit/unlit texture swaps and 18 ambience lights (no bulb mesh, falloff radii of 100-200 units), not per-socket bulb objects, so the script's single binding proves no bulb's string (in the one recorded attract-mode harness run the ROM moved GI 0-2 together, which is why a single stand-in looks right there; gameplay lighting was not traced). Photographs settle the strings: one shows the playfield with only the left string lit and one with only the right, the wires of the third are orange, and an underside carries the wire colours in pencil.
- Flashers 16, 17, 20, 25 and 28 and the skill-shot switches 63-65 are measured from the photographs and the manual's drawings. The table's Light objects and primitive origins for them, 0.04 to 0.21 away, lie on no hole, insert or target. Every other placement was compared with the flattened playfield picture and with the drawings on printed 2-39 and 2-41.
- Flashers 25 and 26 each light a dome of the back panel besides their playfield insert. The wire colours on the photographed domes are those of the two circuits (Blue-Brown and Blue-Red); the manual's table counts only the insert and the backbox bulb. The drawing on printed 2-41 has no leader for 26.
- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both PinMAME core and manual provenance.

## Explicit projections

- Switch 31: Projected onto the trough Ball 1 kicker position (sw32): the retained script's ball-release handler (SolRelease) kicks the ball resting on switch 32 and pulses trough-eject opto 31 in the same event (vpmTimer.PulseSw 31), and the manual switch-location map places the trough-eject opto immediately outboard of Trough Ball 1.
- Switch 42: Projected onto the Genie figure (Primitive GenieP, table object center): public switch 42 (Genie Target) is set from UpdateGenie's rocking-angle threshold (GenieAngle > 4.5) on the figure itself, not from a discrete trigger-hit event on either physical target blade.
- Switch 56: Projected onto the Spinning Lamp Unit disc center (Primitive LampPr/LampPr1/LampPr3, table object center at raw (510, 840)): SpinnerBallTimer_Timer pulses public switch 56 (Lamp Spin CCW) whenever the disc's simulated rotation crosses a position threshold while spinning counter-clockwise; there is no fixed sensor object.
- Switch 57: Projected onto the Spinning Lamp Unit disc center; see switch 56. SpinnerBallTimer_Timer pulses public switch 57 (Lamp Spin CW) at the same thresholds while the disc spins clockwise.

## General illumination

| Public address | Wires | Bulbs | Where |
| ---: | --- | ---: | --- |
| 0 | Brown and White-Brown | 14 | Two in the right half of the back panel, one in the rear right corner, two behind the magic lamp and one beside the inner loop, two beside the shooter lane, the right inlane guide, the right slingshot (2), the right flipper lane (2) and one under the apron at the front right. |
| 1 | Orange and White-Orange | 14 | The three jet bumpers, the one at the middle of the rear, two behind the lock, seven beside the bazaar and the right loop, and the one in the hood of the skill shot. |
| 2 | Yellow and White-Yellow | 16 | Two in the left half of the back panel, one in the rear left corner, three behind and beside the left ramp, three at the left edge and the one beside them, the one under the left eject's violet plate, the left inlane guide, the left slingshot (2) and the left flipper lane (2). |

- The round red insert at the front left, under the apron: the underside photographs show no socket at it.
- The table's 18 FadingGIlights: ambience lights with no bulb mesh.

### Back panel

The front view of the panel has 20 details of the printed art as controls (largest miss of one left out 0.0071), the bare panel 14 holes and corners (0.0049). The panel's sides land at x -0.001 and 1.0071, the two sides of the playfield.

| Hole | x | Offset between the two views |
| --- | ---: | ---: |
| flasher opening, left | 0.155 | 0.0027 |
| flasher opening, right | 0.889 | 0.0048 |
| panel-left-inner | 0.141 | 0.0012 |
| panel-left-outer | 0.035 | 0.0026 |
| panel-right-inner | 0.825 | 0.002 |
| panel-right-outer | 0.945 | 0.0021 |

## Photo register

`tools/seeds/williams/tales-of-the-arabian-nights-1996-photo-register.json` holds the pixel reads and `tools/playfield_register.py` fits them. Pixel reads by separate readers who saw only gridded crops of the images, never table coordinates or definition data. Each reader worked on its own set of crops. The hole at the third right rail screw, the fastener and the small hole at the rear left corner and the rear corners of the wood on the left-string photograph were first read by the curator; a later reader repeated all but the wood corner to within two pixels. The curator matched each read to its part and chose the checks. Where a socket stands off the wood, the hole under it is used when it can be seen, otherwise the barrel. Left out as controls: the rear left wood corner on the right-string and all-lit photographs and the rear right one on the left-string and all-lit photographs, which land 0.015 to 0.019 from the table corner; five inserts whose centre glare shifts by 0.011 to 0.013; and on both drawings the inserts of lamps 18, 22, 32 and 75, which the drawings show 0.011 to 0.024 from the printed playfield, and of lamp 71, which they do not show. Every check must land within 0.0125 of the playfield, controls within 0.02 of a position take no part in measuring or checking it, and all positions are inside their controls both where they are measured and on a picture that checks them.

| Picture | Controls | Largest residual | Largest miss of a control left out |
| --- | ---: | ---: | ---: |
| drawing-2-33 | 17 | 0.0042 | 0.0095 |
| drawing-2-41 | 17 | 0.0032 | 0.0056 |
| table-picture | the frame itself | - | - |
| top-all-lit | 28 | 0.0054 | 0.0071 |
| top-left-string-lit | 48 | 0.007 | 0.0072 |
| top-right-string-lit | 32 | 0.0044 | 0.0084 |
| underside-assembly | 41 | 0.0074 | 0.0084 |
| underside-complete | 7 | 0.0024 | 0.0102 |
| underside-pencilled | 23 | 0.0059 | 0.0065 |
| underside-rear | 18 | 0.0041 | 0.0061 |

| Position | x | y | Checks |
| --- | ---: | ---: | --- |
| bottom-skill | 0.922 | 0.45 | drawing-2-41 0.0015; pocket.65 0.0055 |
| device.bazaar-flasher.emitter | 0.77 | 0.383 | underside-pencilled 0.0023; top-left-string-lit 0.002; top-right-string-lit 0.0021; drawing-2-41 0.0021 |
| device.inlane-flashers.emitter | 0.103 | 0.776 | underside-assembly 0.0006; top-all-lit 0.0029; top-left-string-lit 0.0055 |
| device.inlane-flashers.emitter.2 | 0.809 | 0.776 | underside-assembly 0.0023; top-all-lit 0.0025; drawing-2-41 0.0063 |
| device.left-eject-flasher.emitter | 0.045 | 0.588 | underside-assembly 0.0038; drawing-2-41 0.0024 |
| device.left-eject-flasher.emitter.2 | 0.045 | 0.631 | underside-assembly 0.0025; drawing-2-41 0.0037 |
| device.ramp-flasher.emitter | 0.228 | 0.199 | underside-pencilled 0.0023; top-left-string-lit 0.0021 |
| device.start-tale-flashers.emitter | 0.381 | 0.307 | underside-rear 0.0008; drawing-2-41 0.0038 |
| gi.string-1.emitter.10 | 0.731 | 0.723 | underside-assembly 0.004; underside-pencilled 0.0089; top-all-lit 0.0103 |
| gi.string-1.emitter.11 | 0.696 | 0.766 | underside-assembly 0.0027; top-all-lit 0.0007 |
| gi.string-1.emitter.12 | 0.758 | 0.803 | underside-assembly 0.002; top-all-lit 0.0007 |
| gi.string-1.emitter.13 | 0.692 | 0.823 | underside-assembly 0.0022; top-all-lit 0.01 |
| gi.string-1.emitter.14 | 0.856 | 0.915 | top-all-lit 0.0073 |
| gi.string-1.emitter.3 | 0.938 | 0.026 | underside-rear 0.0078 |
| gi.string-1.emitter.4 | 0.683 | 0.134 | underside-pencilled 0.0021; underside-complete 0.0064; underside-rear 0.0084 |
| gi.string-1.emitter.5 | 0.72 | 0.152 | underside-complete 0.0076; underside-pencilled 0.006; underside-rear 0.0033 |
| gi.string-1.emitter.6 | 0.656 | 0.243 | underside-rear 0.0037; top-right-string-lit 0.0058 |
| gi.string-1.emitter.7 | 0.963 | 0.561 | underside-pencilled 0.0009; underside-complete 0.0034 |
| gi.string-1.emitter.8 | 0.913 | 0.57 | underside-assembly 0.0004; underside-complete 0.0035; underside-pencilled 0.0004 |
| gi.string-1.emitter.9 | 0.837 | 0.616 | top-all-lit 0.0023; underside-assembly 0.0029; underside-pencilled 0.0063 |
| gi.string-2.emitter.10 | 0.761 | 0.325 | underside-pencilled 0.0004; top-left-string-lit 0.0072; top-right-string-lit 0.0078 |
| gi.string-2.emitter.11 | 0.766 | 0.356 | underside-pencilled 0.0032; top-right-string-lit 0.0053; top-left-string-lit 0.0065 |
| gi.string-2.emitter.12 | 0.889 | 0.371 | underside-pencilled 0.0003; top-right-string-lit 0.004; top-all-lit 0.0061 |
| gi.string-2.emitter.13 | 0.765 | 0.417 | underside-pencilled 0.0035 |
| gi.string-2.emitter.14 | 0.89 | 0.433 | underside-pencilled 0.0007; top-all-lit 0.007 |
| gi.string-2.emitter.2 | 0.533 | 0.073 | underside-pencilled 0.0015 |
| gi.string-2.emitter.5 | 0.559 | 0.183 | underside-pencilled 0.0011 |
| gi.string-2.emitter.6 | 0.564 | 0.215 | underside-pencilled 0.001 |
| gi.string-2.emitter.7 | 0.84 | 0.244 | underside-pencilled 0.0065 |
| gi.string-2.emitter.8 | 0.922 | 0.292 | drawing-2-41 0.0004 |
| gi.string-2.emitter.9 | 0.879 | 0.306 | underside-pencilled 0.0019 |
| gi.string-3.emitter.10 | 0.044 | 0.494 | underside-pencilled 0.0111 |
| gi.string-3.emitter.11 | 0.041 | 0.551 | top-all-lit 0.0069; top-left-string-lit 0.0057; underside-pencilled 0.0118 |
| gi.string-3.emitter.12 | 0.077 | 0.617 | top-all-lit 0.0036 |
| gi.string-3.emitter.13 | 0.181 | 0.722 | underside-assembly 0.0035; top-left-string-lit 0.0005 |
| gi.string-3.emitter.14 | 0.214 | 0.766 | underside-assembly 0.0048; top-all-lit 0.01 |
| gi.string-3.emitter.15 | 0.152 | 0.803 | underside-assembly 0.0058; top-all-lit 0.0008 |
| gi.string-3.emitter.16 | 0.218 | 0.823 | top-all-lit 0.0008; underside-assembly 0.0054 |
| gi.string-3.emitter.3 | 0.108 | 0.056 | top-left-string-lit 0.0076 |
| gi.string-3.emitter.4 | 0.206 | 0.124 | underside-assembly 0.004; top-left-string-lit 0.0089 |
| gi.string-3.emitter.5 | 0.2 | 0.14 | underside-assembly 0.0032; underside-rear 0.0101; top-left-string-lit 0.0039 |
| gi.string-3.emitter.6 | 0.161 | 0.336 | underside-pencilled 0.0036; underside-rear 0.0073 |
| gi.string-3.emitter.7 | 0.038 | 0.38 | underside-assembly 0.0035; underside-pencilled 0.0015 |
| gi.string-3.emitter.8 | 0.069 | 0.439 | top-all-lit 0.0092; top-left-string-lit 0.008; underside-pencilled 0.009 |
| gi.string-3.emitter.9 | 0.223 | 0.44 | top-left-string-lit 0.0025; top-all-lit 0.0115 |
| middle-skill | 0.922 | 0.383 | drawing-2-41 0.0011; pocket.64 0.0054 |
| top-skill | 0.923 | 0.316 | drawing-2-41 0.0008; pocket.63 0.0051 |

## Counts

- Placements: 194
- Located input addresses: 42
- Located output bindings: 101
- Inputs with a controlled `cabinet_or_service` record: 17
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 2
- Inputs with a controlled `unused` record: 18
- Outputs with a controlled `cabinet_or_service` record: 4
- Outputs with a controlled `virtual` record: 28

## Promotion decision

No authoring-critical placement, quantity or semantic question remains open, and the definition carries no conflicts. Two points are weaker than the rest and are stated on their devices: the second bulb of flasher 16 has a hole and a leader on the drawing but no photograph with its socket fitted, and the skill shot's lamp is given to string 2 by the colours of a harness plug beside it. The record is `author_ready`.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/tales-of-the-arabian-nights-1996/extracted-vpxtool.manifest.json`, SHA-256 `761846f3369203502a9083c19e46a0da046893a46df43abc734a53c61b19a04d`, 944 files, 128702095 bytes.
- Restoration photographs, drawing renders and pixel reads `external:pinmame-review-artifacts/tales-of-the-arabian-nights-1996/gi-photographs`, manifest SHA-256 `d88defcd2dc0ef22cb7a43deb122dde5ab118e73b733106d9b308c5eda2d34b1`.
- Human transcription of every printed table read from the rendered manual pages, SHA-256 `fd33e241ed3715c93213ced0f051df1a72a1d042eb9dda0536273eb3b84ac176`.
- Flipper button harness run `external:pinmame-runtime-evidence/tales-of-the-arabian-nights-1996/totan_14-flipper-button-polarity/run.json`, SHA-256 `e28cb9c5101d4e94fddc4ff9afa19e259e9381ca27f9704fd0861763d0949b1c`: the ROM fires each lower flipper from both optos of its cabinet button.
- Attract-mode G.I. harness run `external:pinmame-review-artifacts/tales-of-the-arabian-nights-1996/harness/run3-scenario-attract.json`, SHA-256 `fea7675de0c9f542bbf3841a1bc4728bb1e13bcbcb98908dfc65ecf7186bf572`, from scenario `tools/harness-scenarios/wpc-95/totan-attract-gi-observe.json` (SHA-256 `a83c1e82f1cb7f329a27b07d7bdbd52e763e6fed5e98100507c191d4f939d4db`), with the run directory pinned by `external:pinmame-review-artifacts/tales-of-the-arabian-nights-1996/harness/run3-scenario.manifest.json` (SHA-256 `2e23f59ffaad461b238947971d76a3c10a9b331ada92b12d851c1e30ac2d80e9`); totan_14.zip SHA-256 `3ec0c9147f0a91cab94aa40ca931dfed3fa7e999f450daac0b2c43bbd092dab6`, pinmame64.dll SHA-256 `deb2c99f44af3ae669a716943e737aca4b6b5126d5a786544206d0e7bd77e83c`. GI 3-4 held at level 8 throughout; in this attract-mode run GI 0-2 moved together between levels 0 and 3-8.
