# What the sound program reads from its option port

Hollywood Heat Y-CPU sound ROMs (hlywoodh.zip yrom1.snd, CRC 9232591e, at $E000, and yrom2.snd, CRC 51709c2f, at $C000) against the PinMAME DIP port.

PinMAME 46e1a01a maps s80bs1_sound_input_r only at Y-CPU address $6000. Bits 0-3 are inputs 37-40, bits 4 and 5 inputs 41 and 42, bit 6 the
reverse of input 33, bit 7 the speech chip's request. Inputs 34-36 have no read path at all. The D-CPU has no such port.
scan_sound_dip_port.py finds three reads of $6000, all in yrom2.snd:
- 0xc0e0 BIT $6000; BVS +3: tests bit 6 (and the instruction's N flag, bit 7, is not used), so it looks at input 33;
- 0xc115 LDA $6000; AND #$80; BEQ back: waits for bit 7;
- 0xc7fc LDA $6000; AND #$80; BNE +1; RTS: tests bit 7.
It finds three byte sequences in yrom1.snd that could be indexed reads reaching $6000, at 0xe225, 0xe989 and 0xf2f3. They lie in sample data, not in
code: the bytes around them do not decode to a run of instructions. No high byte $5F or $60 is stored to the zero page, so there is no pointer to the port.
No instruction looks at bits 0-5, so nothing consumes inputs 37-42.
