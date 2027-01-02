# Spirit (Gottlieb 1982) - option switches, switch entries and sound board in the ROMs

Two sources:

- The Devil's Dare manual (Game #670, 1982), printed page 8, `CONTROL BOARD SWITCH ADJUSTMENTS`, which says: "NOTE: The following switch adjustments pertaining to system 80A only. There are 32 switches on the control board". The [Devil's Dare excerpt](../gottlieb.devil-s-dare.1982/manual-adjustments-cabinet.md) holds the full table and the source record of that manual. Devil's Dare and Spirit run the same operating ROMs: `u2_80a.bin` CRC 241de1d4 and `u3_80a.bin` CRC 2d77ccdc in both sets.
- Spirit's own ROMs, `spirit.zip` of the authorized library, followed from their vectors by `rom-trace-2027-01-02/trace_spirit_roms.py`; result in `trace-output.json` beside it. ROM bytes stay outside Git.

## Control board, S1 to S32

At $22E9-$22F7 the operating ROM stores the four banks: S1-S8 in $2B, S9-S16 in $2A, S17-S24 in $29 and S25-S32 in $28, the first switch of a bank in bit 7. The trace reached 27 reads of these bytes. Four of them ($337A-$3386) only show the raw bytes in a step of the service menu. The others:

| switches | manual for System 80A | what the ROM does |
| --- | --- | --- |
| S1-S5 | Left Coin Chute price | $2303: the five bits index the 32 prices at $2ED5; used for the left coin switch (17) |
| S6, S7, S8 | SPARES | read by nothing. The operating ROM has three helpers for a game's rules ($3614 S8, $361E S7, $3622 S6), but neither it nor Spirit's PROM holds their addresses anywhere |
| S9-S13 | Right Coin Chute price | $232F: as S1-S5; used for the right coin switch (27) |
| S14 | COIN CHUTE 1 & 2 CONTROL: ON Same, OFF Separate | $232B, $2447, $2478: on, the second chute takes the price and the coin count of the first |
| S15, S16 | MAXIMUM CREDITS: OFF OFF 8; OFF ON 10; ON OFF 15; ON ON 25 | $2339: the two bits index `08 10 15 25` at $2ED1 |
| S17-S21 | Center Coin Chute price | $2334: as S1-S5; used for the center coin switch (37) |
| S22 | PLAYFIELD SPECIAL: ON Extra Ball, OFF Special | $3815 |
| S23, S24 | HIGH GAME TO DATE AWARDS: OFF OFF None; OFF ON None; ON OFF 2 Replay; ON ON 3 Replay | $258E, $2A36 |
| S25 | BALLS/GAME: ON 3, OFF 5 | $2345, $2353, $3AF1, $3D35 |
| S26 | MATCH: ON On, OFF Off | $29C1 (`BVC` tests bit 6) |
| S27 | REPLAY LIMIT: ON 1, OFF No Limit | $219A, $2AB7 |
| S28 | NOVELTY: ON Yes, OFF Normal | $2353, $29C1, $2A2F, $3808, $3EAA |
| S29 | GAME MODE: ON Extra Ball, OFF Replay | $29C1, $2A2F, $3808, $3EAA, $3EEC |
| S30 | 3RD COIN CHUTE CREDIT CONTROL: ON Add 9, OFF No Effect | $2313: on, adds 9 credits to the price of the third chute only |
| S31, S32 | LIBERAL/CONSERVATIVE: Not Used | $234D copies them to bits 1 and 0 of the flag byte $91. Only rules of a game PROM can test that byte ($38C2); Spirit's PROM has one such rule ($13F9), and it tests bit 4 |

The 32 prices at $2ED5 are `81 82 83 84 85 86 87 88 89 90 01 02 03 04 05 06 07 08 09 10 21 22 41 43 61 00 73 72 74 75 76 71`. Read with S1 as the highest bit they follow the order of the manual's list: 00000 to 01001 1 to 10 credits for 1 coin, 01010 to 10011 1 to 10 credits for 2 coins, then 1/3, 2/3, 1/4, 3/4 and 1/5, and the incentive prices from 11001 on.

## Matrix switches

The game PROM starts with a table of entries, one byte per switch at $1000 + 16 x strobe + return. Entry 77 points to a single rule that returns at once. Entries for strobes 0 to 6 and returns 0 to 6:

| Return | 0x | 1x | 2x | 3x | 4x | 5x | 6x |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | B7 | B2 | BA | A0 | EB | E4 | D4 |
| 1 | EF | F2 | F5 | A2 | E8 | E1 | D7 |
| 2 | A4 | A6 | CB | A8 | DD | 77 | DF |
| 3 | BE | C1 | C4 | C7 | B0 | 77 | DB |
| 4 | 77 | 77 | 77 | 77 | 77 | 77 | CD |
| 5 | F9 | FC | FF | 77 | 77 | 77 | 77 |
| 6 | AA | 7A | 8E | 77 | 77 | 77 | 77 |

The operating ROM handles the outhole (34) and the trough (44) itself. Return 7 has its own table of handlers in the operating ROM, $3F77: PLAY/TEST, three times the coin handler, replay, tilt and two more. The eighth, for 67 and 77, belongs to a PROM hook at $1200. A Spirit machine has no switch there; closing 67 in the harness therefore ran code that no contact can start.

The matrix inputs are 1 for a closed contact. All of them rest at 0 in the runs, and the ROM counts a change to 1 as the hit. A contact that is closed at rest would read 1 and keep the ROM from seeing the next hit, so the contacts are normally open. The slam switch is the exception: it has its own input, A1J5-10 of the control board, which reads high when the contact opens. The Devil's Dare cabinet sheet (drawing E-21858, same control board and operating ROM) draws it normally closed; Spirit's own cabinet sheet is not public.

## Sound/speech board, SB1

`673-s1.snd` sits at $F000, `673-s2.snd` at $F800. The trace follows the vectors and the 31 entries of the command table at $FA19, meets no undefined opcode and leaves out tables only. PinMAME puts the switches on port $0202, active low: SB1-1 bit 3, SB1-3 bit 5, SB1-4 bit 4, SB1-5 bit 2, SB1-6 bit 1, SB1-7 bit 0. All reads of the port:

| address | code | use |
| --- | --- | --- |
| $F042, $F093 | `LDA $0202`, `EOR #$FF`, `AND #$30` | SB1-3 and SB1-4: how often a sound plays in attract mode. Delay counters 0403F9 for SB1-3 alone, 302FB5 for SB1-4 alone, 605F6A for both, about 1 : 12 : 24 |
| $F071 | `BIT $0202`, `BVS` | bit 6, the test button (public -4): low starts the sound test at $FCB6 |
| $F0E2 | `LDA $0202`, `AND #$04` | SB1-5: on, the background sound plays |

Nothing reads SB1-1, SB1-6 or SB1-7. All three stores to the speech chip's latch ($2000) write 0, so Spirit's sound ROMs say nothing; the attract mode plays one of the sound commands 13, 18, 1A and 01 (table at $FAB9).

The Devil's Dare manual, printed page 9: SB1-1 `USED IN SELF-TEST ONLY`; SB1-2, 6, 7 and 8 `NOT USED`; SB1-3 on `Every 10 Seconds`, SB1-4 on `Every 2 Minutes`, both on `Every 4 Minutes`, both off `Disabled`; SB1-5 `Background Sound`.
