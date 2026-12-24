# Frontier (Bally 1980) spatial audit

Coverage: **author_ready**.

The coordinate source is the retained `Frontier (Bally 1980).vpx` (bord v2.0) at SHA-256 `39a399a28bff018efc10e91109bf455f2702516c10b10c18764ac31a12a8dbf2`, extracted with vpxtool git:v0.33.3 (1068 files, 68,276,966 bytes, canonical manifest `a463dacd3606d3ecc9920adb64223b9c2b9d2d5a79f76209a7571efbad7950ec`). Its bounds are `left=0 top=0 right=952 bottom=1974`, so a coordinate taken from a table object is x/952 and y/1974 rounded to six places. One measured on the table's playfield scan or on a photograph is rounded to three.

Placements by status: 124 validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (22 cabinet_or_service, 32 dip_switch, 27 unused, 2 virtual).

## Evidence decisions

- Switch, coil and flipper placements are the objects the script binds, confirmed on photographs of bare boards by the register below, except the outhole and its kicker, the slingshot coils and contacts, the panel tilt and the gate, which are measured there, and the outer two side drop targets, which the factory drawing confirms.
- They were also compared with the manual's Figure V with `tools/drawing_callouts.py`: 30 of 38 checked placements land within 0.07 normalized of their own callout under both the control fit and the leave-one-out callout fit. Figure V prints solenoid self-test numbers in squares and switch numbers in circles, so the two are checked as separate pages of one image. The rest miss by more than the limit under one fit or the other, so the drawing does not confirm them (`device.gate.effect`, 0.075; `device.right-slingshot.effect`, 0.087; `switch.30-point-rebound.upper-left-rebound-lower`, 0.132; `switch.bottom-thumper-bumper.sensor`, 0.082; `switch.right-flipper-feed-lane.sensor`, 0.077; `switch.right-outlane.sensor`, 0.087; `switch.right-slingshot.sensor`, 0.118; `switch.saucer-rollover-button.sensor`, 0.074); the photographs decide those.
- Switch 1 has four parallel contacts; each has its own placement on its rubber wall (sw1a1-sw1a4), beside the hole its blade comes through.
- Each slingshot has two leaf switches on one address, placed at the two holes behind the rubber. The panel tilt is placed; the plumb bob and ball tilt on the same address are in the cabinet.
- The spinner is the table's object, checked against the two posts that carry it: it lies 0.0001 from the line between them and 0.0018 from that line's middle.
- The in-line drop-target reset is projected onto the mean of its three targets and the right-bank reset onto its middle target; both coils are hidden assemblies under their banks.
- The gate (17) is placed in the middle between the two posts that carry its housing at the top of the saucer lane, where Figure V prints 11 with an arrow. The table's invisible gate Gate2 stands 0.05 away.
- The thumper bumper lamps 10, 26 and 42 are placed at the bumpers' centres.
- Back box lamps 11, 13, 27, 29, 45 and 61, the knocker, the coin lockout, the K1 relay, all other cabinet and service switches, the option switches, the displays and the synthetic flipper states 45 and 47 (virtual) take controlled `not_applicable` records.

## Positions measured on photographs

The frame is the table's own playfield image, `Frontier PF.png`, a flat scan of a real bare playfield that the table draws edge to edge, apron wood included. Every position read on it must be confirmed on a photograph. 10 photographs are fitted to it through the inserts, cut-outs and holes they share with it, and independent readers took the pixels without seeing any table or definition data.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `playfield-scan` | the table's playfield image, a flat scan of a bare playfield from above | the frame itself | - | - |
| `board-a` | new bare board, from above | 121 | 0.004 | 0.0054 |
| `board-b` | the same new board, from its rear | 132 | 0.0047 | 0.0052 |
| `board-c` | the same new board, from its front | 130 | 0.0038 | 0.004 |
| `board-d` | another owner's bare board, from above | 130 | 0.0074 | 0.0092 |
| `under-a` | first restored board from below, wired | 77 | 0.0071 | 0.0085 |
| `under-c` | another machine's wired playfield from below | 51 | 0.0117 | 0.0122 |
| `under-d` | rear of the first restored board from below, sockets being fitted | 14 | 0.004 | 0.0048 |
| `under-e` | rear right of the same board at that stage | 15 | 0.01 | 0.0388 |
| `under-j` | rear of the old playfield from below, wired as it came out of the machine | 47 | 0.0083 | 0.0123 |
| `under-k` | the same old playfield from below, whole, partly stripped | 44 | 0.003 | 0.0039 |

