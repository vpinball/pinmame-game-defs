# Devil's Dare: sound ROM reads of the SB1 switch bank

Source: `670-s1.snd` and `670-s2.snd` from the authorized dvlsdre.zip, joined at F000-FFFF, disassembled with Capstone. `scan.py` lists every absolute read of the port at 0202. PinMAME's `gts80ss_init` puts the switches on that port active low: SB1-1 bit 3, SB1-3 bit 5, SB1-4 bit 4, SB1-5 bit 2, SB1-6 bit 1, SB1-7 bit 0.

| address | code | bits used |
| --- | --- | --- |
| F04B, F09C | lda 0202, eor #FF, and #30 | SB1-3 and SB1-4 |
| F0F3 | lda 0202, and #04 | SB1-5 |
| F6C8 | lda 0202, and #02, beq F6DB | SB1-6 |
| F07A, FFB7, FFC9 | bit 0202, bvs or bvc | bit 6, the test button |
| F2EE | bit 0202, bmi | bit 7, speech chip status |

At F6CF-F6D9 the code compares the current sound command (zero page 19) with sixteen bytes at F7F2, `0E 11 13 14 16 1E 1F` followed by nine zeros, and branches to F719, the interrupt's exit, on a match. It only gets there with SB1-6 OFF. SB1-6 OFF therefore drops exactly those commands (and command 0).

No read uses bit 0, SB1-7, or bit 3, SB1-1. The test routine is entered through bit 6, the separate test button.
