# What the sound program reads from its option port

Raven Y-CPU sound ROM (raven.zip yrom1.snd, CRC ee5f868b, at $E000) against the PinMAME DIP port.

PinMAME 46e1a01a maps s80bs1_sound_input_r only at Y-CPU address $6000. Bits 0-3 are inputs 37-40, bits 4 and 5 inputs 41 and 42, bit 6 the
reverse of input 33, bit 7 the speech chip's request. Inputs 34-36 have no read path at all. The D-CPU has no such port.
scan_sound_dip_port.py finds four reads of $6000:
- 0xe0e0 BIT $6000; BVS +3: tests bit 6 (and the instruction's N flag, bit 7, is not used), so it looks at input 33;
- 0xe115 LDA $6000; AND #$80; BEQ back: waits for bit 7;
- 0xe7fc LDA $6000; AND #$80; BNE +1; RTS: tests bit 7;
- 0xee5b LDA $6000; AND #$20; BEQ $EE75; JMP $EE7A: tests bit 5, input 42.
The last one stands in the routine that takes a sound command from $A800 ($EE35, kept in $28). Commands below $10 are handled apart. Of the
others, only $15, $16 and $18 go through the test at $EE5B. With bit 5 clear the routine goes on to $EE75, which stores the command in $0200, as it
does for every other command from $10. With bit 5 set it jumps to $EE7A, the routine's end, and the command is lost.
No indexed read reaches the port, and no high byte $5F or $60 is stored to the zero page, so there is no pointer to it.
No instruction looks at bits 0-4, so nothing consumes inputs 37-41.
