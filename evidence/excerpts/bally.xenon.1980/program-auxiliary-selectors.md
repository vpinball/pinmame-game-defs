# Which auxiliary lamp selectors the program latches

Read in the program ROMs of all four sets: `811-40_1.716`, `811-41_2.716` and `720-40_6.732` (xenon, xenonf), `xeno2732.u2` and `7406fn.u6` (xenona, xenonfa). The two builds differ in 52 bytes, none of them named here. `tools/seeds/bally/xenon-1980-auxiliary-lamp-scan.json` holds the result of `tools/by35_auxiliary_lamp_scan.py`, which finds the loop and lists every store to $0091.

`pia1ca2_w` of pinned by35.c latches the auxiliary selector from port A of PIA0 ($0088) when CA2 of PIA1 falls. The program sets CA2 through control register $0091. All its stores there:

| Address | Store | What port A holds when CA2 falls |
| --- | --- | --- |
| $5573, $5577 | $3D, then $35 | the lamp loop at $5569: selector in the low half, counted from 0 to 7 by INCB from $F0 while B is not $F8 |
| $58CF, $58D7 | $3D, then $35 | the display interrupt: the value of $1C, or $FF from $58C7 when that is 0. The only two stores to $1C ($5867, $58A2) write 0 and $FF, so the selector is 15, which lights nothing |
| $59EF | $30 | reset entry, before the first store to port A |
| $5A89, $5A93 | $38, then $30 | the self-test's flash of the diagnostic LED, before the first store to port A |
| $5B0D, $5B24 | $38, then $35 | set-up of the PIAs after the self-test; port A is still 0, selector 0 |

The self-test also stores through X into $008B and $0093 and the data registers below them, port B of either PIA, never into port A. So no program latches a selector from 8 to 14.

## Why selector 7 reads as lit

Selector 7 (public 72, 88, 104 and 120) is output 7 of the decoders U2-U5, which W-1207-3 marks N/U: no resistor, no SCR and no load. It is the last selector of the loop. After it the program leaves through $5584 (JMP $5863) into the switch scan, which writes the strobes $10, $08, $04, $02, $01 and $00 to port A at $5896 without another edge on CA2. `pia0a_w` hands every store to port A to `by35_lampStrobe`, which takes the inverted upper half of the byte as the data of the four lamp lines. For $08 to $00 all four bits are set, so PinMAME publishes all four addresses of the selector that is still latched. The display interrupt then latches selector 15. The state of these addresses is this side effect of the switch scan and announces nothing.
