# NASCAR — General Illumination Circuit Detailed Wiring Diagram

Accompanying crop: `gi-wiring.webp`, rendered from `Nascar_Manual.pdf`, PDF page 136 (Section 5, Chapter 2, printed
page 109), "General Illumination Circuit Detailed Wiring Diagram", together with the fuse list from PDF page 3
(printed `DR. 1`).

## Relay and power feed

- I/O Power Driver Board `520-5137-01`: `U206` (74HCT273 Data Latch, pin 3 `1D` -> pin 2 `1Q`) -> `R254` (1K ohm) -> `Q200` (2N3904 Relay Driver, with flyback diode `D229` 1N4004 to `+20v DC`) drives the single G.I. Relay.
- Transformer (`PRI-103.5-115-207-230V 50/60Hz 750VA CLASS 130 EPBO`) Secondary `5.7v AC` feeds `J14` pins 1-3 (`YEL`) and pins 4-6 (`YEL-WHT`).
- Four separately fused `5A 250v SLO-BLO` circuits (`F24`-`F27`) exit via `J15` pins 1-4 and 6-9 (pin 5 is keyed).

## Four G.I. circuits (verbatim from Page 109)

| Circuit | Marker | Fuse | Connector pins | Wires | Location text as printed | Bulb line as printed |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `B` | F24 | J15-P6 to J15-P1 | BRN-WHT to WHT-BRN | Upper Playfield X9 | `#1, #2 ... x ea. #44 Bulb (#xx*)` |
| 2 | `Y` | F25 | J15-P7 to J15-P2 | YELLOW to WHT-YEL | Lower Playfield X6 | `#1, #2 ... x ea. #44 Bulb (#xx*) + 2 ea. #555 Bulb` |
| 3 | `G` | F26 | J15-P8 to J15-P3 | GREEN to WHT-GRN | Left, Right & Upper Playfield X5 + US Coin Door X2 (Euro X3) | `#1 2 ea. #44 Bulb -> Wiring Harness Connector -> x ea. #555 Bulb -> #3 ... #xx* On Coin Door (YEL-WHT / YEL)` |
| 4 | `V` | F27 | J15-P9 to J15-P4 | VIOLET to WHT-VIO | Upr. P/F X1; Back Panel X10 (x4 on B.P. are #44 Yellow) | `#1, #2 ... 11 ea. #44 Bulb (#11*)` |

Footnote: `* G.I. Bulb quantities may change during production.`

## Count of drawn socket markers on Page 109

The playfield outline at left is a mirrored **bottom view** ("Below: Bottom of Playfield shown as if leaning up
against the Backbox", with "This Edge is 'Top of Playfield' (Back Panel)" at the bottom edge of the drawing). The
Back Panel inset at bottom left is a rear view.

- Playfield bottom view: **9** `B` markers (Upper Playfield), **6** `Y` markers (Lower Playfield, 3 left and 3 right around slingshots/inlanes), **5** `G` markers (Left, Right & Upper Playfield), **1** `V` marker (Upper Playfield) = **21 playfield sockets**, matching the Location text (`9 + 6 + 5 + 1 = 21`).
- Back Panel rear view: **10** `V` markers (`V X10`, 4 of them `#44 Yellow` and 6 `#44 Clear`, corroborated by Page 103 Back Panel Parts Table: `6` `#44 Clear` + `4` `#44 Yellow` = `10`).
- Coin Door: **2** bulbs on US Coin Door (`Euro X3`).
- Total standard US G.I. bulbs = `21 (playfield) + 10 (back panel) + 2 (US coin door) = 33` (34 on Euro 3-slot coin door). The backbox translite is lit by a separate 24" fluorescent tube (`F20T9CW`, Page 60), not by the 5.7v AC G.I. relay.

## Fuse chart entry (PDF page 3, DR. 1)

- `F24`: `5A 250v S.B.` `6.3v AC` `G.I. Lamps (BRN-WHT <-> WHT-BRN)`
- `F25`: `5A 250v S.B.` `6.3v AC` `G.I. Lamps (YEL <-> WHT-YEL)`
- `F26`: `5A 250v S.B.` `6.3v AC` `G.I. Lamps (GRN <-> WHT-GRN)`
- `F27`: `5A 250v S.B.` `6.3v AC` `G.I. Lamps (VIO <-> WHT-VIO)`
