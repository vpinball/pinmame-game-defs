# The Adventures of Rocky and Bullwinkle and Friends (Data East 1993) - The Green button's two levels and every write to the printer port

Runs of the LibPinMAME harness and a static reading of the CPU ROMs. The runs are retained under `external:pinmame-review-artifacts/adventures-of-rocky-and-bullwinkle-and-friends-1993/coin-and-service-20261225`; `tools/build_rab_port_b_evidence.py` rebuilds `tools/rab_port_b.json` from them and from the ROMs.

## Green button, public -6 (rab_320)

| Level of -6 | After the first press of Black | After the second press |
| --- | --- | --- |
| 0 | `AUDITS & ADJUSTMENTS` | `-AUDIT- 01 TOTAL PAID 00` |
| 1 | `DIAGNOSTICS` | `FOR SERVICE CALL: 1-708-345-7700` |

The manual's text (printed pages 7 and 21, PDF 11 and 25) sets the FORWARD/REVERSE button to FORWARD (up) for the audits and to REVERSE (down) for the diagnostics. So 0 is FORWARD and 1 is REVERSE.

## Coins and outputs 37 to 44

| Set | Outputs that move | 37 to 43 | Pulses of 44: left, center, right coin |
| --- | --- | --- | --- |
| rab_320 | none | stay off | none |
| rab_130 | 37 to 44 | go on with the first coin and stay on | 1, 4, 1, each about 0.2 s |
| rab_103 | 37 to 44 | go on with the first coin and stay on | 1, 4, 1, each about 0.2 s |

## Every store to PIA 11B port B (`$2802`)

| Set | CPU ROM | Addresses of the stores |
| --- | --- | --- |
| rab_320 | rabcpua.320 | 45A0, 4E62, 4E8D, B1C4, B20A |
| rab_130 | rabcpua.130 | 4556, 4668, 4EFA, 4F1C |
| rab_110be | Rocky-Bull_1.10_Belgium-C5.bin | 4556, 4668, 4EFC, 4F1E |
| rab_103it, rab_103 | rabcpu.103 | 4559, 466B, 4EF3, 4F15 |

- One store clears the port when the program starts.
- The others belong to a queue of coin pulses, which counts a pulse for every coin unit and holds a line for five ticks on and ten ticks off. The sets before 3.20 write a stored byte and toggle its bit 7, which is output 44. That is why 37 to 43 stay on: they carry the rest of the byte.
- 3.20 first tests a bit of the sampled inputs and by it pulses either CB2 or bit 7. In the emulator it takes CB2, so 37 to 44 stay still.
- 3.20's stores at B1C4 and B20A send printer data, and only while another sampled input says that a printer is there.

A coin meter or a printer would have to hang on CN3. The manual's wiring diagram draws no wire on that connector (`cpu-board-and-cabinet-wiring.md`).
