# Star Trek sound module

Sources: schematics PDF page 2, "SOLID STATE SOUND MODULE A8", part number W-1193 revision c, assembly AS-2518-32; page 8, the A8 column of the plug sheet W-1187-9c; manual PDF page 22, which lists the module as AS-2888-1.

The module has no processor. A latch (U2) takes the sound address from the MPU, a PROM (U3, "SEE AS-2888 FOR P/N") turns it into the two counters' presets (U4, U5), a 555 (U7) times the strobe, and an amplifier (U10) drives the 8 ohm speaker at J2. Three adjustments are drawn: pitch (fixed since change B), SUSTAIN ADJ. and VOLUME ADJ. The sheet draws no push button and no self-test.

## Plug J1 (W-1187-9c)

| pin | wire | from |
| --- | --- | --- |
| 1 | 23 | A4J4-4, A3J4-6 |
| 2 | 21 | A4J4-3, A3J4-5 |
| 3 | 78 | A4J4-2, A3J4-4 |
| 4 | 15 | A4J4-1, A3J4-3 |
| 5 | 84 | A5J4-3, A3J3-16 |
| 6 | 60 | A1J1-13, A3J3-20 |
| 7 | (none) | N/U |
| 8 | 61 | A4J4-10, A3J4-7 |
| 9 | 30 | A3J3-5, A2J3-9 |
| 10 | (none) | N/U |
| 11 | (none) | KEY |
| 12 | 62 | A4J1-7 |
| 13 | (none) | N/U |
| 14 | (none) | N/U |
| 15 | 13 | A3J3-23, A2J3-19 |
