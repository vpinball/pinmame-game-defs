# Big Game: what switches public 20

Source: the four program ROMs of `biggame.zip` (SHA-256 `e5cedcdb33f648a2a735fa4c250b9a379a935c06370c7c67500fe2cf70bc8043`), disassembled, and a small 6800 and PIA emulation of the M-200 board that records which instruction changes a continuous output and which command byte called it. The scripts, the logs and the digests of the ROM images are in `external:pinmame-review-artifacts/big-game-1980/continuous-output-trace-2026-12-24`.

Public 20 is PIA U11 port B bit 7. The outputs are active low.

| Address | Instruction | Meaning |
| --- | --- | --- |
| `$16D8`-`$16DA` | `LDAA #$04`, `STAA $62` | Attract display routine, the step after the count of digits |
| `$16DC` | `SWI`, command `$10` | Calls `$1816` |
| `$1816`-`$1828` | `LDAB #$80`, `COMB`, `ANDB $92`, `STAB $92` | Clears the bit in port B: output on |
| `$16E4`-`$16E9` | `LDX #$7777`, `STX $00`, `STX $02` | Fills the display buffer with sevens |
| `$5822` | command `$14` | Calls `$1829` |
| `$1829`-`$183A` | `LDAB #$80`, `ORAB $92`, `STAB $92` | Sets the bit: output off |

| Time, s | Event (option switch 1 on; the same with every switch on) |
| ---: | --- |
| 8.38 | Bit 5 on, command `$4A` at `$1350`: the coin lock-out at the end of the power-up test |
| 15.14 | Bit 7 on, command `$10` at `$16DD` |
| 16.54 | Bit 7 off, command `$14` at `$5822`, the displays hold `7777777` |
| 24.34, 33.54, 42.74, 51.94 | Bit 7 on again, 1.40 s each time, from the same two commands |

- `SWI` with command `$10` stands once in the ROM, at `$16DC`.
- The harness runs agree. Public 20 comes on for about 1.5 s in the attract mode before a game and after game over, and never while a ball is in play. The start of the second game cuts a pulse that is under way after 0.2 s.
- The other times are the power-up pulse, which the ROM gives all four continuous outputs, and the ROM's own burn-in and solenoid tests.

So the ROM pulses the output with a display effect of its attract mode. On this machine the pulse reaches no load. The [Solenoid Driver Schematic](solenoid-driver-continuous-section.md) wires driver Q18 only to J5 pin 3, J2 pin 15 and J3 pin 9 and prints `N/U` at each, and the [solenoid table](solenoid-identification.md) prints 18 as `OPEN`.
