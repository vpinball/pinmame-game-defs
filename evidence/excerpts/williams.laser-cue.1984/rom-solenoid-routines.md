# Laser Cue L-2 — Solenoid Calls in the Game ROM

Static reading of the authorized `lsrcu_l2` set: `ic26.716` at `$D800`, `ic14.716` at `$E000`, `ic20.716` at `$E800`, `ic17.532` at `$F000`. Addresses and operand bytes only.

The flipper ROMs run the game ROMs' rules as an interpreted byte code. Code `3n` takes `n` operand bytes and passes each to the solenoid routine `$EB23` (handler `$F442`-`$F44D`: mask the low four bits as a count, then fetch and `JSR $EB23` for each). The low five bits of an operand are the solenoid number minus one; the top three bits select a pulse length, and `111` holds the solenoid on.

| Address | Bytes | Solenoids | Where the retained runs show it |
| --- | --- | --- | --- |
| `$D8D0` | `31 47` | pulse 8 | every plumb-bob or playfield tilt closure below the limit |
| `$D8DA` | `31 E7` | hold 8 | the tilting closure, together with the drop of 25 |
| `$E4AB` | `31 77` | pulse 24 | game start, new ball |
| `$E4AD` | `31 46` | pulse 7 | right after 24 |
| `$E417`, `$E4B7`, `$E5AF` | `35 41 42 43 44 45` | pulse 2, 3, 4, 5, 6 | bank raised at game start and when the bank or a rack is completed |
| `$E469`, `$E58B` | `32 4D 6D` | pulse 14 twice | bell |

No literal operand of a `3n` code found in the game ROMs addresses solenoid 11. Four more calls to `$EB23` (`$E4C7`, `$E530`, `$E5BB`, `$E5D2`) add a register to a base, `$21` or `$41`, so their target depends on the ball number; they are the likely source of the single pulses of 9 and 10 at the end of a rack. This static reading is not a proof that no path reaches 11. It agrees with the runs, where only Test 02 drives it.
