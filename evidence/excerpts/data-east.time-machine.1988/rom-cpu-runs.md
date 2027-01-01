# Time Machine program run: the six lines behind public 17 to 22

The CPU programs of tmac_a24, tmac_a18 and tmac_g18 were run in a small model of the 6808 and its six PIAs that records every store. The scripts and the output are retained at `external:pinmame-review-artifacts/data-east.time-machine.1988/cpu-runs-20270101/`. The ROM archives are the reader's own; no ROM bytes are given here.

Each run lasts 373 emulated seconds: 12 s after power-on, every matrix contact once, coins and the credit button, a ball in the shooter lane, the playfield contacts four times each in a random order, the outhole, and 140 presses of the service buttons. What the displays showed was not checked, so the runs do not prove which tests of the menu were reached.

## Which line belongs to which public address

`setSSSol` in s11.c adds the Data East row of `ssSolNo`, (3, 4, 5, 1, 0, 2), to 17. Its six handlers give:

| Public | PIA line in s11.c | Control register | Stores in every run | Values |
| ---: | --- | --- | --- | --- |
| 17 | PIA 4 CA2 | $3001 | 4B65, 4B70 | $38, $3C |
| 18 | PIA 3 CB2 | $2C03 | 44BF, 44CC | $38, $3C |
| 19 | PIA 4 CB2 | $3003 | 4B78, 4B85 | $38, $3C |
| 20 | PIA 1 CA2 | $2401 | 4BCC, 4BD9 | $38, $3C |
| 21 | PIA 1 CB2 | $2403 | 4BE1, 4BEE | $38, $3C |
| 22 | PIA 3 CA2 | $2C01 | 44AA, 44B7 | $38, $3C |

$2C01 and $2C03 were written once each way, at power-on; the other four 98 times each way. Both values hold the line high, which is off. No other instruction wrote one of the six registers. Each copy in RAM, $0102, $0103 and $0106 to $0109, was written once, with $38, by the start-up routine.

161 to 163 indexed stores ran, and none reached an address at or above $2000. Six indirect calls reached 43 to 45 targets. No line ever fell, and nothing appeared at 17 to 22, although the program enabled the special solenoids for the game.