The largest offset between a measured position and any of its checks is 0.0141, against a limit of 0.02 normalized; generation fails beyond it. Controls enclose every position but the panel tilt, both where it is measured and in a photograph that checks it.

### The panel tilt

The panel tilt is accepted by the extrapolation rule of `docs/SPATIAL.md`. Photographs of two owners' playfields show the two screws of the switch, or their holes, 0.0006 apart (under-c: 0 beyond its controls, largest leave-one-out error 0.0122; under-k: 0.0712 beyond its controls, 10 controls held out over 0.1457, worst error 0.004). The front right corner of the board, the only control in front of the switch, is outside the second photograph. Figure V prints its 07 there a little farther away than the callout limit, so the drawing does not decide it.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `bumper.bottom` | 0.453 | 0.374 | 0.0017, 0.0012, 0.0011, 0.0018, 0.0004, 0.001 |
| `bumper.left` | 0.329 | 0.274 | 0.0008, 0.0005, 0.0012, 0.0015, 0.0024, 0.0001 |
| `bumper.right` | 0.559 | 0.274 | 0.0006, 0.0004, 0.001, 0.0016, 0.0004 |
| `flipper.left` | 0.286 | 0.833 | 0.0018, 0.0007, 0.0021, 0.0006, 0.0012 |
| `flipper.right` | 0.622 | 0.833 | 0.0014, 0.0008, 0.0022, 0.0013, 0.0007 |
| `gate-post.front` | 0.651 | 0.157 | 0.0004, 0.0011 |
| `gate-post.rear` | 0.731 | 0.101 | 0.0016, 0.0012, 0.0018, 0.0027 |
| `outhole` | 0.466 | 0.962 | 0.001, 0.0019, 0.0017 |
| `panel-tilt` | 0.793 | 0.809 | 0.0006 |
| `rebound.left-side` | 0.091 | 0.505 | 0.0015, 0.0024, 0.0021, 0.0015, 0.0031, 0.0032, 0.003 |
| `rebound.top-right` | 0.676 | 0.217 | 0.001, 0.0004, 0.0016, 0.0016, 0.004, 0.0039, 0.004 |
| `rebound.upper-left-lower` | 0.181 | 0.29 | 0.0005, 0.0007, 0.0005, 0.0015, 0.0062, 0.0012, 0.0037 |
| `rebound.upper-left-upper` | 0.21 | 0.221 | 0.0005, 0.0005, 0.0012, 0.0021, 0.0021, 0.003 |
| `rollover.a-lane` | 0.348 | 0.167 | 0.0002, 0.0006, 0.001, 0.0022, 0.0024 |
| `rollover.b-lane` | 0.453 | 0.167 | 0.0004, 0.0006, 0.0012, 0.002, 0.0004 |
| `rollover.c-lane` | 0.558 | 0.167 | 0.0008, 0.0008, 0.0015, 0.0018, 0.0012 |
| `rollover.left-feed-lane` | 0.122 | 0.711 | 0.0012, 0.0013, 0.0007, 0.001, 0.0006, 0.0016 |
| `rollover.left-outlane` | 0.054 | 0.711 | 0.0018, 0.001, 0.0007, 0.0004, 0.0024, 0.0019 |
| `rollover.right-feed-lane` | 0.783 | 0.712 | 0.0008, 0.0005, 0.0009, 0.0011, 0.0016, 0.0023 |
| `rollover.right-outlane` | 0.851 | 0.712 | 0.0013, 0.0003, 0.0014, 0.001, 0.0024, 0.0023 |
| `saucer` | 0.785 | 0.261 | 0.0004, 0.002, 0.0011, 0.0022, 0.0016 |
| `slingshot-coil.left` | 0.224 | 0.719 | 0.0008, 0.0013, 0.0009, 0.0012 |
| `slingshot-coil.right` | 0.677 | 0.723 | 0.0008, 0.0013, 0.0002, 0.0013 |
| `slingshot-switch.left-front` | 0.255 | 0.743 | 0.0008, 0.0013, 0.0006, 0.0008, 0.0008 |
| `slingshot-switch.left-rear` | 0.209 | 0.692 | 0.0006, 0.0016, 0.0012, 0.0004, 0.0014 |
| `slingshot-switch.right-front` | 0.651 | 0.745 | 0.0012, 0.0012, 0.0006, 0.0013, 0.0013 |
| `slingshot-switch.right-rear` | 0.696 | 0.694 | 0.001, 0.0014, 0.0009, 0.0012, 0.0013 |
| `spinner-post.left` | 0.718 | 0.349 | 0.0017, 0.0017, 0.0004, 0.0024 |
| `spinner-post.right` | 0.871 | 0.382 | 0.0024, 0.0018, 0.0029 |
| `target.center` | 0.452 | 0.419 | 0.0016, 0.0016, 0.0004, 0.0018, 0.0004, 0.002, 0.0059 |
| `target.grizzly` | 0.189 | 0.103 | 0.0007, 0.0013, 0.0011, 0.0037, 0.0131 |
| `target.in-line-front` | 0.132 | 0.361 | 0.0012, 0.0015, 0.0014, 0.0015, 0.0014, 0.001 |
| `target.in-line-middle` | 0.11 | 0.327 | 0.0012, 0.0015, 0.0009, 0.0016, 0.0012, 0.0011 |
| `target.in-line-rear` | 0.087 | 0.293 | 0.0009, 0.0011, 0.0006, 0.0013, 0.0007, 0.0011 |
| `target.left` | 0.08 | 0.436 | 0.0015, 0.0024, 0.0021, 0.001, 0.0099 |
| `target.right` | 0.699 | 0.364 | 0.0018, 0.0015, 0.0018, 0.0024, 0.0063 |
| `target.side-middle` | 0.831 | 0.476 | 0.0021, 0.0016, 0.0014, 0.0025, 0.0029 |

