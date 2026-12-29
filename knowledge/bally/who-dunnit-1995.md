# Bally WHO dunnit (1995)

The Bally/Midway game of 1995, model 50044, catalogued as [IPDB 3685](https://www.ipdb.org/machine.cgi?id=3685). One physical game runs all ten `wd_*` drivers. The two 2020 versions patch the elevator's floor text and are no later edition. The `wd_03r` and `wd_048r` prototype ROMs were run through the same service tests as `wd_12`: they name the same switches, lamps, coils, flashers and G.I. strings, take the same inputs and drive the same outputs, so they run on the production machine.

The record is `partial` for one reason: 32 placements stay `observed`. They are listed at the end.

## Boards and PinMAME addresses

The [Bally manual](https://www.ipdb.org/files/3685/Bally_1995_WHO_dunnit_English_Manual_WPC_Schematic_Manual_January_1995_Rev_Level_3_OCR_searchable.pdf) names a WPC Security CPU board, A-17651-50044, with a game-specific security chip, a Fliptronic II board, A-15472-1, and the older power driver board. The pinned [PinMAME `wd.c`](https://github.com/vpinball/pinmame/blob/8371478a7640f1896dcdf565aed340dc5df989ba/src/wpc/sims/wpc/prelim/wd.c) declares the hybrid generation `GEN_WPC95DCS` (`0x40`) for all ten drivers. Three things follow for the public addresses.

- Solenoids 37 to 40 are the bits of a WPC-95 board that this machine does not have, and 41 to 44 repeat them. No service test of the three examined ROMs changes one. They are unused.
- The lower flippers are circuits 29 to 32 in the manual and public 45 to 48 in PinMAME: right power 45, right hold 46, left power 47, left hold 48.
- Output 36, the hold circuit of an upper left flipper, drives the up/down post. The game has no upper flippers.

`wd.c` marks its own mechanism model as preliminary. It connects the first reel to output 22, the motor of the three-bank, and the third reel to switch 12, the index of the first. The manual, the ROM's T.18 test and the table's script agree with each other and not with it. Turn PinMAME's mechanism handling off and simulate the reels and the bank in the table.

## The game in short

A murder case is played with a slot machine. Three reels stand behind a window in the middle of the playfield, and most shots spin, nudge or score them. Rules that a recreation has to feed with the right switches (manual, PDF 14 to 16):

- The three scoops behind the three-bank are the elevator: left is up, right is down and the center scoop leaves it. The center scoop also takes the telephone and the TAXI clues. In multi-ball the scoops stop the reels.
- The three-bank in front of the elevator relights SPIN.
- ROULETTE uses the red target (58), the black target (78) and the spinner.
- The jet bumpers nudge the reels, and the hole below them scores what the reels show.

## Ball paths and mechanisms

- **Trough.** Four balls. A drained ball rolls to the right under the apron. Optos 32 to 35 report the balls at rest, 32 at the kicker, just below the feed opening. Coil 1 throws that ball up through the opening into the shooter lane, to switch 15, past jam opto 31. The optos sit on two long boards on the side walls of the trough; the manual draws the board on printed 3-16. The jam opto stands 1.7 ball widths beyond opto 32, not one. The script pulses 31 with every ejected ball.
- **Shooter lane.** A hand plunger for the skill shot and an auto plunger, coil 2. Two adjustments let the coil fire by itself after 30 to 90 seconds or when a flipper button is pressed.
- **Motorized three-bank.** Motor 22 runs in one direction and moves the bank down and up again for as long as it is on. Switch 73 closes with the bank up and 11 with it down. The ROM switches the motor off at the end it wants. The script holds the bank for one second at each end so that the switch-off meets a bank at rest; that pause is the script's choice. Up, the bank stands in front of the elevator; down, it lets the ball in. The ROM's T.16 test offers CYCLE, BANK UP and BANK DOWN.
- **Up/down ramp.** Coil 5 lowers the front flap and coil 16 raises it, each with a short pulse. Switch 74 is closed with the flap up. Down, the ball climbs the ramp past opto 36 at the entrance and opto 37 at its left end; up, the shot passes below. The script starts with the flap up.
- **Up/down post.** A post in the rear loop above the jet bumpers, up while output 36 is on. Up, it stops the ball above the jets.
- **Subway.** The top left hole (opto 41 behind it), the hole between the jet bumpers (opto 42) and the right hole (opto 47) lead into one subway below the playfield. It ends at the right front popper: the first ball rests at opto 44 above coil 8, a second one behind it at switch 57.
- **Right back popper.** A ball in the upper right hole rests at opto 43; coil 4 throws it straight up.
- **Left lock-up.** A ball rests on switch 51; coil 3 kicks it toward the front.
- **Reels.** Each reel is an A-20425 assembly with a 14-8024 stepper of 1.8 degrees per full step, 200 steps per turn, driven by two phases: left B/A 23/24 with index opto 12, center 25/26 with 25, right 27/28 with 48. The script closes the index during 8 of 360 positions; the manual gives no width. The order in which the ROM steps the phases for each direction was not measured.
- **Lower flippers.** FL-15411 coils with a power and a hold winding. F2 and F4 (public 112 and 114) are the cabinet buttons. F1 and F3 (111 and 113) are SW-1A-194 end-of-stroke leaf switches, open at rest with a gap of 0.062 inch; PinMAME closes them by itself after the coil fires. F6 and F8 (116 and 118) are a second input of each button: the ROM fires the same lower flipper for them. The switch matrix calls them not used and the board's connector list wires them, so they are optional.

Switch 24 is the matrix link that is always closed. The retained script writes `Controller.Switch(24) = 0` beside a comment that says so; hold it closed at 1.

## Where the manual disagrees with itself

None of these reaches a recreation. Each device note gives both readings.

- **Lamp connectors.** The [lamp matrix](../../evidence/excerpts/bally.who-dunnit.1995/lamp-matrix.md) (printed 2-42) prints columns 1 to 6 on J137 and rows on J133. The [connector list](../../evidence/excerpts/bally.who-dunnit.1995/lamp-connectors.md) (printed 3-27) calls both headers not used and prints J138 and J135, with J134 and J136 for the cabinet lamps. Column and row of every lamp agree.
- **Reel connectors.** The [circuit table](../../evidence/excerpts/bally.who-dunnit.1995/solenoid-flasher.md) (printed 2-46) puts 23/24 on J126-7/-8 and 27/28 on J122-3/-4; the [driver's connector list](../../evidence/excerpts/bally.who-dunnit.1995/service-mechanisms.md) (printed 3-23) has them the other way round. Both agree which outputs drive which reel.
- **Left flipper button wire.** Black-Gray in the [switch matrix](../../evidence/excerpts/bally.who-dunnit.1995/switch-matrix.md), Blue-Gray in the [Fliptronic list](../../evidence/excerpts/bally.who-dunnit.1995/flipper-circuits.md), both at J905-2.
- **Flipper coils.** One duplicate table prints FL-11541. The assembly drawings, the other tables, the chart in the cabinet and the labels of photographed coils read FL-15411.
- **Right jet coil.** The circuit tables print AE-26-1500 for coil 13. The locations list and the A-9415-2 assembly that all three jets share print AE-26-1200, which the record follows.
- **Shaded optos.** The matrix shades every opto but 12, whose assembly the locations list prints as an opto.

## Lamps, flashers and general illumination

Lamps 85 and 86 are not used; 87 and 88 light the Buy-In and Start buttons in the cabinet. Lamps 51, 81 and 82 light the reels. The script's `L16`, `L17` and `L18` arrays hold several glow objects for one bulb each. Flashers 17 and 19 to 21 drive bulbs on the playfield and in the backbox with one output each. Flasher 14 stands inside the telephone.

Lamps 83 and 84 are spot lamps on brackets above the left lock-up and at the right rail. They are on the lamp matrix, not on a G.I. string, and an owner can aim them.

Strings 1 to 3 are the left, right and back playfield, strings 4 and 5 the backbox inserts, which the retained script does not light. The [sockets and the wires at them](../../evidence/excerpts/bally.who-dunnit.1995/gi-sockets-and-wires.md) were read on wired undersides of seven machines. The table splits the bulbs at other places than the machine: bulbs 3.3 to 3.6 belong to string 1 and 3.2 and 3.24 to 3.28 to string 2, and two sockets of string 1 at the upper left are missing in it. Here N.M stands for `gi.string-0N.candidate-M`. The strings have 17, 16 and 18 sockets.

A thin yellow jumper joins the sockets of all three strings and looks the same on each. Only the feed pair shows the string: Brown, Orange or Yellow with its White partner.

## Placements

The [spatial report](../../reports/spatial/bally/who-dunnit-1995.md) gives every measurement. The frame is the table's playfield picture, a rectified photograph of an original playfield that shows its holes. A bare original board, two populated boards and the undersides of several machines are fitted to it and confirm most table places within 0.015. The reels, the jets and the target banks are placed at their openings in the wood.

Two production versions of the board exist. The table and seven photographed machines have a round hole at the left lock-up; one bare board and the undersides of two machines have a long keyhole there whose round end lies about 0.03 nearer the front. The placements of switch 51 and coil 3 follow the first.

The table draws each slingshot with one switch. The machine has two leaf switches in parallel, one behind each end of the rubber.

## Service tests

The runs under `evidence/runtime/wpc-security` step `wd_12`, `wd_048r` and `wd_03r` through the ROM's own tests. The ROM names every switch while its public input is 1, the optos included, and clears the name at 0. The single-lamp, solenoid, flasher, flipper-coil and G.I. tests tie each printed name to one public output. `wd_048r` reaches the tests over another menu path and has its own scenarios. No mechanism was simulated in these runs, so they say nothing about travel times or the width of an index mark.

## What stays open

- **26 G.I. bulbs** are confirmed in place, but no feed wire was traced to them, so their string is the most likely one and not proven. A film of the playfield during the ROM's T.6 test, which lights one string after the other, would settle all of them.
- **Trough optos 31 to 35** are placed from the undersides of four machines and the drawing of the board. The pictures look in nearly the same direction, so the places can be off by a few hundredths.
- **Opto 37** stands high at the left end of the made ramp. The cameras hit the table's trigger, but their error is large, and the manual's leader ends 0.07 away.
