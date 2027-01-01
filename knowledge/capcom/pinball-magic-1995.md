# Pinball Magic (Capcom, 1995)

Pinball Magic is Capcom Coin-Op's first pinball machine, of October 1995 (IPDB 3596, model PBM3000, project PB-1, 1,200 built), designed by Bryan Hansen and Rob Hurtado. It has two flippers, a magician's hand that carries the ball under its wand with
magnets, a stage with doors and a floating ball, a locked trunk, a genie bottle fed by a tunnel below the playfield, and five M-A-G-I-C drop targets. This note collects what a table author needs beyond the structured definition
`machines/author-ready/capcom/pinball-magic-1995.json`.

## Identity and drivers

One physical machine, two drivers with the same switch mask, flippers and address map: `pmv112` (1.0.12, the root) and `pmv112r` (redemption 1.0.12). Both publish solenoid 51, the ROM's flipper-enable state. All runs for this record used `pmv112`.

`pmv112r` is recorded as compatible, not identical. The manual describes one playfield and one set of parts. Some machines came with a ticket dispenser in the cabinet, and the standard software supports one too; the ROM names switch 16 DISPENSER NOTCH. PinMAME
publishes no dispenser output, so a redemption build needs the dispenser modelled outside the emulator.

## Controller and addresses

- **Switches.** 1-8 are cabinet inputs on the CPU board, 9-16 the second cabinet group (slam 9, tilt 10, continue 11), 17-80 the matrix on the switch board. Write a closed contact or a blocked beam as 1: PinMAME's mask already inverts eleven optos (25-30, 35, 60, 74-76).
  `normally_closed` is true only for optos.
- **61 and 62**, the two door optos, are in the manual and on the wiring sheet. ROM 1.0.12 calls both UNUSED and PinMAME's mask leaves them out. Leave them alone.
- **Flipper buttons.** Press 84 (left) and 82 (right). PinMAME copies them into 5 and 6 every frame, so writing 5 or 6 does not last.
- **Solenoids.** 1-32 are the driver outputs, all fitted. 45/46 repeat 10, 47/48 repeat 9. 33-44, 49 and 50 never change.
- **Lamps.** 1-64 and 65-128 are two 8x8 matrices. Only 108 has no lamp. 129 and 130 are the board LEDs.
- **General illumination is controlled.** Fifteen addresses, GI 1 to GI 15, twelve in matrix A and three (105-107) in matrix B, light 25 sockets on the playfield; there is no uncontrolled string. The 28 backbox addresses (named BB) are lamps too.

The ROM's tests print every name and wire (`evidence/excerpts/capcom.pinball-magic.1995/service-tests.md`). Names here follow it.

## Ball path

1. The trough coil (6) serves the ball from 76 to the shooter groove (33). The ROM repeats the pulse about once a second until 74 clears.
2. The skill shot is the magic hat at the right. A ball that drops into it falls below the playfield, rolls through the hidden tunnel past 30 and 29 and rests at 28 under the genie bottle; coil 2 kicks it out. A ball that runs under the hat passes 35 and takes the same tunnel.
3. Left ramp (49): with the wand diverter (14) off, the ball runs behind the stage to the long wireform (52) and the flippers. With it on, it goes under the hand (51). The ROM fires 14 on 49 and lets go on 51. For the third ball locked in a row it did not fire, so let the coil, not the switch, decide the path.
4. Center ramp: no switch at its entrance. With the stage diverter (13) off the ball reaches the stage (60); with it on, the elevator's bucket (57), which lifts it to the long wireform (52).
5. The orbit behind the stage has the spinner (66) and the rollovers 40 and 38.
6. A drained ball closes 73; coil 7 returns it to the trough.

## The magic wand

The hand turns on a pivot at the rear. Its home position is left, over the trunk (67 closed); right is over the critic's triangle (68 closed). Motor 17 runs until the wanted switch closes and a few hundredths of a second longer. When a ball passes 51 the ROM switches both magnets
(20, one output) on for about two seconds, and the ball is carried along the wand. Left, it drops into the trunk. Right, it drops onto the critic's triangle (36, 37); by the manual the right flipper button drops it.

Two things a recreation must do:

- write 67 and 68 from the motor's travel, also at power-up, when the ROM drives the wand away and back;
- let go of the ball when 20 goes off, not after a fixed time.

With hot coils (many wand shots in a row) the ROM stops firing 14 for one to four minutes. The ball then takes the long wireform, 52 completes Silence the Critics, and the locks are not allowed.

