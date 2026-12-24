# Flash Gordon (Prototype) (Bally, 1981)

Coverage: **partial: identity and the two drivers only. No input, output, display or mechanism inventory is recorded yet.**

This record holds `flashgdp` and `flashgp2`, PinMAME's Flash Gordon prototype revisions 1 and 2. They were split from the production record `bally.flash-gordon.1980`, because they run on other hardware. `tools/curate_flash_gordon.py` writes and checks both records.

## Why the prototype is its own record

Pinned PinMAME runs the two sets on `by68701_61S` (`src/wpc/by68701.c`), a board that Bally designed in 1981 as a successor of the AS-2518-35 and then shelved. As that file describes it:

- the CPU is a 68701, a 6803 with internal ROM and RAM;
- there are no option switches: the settings are made on a diagnostic keypad;
- the switch matrix has 64 positions, 120 lamps and 26 solenoids are driven without an auxiliary board, and the displays have nine segments per digit.

None of the public addresses of the production record can be assumed to hold here. The sound board is Squawk & Talk in both.

IPDB 874 describes the production game. Its document list has a "Prototype ROM", and its image list shows photographs of an "Engineering Prototype" playfield. Nothing retained says whether that playfield belongs to this board, or how it differs from the production one.

## What a curator must establish next

- Whether the two sets run. PinMAME marks the dump of the CPU's internal ROM (`fg6801.bin`) as bad.
- A controller profile for this board, and the switch, lamp, solenoid and display inventory from the ROM's own service tests.
- The physical playfield, from IPDB's photographs of the engineering prototype.
