# Secret Service program run: the six lines behind public 17 to 22

The CPU programs of ssvc_a26, ssvc_b26 and ssvc_a42 were run in a small model of the 6808 and its six PIAs that records every store. ssvc_a26 and ssvc_b26 have the same CPU program. ssvc_e40 (4.0 Europe) was not at hand. The scripts and the output are retained at `external:pinmame-review-artifacts/data-east.secret-service.1988/cpu-runs-20270101/`. The ROM archives are the reader's own; no ROM bytes are given here.

Each run lasts 381 emulated seconds: 20 s after power-on with the memory as PinMAME fills it, every matrix contact once, coins and the credit button, a ball in the shooter lane, the playfield contacts four times each in a random order, the outhole, and 140 presses of the service buttons. What the displays showed was not checked, so the runs do not prove which tests of the menu were reached.

## Which line belongs to which public address

`setSSSol` in s11.c adds the Data East row of `ssSolNo`, (3, 4, 5, 1, 0, 2), to 17. Its six handlers give:

| Public | PIA line in s11.c | Control register | Stores in every run | Values |
| ---: | --- | --- | --- | --- |
| 17 | PIA 4 CA2 | $3001 | 4AEF, 4AFA | $38, $3C |
| 18 | PIA 3 CB2 | $2C03 | 446F, 447C | $38, $3C |
| 19 | PIA 4 CB2 | $3003 | 4B02, 4B0F | $38, $3C |
| 20 | PIA 1 CA2 | $2401 | 4B56, 4B63 | $38, $3C |
| 21 | PIA 1 CB2 | $2403 | 4B6B, 4B78 | $38, $3C |
| 22 | PIA 3 CA2 | $2C01 | 445A, 4467 | $38, $3C |

$2C01 and $2C03 were written once each way, at power-on; the other four 101 times each way. Both values hold the line high, which is off. No other instruction wrote one of the six registers. Each copy in RAM, $0102, $0103 and $0106 to $0109, was written once, with $38, by the start-up routine. A scan of every address of the programs finds no other extended store to a register or a copy.

110 indexed stores ran, and none reached an address at or above $2000. Five indirect calls reached 26 targets. No line ever fell, and nothing appeared at 17 to 22, although the program enabled the special solenoids for the game. A path that no run took is not ruled out.