## The stage, its elevator and the floating ball

Two mechanisms share the stage.

- **The stage** holds the ball on the opto 60. One coil (11) opens both doors; about a third of a second later the kicker (12) throws the ball out at the star bumper.
- **The elevator** behind it is a bucket on a rod, lifted by a crank on motor 18. The floating ball in front of the curtain is a dummy on the same rod. 58 reads 0 only at the top, 59 only at the bottom; in between both read 1.

While Float the Ball is the next trick, the ROM holds 13 and has the lift at the bottom. When the ball lies in the bucket (57), it opens the doors, runs the motor up, and stops a quarter of a second after 58 has closed again. The bucket gives the ball to the long wireform, and 52 awards the trick.
The ROM drives the lift at power-up as well. A table that never writes 58 and 59 leaves it waiting for them.

## Locks and Magic Mayhem

The three standups or the five MAGIC targets light the trunk. The first ball rests at 25, the second at 26, and after each the ROM serves another. When the third rests at 27 the ROM pulses 1, the door slides open and all three roll out. By the manual the mayhem also starts with one or two balls
through the hat; that was not observed.

Stored balls are not visible from above. The ROM's feature test HIDDEN BALL STATUS draws the trunk and the bottle with the balls it believes are there.

## Parts the sources disagree on

- **The printed lamp matrix** (the manual's last page) lists the captive ball, several magicians' tricks, the ramp signs and the stage sign in another order than the ROM, and calls 105-107 unused. Two owners' pictures of the same page show that it was widely copied. The ROM's Lamp Test, wiring sheets 9 and 10 and an
  owner's video of the test agree with each other, and this record follows them.
- **S24** is a backbox flasher in the solenoid table. The red dome at the left rear belongs to it: the wiring sheet draws a playfield lamp, and the dome lights with S24 in the solenoid test video.
- **S20** is printed with coil CL00109; the wand's parts list has two CL00100.
- **GI 5 and GI 6** have one bulb each, though the wiring sheet draws two.
- **46** is called STAR S in the switch table and UPPER SLINGSHOT by the ROM and the wiring sheet. It is the third slingshot, beside the star bumper.
- **B2-07**, the lift's extra travel, is 265 ms in the manual and 256 ms in two bulletins.

## Flashers

S26 and S27 to S32 stand on the playfield: beside the bottle (26), behind Matra Magna's window (27), the green dome beside the trunk (28), two bulbs behind the spinner (29), the stage sign's middle dome together with lamp 115 (30), the star bumper's dome (31), and the right edge below the hat (32). The red dome is 24.
S24, S27, S28 and S32 each light one more lamp in the backbox; S21, S22, S23 and S25 only the backbox.

## Retained table

Version 2.0.8 by unclewilly and rothbauerw runs `pmv112`. Its defects, so that nobody copies them:

- It lights the red dome with S28. S24, which belongs there, is not bound.
- Its red dome and its flasher for lamp 100 stand in the wrong place, and its trigger for 35 stands in the tunnel instead of under the hat.
- Lamps 28, 29, 38, 46 and 105-107 are not bound, and its general illumination lights do not stand at the sockets.
- The objects of the stage sign are numbered differently from their lamps: L114P shows 115, L115P shows 117, L117P shows 114. The bindings are right.
- It does not set 20 and 21, and its flippers follow the keys.

## Spatial evidence

The manual has no lamp drawing. `reports/spatial/capcom/pinball-magic-1995.md` has every measurement: windows and holes on two bare boards, sockets on two undersides, domes on four machines, and the two location drawings. Documented projections are the trough under the apron, the elevator's motor and limit switches, the stage's
coils, the wand's motor, magnets and ring lamp, and the six lamps under the colour ball.

## Sources

- Capcom's operators manual with the PB-1 wiring diagrams, from IPDB through the Internet Archive, and ten service bulletins. Excerpts are under `evidence/excerpts/capcom.pinball-magic.1995/`.
- The ROM's own Switch, Solenoid and Lamp Tests, its feature tests and three short games, run on LibPinMAME (`evidence/runtime/capcom/pinball-magic-service-diagnostics.json`).
- PinMAME `src/wpc/capgames.c`, `capcom.c` and `core.c` at the pinned revision.
- The table and its script, with the VPinMAME `Capcom.vbs` it loads.
- Owners' photographs on Pinside, a repairer's page, and three videos: the lamp test, the solenoid test and a restoration (`playfield-photographs.md` in the excerpts).
