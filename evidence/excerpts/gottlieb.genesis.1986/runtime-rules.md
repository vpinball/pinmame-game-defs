# Genesis: ROM runs of 1 January 2027

LibPinMAME at PinMAME 46e1a01a0f73dc5ce163d98db1ae435883ecc450 (pinmame64.dll, SHA-256 8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5) with genesis.zip (SHA-256 7584de9866c6e175f548da5682bf55b8b70df4322a970cd5c14504c09da90a9c). Each run started from an empty state folder, in binary output mode, with HandleMechanics 0 and no keyboard, both balls in the trough (74 closed). Scenarios: `tools/harness-scenarios/gts80/genesis-1986/genesis-<run>.json`. Runs: `external:pinmame-runtime-evidence/gottlieb.genesis.1986/runs-20270101/<run>/run.json`. Times are seconds of the run.

| Run | Scenario SHA-256 | Run SHA-256 |
| --- | --- | --- |
| vari-target-rest | fff4bbe2ea47b1b7f2f3fe3b17e9426ba61c063f396bb8f397b577ef275a737d | eb1b8661c9d1cbd8ccc4bd4f1c226f043fb569918622ded29b01dc563dace965 |
| lifeforce | 770a9e4e84759ec545bed1e1e693fe919a18a3e82008d8d46224fb8c0a59e107 | a9eb14029da531239cfa7bb9dc8c7735a04a0e62ee097609535470d94d5beb19 |
| two-ball-play | 9d041b43f3f125a2a3244267503edea71dfa37242a09fc0c0bde39ee8eeed624 | 4b27b08c43de980aaaba01afefb2b9195396c13f0e3248093de762f57d287b84 |
| right-kicker-first | f46899dba03b3fdd0ec9e5525b23c09a9f3fbec5b55f102c330ccce2080d4e67 | beb73326b9514275a0b98ae2be5713c9d3626b0756133a09535421d3c0680fb9 |
| coinage-1 | 58b10f16b840c0226c92e662db269e5faafd90f23355548760d456f98e2378e6 | 07f6cf6f17223087a8d7ba6af630d5a81c22d992c303ebdc06803e233a94efae |
| coinage-2 | 82b2a6218db9c1f655187084ae4d8c6e690cf09a44c04afc03021f6cc03078c1 | 1927b146a1ea8e4de3c47bde18f9ff413fef26fe86bd9089f33db9157987e749 |
| coinage-3 | c3e01e05fd0e511931c72e44d5874b6aaf317f839d483f4a33efa0ea657fd251 | a7040b243462953f677b7f1b92ca1fbc680b3e4d1bb8403f0929ff046edae605 |
| coinage-4 | 05fa6d2722c62cfdf6907ca85e392cdeb66874cf21f1e317b7325047ee642e50 | 524358e19dbf3feeb4beb7ec0cc0e810cb51296c751b8d4a3ae495bd8e137db3 |
| coinage-5 | 0684a18ce2f5435d37fdfd7f1eaad025b6ec8c240173604704c56f7b22f34791 | 40d0db55a911118286737c3b81159ddaa060327ffe1521cc9c15be99e842d24e |

## vari-target-rest

The factory matrix draws the wiper on contact 1, switch 40. In this run 40 is closed from before power-up and again whenever the target is back at rest.

- At rest after a push, with 40 closed, the ROM lights L5, scores 10,000 and fires solenoid 1, and repeats that about every 1.5 s (solenoid 1 at 20.49, 21.96 and 23.43 after the first push). It does not stop by itself.
- A push that stops on 50 scores 20,000, one that stops on 60 scores 30,000 and one that reaches 70 scores 40,000, each with solenoid 1 0.5 to 0.8 s after the last contact.

So contact 1 has to be open while the target is at rest, and closed only once the ball has begun to push it. All other runs keep 40 open at rest and show none of this.

## lifeforce

