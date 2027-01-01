# Strange Science in the pinned driver source

Source: PinMAME at 46e1a01a0f73dc5ce163d98db1ae435883ecc450, src/wpc/by6803games.c lines 170-194, src/wpc/by6803.c, src/wpc/core.c.

`INITGAME6803(strngscc,GEN_BY6803,dispBy104,FLIP_SW(FLIP_L),4,SNDBRD_BYTCS, BY6803_DISPALPHA)` serves the three sets; the comment above it is "Strange Science (6803-0E35: 10/86)". The machine driver is `by_mBY6803_TCSS`.

| set | clone of | description | U2 | U3 | U7, sound |
| --- | --- | --- | --- | --- | --- |
| strngscc |  | Strange Science (rev. C) | strange_science_u2_rev-c.128.bin (0a0ebf25) | strange_science_u3_rev-c.128.bin (c5b17b07) | sound_u7.256 (bc33901e) |
| strngsci | strngscc | Strange Science (rev. A) | cpu_u2.128 (2ffcf284) | cpu_u3.128 (35257931) | the same |
| strngscg | strngscc | Strange Science (German) | cpub_u2.128 (48ef1052) | cpub_u3.128 (da5b4b3b) | the same |

- `FLIP_SW(FLIP_L)` names no matrix switch. So the flipper buttons 84 and 82 are not copied into the matrix, and the addresses 5 and 7 are free for the two lower cabinet buttons.
- `dispBy104` has five segment areas: starts 9, 2, 28, 35 and 22 with 7, 7, 7, 1 and 6 digits at the columns 0, 16, 32, 48 and 50 of one row. The comment there: "For backward compatibility we keep an old ordering bug".
- Momentary outputs: the public address is the selector of PIA1 port B plus 1. Continuous outputs: bits 4 to 7, inverted, at 17 to 20. Bit 4 is also the sixth switch strobe.
- Lamps: two decoders and two phases; every sixteenth output reaches nothing.
