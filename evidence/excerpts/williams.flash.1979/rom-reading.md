# Flash program ROMs: what sound option 2 selects and what the firmware uses the unfitted lamps for

## Sound option

A static reading of `sound1.716`, CRC32 F4190CA3, which all five sets share. It is mapped at $7800. The listing is retained at `external:pinmame-review-artifacts/williams.flash.1979/rom-reading`. No ROM bytes are kept here.

| Address | What is there |
| --- | --- |
| $7B65 | The interrupt routine. It reads the sound command from port B at $8402 and inverts it |
| $7B7F | Tests inverted bit 6 and branches to $7B06 when port line PB6 is low |
| $7B06 | Keeps the low four bits as a note number and looks it up in a table of falling periods at $7BF4: the musical notes |
| $7B83 | Keeps the low five bits and goes on to the table of sound effects: the synthesized sounds |

No other instruction reads port B, and this routine tests no other option bit. PinMAME's `wmssnd.c` puts public DIP 1 on PB5 and public DIP 2 on PB6. So DIP 2 is the board's switch SW1, 0 for musical notes and 1 for synthesized sounds, and DIP 1 does nothing in this game.

## Lamp positions without a lamp

The harness runs of L-1, L-2 and T-1 show lamp states at positions that the manual calls "Not Used". The evidence files under `evidence/runtime/williams.flash.1979` give the steps.

| Position | State |
| --- | --- |
| 11 | The tenth step of the bonus ladder, between 9000 at 10 and 10,000 at 12. It pulses when the count passes to 10,000 or 20,000. At the full count of 30 it stays lit with the rest of the ladder until the bonus is collected |
| 46, 47 | Pulse once while a front lane adds its bonus steps. L-1 and T-1 use 47 for all four lanes. L-2 uses 47 for the return lanes and 46 for the special lanes |
| 48 | Pulses once when the third or the fourth of the 1-4 rollovers raises the multiplier |
| 1, 49 | Move only in the lamp test |
