# Option switches: every read, and the same game with a switch on and off

FO 579 gives no function for S14, S15, S22 and S29. Two checks settle whether a program uses them.

## Reads of the switch copies

At start-up the ROM copies the four banks of option switches into RAM. `tools/mata_hari_option_switches.py` decodes the factory program and Oliver's free-play program from the hash-pinned ROM images, follows every jump table, lists each instruction that reads one of the four copies, and notes which bits its mask keeps. It also closes the indexed reads: none reaches the copies except the memory check of the self-test, which runs before they are written. The result is `tools/seeds/bally/mata-hari-1977-option-switch-reads.json`.

| Program | Switches tested | Never tested |
| --- | --- | --- |
| `matahari` | S1–S13, S16–S21, S23–S28, S30–S32 | S14, S15, S22, S29 |
| `mataharb` | S1–S13, S16–S21, S23–S28, S30–S32 | S14, S15, S22, S29 |

The other programs replace the U6 image as well, and this method cannot decode them. The [reviewed read paths](derivative-dip-read-path.md) list their option reads: none selects S22. Revision 7 (`matatest`) uses S14 and S15 for its first attract interval, and V22 uses S29 in its award table.

## The same game, played again

Scenarios under `tools/harness-scenarios/by17` were played from empty NVRAM on the pinned LibPinMAME build. `matahari-option-switches.json` is a whole three-ball game with every scoring switch, seven A and B pairs, five saucer visits and three completions of the drop targets, and it counts out the bonus of each ball. `matahari-option-switches-lanes.json` completes twelve A and B pairs on one ball, because in the factory schedule S24 changes nothing before the eighth pair. S20 and S21 were on in every run, and S19 as well for the seven-digit driver. In each comparison only the switches named differ from the first run.

The last column counts the actions, from the ball leaving the outhole to the drain of the last ball, after which any lamp, solenoid or display differs from the run with the switches off. In the runs without a control the solenoid pulses of every action are the same too. Attract mode and the match number at the end depend on the moment a key is pressed and are left out.

| Driver | Game | Switch changed | Actions with a difference |
| --- | --- | --- | ---: |
| `matahari` | whole | `s22` | 0 |
| `matahari` | whole | `s14-s15-s22-s29` | 0 |
| `matahari` | whole | `control-s23` | 50 |
| `matahari` | whole | `control-s24` | 0 |
| `matahari` | lanes | `s22` | 0 |
| `matahari` | lanes | `control-s24` | 9 |
| `mataharb` | whole | `s22` | 0 |
| `mataharb` | whole | `control-s23` | 50 |
| `mataharb` | whole | `control-s24` | 0 |
| `mataharb` | lanes | `s22` | 0 |
| `mataharb` | lanes | `control-s24` | 9 |
| `mataharc` | whole | `s22` | 0 |
| `mataharc` | whole | `control-s23` | 50 |
| `mataharc` | whole | `control-s24` | 0 |
| `mataharc` | lanes | `s22` | 0 |
| `mataharc` | lanes | `control-s24` | 9 |
| `matahard` | whole | `s22` | 0 |
| `matahard` | whole | `control-s23` | 106 |
| `matahard` | whole | `control-s24` | 63 |
| `matahard` | lanes | `s22` | 0 |
| `matahard` | lanes | `control-s24` | 11 |
| `matahard7` | whole | `s22` | 1 |
| `matahard7` | whole | `s22-repeat` | 0 |
| `matahard7` | whole | `control-s23` | 106 |
| `matahard7` | lanes | `s22` | 0 |
| `matahard7` | lanes | `control-s24` | 11 |

S23 and S24 are documented switches of the same bank as S22. They change these games, so the comparison would have shown a use of S22. The single difference on `matahard7` is a blinking score that one run caught in its dark phase. The repeated run shows none.

## Revision 7

`matatest` counts a saucer award out step by step, and how far it has come after a given time varies between runs. In the first game the ball leaves the saucer before the count is over, so even runs with equal switches end with different scores, and those runs show nothing. `matahari-option-switches-slow.json` is the same game with longer stops in the saucer. Lamps blink and the count still runs at the end of some saucer actions, so this table compares the displays after the 90 other actions. A score caught in its dark phase counts as equal.

| Switch changed | Actions with a difference |
| --- | ---: |
| `none-repeat` | 0 |
| `s22` | 0 |
| `s22-repeat` | 0 |
| `control-s23` | 62 |
| `control-s27` | 90 |

The first row repeats the run with the switches off. S23 and S27 are the documented saucer and credit display switches of revision 7. The runs with S31 on (its ball count switch) are retained too. They show no difference, because no game reaches its last ball there. The first attract interval was compared separately: S14 and S15 change it, S22 does not.

The raw runs, with their event streams and settings, are in `option-switches/` under the machine review directory. `manifest.json` lists them.