The lamps' inserts and sockets:

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `lamp.1` | 0.381 | 0.777 | 0.0005, 0.0013, 0.0004, 0.0007, 0.0012, 0.004, 0.0007, 0.0014 |
| `lamp.2` | 0.38 | 0.741 | 0.0009, 0.0013, 0.0005, 0.0013, 0.0008, 0.0021, 0.0012, 0.0018 |
| `lamp.3` | 0.38 | 0.705 | 0.0013, 0.001, 0.0008, 0.0011, 0.0005, 0.0019, 0.0015, 0.001 |
| `lamp.4` | 0.379 | 0.67 | 0.0014, 0.0009, 0.0011, 0.0009, 0.0009, 0.0009, 0.0015, 0.0018 |
| `lamp.5` | 0.379 | 0.634 | 0.0011, 0.0007, 0.0014, 0.0012, 0.0008, 0.0016, 0.0009, 0.0027 |
| `lamp.6` | 0.345 | 0.104 | 0.0013, 0.0003, 0.0025, 0.0008, 0.0046, 0.0034, 0.0024, 0.0009, 0.0026 |
| `lamp.7` | 0.233 | 0.548 | 0.0015, 0.0021, 0.002, 0.0008, 0.0035, 0.0044, 0.0011, 0.0004 |
| `lamp.8` | 0.533 | 0.513 | 0.0011, 0.0014, 0.0016, 0.0018, 0.0015, 0.0026, 0.0067, 0.001, 0.001 |
| `lamp.9` | 0.131 | 0.482 | 0.0015, 0.0021, 0.0018, 0.0007, 0.0128, 0.0141, 0.0018, 0.004 |
| `lamp.12` | 0.783 | 0.652 | 0.001, 0.0015, 0.0003, 0.0025, 0.0035, 0.0015, 0.0017 |
| `lamp.14` | 0.741 | 0.532 | 0.0021, 0.0019, 0.0014, 0.0024, 0.0044, 0.0019 |
| `lamp.15` | 0.569 | 0.079 | 0.0017, 0.0019, 0.0009, 0.0035, 0.0127, 0.0056 |
| `lamp.17` | 0.455 | 0.777 | 0.0006, 0.0014, 0.0005, 0.0009, 0.0021, 0.0122, 0.0024, 0.0017 |
| `lamp.18` | 0.455 | 0.741 | 0.001, 0.0014, 0.0003, 0.0011, 0.0031, 0.0024, 0.0018, 0.0018 |
| `lamp.19` | 0.454 | 0.705 | 0.0012, 0.0011, 0.0009, 0.0008, 0.0014, 0.0035, 0.0006, 0.0017 |
| `lamp.20` | 0.453 | 0.67 | 0.0011, 0.0005, 0.0007, 0.0013, 0.0019, 0.0015, 0.0012, 0.002 |
| `lamp.21` | 0.454 | 0.634 | 0.0008, 0.0005, 0.0014, 0.0017, 0.0014, 0.0015, 0.0007, 0.0018 |
| `lamp.22` | 0.452 | 0.104 | 0.0011, 0.0012, 0.0005, 0.0021, 0.0004, 0.0038, 0.0003, 0.0021, 0.0011, 0.0018 |
| `lamp.23` | 0.299 | 0.527 | 0.0015, 0.0015, 0.0021, 0.001, 0.001, 0.0022, 0.0017, 0.0007, 0.0007 |
| `lamp.24` | 0.607 | 0.526 | 0.0015, 0.0016, 0.0016, 0.0019, 0.0015, 0.0013, 0.0019, 0.0022 |
| `lamp.25` | 0.453 | 0.46 | 0.0013, 0.0014, 0.0009, 0.0016, 0.0041, 0.0048, 0.0014, 0.0033 |
| `lamp.28` | 0.121 | 0.651 | 0.0004, 0.0016, 0.0012, 0.001, 0.0014, 0.0012, 0.0008 |
| `lamp.30` | 0.729 | 0.502 | 0.0022, 0.0018, 0.0018, 0.0022, 0.0036, 0.0024 |
| `lamp.31` | 0.379 | 0.814 | 0.0004, 0.0012, 0.0007, 0.0017, 0.0021, 0.0019, 0.0024, 0.0011 |
| `lamp.33` | 0.529 | 0.777 | 0.0004, 0.0013, 0.0005, 0.001, 0.0022, 0.002, 0.002, 0.001 |
| `lamp.34` | 0.529 | 0.741 | 0.0009, 0.0014, 0.0001, 0.0012, 0.0017, 0.0022, 0.0012, 0.0009 |
| `lamp.35` | 0.528 | 0.706 | 0.0011, 0.0011, 0.0005, 0.0015, 0.002, 0.0062, 0.0007, 0.0009 |
| `lamp.36` | 0.528 | 0.669 | 0.0011, 0.001, 0.0009, 0.0017, 0.0017, 0.0014, 0.0006 |
| `lamp.37` | 0.528 | 0.634 | 0.0009, 0.0009, 0.0013, 0.0016, 0.0035, 0.0009, 0.0009, 0.0007 |
| `lamp.38` | 0.557 | 0.104 | 0.0009, 0.0012, 0.0005, 0.0017, 0.0011, 0.0061, 0.0018, 0.0019, 0.002, 0.0006 |
| `lamp.39` | 0.373 | 0.513 | 0.0011, 0.0014, 0.0018, 0.0013, 0.0008, 0.0036, 0.0007, 0.001, 0.0012 |
| `lamp.40` | 0.768 | 0.4 | 0.0017, 0.0012, 0.0017, 0.0026, 0.0037, 0.0046, 0.0026 |
| `lamp.41` | 0.658 | 0.407 | 0.0021, 0.0017, 0.0017, 0.0026, 0.0033, 0.0044 |
| `lamp.43` | 0.455 | 0.86 | 0.001, 0.0007, 0.0018, 0.001, 0.0002, 0.0007, 0.0009 |
| `lamp.44` | 0.852 | 0.652 | 0.0003, 0.0007, 0.0006, 0.0024, 0.0018, 0.002, 0.0013, 0.001 |
| `lamp.46` | 0.716 | 0.473 | 0.0023, 0.0019, 0.0015, 0.0022, 0.0051, 0.0028 |
| `lamp.47` | 0.455 | 0.815 | 0.0005, 0.0011, 0.0011, 0.0021, 0.0011, 0.0004, 0.0015, 0.0017 |
| `lamp.49` | 0.261 | 0.619 | 0.0014, 0.0015, 0.0014, 0.0012, 0.0023, 0.0014, 0.0026, 0.0006 |
| `lamp.50` | 0.646 | 0.62 | 0.0017, 0.0017, 0.0013, 0.0017, 0.0026, 0.0008, 0.0026, 0.0015 |
| `lamp.51` | 0.453 | 0.596 | 0.0003, 0.0007, 0.0015, 0.0016, 0.0006, 0.0014, 0.0025, 0.0015 |
| `lamp.52` | 0.522 | 0.551 | 0.0007, 0.0011, 0.0018, 0.0016, 0.0014, 0.0014 |
| `lamp.53` | 0.674 | 0.549 | 0.0019, 0.0018, 0.0015, 0.0021, 0.0017, 0.0025, 0.0015, 0.0016 |
| `lamp.54` | 0.077 | 0.217 | 0.0005, 0.0004, 0.0006, 0.0021, 0.0023, 0.0015, 0.0024 |
| `lamp.55` | 0.453 | 0.508 | 0.0009, 0.0014, 0.0013, 0.0014, 0.0005, 0.0031, 0.0007, 0.0008, 0.0015 |
| `lamp.56` | 0.094 | 0.183 | 0.0004, 0.0004, 0.0012, 0.0023, 0.0029, 0.0027, 0.0007 |
| `lamp.57` | 0.386 | 0.551 | 0.001, 0.001, 0.0017, 0.0011, 0.0016, 0.0016, 0.0011 |
| `lamp.58` | 0.452 | 0.551 | 0.0005, 0.0007, 0.0016, 0.0012, 0.0032, 0.0023, 0.0016 |
| `lamp.59` | 0.17 | 0.883 | 0.0039, 0.0012, 0.0021, 0.0002, 0.0018, 0.0106, 0.001 |
| `lamp.60` | 0.059 | 0.65 | 0.0011, 0.0012, 0.001, 0.0007, 0.0005, 0.0011, 0.0011, 0.0014 |
| `lamp.62` | 0.703 | 0.443 | 0.0023, 0.0028, 0.0018, 0.0023, 0.004, 0.0025, 0.0022 |
| `lamp.63` | 0.529 | 0.815 | 0.0009, 0.0011, 0.0011, 0.0006, 0.0004, 0.0014, 0.0005, 0.0013 |

