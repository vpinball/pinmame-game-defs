# Literal transcription — COMET ramp gates: which end is switch 28 and which is 50

`reviewed: true`; transcribed by the curator from the retained pages and visually checked against them on 2026-12-23
`source: Instruction Manual PDF page 25 (printed folio 19, playfield parts list); Williams parts catalog 16-9064-B, page 258 (printed "4-4"), "WIREFORMS AND BALL GATE LOCATIONS COMET (540)"; two owners' forum threads`

Retained pages: `external:pinmame-manuals/by-machine/williams.comet.1985/rendered-native/n-25.png`, `parts-catalog/page258.html` and its two page images,
`forum/pinside-switch-also-activates-another-switch.txt`, `forum/pinside-comet-center-ramp-points-issue.txt`.

## Gate assemblies

| Source | Item | Part | Name as printed | Components as printed |
| --- | --- | --- | --- | --- |
| Manual | 13 | A-10734 | COMET Entrance Gate | 01-8112, 12-6658, 12-6659, 03-7796-1 |
| Manual | 15 | A-10735 | COMET Exit Gate | 01-8114, 12-6660, 12-6661, 03-7796-1 |
| Parts catalog | 16 | A-10734 | Comet Entrance Gate (Lower) | 01-8112 bracket, 12-6658 Switch Wire Lower, 12-6659 Actuator Lower, 03-7796-1 |
| Parts catalog | 17 | A-10735 | Comet Exit Gate (Upper) | 01-8114 bracket, 12-6650, 12-6661, 03-7796-1 |

Both gates carry a switch wire and an actuator, so both ramp switches are wire gates. `Lower` is the entrance and
`Upper` the exit.

## What names the switches

| Source | 28 | 50 |
| --- | --- | --- |
| Switch matrix, PDF page 20 | COMET Ramp/Upr Sw | COMET Ramp/Lwr Sw |
| Switch list, PDF page 25 | COMET Ramp Entry Switch | COMET Ramp Exit Switch |
| Switch location drawing, PDF page 25 | leader ends at the ramp mouth | leader ends at the ramp exit |

By the parts catalog the matrix makes 28 the exit gate and 50 the entrance gate; the switch list and its drawing have
the two exchanged. Two independent observations of real machines agree with the matrix:

- An owner chasing a wiring fault (2019-11-27) places "the comet ramp upper switch (at the end of the ramp)" and tests it
  by connecting `J8-4 and J10-6 (the comet ramp upper) pins`: column 4, row 4 is matrix position 28.
- Owners of a machine whose ramp shot scored only 10 points traced it to the gates, "The exit switch especially". The
  ROM awards the ride on 28 and only 10 points on 50 (ramp-order run), so the switch that fails to award the ride, 28,
  is the exit.
