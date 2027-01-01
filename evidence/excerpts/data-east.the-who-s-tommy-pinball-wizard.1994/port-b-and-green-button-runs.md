# The Who's Tommy Pinball Wizard (Data East 1994) - The Green button, the printer port and jumper J8 in the ROMs

Runs of the LibPinMAME harness and a static reading of the CPU ROMs. The runs are retained under `external:pinmame-review-artifacts/data-east.the-who-s-tommy-pinball-wizard.1994/runs-20270101`; `tools/build_tommy_port_b_evidence.py` rebuilds `tools/tommy_port_b.json` from them and from the ROMs. Times are the host's, in seconds.

## Green button, public -6 (tomy_400)

| Level of -6 | After the first press of Black | After the second press |
| --- | --- | --- |
| 0 | `AUDITS & ADJUSTMENTS` | `-AUDIT- 01 TOTAL PAID CREDITS 00` |
| 1 | `DIAGNOSTICS` | `FOR SERVICE CALL: 1-800-KICKERS` |

The manual sets the FORWARD/REVERSE button to FORWARD (up) for the audits and to REVERSE (down) for the diagnostics.

## Outputs 37 to 44

Three coins, one per slot, on tomy_102, tomy_h30, tomy_400 and tomy_500 move none of 37 to 43. Output 44 moves only for the blinder's cycle at power-up, 0.7 seconds on tomy_h30, tomy_400 and tomy_500. tomy_102 does not cycle the blinder at power-up.

Each set's CPU ROM stores to PIA 11B port B (`$2802`) at four addresses:

| Set | Power-up | Interrupt routine | Printer |
| --- | --- | --- | --- |
| tomy_102 | 4599, 44D6 | 644C | D6A6 |
| tomy_h30 | 4599, 44D6 | 644F | D6D3 |
| tomy_400, tomy_500 | 4599, 44D6 | 6468 | D6FF |

The interrupt routine is the same 23 bytes in all four. It takes bit 7 from the RAM cell `$0122`, which the blinder's code sets and clears, and bits 3 to 0 from four down-counters at `$0121` to `$011E`. It leaves bits 6 to 4 at 0. No instruction in any of the four ROMs fills a counter: in tomy_h30 two byte pairs look like such a store but lie inside the operand of a JSR.

The printer's store comes after a wait for a signal on CA2, which PinMAME never gives.

## Jumper J8, bit 7 of port A

Each ROM reads port A (`$2800`) at four places. Two values are overwritten by a later load, one is dropped at the return, and one is written back with bit 4, the board's LED, flipped. None tests bit 7.
