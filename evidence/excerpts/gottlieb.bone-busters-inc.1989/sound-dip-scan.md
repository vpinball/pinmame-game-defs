# What the sound program reads from its option port

Bone Busters Inc. Y-CPU sound ROM (bonebstr.zip yrom1.snd, CRC a95eedfc, at $8000) against the PinMAME DIP port.

PinMAME 46e1a01a gives the third generation of the System 80B sound board (gl_mGTS80BS3A, GTS80BS3_yreadmem) no option port at all:
its Y-CPU map reads only RAM, the sound latch at $6800, the D-CPU trigger at $7000 and the ROM, and $6000 is a write address, the NMI rate.
s80bs1_sound_input_r, which carries inputs 33 and 37-42 on the older boards, is not mapped. The two D-CPUs read RAM, latch and ROM only.
scan_sound_dip_port.py finds no absolute and no indexed read of $6000 in the program and no pointer to it in the zero page.
So no input from 33 to 42 reaches the sound program in PinMAME.
