# WWF Royal Rumble: printer connector CN3

`WWF_Royal_Rumble.pdf`, read from rendered pages; the document has no text layer.

## Backbox Wiring Diagram (PDF 67, printed page 63, dated 02-22-94), CPU board CN3

| Pin | Wire | Printed |
| --- | --- | --- |
| 1 | ORG/GRY | DATA LINE TO PRINTER |
| 2 | ORG/VIO | DATA LINE TO PRINTER |
| 3 | ORG/BLU | DATA LINE TO PRINTER |
| 4 | ORG/GRN | DATA LINE TO PRINTER |
| 5 | ORG/YEL | DATA LINE TO PRINTER |
| 6 | (none) | KEY |
| 7 | ORG/BLK | DATA LINE TO PRINTER & MAGNET |
| 8 | ORG/RED | DATA LINE TO PRINTER & MAGNET |
| 9 | ORG/BRN | DATA LINE TO PRINTER & MAGNET |
| 10 | GRY/RED | CB2 METER STROBE |
| 11 | ORG/WHT | CA2 PRINTER BUSY |
| 12 | (none) | N.C. |

## CPU Board Logic Diagram, sheet 2 (PDF 74, printed page 70)

PIA `11B` port B leaves the board at CN3: PB0 at pin 9, PB1 at 8, PB2 at 7, PB3 at 5, PB4 at 4, PB5 at 3, PB6 at 2 and PB7 at 1. PinMAME publishes PB0 to PB7 as solenoids 37 to 44.

## The magnets

Pins 7 to 9 are the only place in the manual's wiring that names magnets as a load. The Coil Chart (printed page 33) and the ROM's coil test list none. The schematic on printed page 34 calls the three playfield bulbs of flash drive 1R "(3) PLFD (MAGNETS)"; the chart calls the same drive Lower Playfield Flash. The lamp drawing on printed page 31 has three empty circles at the place of those bulbs.

The game's IPDB page (source `ipdb.wwf`) describes a test game with "three large round magnets in the lower playfield area that were to activate during multiball". It quotes Orin Day, credited with the game's software: "early WWF games did have the magnets" and "I know we removed them, pretty sure the reason was that they gave little bang for the buck". He takes the pictured game for "one of the first five or six made", and thought that the magnet code was still in the CPU software but could not check.

It is not in the three catalogued ROMs. They carry the dates APR. 28, 1994 (1.03, USA and French) and AUG. 01, 1994 (1.06), after production began on April 11, and none of them stores to the port outside its start-up and its printer routine (`pia2-static.md`). `owner-photographs.md` lists what undersides of production machines show at the place.
