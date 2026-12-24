# Bram Stoker's Dracula — General Illumination

Transcribed from `Dracula_Bram_Stoker_OPS.pdf`, PDF page 120 (printed 3-8, Solenoid/
Flasher Table's GI rows — see `solenoid-flasher-wiring.md` for the full table) and PDF
page 128 (printed 3-16, General Illumination Circuit, theory only, no additional wiring
facts). Cross-checked against the retained known-working script's `GIUpdate2` handler.

| GI addr (public, 0-based) | Manual item | Function | Playfield conn. | Backbox conn. | Cabinet conn. | Bulb |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 01 | Lower Playfield / Insert | J121-1 | J120-1 | — | #555 |
| 1 | 02 | Upper Playfield / Insert | J121-2 | J120-2 | — | #555 |
| 2 | 03 | Center Playfield / Insert | J121-3 | J120-3 | — | #555 |
| 3 | 04 | Insert | — | J120-5 | — | #555 |
| 4 | 05 | Insert | — | J120-6 | J119-3 | #555 |

GI addresses 0-2 are the only strings with a printed Playfield connector. GI address 3 feeds the
backbox alone; GI address 4 feeds the backbox and, through J119 (printed voltage J119-3, drive J119-1), the
cabinet, matching the "Cabinet,
Insert" description on the Solenoid/Flasher Location page (`solenoid-flasher-locations.md`).

## Which pin is the supply (printed 3-36 and 3-30)

The Power Driver Board's interboard wiring list (PDF page 148, printed 3-36) names the G.I. pins of its three output
connectors; every pin it prints N/C is left out here:

| Pin | Text | Pin | Text |
| --- | --- | --- | --- |
| J120-1 | Brown (return) G.I. to backbox | J120-7 | White-Brown (6.8VAC) G.I. to backbox |
| J120-2 | Orange (return) G.I. to backbox | J120-8 | White-Orange (6.8VAC) G.I. to backbox |
| J120-3 | Yellow (return) G.I. to backbox | J120-9 | White-Yellow (6.8VAC) G.I. to backbox |
| J120-5 | Green (return) G.I. to backbox | J120-10 | White-Green (6.8VAC) G.I. to backbox |
| J120-6 | Violet (return) G.I. to backbox | J120-11 | White-Violet (6.8VAC) G.I. to backbox |
| J121-1 | Brown (return) G.I. to playfield | J121-7 | White-Brown (6.8VAC) G.I. to playfield |
| J121-2 | Orange (return) G.I. to playfield | J121-8 | White-Orange (6.8VAC) G.I. to playfield |
| J121-3 | Yellow (return) G.I. to playfield | J121-9 | White-Yellow (6.8VAC) G.I. to playfield |
| J119-1 | White-Violet (6.8VAC) G.I. to Coin Door Brd J2-2 | J119-3 | Violet (return) G.I. to Coin Door Brd J2-1 |

The Coin Door Interface Board's list (PDF page 142, printed 3-30) agrees: J2-1 "Violet (G.I. return) from Power Driver
Board J119-3", J2-2 "Violet-White (G.I. 6.8VAC) from Power Driver Board J119-1". So the 3-8 table prints each string's
return under Voltage Connections and its 6.8 VAC supply under Drive Connections; the triac switches the return, and the
definition's control and power connections follow this list. The Coin Door Assembly list (printed 2-40, item 36) has
"Lamp Socket" and "Lamp", quantity "2 or 3", for the two- or three-chute door.

## Script cross-check (`script.vbs`, `Sub GIUpdate2(no, pwm)`)

```
Case 0 : For each bulb in GIBOT: bulb.State = pwm: Next
Case 1 : For each bulb in GITOP: bulb.State = pwm: Next
Case 2 : For each bulb in GIMID: bulb.State = pwm: Next
Case 3 : gibg4.state = pwm
Case 4 : gibg5.state = pwm
```

The table follows the manual's names: GI 0/1/2 drive its lower, upper and middle playfield `Light`
collections (GIBOT 8 members, GITOP 20 members, GIMID 10 members — see `vpx-geometry.txt` for every
member's normalized coordinate), and GI 3/4 drive single non-playfield bulbs, exactly as the manual's
connector columns show.

The names do not fit the machine's own harness, though the wire colours the 3-8 table prints beside them do.
`production-playfield-photographs.md` has the evidence: the brown string (01) lights the rear of the
playfield, the orange one (02) the upper playfield with the jet bumpers and both 3-banks, and the yellow one
(03) the slingshots, lower lanes and lower side walls.
