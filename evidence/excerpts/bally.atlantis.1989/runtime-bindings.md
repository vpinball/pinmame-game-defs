# Atlantis known-working script bindings

- Source: `Atlantis (Bally 1989) w VR Room v2.0/Atlantis (Bally 1989) w VR Room v2.0.vbs`, jsm174/vpx-standalone-scripts at revision 15d112648a1b94b9f59eb8b3c335d57283653c50, SHA-256 `566edd01d8fccba8f94b6bee9a27c9e7a12b44b89deae31faa9c3ef469283a33`.
- Region: the controller-facing bindings only.

## Solenoid callbacks (lines 594-606)

The script's own comment reads "solenoids - looks like no ID matches the manual".

| Public | Callback |
|---|---|
| 1 | SolVUKKickout |
| 2 | SolDropTargetReset |
| 3 | SolRampUp |
| 9 | SolDrainPost (toggles the post on every pulse) |
| 10 | SolRampDown |
| 11 | SolSaucerKickout |
| 12 | SolBallRelease |
| 14 | SolOuthole |
| 15 | SolKnocker |
| 18 | SolReleaseLockedBall |
| sLLFlipper, sLRFlipper | SolLFlipper, SolRFlipper |

## Switches

| Public | Behaviour |
|---|---|
| 46, 47, 48 | set to 1 at start, three balls created on them (397-399) |
| 5, 7 | set by the flipper keys; the right key's release clears 5, not 7 (521-578) |
| 20, 21 | slingshots |
| 22 | 1 while the drain post is down (1379) |
| 31 | three rebound walls (950-952) |
| 37 | 1 with the ramp down, 0 with it up (1241) |
| 42, 43 | pulsed by the ball on the ramp (1286-1299) |
| 44 | ball in the submarine; cleared when 18 kicks it out (1282-1311) |
| 45 | two triggers, sw45a and sw45b (929-932) |

## General illumination (lines 4927-4936)

| Public lamp | Effect |
|---|---|
| 17, 65 | red G.I. on when the state is 1 |
| 33, 81 | white G.I. on when the state is 0 |
