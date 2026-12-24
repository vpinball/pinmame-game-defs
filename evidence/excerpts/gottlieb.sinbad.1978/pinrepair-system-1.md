# Shared System 1 hardware, from the PinRepair guide

"Gottlieb System1 Pinball Repair", http://www.pinrepair.com/sys1/ (retained page SHA-256
`d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a`). Facts taken from the guide,
paraphrased, 2026-12-24. It is a repairer's guide to the whole platform; where it names Sinbad that is said.

- **Sinbad** is the second System 1 game: chimes, CPU ROM "B", no sound ROM, 12,000 made. The guide dates it May
  1978, the date IPDB has since corrected to February 1978.
- **Solenoids.** The driver board has eight solenoid drivers. Five are the same in every game (outhole, knocker and
  three for the sounds), solenoids 6, 7 and 8 are the game's own. The big loads are on 8, whose driver ends in a
  2N3055.
- **Bumpers** are not controlled by the CPU. The ball closes a playfield switch, which
  powers the coil directly. "a secondary switch that was closed by the moving coil mechanics" tells the CPU to
  score.
- **Driver board revisions.** Boards of the first revision, in Cleopatra, Sinbad and early Joker Poker, lack the
  seven isolation diodes CR1 to CR7.
- **Q (game over) and T (tilt) relays** sit under the playfield. Q is held during a game: it feeds the
  flippers, bumpers and kicking rubber and puts out the Game Over light. T pulls in on a tilt: it cuts the power
  of the flippers, bumpers and kicking rubber, of all CPU-controlled lamps and of the playfield general
  illumination, and lights the Tilt light. The guide says T lets go when the ball reaches the outhole; the ROM
  holds it until the ball has left the outhole again if the tilt costs one ball (S12 on), and drops it at once
  if the tilt ends the game (S12 off).
- **Slam switches.** Two normally closed contacts in one circuit at A1J6 pin 2: a weighted one on the coin
  door and one at the end of the ball-roll tilt cage inside the cabinet. The machine does not run while
  either is open.
- **Tilt switches.** The pendulum tilt and a weighted tilt under the playfield are normally open.
- **Outhole switch.** Wired to A1J7 pin 1, outside the matrix, and closed to ground by the ball.
- **Matrix.** Every matrix switch has a diode. Strobe 5 is not used by any System 1 game.
- **Coin lockout.** Always energized while the game is on; not under CPU control.
- **Sound.** A unit of three chimes in the lower cabinet, beside the knocker, played by solenoids 3, 4 and 5.
- **End-of-stroke switches.** Each flipper coil is two coils in one package. A normally closed EOS switch shorts
  the 40 ohm hold side; the crank opens it at the end of the stroke, which puts both windings in series. Flipper
  EOS, cabinet, bumper and slingshot activation switches are 24 V tungsten contacts outside the switch matrix.
- **Coils.** A-17875 (flipper) 2.8 ohms power and 40 ohms hold; A-1496 (pop bumper) 3 ohms; A-5195 (early
  outhole, knocker) 12 ohms; A-16570 (later outhole, kick-out hole) 15 ohms; A-17891 (reset, five targets) 3.5 ohms; A-17876 (chime) 24 ohms; A-16890
  (relays, coin lockout) 230 ohms.
- **Option switches.** 1-4 price the left chute and 5-8 the right one. 9 on: three balls, off: five. 10
  match. 11 on: replay, off: extra ball. 12 on: a tilt loses the ball, off: the game. 13 show credits. 14
  start tune. 15 and 16 not used. 17 and 18 credit limit. 19 both chutes alike. 20 scoring sounds. 21 show
  high score. 22 three credits for beating the high score. 23 coin tune. 24 not used.
- **Bookkeeping and test.** The button inside the coin door steps through 0 coins in chute 1, 1 coins in
  chute 2, 2 plays, 3 replays, 4 slam tilts, 5 extra balls, 6 tilts, 7-9 replay levels, 10 high score, 11
  displays of players 1 and 3, 12 displays of players 2 and 4, 13 lamps, then solenoids, then switches. The
  button on the CPU board clears the shown figure. A slam or tilt leaves the test.
- **Lamps.** General illumination runs on 6.3 V AC in two fused circuits, playfield and backbox; the
  controlled lamps run on 6 V DC. The guide calls all
  of them #44 or #47; the factory drawing C-19410 marks the Game Over and Shoot Again legends #455, a bulb that
  flashes by itself (`factory-drawings.md`).