PinMAME's default option switches, which leave S31 and S32 on.

- The five pulses of the side lanes 53 and 63 light a BRAIN letter each. The fifth completes BRAIN: L17 comes on at 26.45, L13 pulses six times and the display shows SCORE MULTIPLIER= 2X. Every letter before it gives one pulse of L13.
- First vari-target stroke, 40, 50, 60, 70: 70 closes at 28.6 and solenoid 1 fires at 29.32. The stroke gives L28, the first ARMS letter.
- Each completed set of the top rollovers gives a BODY letter. The fourth set completes BODY: L18 at 49.25, SCORE MULTIPLIER= 3X. From 51.34 L2 flashes.
- The ball rests in the top left hole (43 closed from 55.5): L14 releases the second ball at 57.65 and the display shows MULTI-MULTIPLIER= 6X. Solenoid 5 follows at 61.85, after a pop bumper closure, and 63.93.
- ARMS is complete at 66.39: L15, and the knocker fires five times; L2, which had flashed until then, goes out.
- With 43 or 73 held closed the ROM fires solenoid 5 or 2 again about every two seconds, with solenoids 4 and 7 flashing and relay T (L1) pulsing in between, and each visit gives a letter.
- LEGS is complete at 101.48: L16, and the knocker fires five times. All four parts are complete: L24 flashes from 106.75, and the special lamps L45 and L46 take turns (L45 from 108.31, L46 from 110.90, L45 from 123.85, L46 from 135.95).
- Second vari-target stroke: 70 closes at 148.8, solenoid 1 fires at 149.46. At 150.19 L12 rises, for 0.15 s, and L13 rises with it and stays on until 166.83. L15 to L18, L24 and L45 go out. No switch was moved and L12 did not rise again in the 29 s that followed.

## two-ball-play

- Before any part is complete, a ball in the top left hole (43 closed at 15.1) is kicked out by solenoid 5 after about 1.7 s.
- With BRAIN complete the ball closes 43 at 33.0: L14 releases the second ball at 35.33 under MULTI-MULTIPLIER= 4X. The first ball stays in the hole for the eight seconds in which no other switch closes; 0.3 s after a pop bumper closure solenoid 5 fires.
- The first drained ball (55 at 51.0) is kicked into the trough by solenoid 9. L0 stays on and play goes on with one ball. The second drained ball (55 at 61.4) ends the ball: L0 falls, and after the bonus solenoids 6 and 1 and L14 start ball 2.
- On ball 2 a ball held in the top right kicker completes LEGS (L16 at 94.45), and the ROM releases no second ball.

## right-kicker-first

- With BRAIN complete a ball in the top right kicker is kicked out by solenoid 2 like any other, without a second ball. Held there, it completes LEGS (L16 at 37.77), and then L14 releases the second ball at 40.16.

Which completions open the capture, and for which hole, is not worked out further here; the ROM decides it, and a table only has to follow the coils.

## coinage

Run with `tools/frontier_dip_harness.py`, which sets the four banks of option switches as soon as the emulation is ready; the scenario's notes give the values. In each run one switch of each chute's five is on, S15 and S16 are on, S30 is off, and coins are dropped one after the other. The credit display after each coin:

| Run | Switches on | Left chute (17) | Right chute (27) | Center chute (37) |
| --- | --- | --- | --- | --- |
| coinage-1 | S1, S11, S21 | 0, 7 | 12 | 14 |
| coinage-2 | S2, S12, S17 | 9 | 12 | 12, 19 |
| coinage-3 | S3, S13, S18 | 5 | 7 | 16 |
| coinage-4 | S4, S9, S19 | 3 | 3, 10 | 15 |
| coinage-5 | S5, S10, S20 | 2 | 11 | 14 |

So the first switch of a chute alone gives 7 credits for 2 coins, the second 9 for 1, the third 5 for 1, the fourth 3 for 1 and the fifth 2 for 1, at each of the three chutes.
