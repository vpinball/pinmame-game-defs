# GoldenEye (Sega 1996)

Coverage: **partial**. Every address, its part, wiring and bulb are settled, and so are polarity, mechanisms
and variants. What is missing is the place of a few parts that stand above the board or hang under the trough,
and of two flash lamp bulbs. [What would complete the record](#what-would-complete-the-record) lists them.

## Identity and drivers

- Sega Pinball, 1996 (IPDB 3792, OPDB `G43wE-MQV5K`). The hardware is a Whitestar CPU/Sound board
  (520-5136-42), an I/O Power Driver board (520-5137-00), a 128x32 dot-matrix display and a 2-Flipper
  Solid State Flipper Board (520-5080-00). GoldenEye is a five-ball game.
- The PinMAME driver `gldneye` is the only one for this machine. It is declared in `src/wpc/segames.c`
  with `INITGAME(gldneye,GEN_WS,se_dmd128x32,SE_BOARDID_520_5143_00)` and machine driver `de_mSES1`.
  The board ID enables PinMAME's model of the 520-5143-00 double-magnet processor.

## Evidence used

- **Two revisions of the operations manual.** The earlier one is a 132-page scan supplied by the contributor.
  The later one is IPDB's 154-page scan with paginated schematics. Its switch and lamp grid page is marked
  "NEW!", and it corrects names, bulbs and wiring, so the record follows it where the two differ. The names of
  the earlier revision are kept in the device notes. Tables of both are transcribed under
  `evidence/excerpts/sega.goldeneye.1996/`; the later revision's files start with `later-`.
- **Playfield register:** `tools/goldeneye_register.py` with its seed. It measures parts on the board (the
  retained table's playfield picture is a photograph of it with the openings cut out), on the later revision's
  location drawings and on undersides of two machines, and accepts a place only when two of these agree.
- **Known-working table:** `Goldeneye (Sega 1996) VPW 1.2.1.vpx`, which supplies the runtime bindings
  and the frame of the coordinates. The pinned `vpxtable_scripts` corpus adds the released VPW 1.2 script (same
  bindings) and an independent Dozer script, which corroborates the magnet-board switches and the tank
  trap door.
- **VPinMAME script library:** the `sega2.vbs` and `core.vbs` the table loads. `sega2.vbs` notes that
  GoldenEye and Apollo 13 put their flipper buttons on the switch matrix.
- **Pinned PinMAME:** `8371478a`, which supplies the Whitestar address routing, the magnet-board model
  and the output typing.
- **LibPinMAME harness runs of `gldneye`:** seven runs (`evidence/runtime/whitestar/`), covering
  satellite home, ball serve and launch, plus three ball-serve controls: one that changes no switch,
  one that raises only the VUK opto, and one that only empties the last trough position.

## Controller facts a recreation needs

- The switch matrix is sequential. Switch = (column - 1) x 8 + row, as printed. Matrix position 1 is
  the plumb bob tilt, 3 the start button, 4-6 the right, center/DBA and left coin slots, 7 the slam
  tilt and 9 the trigger of the cabinet gun.
- The coin-door buttons are the dedicated inputs:
  - -2 is Red (DS-6, Volume, or Left in test).
  - -1 is Green (DS-7, Service Credits, or Right in test).
  - 0 is Black (DS-8, Begin Test, or Enter in test).
  - -3 is the memory protect switch, which opens when the coin door opens.
- **Flipper buttons are matrix switches 63 (left) and 64 (right).** The cabinet buttons are wired to
  the SSFB, which fires the flipper coils itself and passes each button to the CPU. The flippers'
  end-of-stroke switches are wired to the SSFB too. The dedicated inputs DS-1 to DS-5, which PinMAME
  exposes at 84, 83, 82, 81 and 88, are printed NOT USED.
- **81 and 83 are written by PinMAME.** Because `gldneye` declares `FLIP_SOL(FLIP_L)`, which implies
  `FLIP_EOS`, `core_updateSw` rewrites 81 from 46 and 83 from 48 every frame. They read 1 while the
  ROM holds the flipper enables, which is throughout play. A host write lasts one frame at most, so a
  recreation must not drive them. 82, 84 and 88 are left to the host, and nothing uses them.
- **Polarity.**
  - GoldenEye has one opto, the trough VUK opto 15. The manual's theory of operation says it is an
    open switch while lit and closes when a ball blocks the beam, and Whitestar reads a closed
    contact as public 1. The harness is consistent with it. Raising only 15 as the lock-ball coil
    fires draws the up-kicker about 0.25 s later. Emptying only trough position 14 also draws it,
    but about 0.81 s later, and changing neither leaves the up-kicker to the ROM's retry cycle, about
    3.45 s after the first lock-ball pulse. In both single-switch runs the ROM then kicks four more
    times whatever 15 does, and then resumes its lock-ball retries only if 14 never opened.
  - The satellite home switch 20 is 1 at home, proven by the home-search runs.
  - The magnet boards report 23 (ball on the satellite magnet) and 24 (ball on the flipper magnet)
    as 1 in both independent scripts.
  - PinMAME applies no inversion; the `invSw` mask is zero. Consume every switch as delivered.
- **Solenoids** 1-14, 17, 18 and 20-24 are the printed drivers. 8 has no coil in the game: the
  earlier revision calls it an optional replay knocker line, the later one a European token dispenser.
  24 is the optional coin meter, which the harness sees pulse with every coin. 3, 5, 6, 7, 19 and 23 are not used.
- **Flippers.** Physical Q15 (Left Flipper Enable) is published at 47 and Q16 (Right Flipper Enable)
  at 45; 48 and 46 are set alongside them. These are enables, not flips: a flipper fires while its
  button is held and its enable is on. In the harness run the ROM raised all four together and held
  them, about 14.8 s after the shooter-lane switch closed; the run does not show what it waited for.
  Public 15 and 16 are constant zero. `se_solenoid_w` masks both bits off in every write, and only
  15 could be reused, by a fast-flip address that se.c does not configure for `gldneye`.
- **Flash lamps** are 25-32 (FLAMP 1-8), each also lighting one or two backbox insert bulbs.
  30 (FLAMP 6) lights the backbox insert alone; the earlier revision's bulb at the helicopter was dropped.
  All of them are #89 bulbs.
- **Magnets.**
  - 33 is the satellite magnet and 34 the flipper magnet, published from the magnet board's aux
    latch.
  - 35 and 36 are unused. They are bits 2 and 3 of the same latch, which PinMAME publishes because it hands the
    magnet board all of its low bits. The wiring diagram leads these lines to the cabinet's printer
    interface only, and the ROM puts something there only while it prints. In physical-output mode 35 carries
    the printer enable strobe instead, which rests at 1.
  - 37-44, 49 and 50 are unused platform slots.
- **Lamps** 1-80 run in ten rows of eight (lamp = (row - 1) x 8 + column), since `gldneye` declares
  two extra lamp columns. 9, 40, 64, 70 and 71 are not used (the ROM still toggles all but 71
  in attract), 57 is the start button, and 72-80 are the nine GOLDENEYE letters on the backbox speaker
  panel. The earlier revision names a lamp 40, "Under Ramp Bottom"; the later one lists it as not used, and its place on the light board
  is empty on the machine whose undersides show it.
  The later revision prints each lamp's bulb: 25 are #44 bayonets, 50 are #555 wedges.
- **Legacy aliases.** The superseded legacy record's numeric and zero-padded addresses (for example
  switch `7`, `07`, `007`) are kept as `vpe-legacy.*` aliases, including the G.I. relay's old lamp
  `0`, while legacy consumers still resolve them.
- **G.I.** is one aggregate channel (the G.I. relay). Behind it are four fused 6.3v AC strings: insert
  left, lower half playfield, insert right and coin door, and upper half playfield.
- **DIP bank SW300:** positions 1-4 select the country (all off is USA), and no setting uses 5-8.

## Mechanisms

### Trough, lock ball and up-kicker

Five balls rest on subminiature roller switches 10 (left) to 14 (right) in the 5-Ball Trough (OPTO)
Assembly. The Lock Ball Assembly (25-1240 coil, solenoid 17) releases one ball onto the up-kicker at
the right end, where the opto 15 sees it, and the 24-940 up-kicker (VUK, solenoid 1) kicks it into the
shooter lane.

Four harness runs show the sequence. After Start the ROM pulses 17. Raising only 15 draws 1 about
0.25 s later; emptying only trough position 14 draws it about 0.81 s later. If neither changes, the
ROM pulses 17 five times about 0.7 s apart, fires the auto launch (2) and the up-kicker (1), and
repeats that cycle about every 4.2 s for as long as the run lasts.

### Shooter lane and gun

There is no plunger. With a ball on the shooter-lane rollover (16), the player pulls the trigger of the
"007" gun on the cabinet (9), and the ROM fires the 24-940 auto launch (2) about 0.08 s
later. It retries while 16 stays closed. Flasher 32 flashes while the ball waits, and the flipper
magnet comes on for about 6 s after the launch.

### Power scoop

The scoop at the upper left has a micro switch (50) on the Power Scoop Assembly and a separate Kick Big
Assembly (23-800, solenoid 4) that kicks the ball out.

### Tank

The Tank Trap Door Plunger Assembly (27-1500, solenoid 22) opens a trap door (diverter) wire in the
wire ramp on the left. A ball on that ramp then drops into the tank at the upper left, where 56 reports
it and the tank kicker (23-800, solenoid 14) kicks it out.

### Satellite

- **Drive.** The dish carries a 22-600 magnet (33). It is swung back and forth by a 24v AC 6 RPM motor
  through a crank arm and cam link, and the motor is switched by the satellite motor relay (21, a 24V
  DC 10A DPDT relay).
- **Home switch.** A motor-cam microswitch reports home (20). The ROM runs the motor at power-up until
  20 closes and releases the relay about 0.1 s after it does. If 20 never closes, it gives up after
  about 14 s.
- **Launch ramp.** The Satellite Launch Ramp Assembly (solenoid 20) lifts a ramp with a skill-shot flap
  in the centre of the playfield so the ball can run up onto the dish.
- **Ball hold.** The magnet board holds the ball there while 33 is on and reports it on 23. The
  Satellite flasher (28) lights the dish.

### Up-down ramp

The Up-Down Metal Ramp Plunger Assembly (27-1500, solenoid 18) moves the metal ramp at the upper right.
The retained script lowers it while 18 is on. No switch reports its position.

### Flipper magnet

A 22-600 magnet sits under the playfield between the flippers (34), and the magnet board reports a
ball on it (24). It catches balls heading down the centre.

### Targets, bumpers and slingshots

These are stand-up targets only, with no drop targets or reset coils:

- the 4-bank 25-28 on the left
- the 5-bank 44-48 in the centre right
- the 2-bank 33/34 on the right
- the two stand-ups 30/31 beside the centre ramp
- the centre stand-up 39

There are also three turbo bumpers (9-11 / 41-43, with lamps 19, 27 and 41 in their caps) and two
slingshots (12/13 / 61/62).

## Manual and table discrepancies worth knowing

- **Bulbs.** The earlier revision prints #44 in every lamp cell and #906 for the playfield flash lamps 25-27,
  while its bulb pages count 54 #555 bulbs and no #906. The later revision prints the bulb of each lamp and
  #89 for every flash lamp, and its cells agree with its bulb counts. One exception remains: the cell of the
  spot light 69 prints #44, the Spot Light Assembly lists a #555.
- **Lamp names.** The later revision renames most lamps after the rules of the released game. The earlier names
  ("Military Intelligence HQ", "Severnaya Station" and so on) are in the device notes.
- **Lamp column pins.** The earlier revision numbers J13 the other way round. The wires are the same.
- **Up-kicker coil.** The later revision's trough (500-5989-15-42) has a 24-940 coil, the earlier one's
  (500-5989-05-42) a 23-800.
- **Switch 49.** The earlier revision prints it Not Used. The later one lists it as the lower rollover of the left
  return lane and draws it, and the table binds a trigger there.
- **Flash lamp 31.** The later chart leaves out the bulb at the upper left, but the later wiring diagram still
  prints it, and it is fitted on the machines whose undersides were read.
- **Slam tilt.** `sega2.vbs` sets `swSlamTilt = 8`, a position the manual prints Not Used. The retained
  table writes the slam tilt at 7 itself, and the manual puts it at 7.
- **Solenoid 45.** The table binds `SolCallback(45)` to a no-op.
- **Flash lamps 26 and 30 in the table.** 26 lights the GOLDENEYE insert, as the later revision has it. 30 drives
  two playfield lights, although its only bulb is in the backbox.

## What would complete the record

- Photographs of the playfield from straight above, or of the ramps taken off, for the ramp switches 17, 19, 32,
  40 and 54, the sign and helicopter lamps 34 and 49, lamp 58 behind the centre target and the satellite dish at home.
- A photograph of the trough from straight below, for switches 10-14 and the lock-ball coil 17.
- A photograph of the back panel, for the domes of flash lamps 31 and 32.
- The second bulbs of flash lamps 29 and 32. A socket at (0.879, 0.453) belongs to one of them; the tracer of its
  black wire (green for 29, grey for 32) decides which.
- A rule for the spot light 69, whose holder can be turned.
