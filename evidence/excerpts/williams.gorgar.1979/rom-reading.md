# Gorgar program ROMs: lamp position 47 and the L-2 change

A static reading of the locally held `grgar_l1` and `grgar_l2` sets. Game ROM at $6000 to $67FF, green ROMs at $7000 to $7FFF, 6800 code. The listings, the disassembler and the comparison are retained at `external:pinmame-review-artifacts/williams.gorgar.1979/rom-reading`. No ROM bytes are kept here. The firmware numbers lamps from 0, so its lamp $2E is public lamp 47.

## Lamp 47 is a flag, not a lamp

| Address | What is there |
| --- | --- |
| $60F5 | Switch table, four bytes per switch: handler and script. Switch 44, the G-A-R series switch, runs the script at $62B1, which lights lamp $2A (public 43, GAR) and the next bumper lamp in order |
| $62C9 to $634F | Rule table, nine bytes per row, walked by $7733 |
| $6311 | The row for lamp $2E: when $2E is off, $29 (public 42, GOR) is lit and $2A (public 43, GAR) is lit, set lamp $2E |
| $6350 to $6373 | Event table, four bytes per row, walked by $77A8: when the lamp of a row is on, queue its routine and clear the lamp |
| $6368 | The row for lamp $2E, which queues $650F |
| $650F | Clears GOR and GAR in the lamp memory, plays a sound and goes on to the extra-ball lamp $2D (public 46) |

So the firmware uses the lamp bit of position 47 to remember, for one pass, that GOR and GAR are both complete. Other rows use lamp numbers of $43 and above, which no System 6 matrix has.

The L-1 trace shows the same order in play: 42 lit at 38.2 s; 43 and 47 on at 44.110 s; 42 and 43 off at 44.141 s; 47 off at 44.188 s. The booklet and the wiring sheet leave position 47 unfitted.

## L-2 differs from L-1 in one guard

The sound, speech and both green ROMs of the two sets are identical. The game ROMs differ at $6000, $6003, $6572, $6573 and $65A7 to $65B1.

- L-1 at $6572 loads the command for solenoid 6, the pit flash lamps, and jumps to the coil queue at $71CB.
- L-2 at $6572 branches to $65A7, which first compares the number of queued coil commands at $62 with two. Above two it returns without the flash. Otherwise it loads the same command and goes on to $71CB as L-1 does.
- $6000 and $6003 are header bytes, and $65B1 follows the last branch and is never executed.

L-2 therefore reads and drives the same devices as L-1. It only drops a pit flash when the coil queue is busy.
