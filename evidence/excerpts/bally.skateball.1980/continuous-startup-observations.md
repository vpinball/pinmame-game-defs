# Skateball — observed continuous-output startup burst

Source: the three current-revision empty-state harness traces retained under `review-artifacts/skateball-1980/harness/`; binary and scenario pins are in `evidence/runtime/by35/skateball-1980-solenoid-tests.json`. The primary curator extracted the exact callback event times below. Times are seconds from each harness run's own start and are observations, not physical pulse specifications.

| Driver | Public output | Rising edge (s) | Falling edge (s) |
|---|---:|---:|---:|
| skatebll | 17 | 5.753528 | 5.819939 |
| skatebll | 18 | 5.753868 | 5.819955 |
| skatebll | 19 | 5.753878 | 5.819965 |
| skatebll | 20 | 5.753884 | 5.819974 |
| skatebla | 17 | 5.763071 | 5.829483 |
| skatebla | 18 | 5.763413 | 5.829498 |
| skatebla | 19 | 5.763423 | 5.829508 |
| skatebla | 20 | 5.763429 | 5.829517 |
| skateblb | 17 | 5.748698 | 5.814993 |
| skateblb | 18 | 5.749022 | 5.815008 |
| skateblb | 19 | 5.749035 | 5.815013 |
| skateblb | 20 | 5.749041 | 5.815019 |

Raw trace pins:
- `skatebll-coil-run.json`: SHA-256 `9a516f328d79f22b8b3ef20e0bfc8b416386faad9bf9e13f6e7095f7b89bb3c3`.
- `skatebla-coil-run.json`: SHA-256 `fd305baaab277a8abf906234554266bd9af703599e8c9e7f09b7b737e28332d5`.
- `skateblb-coil-run.json`: SHA-256 `1ad53e61bfbcb0968996bd31643ef54c619a0f41107cbd31baa93e4148fbb34b`.

These are all events for outputs 17–20 in the first eight seconds of each retained run. The startup burst is visible on all four continuous outputs; the later service-test pairings separately identify fitted coin-lockout 18 and flipper-enable relay 19. The game's own A3 wiring marks the loads behind 17 and 20 N/U.

The burst comes once, about six seconds after power-on, on all four continuous outputs together, and every one of them drops again after 0.07 s, before the program lights a lamp. 17 and 20 stay low for the rest of these runs, of the flipper and tilt run, and of the ten whole games in `tools/seeds/bally/skateball-1980-option-switches.json`. With no load drawn, connected or listed for them, both are recorded as unused.
The start-up code explains the burst. It is the same in the U6 ROM of all three sets, at $5B05: PIA U11's port B still holds zero from the reset when `STAB $92` at $5B15 makes all eight of its lines outputs. The four high lines are the continuous drivers and are active low, so a zero turns all four on; `STAA $92` with $FF at $5B28, some instructions later, turns them off for good. Pinned `6821pia.c` calls the port's output function when the direction register changes (lines 540-546), `by35.c` inverts the high nibble (`pia1b_w`, lines 357-359), and its solenoid smoothing over two video frames (`BY35_SOLSMOOTH`) holds the pulse, a few microseconds on the board, long enough to be published.
