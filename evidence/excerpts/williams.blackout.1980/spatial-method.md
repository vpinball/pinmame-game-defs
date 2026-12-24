# Williams Blackout (game 495) - Spatial method and retained table geometry

Sources:

- Retained community table `Blackout (Williams 1980) v1.0.1 - SBR34.vpx`, SHA-256 `8b62fa464257f7fabfb2a6ac6c85c3360c7a6dfb2b60db50830dc6e792d2c483`, 112779264 bytes, at `external:pinmame-vpx-sources/williams/blackout-1980/sbr34-1.0.1/`. Downloaded from `https://vpuniverse.com/files/file/9109-blackout-williams-1980-schlabber34/`; `retention.json` beside it records the download.
- The download page says: "Bord managed to get a complete set of scans including the playfield (thanks Chris)! The table dimensions and layout are as accurate as possible thanks to those scans. All posts were positioned on the corresponding holes in the PF scan."
- Its vpxtool (git:v0.33.3) extraction `extracted-vpxtool`: 1288 files, 149422129 bytes, manifest SHA-256 `59f4d6100868769d07d42b71ab5552065eae9e4577dee94f9f464358495fe841`. `gamedata.json` gives table bounds left 0, top 0, right 952.9412, bottom 1976.471.
- The table's playfield picture `images/BO-Playfield_GI-ON.png`, 1999 x 4091 pixels, drawn edge to edge. It is made from the scan of a real board and shows the drilled holes, slots and inserts, the outhole opening and the screw holes that the apron covers. One hole is missing from it: at the credits lamp 56 it shows plain wood, and that hole is measured on the stripped boards.
- The photographs under `external:pinmame-manuals/by-machine/williams.blackout.1980/photos/` and the native scan of the booklet's Figure 4 (PDF page 10) under `register-pages/`. The seed names each file with its digest.

## Method

`tools/seeds/williams/blackout-1980-photo-register.json` holds every read, control and check. Independent readers measured the images without seeing table or definition data. Ten images are fitted to the playfield picture through parts visible in both: two stripped boards, a wired underside, the front of another underside, four assembled playfields, the front of a playfield with its apron off, and Figure 4. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

`tools/seeds/williams/blackout-1980-spatial.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 952.9412 and y = raw_y / 1976.471, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 10, 45, 42, 41, 29, 30, 31 | the rollover's slot | `sw10`, `sw45`, `sw42`, `sw41`, `sw29`, `sw30`, `sw31` |
| switches 11-15 | the leaf switch of each green target on the underside, and the target's slot on Figure 4 | `tsw11` ... `tsw15` |
| switch 20 | the target's slot | `tsw20` |
| switches 25-27 | the targets' slots on Figure 4; the contacts are on the bank below the board | `psw25` ... `psw27` |
| switches 33-35 | the foot of each raised target on a photograph, and its slot on Figure 4; the contacts are on the bank below the board | `psw33` ... `psw35` |
| switches 28, 36; solenoids 4, 5 | the bank's long slot in the board | none |
| switches 18, 37, 39 | the hole through which the spinner's crank reaches its leaf switch | `SpinnerRod1`, `SpinnerRod2`, `SpinnerRod3` check it |
| switches 19, 38 | the hole behind the rubber, with the leaf switch below it on the underside | none |
| switch 40, solenoid 6 | the eject hole | `sw40` |
| switches 21, 22, 23; solenoids 18, 17, 19; lamps 25, 26, 27 | the right, left and bottom jet bumper | `sw21`, `sw22`, `sw23` |
| switches 44, 43; solenoids 20, 21 | the slot of the left and right kicker arm | none |
| switch 9, solenoid 1 | the outhole opening | none |
| switch 32 | the contact of the tilt below the board, seen on both undersides | none |
| lamps 1-10, 12-24, 28-49 | the insert's opening in the board; the bulb stands in a socket below it | `l1`, `L2` ... `l48`, `L49` check it; they show no bulb and place nothing |
| lamp 56 | the round hole beside the apron's left edge, with a bulb in it where the apron is off | none |

The lamp placements are projections: the bulb hangs below its insert, and the insert's opening marks it. The wired underside shows a socket under each of these inserts except those of lamps 2 and 22, which its reader did not list; the farthest lies 0.015 from the opening. The controls of that photograph do not surround all of them, so the openings, not the sockets, are published.

Three lamps need a word:

- Lamps 25-27 are the jet bumpers' cap lamps. The booklet's lamp matrix gives 25 to the right bumper, 26 to the left and 27 to the lower one. The SBR34 table draws `l25` at the left bumper and `l26` at the right; the older S34 table follows the booklet. The record follows the booklet, so the SBR34 lights check neither lamp.
- Lamp 38 is measured on the stripped boards. The reader of the playfield picture did not list its insert.
- Lamp 56, the playfield credits lamp, has no light in the SBR34 table.

The top 3-bank's targets are measured on a photograph of an assembled playfield. The stars and prints that the reader matched on it, two of them behind the bank near the rear outline, surround the bank. Figure 4 confirms the targets and its controls surround them too. A second photograph shows the three targets down, level with the board, within 0.006 of the table's objects. The long slot that holds them is measured on the playfield picture from (0.650, 0.080) to (0.788, 0.133) and confirmed by both stripped boards. Figure 3 is another print of Figure 4's drawing, so it checks nothing here.

## Not used

- The playfield picture of the older S34 v1.1 table is blank under the apron and its y scale differs: FIRE AGAIN lies at .829 there and at .860 on the scan. No coordinate comes from that table.
- One small diode socket stands below FIRE AGAIN on the second underside, at about (.43, .90). It has no hole of its own in the board, and no source names it.

## General illumination

The SBR34 script switches its general illumination with solenoid 15, as the drawing set does. The strings have no controller address of their own, no source prints a socket count, and their bulbs are not placed.

## Not applicable

Lamps 50-55 and 57-64 are backbox insert-board lamps (`insert-board.md`, `lamp-wiring.md`); lamp 11 is unused. Switches 1-8, the cabinet flipper buttons and the service inputs are cabinet or service devices; switches 16, 17, 24 and 47-64 are unused; switch 46 is PinMAME's copy of the right flipper button. Solenoids 2, 3, 7, 8 and 22 are unused; 9-13 (sound lines), 14 (knocker), 15 (Special Relay), 16 (coin lockout) and 23 (game-on relay) are backbox, cabinet or internal devices; 45-48 are PinMAME's fabricated flipper outputs.
