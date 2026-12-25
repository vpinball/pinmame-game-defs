# What the CPU does with jumper J8 and with output 20

Method: the CPU code of poto_a29 (2.9) and poto_a32 (3.2) was run in a small instrumented model of the 6808 and its six PIAs, written for this purpose. Scripts and output are retained in external:pinmame-review-artifacts/phantom-of-the-opera-1990/cpu-runs-2026-12-26/. The ROM archives are the reader's own; no ROM bytes are given here. poto_a31 (3.1) was not at hand.

Each run lasts 371 emulated seconds: 12 s of attract mode, every matrix contact once, credits and start, a ball with the playfield contacts four times each in a random order, the outhole, and 140 steps through the service menu. For each CPU one run has configuration bit 0 at 0 and one at 1.

Check of the model: it shows the game's own displays, among them PHANTOM OPERA with the version line AO3-2, and the service menu's titles. The segments of the start screen are the same as those that LibPinMAME delivers for poto_a32.

## J8, PIA2 port A bit 7

- Routine $4C29 sets port A of PIA2, $2800, with direction $7F ($4C86). So bit 7 is an input.
- A scan of every opcode position finds two loads from $2800, at $42BE and $436E. $42BE belongs to the fatal error loop, which reads the port, inverts the board lamp's bit and writes it back. $436E is in the interrupt routine and acknowledges the interrupt. The next instruction loads the other port into the same register, so the value is lost.
- The runs read the port 24939 times each, always at $436E.
- With bit 0 at 0 and at 1 the RAM below $2000 and the display latches are the same at every checkpoint, for both CPUs.

## Output 20, PIA1 CA2

- CRA $2401 was written at $4C96 with $38 and at $4CA3 with $3C, 98 times each, and by nothing else. Both values hold CA2 high, which is off.
- The shadow $0102 was written once per run, at $42E2, with $38.
- The indirect calls at $45ED, $472C, $A99B, $DCC4 and $F224 (3.2; $A97C, $DC79 and $F1D9 in 2.9) reached 29 targets. 147 indexed store instructions ran. None of them wrote $0102 or $2401.
- The line never went on while the special solenoids were enabled, so output 20 was never published.

## The same with LibPinMAME

LibPinMAME (46e1a01a) ran poto_a32 twice through the same 202 steps of the service menu, with configuration bit 0 at 0 and at 1, and nothing else changed.

- The displays read the same at all 331 checkpoints, and every step changed the same solenoids.
- Solenoids 1-16, 23, 25-32 and 45-48 were seen on. Output 20 was not.
