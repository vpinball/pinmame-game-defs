# TRON: Legacy Pro (Stern, 2011)

Coverage: **partial - physical inventory, PinMAME bindings, wiring, mechanisms, initial state and edition boundary are validated; the places of the parts on the back panel and of the two slingshot reflectors are open**

## Identity and evidence precedence

This definition covers non-`h` drivers `trn_110`, `trn_120`, `trn_140`, `trn_150`, `trn_160`, `trn_170`, `trn_174`, and `trn_17402`. PinMAME roots them under LE firmware for software lineage, but they run the physically different Pro playfield. The official Pro service charts govern installed hardware and wiring. The known-working LE script is ground truth only for shared callbacks, motion, ball routing, and controller behavior; no LE-only device is projected onto Pro. IPDB 5682 identifies this first-edition Pro product as model I-00B9.

No table of the physical Pro exists in the searched collections. The VPForums showfile 15427 candidate `Tron Legacy (Stern 2011)_Bigus(MOD)4.0.vpx` is retained under `external:pinmame-vpx-sources/stern/tron-legacy-pro-2011/rejected/vpforums-showfile-15427/source` and was extracted with vpxtool `git:v0.33.3` under the corresponding rejected `analysis` and `extraction` folders. It is conclusively Limited Edition, not Pro: the script declares `cGameName = "trn_174h"`, working output 3 resets a four-drop bank through `DTBank4.SolDropUp`, and the upper-left flipper is staged from `SolLFlipper` through `LeftFlipper1` with the dedicated `SolCallback(12)` hook commented out and no D13/D14 (public 88/87) inputs—the LE control topology, not the Pro one. This candidate is explicitly rejected and retained only as negative identity evidence; it must not supply Pro coordinates or provenance. The downloaded ZIP is retained beside it under `download-archive`.

## Placements

Every placement is measured on the Pro itself. The coordinate frame is a flat picture of the bare Pro board, whose holes, slots and inserts give most positions directly. The manual's Pro location drawings (PDF pages 50, 52 and 54) and its rubber parts drawing (PDF page 41) are fitted to that board and supply what the board does not show: the parts under and above it. The manual's pages are one drawing, so each such part is checked elsewhere, within .025 of the board's size: the coils, relays and target bank on the screw holes of a bare board's underside, the domes and spinners on photographs taken from several directions, the slingshot bulbs and the trough on their openings in the board, flasher 29 on the Limited Edition table, and the bulb under the FLYNN'S plastic on the size of its hole. Two positions rest on the manual's drawing alone: the bulbs under the apron's windows (outputs 20 and 21). The parts of the back panel and the two light reflectors on the slingshot plastics have no source that settles them; they are observed, and the record is partial because of them. `reports/spatial/stern/tron-legacy-pro-2011.json` lists every position, its basis and its checks.

- Ramp switches 34, 35, 37 and 38 are located on photographs of Pros taken from different directions. The numbers that the manual prints on the ramps are up to .03 away from them. The retained Limited Edition table has the same four switches within .025; it supplies no coordinate.
- The six bulbs and two domes on the back panel stand where the panel's drawing puts them on its clear sheet. That sheet is narrower than the board: it runs from .04 to .96 of the board's width. Photographs of another Pro agree within .01 when both are given one assumed focal length. With other lenses only two of the eight stay within .02, and the depth changes by up to .13, so the photographs confirm none of them. Two photographs of one lit Pro from clearly different heights or sides, with the whole panel and the inserts in view, would settle them.
- The two reflectors stand where the manual draws them. The Limited Edition's table has both more than .04 nearer the player, and no photograph from above settles which is right.
- Trough balls 18, 19 and 20 are projected along the trough at one ball diameter each. The six back panel bulbs, the two back panel domes, the video game's flasher and flasher 29 are projected onto the playfield.
- The general illumination has 25 bulbs in the playfield, one #555 bulb in the reflector on each slingshot plastic and six bulbs on the back panel. The wiring diagram prints ten back panel bulbs and says quantities may change during production; the Pro's own back panel assembly and a photograph of a lit Pro show six. The same circuit lights the coin door, with two bulbs in the US and three in Europe.
- Flasher 29 (RECOGNIZER) shines through the RECOGNIZER insert in front of the three-target bank, together with lamp 44. The Recognizer model that stands on the clear plastic over the front of the disc has no lamp on a Pro; its parts list names none. The manual's location drawings show the model further forward and print the numbers 29 and 52, 53 on it.
- Down switch 52 and up switch 53 share one placement, the middle of the four fixing points of the target bank's motor assembly. No source shows where in the assembly the two switches stand.
- Switch 41 is placed in the middle of its beam, between the two housings at the disc's front corners.
- The four TRON standups share one long opening on the left and face right. The four CLU and Zen rollovers, both outlanes, the inner loop and both orbits have their own slots in the board.
- The disc motor's direction and power relays (outputs 3 and 30) and the target bank's motor relay (output 6) are small tilted relay boards under the rear of the playfield, not at the parts they control.

## Initial balls, launcher, and eject

