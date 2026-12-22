# The Party Zone (Bally 1991) — Switch Matrix (Manual p. 2.40 / PDF p. 102)

Source: `Bally_1991_Party_Zone_Manual.pdf`, PDF page 102 (printed page `2.40`, `SWITCH MATRIX`).
Transcribed visually from the rendered scan. Literal wording, capitalization, wire order, and blank/Not Used cells preserved.

## Dedicated Grounded Switches

| Direct | Wire Color | Connector | IC | Normal Function | Test Function | Label |
| --- | --- | --- | --- | --- | --- | --- |
| (1) D1 | Orange-Brown | J205-1 | U17-5 | Left Coin Chute | — | Left Coin Chute |
| (2) D2 | Orange-Red | J205-2 | U17-7 | Center Coin Chute | — | Center Coin Chute |
| (3) D3 | Orange-Black | J205-3 | U17-11 | Right Coin Chute | — | Right Coin Chute |
| (4) D4 | Orange-Yellow | J205-4 | U17-9 | 4th Coin Chute | — | 4th Coin Chute |
| (5) D5 | Orange-Green | J205-6 | U16-9 | Service Credits | Escape | Normal: Service Credits / Test: Escape |
| (6) D6 | Orange-Blue | J205-7 | U16-11 | Volume Down | Down | Normal: Volume Down / Test: Down |
| (7) D7 | Orange-Violet | J205-8 | U16-7 | Volume Up | Up | Normal: Volume Up / Test: Up |
| (8) D8 | Orange-Gray | J205-9 | U16-5 | Begin Test | Enter | Normal: Begin Test / Test: Enter |

## Switch Matrix (8x8)

Columns (J206, Green wire, cathode side of diode):
- Col 1: Green-Brown, J206-1, U20-18
- Col 2: Green-Red, J206-2, U20-17
- Col 3: Green-Orange, J206-3, U20-16
- Col 4: Green-Yellow, J206-4, U20-15
- Col 5: Green-Black, J206-5, U20-14
- Col 6: Green-Blue, J206-6, U20-13
- Col 7: Green-Violet, J206-7, U20-12
- Col 8: Green-Gray, J206-9, U20-11

Rows (J208, White wire, anode side of diode):
- Row 1: White-Brown, J208-1, U18-11
- Row 2: White-Red, J208-2, U18-9
- Row 3: White-Orange, J208-3, U18-5
- Row 4: White-Yellow, J208-4, U18-7
- Row 5: White-Green, J208-5, U19-11
- Row 6: White-Blue, J208-7, U19-9
- Row 7: White-Violet, J208-8, U19-5
- Row 8: White-Gray, J208-9, U19-7

| Row | Col 1 (1x) | Col 2 (2x) | Col 3 (3x) | Col 4 (4x) | Col 5 (5x) | Col 6 (6x) | Col 7 (7x) | Col 8 (8x) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 11 Right Flipper | 21 Slam Tilt | 31 Back Ramp Switch | 41 Back Ball Popper | 51 Head Opto 1 | 61 Shooter Lane | 71 Cottage Entrance | 81 Way |
| 2 | 12 Left Flipper | 22 Coin Door Closed | 32 Not Used | 42 Right Ball Popper | 52 Head Opto 2 | 62 Lane To Top | 72 Enter Left Ramp | 82 Out |
| 3 | 13 Start Button | 23 Ticket Opto | 33 Not Used | 43 Left Jet Bumper | 53 Head Opto 3 | 63 Out Of Control | 73 Left Ozone | 83 Of |
| 4 | 14 Plumb Bob Tilt | 24 Always Closed | 34 EDM Qual. 1 | 44 Right Jet Bumper | 54 Left Return Lane | 64 Top Rebound | 74 Right Ozone | 84 Control |
| 5 | 15 Not Used | 25 Not Used | 35 EDM Qual. 2 | 45 Bottom Jet Bumper | 55 Left Drain | 65 Skill Shot | 75 Outhole | 85 2nd Cottage Switch |
| 6 | 16 HA 1 | 26 Bop B | 36 EDM Qual. 3 | 46 Not Used | 56 End Zone Target | 66 Request | 76 Trough 1 | 86 Not Used |
| 7 | 17 HA 2 | 27 Bop O | 37 EDM Qual. 4 | 47 Not Used | 57 Right Return Lane | 67 D.J. Eject | 77 Trough 2 | 87 Not Used |
| 8 | 18 HA 3 | 28 Bop P | 38 EDM Qual. 5 | 48 Not Used | 58 Right Drain | 68 Time | 78 Trough 3 | 88 Not Used |

Note: Cells 73 and 74 print `Left Ozone` and `Right Ozone` in the matrix, whereas Switch Locations (p. 2.41) prints `Left Sling` and `Right Sling` (part `SW-1A-114`, assy `A-4834-H`). Cells 51-53 are unshaded in this print, though their labels (`Head Opto 1`..`3`), Switch Locations (`5490-12451-00`, `A-14766`), and Motor Opto Switch Assy. schematic (p. 3-4) prove opto construction.
