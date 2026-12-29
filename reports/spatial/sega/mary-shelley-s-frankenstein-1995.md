# Mary Shelley's Frankenstein (Sega 1995) spatial audit

43 switches, 50 lamps and 27 coils and flash lamp circuits have 163 placements. 142 are `validated`; 21, listed at the end, are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a real board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

The table draws a scan of a bare board edge to edge. Every insert, hole and slot was measured on that scan, and the same feature was found on each photograph of a bare board by matching the picture around it; reads with a weak match, or that a fit of all reads puts elsewhere, are left out. On the bare underside each hole, insert and lamp socket was read by fitting a circle to it. The parts of the location drawings were read by hand on enlarged tiles with a pixel grid.

The curator looked at every matched and fitted read side by side with the scan. The corners of the drawn outline serve as controls because the fits of the other controls put them within 0.02 of the corners of the board.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-a` | Bare board, whole | 131 | 0.0186 | 0.02 |
| `board-b` | Bare board, whole | 124 | 0.0167 | 0.0175 |
| `board-c` | Bare board with its front end cut off by the picture | 118 | 0.0154 | 0.016 |
| `coil-drawing` | Coil location drawing, PDF page 39, left half | 19 | 0.0138 | 0.029 |
| `flash-lamp-drawing` | Flash lamp location drawing, PDF page 39, right half | 27 | 0.0133 | 0.0153 |
| `lamp-drawing` | Lamp location drawing, PDF page 37 | 31 | 0.017 | 0.0255 |
| `parts-drawing` | Bottom view of the parts below the playfield, PDF page 55, printed page 51 | 13 | 0.0103 | 0.0687 |
| `switch-drawing` | Switch location drawing, PDF page 35 | 25 | 0.0148 | 0.0205 |
| `table-playfield` | The playfield picture of the table, a scan of a bare board edge to edge | frame | - | - |
| `under-1` | Wired underside, whole | 26 | 0.0128 | 0.0213 |
| `under-2` | Wired underside, whole | 22 | 0.0118 | 0.0195 |
| `under-bare` | Bare underside with its lamp sockets, whole | 86 | 0.0119 | 0.013 |

## Projections

- `lamp.letter-f.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-r.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-a.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-n-1.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-k.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-e-1.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-n-2.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-s.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-t.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-e-2.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-i.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.letter-n-3.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.top-turbo-bumper.emitter.1`: the middle of the pop bumper's cut-out.
- `lamp.middle-left-turbo-bumper.emitter.1`: the middle of the pop bumper's cut-out.
- `lamp.middle-right-turbo-bumper.emitter.1`: the middle of the pop bumper's cut-out.
- `lamp.bottom-turbo-bumper.emitter.1`: the middle of the pop bumper's cut-out.
- `lamp.frankenstein-millions-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.stoning-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.creature-feature-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lynch-justine-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.north-pole-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lite-extra-ball-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.voltage-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.graveyard-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.ramp-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.north-pole-vuk-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.ice-cave-ball-eject-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-orbit-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-outlane-alive-kick-back.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-outlane-special.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.left-return-lane-lite-ingolstadt.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-return-lane-lite-geneva.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.right-outlane-double-bonus.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.ice-cave-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lite-lock-1.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.lite-lock-2.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.move-jackpot.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.change-scene.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.ingolstadt-spinner-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.jackpot-grows.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.justine-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.extra-ball.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.creature-mode.emitter.1`: the insert; its bulb stands in a socket below it.
- `lamp.live-again-shoot-again.emitter.1`: the insert; its bulb stands in a socket below it.
- `coil.trough-up-kicker.effect.1`: the table's kicker at the right end of the trough, where the ball lies on the up-kicker; the coil and parts drawings put the up-kicker there.
- `coil.autolaunch.effect.1`: the plunger of the auto launcher at the front end of the shooter lane.
- `coil.geneva-lower-scoop-kick-big.effect.2`: the middle of the scoop's cut-out in the board; the table holds the ball farther inside the scoop.
- `coil.sarcophagus-upper-scoop-kick-big.effect.2`: the middle of the scoop's cut-out in the board; the table holds the ball farther inside the scoop.
- `coil.ice-cave-ball-eject.effect.1`: the eject hole.
- `coil.north-pole-vuk.effect.1`: the hole of the up-kicker.
- `coil.ramp-trap-door-right.effect.1`: the trap door in the upper level ramp, on which the coil drawing prints this coil's number.
- `gi.general-illumination-relay.emitter.1`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.2`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.3`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.4`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.5`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.6`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.7`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.8`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.9`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.10`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.11`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.12`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.13`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.14`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.15`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.16`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.17`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.18`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.19`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.20`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.21`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.22`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.23`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.24`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.25`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.26`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.27`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.28`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.29`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.30`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.31`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `gi.general-illumination-relay.emitter.32`: 32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield.
- `coil.ramp-trap-door-left.effect.1`: the trap door in the upper level ramp, on which the coil drawing prints this coil's number.
- `coil.creature-arms-throw.effect.3`: the middle of the round cut-out below the creature. The coil drawing shows the axle of the arms across it, and the coil hangs under it. The hands into which the balls drop are at about 0.31, 0.11 and 0.60, 0.11 in the table.
- `coil.right-orbit-ball-diverter.effect.2`: the hole through which the diverter's shaft passes. Undersides of four machines show the crank on it, and the parts drawing (PDF 55) the coil beside it; the blade swings above the board to the left of the hole.
- `coil.laser-kick-kickback.effect.2`: the coil of the kickback on the coil drawing (PDF 39) and on the view of the playfield from below (PDF 55), which are pages of one manual: this place rests on one drawing alone. The ball lies on rollover 37, about 0.06 nearer the rear.
- `coil.top-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.middle-left-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.middle-right-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.bottom-turbo-bumper.effect.1`: the middle of the pop bumper's cut-out.
- `coil.left-slingshot.effect.1`: the slot of the slingshot's kicking arm.
- `coil.right-slingshot.effect.1`: the slot of the slingshot's kicking arm.
- `flasher.flasher-1r-above-a-n-k.emitter.1`: the notch at the end of the middle stand-up bank in which the flash lamp stands.
- `flasher.flasher-2r-above-f-r.emitter.2`: the second placement, the hole in the board left of the bottom stand-up bank.
- `flasher.flasher-3r-above-i-n.emitter.1`: the notch at the end of the right stand-up bank in which the flash lamp stands.
- `flasher.flasher-4r-pop-bumpers.emitter.1`: the hole left of the bumpers for the first placement, and the rear and the right one of the three clear yellow inserts between the bumpers for the second and the last. The flash lamp drawing prints stars for the three inserts only and leaves out the fourth bulb of the driver table. That one is the hole: the table has a light of this circuit there and four undersides show a flash lamp socket.
- `flasher.flasher-4r-pop-bumpers.emitter.2`: the hole left of the bumpers for the first placement, and the rear and the right one of the three clear yellow inserts between the bumpers for the second and the last. The flash lamp drawing prints stars for the three inserts only and leaves out the fourth bulb of the driver table. That one is the hole: the table has a light of this circuit there and four undersides show a flash lamp socket.
- `flasher.flasher-4r-pop-bumpers.emitter.6`: the hole left of the bumpers for the first placement, and the rear and the right one of the three clear yellow inserts between the bumpers for the second and the last. The flash lamp drawing prints stars for the three inserts only and leaves out the fourth bulb of the driver table. That one is the hole: the table has a light of this circuit there and four undersides show a flash lamp socket.
- `flasher.flasher-5r-by-spinner.emitter.1`: the hole beside the spinner lane and the round blue insert before the right orbit, in this order.
- `flasher.flasher-5r-by-spinner.emitter.3`: the hole beside the spinner lane and the round blue insert before the right orbit, in this order.
- `flasher.flasher-6r-upper-left-corner.emitter.4`: the last placement, a hole in the board in the left rear corner with a flash lamp socket below it.
- `flasher.flasher-7r-around-vuk.emitter.1`: the hole in the right rear corner, the round hole and the oval hole left of the up-kicker, in this order; each has a flash lamp socket below it.
- `flasher.flasher-7r-around-vuk.emitter.2`: the hole in the right rear corner, the round hole and the oval hole left of the up-kicker, in this order; each has a flash lamp socket below it.
- `flasher.flasher-7r-around-vuk.emitter.3`: the hole in the right rear corner, the round hole and the oval hole left of the up-kicker, in this order; each has a flash lamp socket below it.
- `switch.trough-up-kicker-ball-7.sensor.1`: the table's kicker at the right end of the trough, where the ball lies on the up-kicker; the coil and parts drawings put the up-kicker there.
- `switch.shooter-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.stand-up-f-bottom-2-bank-left.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-r-bottom-2-bank-right.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-a-middle-3-bank-bottom.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-n-middle-3-bank-middle.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-k-middle-3-bank-top.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-e-top-3-bank-left.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-n-top-3-bank-middle.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-s-top-3-bank-right.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.move-jackpot-stand-up.sensor.1`: the slot in the board below the stand-up target.
- `switch.stand-up-t-ramp-left.sensor.1`: the hole in the board below the stand-up target's switch.
- `switch.stand-up-e-ramp-right.sensor.1`: the hole in the board below the stand-up target's switch.
- `switch.stand-up-i-right-2-bank-top.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.stand-up-n-right-2-bank-bottom.sensor.1`: the middle of the stand-up target's face, in front of the slot of its bank.
- `switch.sarcophagus-upper-scoop.sensor.2`: the middle of the scoop's cut-out in the board; the table holds the ball farther inside the scoop.
- `switch.geneva-lower-scoop.sensor.2`: the middle of the scoop's cut-out in the board; the table holds the ball farther inside the scoop.
- `switch.left-orbit-bottom.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-orbit-top.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-orbit-top.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-orbit-bottom.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.top-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.middle-left-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.middle-right-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.bottom-turbo-bumper.sensor.1`: the middle of the pop bumper's cut-out.
- `switch.ramp-entrance-gate.sensor.1`: the wire gate at the ramp's entrance, at the bracket that both drawings print across the ramp.
- `switch.ramp-exit-gate.sensor.1`: the wire gate at the ramp's exit. The coil drawing and the flash lamp drawing (PDF 39) print the bar that the switch drawing (PDF 35) labels 46, about 0.02 nearer the rear.
- `switch.left-slingshot.sensor.1`: the slot of the slingshot's kicking arm.
- `switch.right-slingshot.sensor.1`: the slot of the slingshot's kicking arm.
- `switch.north-pole-vuk.sensor.1`: the hole of the up-kicker.
- `switch.ingolstadt-right-orbit-spinner.sensor.1`: the spinner in its gate.
- `switch.ice-cave-ball-eject.sensor.1`: the eject hole.
- `switch.mini-orbit-rollover-by-eject.sensor.1`: the slot in the board in which the rollover's wire stands.

## Not confirmed

| Placement | x | y | Taken from |
| --- | ---: | ---: | --- |
| `lamp.geneva-lower-scoop.emitter.1` | 0.238437 | 0.593144 | table object `lPlasticBulb29` |
| `lamp.sarcophagus-upper-scoop.emitter.1` | 0.436339 | 0.336756 | table object `lPlasticBulb30` |
| `lamp.vuk-entrance-left.emitter.1` | 0.673 | 0.141 | lamp drawing, `lamp-31` |
| `lamp.vuk-entrance-right.emitter.1` | 0.737 | 0.148 | lamp drawing, `lamp-32` |
| `lamp.shooter-lane.emitter.1` | 0.945405 | 0.887254 | table object `lPlasticBulb48` |
| `lamp.vuk-entrance-middle.emitter.2` | 0.705 | 0.144 | lamp drawing, `lamp-56` |
| `coil.6-ball-trough-lockout.effect.1` | 0.817988 | 0.875016 | table object `BallLockout` |
| `flasher.flasher-upper-right-playfield-around-vuk.emitter.1` | 0.953257 | 0.44919 | table object `lFlasher15Ab` |
| `flasher.flasher-upper-right-playfield-around-vuk.emitter.2` | 0.818282 | 0.153098 | table object `lFlasher15Ba` |
| `flasher.flasher-upper-right-playfield-around-vuk.emitter.3` | 0.475227 | 0.061304 | table object `lFlasher15Ca` |
| `flasher.flasher-upper-right-playfield-around-vuk.emitter.4` | 0.835908 | 0.054607 | table object `lFlasher15Da` |
| `flasher.flasher-2r-above-f-r.emitter.1` | 0.044521 | 0.451696 | table object `lFlasher2Ab` |
| `flasher.flasher-4r-pop-bumpers.emitter.5` | 0.085 | 0.429 | photo register, `i-165` |
| `flasher.flasher-6r-upper-left-corner.emitter.1` | 0.091 | 0.015 | photo register, `c-ul` |
| `flasher.flasher-6r-upper-left-corner.emitter.2` | 0.231 | 0.1 | photo register, `h-438` |
| `switch.trough-ball-1-left.sensor.1` | 0.537 | 0.956 | side view of the trough, switch 9 |
| `switch.trough-ball-2.sensor.1` | 0.584 | 0.944 | side view of the trough, switch 10 |
| `switch.trough-ball-3.sensor.1` | 0.63 | 0.933 | side view of the trough, switch 11 |
| `switch.trough-ball-4.sensor.1` | 0.677 | 0.922 | side view of the trough, switch 12 |
| `switch.trough-ball-5.sensor.1` | 0.724 | 0.911 | side view of the trough, switch 13 |
| `switch.trough-ball-6-right.sensor.1` | 0.77 | 0.899 | side view of the trough, switch 14 |

- `lamp.geneva-lower-scoop`, `lamp.sarcophagus-upper-scoop`, `lamp.shooter-lane`: the bulb stands above the board on a plastic, so neither the bare boards nor the undersides show it, and the lamp drawing (PDF 37) prints only the number near it. The place is the table's light. Resolution path: Read the part on photographs of two machines through the cameras of tools/photo_cameras.py, or find a photograph that shows it straight from above.
- `lamp.vuk-entrance-left`, `lamp.vuk-entrance-right`, `lamp.vuk-entrance-middle`: the bulb hangs under the front edge of the North Pole sign, above the board. Photographs show the three bulbs of the sign side by side, and the place is the one that the lamp drawing (PDF 37) prints; the table has a light for the middle one only, 0.046 away. Resolution path: Read the part on photographs of two machines through the cameras of tools/photo_cameras.py, or find a photograph that shows it straight from above.
- `coil.6-ball-trough-lockout`: the table's kicker marks where the lock-out holds the ball, and the coil drawing (PDF 39) covers the coil with its number. Resolution path: Photograph the lock-out assembly from below with the trough's cover off.
- `flasher.flasher-upper-right-playfield-around-vuk`: the four places are the table's. The flash lamp drawing (PDF 39) prints its four stars at 0.933, 0.42; 0.821, 0.16; 0.405, 0.08; 0.865, 0.057. The first and third lie farther apart than the limit, and the undersides show sockets near these places that no photograph lets one assign to this circuit or to 7R. Resolution path: Follow the wires of each socket on an open machine: BRN-VIO is output 15 and BLK-VIO is 7R.
- `flasher.flasher-2r-above-f-r`: the first of the two bulbs, in the dome on the left wall, stands above the board; the table's light is 0.063 from the star on the flash lamp drawing (PDF 39). Resolution path: Read the part on photographs of two machines through the cameras of tools/photo_cameras.py, or find a photograph that shows it straight from above.
- `flasher.flasher-4r-pop-bumpers`: the left one of the three clear yellow inserts between the bumpers, whose socket stands at one place on three undersides. Both other sources put this bulb farther away than the limit: the star of the flash lamp drawing (PDF 39) lies 0.046 from it and the light of the table 0.036. The photographs do not show the tracer of the socket's black wire. Resolution path: Follow the wires of each socket on an open machine: BLK-YEL is 4R.
- `flasher.flasher-6r-upper-left-corner`: the undersides of four machines show exactly three flash lamp sockets with the orange supply wire in the left rear corner, as many as the driver table gives 6R. Two of them, the first two placements, have no star on the flash lamp drawing (PDF 39) within the limit: it prints its stars at 0.136, -0.001; 0.056, 0.033; 0.171, 0.123, and the second one stands over a hole that is empty on all four machines. The tracers of the black wires cannot be told apart on the photographs. Resolution path: Follow the wires of each socket on an open machine: BLK-BLU is 6R.
- `switch.trough-ball-1-left`, `switch.trough-ball-2`, `switch.trough-ball-3`, `switch.trough-ball-4`, `switch.trough-ball-5`, `switch.trough-ball-6-right`: the switch hangs under the board in the trough. Its place is laid out along the trough's cut-out from the side view of the trough (PDF 57 / printed 53), one ball's width from switch to switch; the table has no object for it and the undersides hide it. Resolution path: Photograph the trough from below with its cover off, or measure the switches on a removed trough.

The place of `coil.laser-kick-kickback` rests on one factory drawing alone: PDF 39 and PDF 55 are pages of one manual. The controls of PDF 39 enclose the drawn coil, and no photograph or table object shows the coil elsewhere.

At least one machine carries spotlights on posts beside the inserts. They can be turned by hand and are not placed.
