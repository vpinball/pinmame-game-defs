# Last Action Hero (Data East 1993) - The Green button, the printer port, the crane and the playfield coils

Runs of the LibPinMAME harness and a static reading of the CPU ROMs. The runs are retained under `external:pinmame-review-artifacts/data-east.last-action-hero.1993/runs-20270101`; `tools/build_lah_port_b_evidence.py` rebuilds `tools/lah_port_b.json` from them and from the ROMs. Times are the host's, in seconds.

## Green button, public -6 (lah_112)

| Level of -6 | After the first press of Black | After the second press |
| --- | --- | --- |
| 0 | `AUDITS & ADJUSTMENTS` | `-AUDIT- 01 TOTAL PAID 00` |
| 1 | `DIAGNOSTICS` | `FOR SERVICE CALL: 1-708-345-7700` |

The manual sets the FORWARD/REVERSE button to FORWARD (up) for the audits and to REVERSE (down) for the diagnostics.

## Outputs 37 to 44

Three coins, one per slot, on lah_110, lah_112, lah_113, lah_l104 and lah_l108 move none of 37 to 44. Each set's CPU ROM stores to PIA 11B port B (`$2802`) at five addresses:

| Set | Power-up | Magnets | Printer |
| --- | --- | --- | --- |
| lah_110 | 4599, 44D6 | 62CD, CD65 | D7C1 |
| lah_112, lah_113 | 4599, 44D6 | 62D5, CDEB | D84C |
| lah_l104 | 4599, 44D6 | 62E5, CCE8 | D744 |
| lah_l108 | 4599, 44D6 | 62CD, CD6A | D7C6 |

The printer's store comes after a wait for a signal on CA2, which PinMAME never gives.

## The crane (lah_112)

| Event | Seconds |
| --- | ---: |
| Power-up: left lock 7 on for | 0.77 |
| Power-up: motor 14 off after the left limit 60 closes | 0.19 |
| Power-up: crane lock 4 on for | 0.65 |
| Second completed bank: motor 14 on after the reset 13 | 0.03 |
| Motor off after the right limit 61 closes | 0.19 |
| Ball on 47: up-kicker 5 fires after | 1.80 |
| Crane lock 4 on after the up-kicker | 0.92 |
| Crane lock 4 on for | 1.94 |
| Motor 14 on after crane lock 4 | 0.07 |
| Motor off after the left limit 60 closes | 0.18 |
| Crane lock 4 on again after the motor stops | 0.18 |
| Crane lock 4 on again for | 1.31 |

The first completed bank, the skill shot's, does not start the motor. The run swings the boom in three seconds, so that the two pulses of 4 stay apart.

## Coils that answer a switch in a game (lah_112)

| Switch | Coil | After | On for |
| --- | --- | ---: | ---: |
| 33, left bumper | 17 | 0.01 | 0.07 |
| 34, bottom bumper | 18 | 0.00 | 0.08 |
| 35, right bumper | 19 | 0.01 | 0.08 |
| 36, left slingshot | 20 | 0.01 | 0.06 |
| 37, right slingshot | 21 | 0.01 | 0.06 |
| 54, the bar, with targets 17 and 19 down | 13, three times | 1.06 | 0.14 |
| 45, the left ramp's high switch | 12 | 0.14 | 1.24 |

Switch 46, the low one, does not fire 12.

## M-BALL (lah_112)

Eight shots at the captive balls and a ball in the left middle scoop 57 start it. 5.18 s after the scoop's first kick 15 the magnets begin to take turns: 38, 37, 39 and again, a new one every 0.16 s, each on for 0.04 to 0.12 s. The run counted 32 turns in 4.89 s.

## Flash drive 9 and relay 10

In 17 retained runs the ROM turned 9 on 135 times. 10 was on before every one of them, by 0.04 s at least.
