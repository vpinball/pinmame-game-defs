# Six Million Dollar Man sound module

Sources: manual PDF pages 39 and 40, the sound module's schematic; page 50, the A8 column of the plug sheet W-1187-6c; page 25, which lists the module as AS-2888-1.

The module has no processor: a latch takes the sound address from the MPU, a PROM turns it into the presets of two counters, and an amplifier drives the 8 ohm speaker. The sheet draws no push button and no self-test.

## Plug J1 (W-1187-6c)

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
