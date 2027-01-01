# What the sound program reads from its option port

Gold Wings Y-CPU sound ROMs (goldwing.zip yrom1.snd, CRC e17e9b1f, at $E000, and yrom2.snd, CRC 4e482023, at $C000) against the PinMAME DIP port.

PinMAME 46e1a01a maps s80bs1_sound_input_r only at Y-CPU address $6000. Bits 0-3 are inputs 37-40, bits 4 and 5 inputs 41 and 42, bit 6 the
reverse of input 33, bit 7 the speech chip's request. Inputs 34-36 have no read path at all. The D-CPU has no such port.
trace_sound_rom.py follows the code from the three vectors (NMI $CF81, reset $C046, IRQ $CF93) and from the 35 entries of the command table at $C000:
2043 instructions, 4392 bytes, and no byte that is not a 6502 instruction. The one indirect jump, $C11D through $0026, takes its target from that table.
Three traced instructions read $6000:
- 0xc10e BIT $6000; BVS: tests bit 6, so it looks at input 33, and runs the sound test at $C233 when the button is pressed;
- 0xc143 LDA $6000; AND #$80: waits for bit 7;
- 0xc82a LDA $6000; AND #$80: tests bit 7.
scan-output.json lists six other byte sequences that could be a read reaching $6000. All of them lie outside the traced code, in sample and table data:
0xe9b0, 0xf930, 0xf940, 0xfae7, 0xfdcc and 0xffdc in yrom1.snd. It also lists 0xdb32 in yrom2.snd, where a $5F is stored to the zero page. No
traced instruction reaches it either, and read as code it would store the address $DB5F, with $5F as its low byte, so it does not point to the port.
No instruction looks at bits 0-5, so nothing consumes inputs 37-42.
