# The two DIP switches of the sound-only board

The retained manual describes the sound/speech board only and prints no switch table for the sound-only board of the 668A
build. PinMAME's `gts80s_init` names them in comments: S1 (public DIP 41) "Sound/Tones" and S2 (42) "Attract Mode Tunes". An
open switch reads 1, so DIP 41 off sets bit 7 and DIP 42 off sets bit 4 of the board's input port at `$0202`.

The sound CPU's program says what the two bits do. It is `6530sy80.bin` (1024 bytes, CRC `c8ba951d`) in `blkholea.zip`, mapped
at `$0C00-$0FFF`; `blkhol7s` uses the same file. The listing was made with
`disassemble.py`; both are retained under `external:pinmame-review-artifacts/gottlieb.black-hole.1981/sound-only-board/`.

| Address | Code | Meaning |
| --- | --- | --- |
| `$0D29` | `LDX $0202` | the port is read again and again while no sound plays |
| `$0D51` | `TXA`, `AND #$0F`, `BEQ $0D29` | without a sound command the loop goes on |
| `$0D2F-$0D3B` | `$9A` to timer `$0207`, counters `$04` and Y (from 45) | the loop counts how long no command has come |
| `$0D3D` | `TXA`, `AND #$10`, `BEQ $0D72` | when the count has run out, bit 4 is tested; only if it is 0 the program goes on to play a tune |
| `$0D56` | `STX $1F` | with a command, the port value is kept |
| `$0E17`, `$0E5D` | `BIT $1F`, `BPL` | bit 7 of the kept value chooses between two ways to make each note |

So bit 4 is the tune played while nothing else happens: closing S2 enables it. Bit 7 selects the kind of sound the notes are made of,
which is what the comment calls Sound/Tones; the program does not name the two kinds.
