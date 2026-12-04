# Apollo 13 — General Illumination (G.I.) information

The manual has no dedicated G.I. wiring page. G.I. information is spread over the pages below. PDF page 32 (printed page
22, Section 3 Chapter 2, "Backbox Insert Flash Lamp Locations") was read from a 200 dpi render; PDF page 120 (printed page
110, Section 5 Chapter 4, "I/O Power Driver Board Theory of Operation") was read from the Windows OCR text only; of its
G.I. paragraph only the phrase "24V coil winding" was compared with a 110 dpi render, the rest is unchecked OCR. The G.I.
connector `J15`, `J14` and the `G RELAY` block on PDF page 100 are described in `power-driver-wiring.md`, and the coin
door G.I. lamps in `cabinet-wiring.md`.

## Backbox Insert Flash Lamp Locations (PDF 32, printed page 22)

"Below are the flash lamp locations in the Backbox Insert (General Illumination (GIs) Lamps are also shown for reference).
The flash lamp locations correspond with the coil numbers as seen in the Coil Test. The table below indicates the numbers
for the flash lamps in the backbox. See the next page for flash lamps on the playfield."

The drawing is captioned "WIRING SIDE" and shows the backbox insert from behind with many small `GI` bulb symbols along
the insert's outline (about 30 G.I. bulb positions, joined by dashed lines in strings) and numbered flash lamps with their
wire colours:

| Flash lamp | Wires printed beside it | Position described |
| --- | --- | --- |
| 1 | ORG, BLK/BRN | right of centre, upper |
| 2 | ORG, BLK/RED | upper left of centre |
| 3 | ORG, BLK/ORG | right, below 1 |
| 4 | ORG, BLK/YEL | right, below 3 |
| 7 | ORG, BLK/VIO | centre, lower |
| 8 | ORG, BLK/GRY | one at the far left (upper left) and one at the right, lower |

Also printed: `GRN WHT/GRN` and `BRN WHT/BRN` beside two G.I. bulbs at the centre; "GI = General Illumination".

Table (Type, Qty): FLAMP 1 Insert X1; FLAMP 2 Insert X1; FLAMP 3 Insert X1; FLAMP 4 Insert X1; FLAMP 5 Not used (shaded);
FLAMP 6 Not used (shaded); FLAMP 7 Insert X1; FLAMP 8 Insert X2.

Bulbs: `#44 Bulb (Bayonet)` `165-5000-44` "#44 Bulb uses 2-Lug Socket (077-5000-00)"; "# = Flash Lamp (FLAMP)" `#89 Bulb
(Bayonet)` `165-5000-89` "#89 Bulb uses a Stand-Up Short Socket (077-5101-00)".

## I/O Power Driver Board Theory of Operation, G.I. paragraph (PDF 120, printed page 110; OCR text only)

"General Illumination (GI lamps): J15 has 6VAC switched on and off by a relay on the I/O. The relay is controlled by Q200
which supplies power to the 24V coil winding to activate the relay. There are 4 taps on J15 each fused at 5A for this
6VAC source."

(The OCR text reads "Jl 5" and "1/0" for J15 and I/O.)

## Notes

- The Coils Detailed Chart Table lists FLAMP 5 and FLAMP 6 with playfield and backpanel positions only and no backbox
  insert, which agrees with this page's "Not used" for FLAMP 5 and 6 in the backbox insert table.
- The G.I. fuse text on the parts pages (OCR lines "5A 250v Slo-Blo 6.3v AC G.I. Lamp Left ... Lower Half Playfield ...
  Right Coin Door ... Upper Half Playfield") is from a fuse list read only from OCR text on a different page and is not
  transcribed here.