2 reads were tried as checks and left out because they miss by more than the limit; each of these positions keeps other checks: `lamp.15` on `under-j`, 0.0207; `gi.rear-right` on `under-e`, 0.0388.

## General illumination

The playfield string `gi.general-illumination` has 25 bulbs. The back box and coin door strings have their own devices and no playfield position.

| Socket | x | y | Check offsets | What shows a socket there |
| --- | ---: | ---: | --- | --- |
| `gi.a-b-lane-divider` | 0.399 | 0.163 | 0.0003, 0.0009, 0.0004, 0.002, 0.0004, 0.0019, 0.0018, 0.0005 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.a-lane-outer` | 0.294 | 0.163 | 0.001, 0.0007, 0.0011, 0.0028, 0.0015, 0.0023, 0.002, 0.0016, 0.0016 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.b-c-lane-divider` | 0.504 | 0.163 | 0.0006, 0.0007, 0.0006, 0.0008, 0.0012, 0.0022, 0.0033, 0.001 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.c-lane-outer` | 0.608 | 0.162 | 0.001, 0.0011, 0.0007, 0.0012, 0.0028, 0.0021, 0.0034, 0.0005 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.in-line-targets` | 0.168 | 0.304 | 0.0007, 0.0006, 0.0006, 0.0025, 0.0042, 0.0015 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-j`) |
| `gi.left-guide-front` | 0.195 | 0.186 | 0.0005, 0.0005, 0.0007, 0.0008, 0.0011, 0.0013, 0.0033, 0.0019 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.left-guide-rear` | 0.238 | 0.137 | 0.0014, 0.0015, 0.0021, 0.0019, 0.0008, 0.0049, 0.0048, 0.0017, 0.0011 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.left-side-front` | 0.05 | 0.547 | 0.0023, 0.0026, 0.0024, 0.0012, 0.002, 0.0026 | a lamp socket over the hole (`under-a`) |
| `gi.left-side-rear` | 0.068 | 0.49 | 0.0027, 0.0021, 0.0023, 0.0004, 0.0021 | a lamp socket over the hole (`under-a`) |
| `gi.left-slingshot-front` | 0.227 | 0.761 | 0.0001, 0.0014, 0.001, 0.0012, 0.0016, 0.0005 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`) |
| `gi.left-slingshot-rear` | 0.174 | 0.686 | 0.0008, 0.0016, 0.0015, 0.0015, 0.0073, 0.0065 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`) |
| `gi.left-target` | 0.073 | 0.433 | 0.0079 | a lamp socket standing in the rear end of the slot (`under-j`) |
| `gi.left-wall` | 0.045 | 0.414 | 0.0009, 0.0019, 0.0018, 0.0026, 0.0009, 0.0023 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-j`) |
| `gi.rear-left` | 0.179 | 0.034 | 0.0019, 0.0035, 0.0031, 0.0051, 0.0042, 0.0075, 0.0033, 0.0084, 0.0034 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.rear-left-corner` | 0.069 | 0.071 | 0.0019, 0.0037, 0.0037, 0.0047, 0.0063, 0.0026, 0.0076, 0.0036 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.rear-right` | 0.816 | 0.034 | 0.0023, 0.002, 0.0026, 0.0034, 0.0066, 0.0021 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-j`) |
| `gi.rear-right-corner` | 0.896 | 0.07 | 0.0027, 0.0024, 0.0038, 0.003, 0.0123 | a lamp socket over the hole (`under-j`) |
| `gi.right-guide` | 0.662 | 0.176 | 0.0008, 0.0007, 0.0004, 0.0014, 0.0012, 0.0016, 0.0034, 0.0023 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-d`); a lamp socket over the hole (`under-e`); a lamp socket over the hole (`under-j`) |
| `gi.right-side` | 0.853 | 0.57 | 0.0012, 0.0006, 0.0013, 0.0015, 0.0013, 0.0039 | a lamp socket over the hole (`under-a`) |
| `gi.right-slingshot-front` | 0.676 | 0.762 | 0.0021, 0.001, 0.0015, 0.0012, 0.0018, 0.0045 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`) |
| `gi.right-slingshot-rear` | 0.732 | 0.687 | 0.0004, 0.0012, 0.0008, 0.0008, 0.0042, 0.0018 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-c`) |
| `gi.saucer-lane` | 0.734 | 0.307 | 0.001, 0.0006, 0.0013, 0.0026, 0.0025, 0.0111, 0.0027 | a lamp socket over the hole (`under-c`); a lamp socket over the hole (`under-j`) |
| `gi.saucer-rollover-button` | 0.759 | 0.2 | 0.0004, 0.0005, 0.0007, 0.0017, 0.003, 0.0112, 0.004, 0.0105, 0.0039, 0.0006 | a lamp socket on a bracket pointing into the hole (`under-a`); a lamp socket on a bracket pointing into the hole (`under-d`); a lamp socket on a bracket pointing into the hole, with its bulb (`under-j`) |
| `gi.side-targets-front` | 0.875 | 0.489 | 0.0014, 0.0008, 0.0016, 0.0009, 0.0017, 0.0081 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-j`) |
| `gi.side-targets-rear` | 0.859 | 0.453 | 0.0032, 0.0007, 0.0004, 0.0038, 0.0015, 0.001 | a lamp socket over the hole (`under-a`); a lamp socket over the hole (`under-j`) |

The table was not used to find these sockets, but it agrees: it models its illumination bulbs as 54 `BulbFil` and `BulbTop` primitives, and every one lies within 0.0027 of one of 23 sockets. The 2 it does not model are `gi.left-target` and `gi.saucer-rollover-button`, the two that have no hole of their own.

The inventory is closed from the wood's side. A reader listed the bare board's 44 round holes that are not inserts. 23 are illumination sockets and 11 are other positions of the register. The rest:

- the hole beside the gate where its coil bracket is fixed from below.
- one of the two holes beside the left thumper bumper that its wires and hardware pass through.
- one of the two holes beside the left thumper bumper that its wires and hardware pass through.
- one of the two holes beside the right thumper bumper that its wires and hardware pass through.
- one of the two holes beside the right thumper bumper that its wires and hardware pass through.
- a hole beside the spinner that carries no lamp.
- one of the two holes beside the bottom thumper bumper that its wires and hardware pass through.
- one of the two holes beside the bottom thumper bumper that its wires and hardware pass through.
- a large hole at the front left, under the apron.
- a hole in the bare wood at the front, under the apron.

## Excluded objects

- `L12`, `L28`, `L44` and `L60`: the table's lights for these lamps lie on the opposite side of the machine to the sheets and the ROM, so each checks the insert it really lies on and not its own lamp's.
- `L11`: a playfield light the script binds to the back box SHOOT AGAIN. `L59` lies outside the playfield. `L48` is a light on the saucer rollover button that the script leaves unbound.
- The `GI_<n>` and `Light8` lights and the bulb primitives: the table's general illumination, compared with the measured sockets above.
- `Drain`, which the script uses for the outhole, lies in front of the outhole's cut-out in the wood, so switch 8 and the outhole kicker take the measured cut-out instead. `BallRelease` is a table helper in the shooter lane.