Four balls occupy trough switches 18-21. Output 1 ejects through jam opto 22 toward shooter switch 23; the proven table uses 90 degrees and force 8. Output 2 drives the auto launcher while retaining a manual plunger. Flynn's video-game eject holds on switch 11 and output 4 ejects at 200 degrees, force 24, Z 0.4, with variance 2.

## Pro TRON bank and Recognizer bank

Pro switches 1-4 are fixed TRON standups, not drop targets. Output 3 is therefore the disc-direction relay and must not reset or animate them. The common three-target Recognizer bank uses hit switches 49-51, output 6, down switch 52, and up switch 53. The proven 29-step recreation starts down, raises targets to Z -20, lowers them to -76, and removes target collisions near the lower endpoint. The Pro's Recognizer model is fixed and switches 54-56/output 23 retain their Pro service-chart meanings instead of the LE motion system.

## Spinning disc and orbit post

The Rinzler identity disc is a real rotating ball-contact surface. Output 5 supplies disc power, output 3 selects direction, and output 30 is the physical motor relay. Switch 41 is the disc-area opto, not an index sensor. The proven recreation uses maximum turntable speed 8, direction steps ±40, a 10 ms motion timer, and 0.1-per-tick coast-down. Output 7 raises the orbit post while active and drops it while clear; there is no post endpoint sensor.

## Flippers and playfield routes

Output 12 drives the upper-left flipper used for the right ramp. The official Pro dedicated-switch chart on PDF page 49 identifies D13/D14 public 88/87 as its button and normally-closed EOS; the LE chart on PDF page 55 leaves both contacts blank. The proven script's commented output-34 compatibility hook is not another coil: local staged-flipper key handlers directly call `SolULFlipper`, while physical output 12 remains authoritative. Lower flippers are 15/16 with button/EOS pairs 84/83 and 82/81. Ramps use switches 34/35/37/38, right inner loop 39, orbits 43/46, and spinners 36/44. CLU lanes are 14/25/28, ZUSE targets 7/8/13/48, Zen rollover 12, and outlanes 24/29. Pops pair 9/30, 10/31, 11/32; slings pair 13/26 and 14/27.

## Lighting and edition boundary

The Pro lamp map is physically different from LE: 1-35, 37-45, 48-53, 55-64, and 66 are populated; 36, 46, 47, 54, and 65 are unused. Start/Tournament are 1/2. Bumper lamps 60-62 are factory LEDs; 35 and 44 use #44 bulbs; the other populated Pro matrix positions use #555 bulbs. Public custom channels 101-106 exist through the common PinMAME TRON transport but the stock Pro lacks the LE tricolor ramp assembly, so they are explicit unpopulated channels. Do not import the LE four-drop reset, moving Recognizer/sensors, LED lamp numbering, dome mapping, or ramp-light hardware.

## Author construction checklist

- Build the four-ball trough, manual/auto shooter, Flynn eject, fixed TRON standups, two-position Recognizer target bank, rotating disc with physical ball interaction, orbit post, three flippers with all Pro button/EOS contacts, pops, slings, ramps, loops, orbits, spinners, CLU/ZUSE targets, Zen rollover, and every flasher group.
- Preserve target-bank collision enablement, disc friction/throw, held-ball states, unsensed post motion, and the upper-flipper shot geometry. Cosmetic animation is insufficient.
- Bind all 64 matrix inputs, dedicated/DIP spaces, physical outputs 1-32, synthetic game-on 33, explicit unused VPX compatibility address 34, lamps 1-80 plus explicit 101-106 compatibility channels, GI 0, and the 128x32 four-bit DMD.

## Sources

- `manual.tron-legacy-pro-le.2011`: official Stern manual, SHA-256 `1212d9f1f5bdb33e9b248299d0e1693ad1103f82129234a1348f0aa8edd47e84`; Pro switches/coils/lamps PDF pages 49/51/53, location maps 50/52/54, Recognizer assembly 23, back panel assembly 28, playfield drawing without domes 41 and general illumination wiring 94.
- `scan.tron-legacy-pro.bare-playfield` and the `photo.tron-legacy-pro` sources: the bare board and nine photographs of Pros, retained under `external:pinmame-manuals/by-machine/stern.tron-legacy-pro.2011` and its neighbour `stern.tron-legacy-pro.2011-forum-photographs`. `photo.tron-legacy.bare-underside`, also there, shows the underside of a bare TRON board.
- `vpx-table.tron-legacy-le-v11`: Limited Edition table, only a check of ramp switches 34, 35, 37 and 38 and of flasher 29. It contradicts the manual's drawing on the two slingshot reflectors.
- `vpx.tron-legacy-le-vpm-1.1.4`: known-working shared-hardware reference at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `d257913fb05fa054bbf15a8605d4b9b3af2887514355784cbfbc5c92a36adfcc`.
- `runtime.tron-legacy-pro.boot-start`: exact `trn_174` harness with the shared target bank initialized down on switch 52, SHA-256 `51af7aa06cbdd8286101a9dba0b8d2376f957d14a9ae6b0172ed6806683be490`.
- `pinmame.core.4ec52ff0ac13`: pinned SAM transport, driver family, DMD, GI, tricolor address allocation, and game-on output.
