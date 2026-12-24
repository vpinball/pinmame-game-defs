# Shared System 1 hardware, from the PinRepair guide

"Gottlieb System1 Pinball Repair", http://www.pinrepair.com/sys1/ (retained page SHA-256
`d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a`). Facts taken from the guide,
paraphrased, 2026-12-23 and 2026-12-24. It is a repairer's guide to the whole platform; where it names Count-Down that is
said.

- **Driver board.** J2: Q25-Q28 solenoids; J3: Q19-Q44 lamps; J4: Q29-Q32 and Q45 solenoids; J5: Q1-Q4 and
  Q6-Q17 lamps and relays. These ranges are the guide's shorthand: the factory drawing has Q1-Q18 on J5, and
  Q19-Q24 and Q33-Q44 on J3 (table in `factory-drawings.md`). There is no lamp matrix: 36 transistors drive one lamp each. Q1-Q4 are MPS-U45, which
  can carry two lamps or a relay; the other 32 are MPS-A13. Eight solenoid drivers exist.
- **Coils on lamp drivers.** Some games use a lamp transistor as the pre-driver of a 2N5875 mounted under
  the playfield. The guide's table lists Count Down's yellow bank on L17 (Q17) and blue bank on L18 (Q18),
  and it reproduces that part of the Count-Down schematic (transcribed in `factory-drawings.md`).
- **Q (game over) and T (tilt) relays** sit under the playfield. Q is held during a game: it feeds the
  flippers and bumper and puts out the Game Over light. T pulls in on a tilt: it cuts the power of the
  flippers and the bumper, of all CPU-controlled lamps and of the playfield general illumination, and lights
  the Tilt light. The guide says T lets go when the ball reaches the outhole; the ROM
  holds it until the ball has left the outhole again if the tilt costs one ball (S12 on), and drops it at once
  if the tilt ends the game (S12 off).
- **Slam switches.** Two normally closed contacts in one circuit at A1J6 pin 2: a weighted one on the coin
  door and one at the end of the ball-roll tilt cage inside the cabinet. The machine does not run while
  either is open.
- **Tilt switches.** The pendulum tilt and a weighted tilt under the playfield are normally open.
- **Outhole switch.** Wired to A1J7 pin 1, outside the matrix, and closed to ground by the ball.
- **Switch connectors.** A1J6 serves the coin door ("Slam switch and the coin, credit, tilt, and test
  switches"), A1J7 "the playfield's entire switch matrix". Printed pins and wires:

  | Line | A1J6 | A1J7 | Wire |
  | --- | --- | --- | --- |
  | strobe 0 | 8 | 2 | blk/brn/brn |
  | strobe 1 | 4 | 3 | blk/red/red |
  | strobe 2 | 5 | 4 | blk/org/org |
  | strobe 3 | 6 | 7 | blk/yel/yel |
  | strobe 4 | - | 6 | blk/grn/grn |
  | return 0 | 3 | 12 | blk/blu/blu |
  | return 1 | - | 13 | brn/blk/blk |
  | return 2 | - | 14 | brn/red/red |
  | return 3 | - | 17 | brn/org/org |
  | return 4 | - | 16 | brn/yel/yel |
  | return 5 | - | 15 | brn/grn/grn |
  | return 6 | - | 11 | brn/blu/blu |
  | return 7 | - | 10 | org/blu/blu |

- **Bumpers and kicking rubbers** are not controlled by the CPU. The ball closes a playfield switch, which
  powers the coil directly. "a secondary switch that was closed by the moving coil mechanics" tells the CPU to
  score.
- **End-of-stroke switches.** Each flipper coil is two coils in one package. A normally closed EOS switch shorts
  the 40 ohm hold side; the crank opens it at the end of the stroke, which puts both windings in series. Flipper
  EOS, cabinet and bumper activation switches are 24 V tungsten contacts outside the switch matrix.
- **Flippers.** Joker Poker, Count-Down and Genie also have 2-inch flippers.
- **Matrix.** Every matrix switch has a diode. Strobe 5 is not used by any System 1 game.
- **Coin lockout.** Always energized while the game is on; not under CPU control.
- **Sound.** Count-Down has the first-generation 3-tone board, in the lower cabinet.
- **Coils.** A-16570 15 ohms; A-5195 12 ohms; A-18318 (four-target reset) 7 ohms; A-1496 3 ohms;
  A-17875 (flipper) 2.8 ohms power and 40 ohms hold; A-16890 230 ohms.
- **Option switches.** 1-4 price the left chute and 5-8 the right one. 9 on: three balls, off: five. 10
  match. 11 on: replay, off: extra ball. 12 on: a tilt loses the ball, off: the game. 13 show credits. 14
  start tune. 15 and 16 not used. 17 and 18 credit limit. 19 both chutes alike. 20 scoring tones. 21 show
  high score. 22 three credits for beating the high score. 23 coin tune. 24 not used.
- **Bookkeeping and test.** The button inside the coin door steps through 0 coins in chute 1, 1 coins in
  chute 2, 2 plays, 3 replays, 4 slam tilts, 5 extra balls, 6 tilts, 7-9 replay levels, 10 high score, 11
  displays of players 1 and 3, 12 displays of players 2 and 4, 13 lamps, then solenoids, then switches. The
  button on the CPU board clears the shown figure. A slam or tilt leaves the test.
- **Lamps.** General illumination runs on 6.3 V AC in two fused circuits, playfield and backbox; the
  controlled lamps run on 6 V DC. All are #44 or #47 bulbs.
- **Knocker.** In the lower cabinet, beside the sound board.
