# Literal transcription - Popeye Saves the Earth general illumination

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-02.
Source: `manual.bally.popeye-saves-the-earth.1994`, `Bally_1994_Popeye_Saves_the_Earth_Manual.pdf`, operations manual 16-50022-101, PDF 134 (printed 3-24), 120 (3-10), 109 (2-49) and 139 (3-29).

The crop beside this file shows J119 to J121 on the board list of PDF 134:

| Pin | Entry |
| --- | --- |
| J119-1 | White-Violet, 6.8VAC G.I. to coin door; J2-2 |
| J119-2 | Key |
| J119-3 | Violet, Return G.I. to coin door; J2-1 |
| J120-1 | Brown, Return G.I. to playfield |
| J120-2 | Orange, Return G.I. to playfield |
| J120-3 | Not Used |
| J120-4 | Key |
| J120-5 | Not Used |
| J120-6 | Violet, Return G.I. to playfield |
| J120-7 | White-Brown, 6.8VAC to playfield |
| J120-8 | White-Violet, 6.8VAC to playfield |
| J120-9 | Not Used |
| J120-10 | Not Used |
| J120-11 | White-Violet, 6.8VAC to playfield |
| J121-1 | Not Used |
| J121-2 | Not Used |
| J121-3 | Yellow, Return G.I. to insert |
| J121-4 | Key |
| J121-5 | Green, Return G.I. to insert |
| J121-6 | Not Used |
| J121-7 | Not Used |
| J121-8 | Not Used |
| J121-9 | White-Yellow, 6.8VAC to insert |
| J121-10 | White-Green, 6.8VAC to insert |
| J121-11 | Not Used |

J120-8 has to be White-Orange: the other wire of its string is Orange, and the ROM's screen and the solenoid table print WHT-ORN at pin 8.

The solenoid table (PDF 115) has the same pin numbers on the other connector, J121 for the playfield and J120 for the backbox. The board list names every pin,
the circuit drawing of PDF 120 shows J120, and the ROM's T.6 screens print `P.F. J120` and `B.B. J121`. The definition follows these three.

PDF 120: `6.3 volt secondary`, `Playfield or Backbox. Up to 18 bulbs.`, fuse `S.B`. PDF 109: *01 `Left Playfield` 24-6549 GI String 1, *02 `Right Playfield` 24-6549 GI String 2, *03 `Backbox General` 24-8768
GI String 3, *04 `Backbox Title` 24-8768 GI String 4, *05 `Upper Playfield` 24-6549 GI String 5. All five are `*Not Shown`.

The coin door page, PDF 139, gives the Violet pair the pins J2-5 and J2-3.
