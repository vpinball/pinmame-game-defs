# Literal transcription - Popeye Saves the Earth switch circuits

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-02.
Source: `manual.bally.popeye-saves-the-earth.1994`, `Bally_1994_Popeye_Saves_the_Earth_Manual.pdf`, operations manual 16-50022-101, PDF 112 (printed 3-2), 122 (3-12), 128 to 132 (3-18 to 3-22), 136 (3-26) and 139 (3-29).

## SWITCH MATRIX (PDF 112, printed 3-2)

The sketch above the table reads `White -|-o/o- Green`. Cells marked * are shaded; the legend says `= Opto, Typically Closed`.

| Row | Column 1, Green-Brown, J207-1, U20-18 | Column 2, Green-Red, J207-2, U20-17 | Column 3, Green-Orange, J207-3, U20-16 | Column 4, Green-Yellow, J207-4, U20-15 | Column 5, Green-Black, J207-5, U20-14 | Column 6, Green-Blue, J207-6, U20-13 | Column 7, Green-Violet, J207-7, U20-12 | Column 8, Green-Gray, J207-9, U20-11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1, White-Brown, J209-1, U18-11 | Left Lane (11) | Slam Tilt (21) | Left Popper (31)* | Two Bank (41) | Right Trough (51)* | Left Cheek (61) | Popeye "P1" (71) | Upper Exit To Wheel (81)* |
| 2, White-Red, J209-2, U18-9 | Buy-In (12) | Coin Door Closed (22) | Right Popper (32)* | Center Lane (42) | Trough 2nd (52)* | Right Cheek (62) | Popeye "O" (72) | Upper Ramp Left (82)* |
| 3, White-Orange, J209-3, U18-5 | Start Button (13) | Ball Launch (23) | Right Loop Opto (33)* | Lockup Upper (43) | Trough 3rd (53)* | Escalator Exit (63) | Popeye "P2" (73) | Upper Ramp Right (83)* |
| 4, White-Yellow, J209-4, U18-7 | Plumb Bob Tilt (14) | Always Closed (24) | Ramp Entrance (34)* | Lockup Center (44) | Trough 4th (54)* | Animal Dolphin (64) | Left Outlane (74) | Animal Jackpot (84) |
| 5, White-Green, J209-5, U19-11 | Right Lane (15) | Left Loop (25) | Ramp Completion (35)* | Lockup Lower (45) | Trough 5th (55)* | Animal Eagle (65) | Left Flipper Lane (75) | Right Outlane (85) |
| 6, White-Blue, J209-7, U19-9 | Left Jet (16) | Popeye "E1" (26) | Escalator Popper (36)* | Wheel Opto 1 (46)* | Left Trough (56)* | Animal Tiger (66) | Left Slingshot (76) | Shooter Lane (86) |
| 7, White-Violet, J209-8, U19-5 | Right Jet (17) | Popeye "Y" (27) | Wheel Exit (37)* | Wheel Opto 2 (47)* | Trough Jam (57)* | Animal Panda (67) | Right Slingshot (77) | Lock-up Kicker (87) |
| 8, White-Gray, J209-9, U19-7 | Center Jet (18) | Popeye "E2" (28) | 'Hag' Standup (38) | Wheel Opto 3 (48)* | 'Sea' Standup (58) | Animal Rhino (68) | Right Flipper Lane (78) | Upper Shot Exit (88) |

`Dedicated Grounded Switches`:

| Cell | Wire | Connector | Function (normal / test) |
| --- | --- | --- | --- |
| D1 | Orange-Brown | J205-1 | Left Coin Chute |
| D2 | Orange-Red | J205-2 | Center Coin Chute |
| D3 | Orange-Black | J205-3 | Right Coin Chute |
| D4 | Orange-Yellow | J205-4 | 4th Coin Chute |
| D5 | Orange-Green | J205-6 | Service Credits / Escape |
| D6 | Orange-Blue | J205-7 | Volume Down / Down |
| D7 | Orange-Violet | J205-8 | Volume Up / Up |
| D8 | Orange-Gray | J205-9 | Begin Test / Enter |

`Flipper Grounded Switches`, Fliptronic II board:

| Cell | Wire | Connector | Name |
| --- | --- | --- | --- |
| F1 | Black-Green | J906-1 | Right Flipper End of Stroke |
| F2 | Blue-Violet | J905-1 | Right Flipper Opto |
| F3 | Black-Blue | J906-3 | Left Flipper End of Stroke |
| F4 | Blue-Gray | J905-2 | Left Flipper Opto |
| F5 | Black-Violet | J906-4 | Upper Right Flipper End of Stroke |
| F6 | Black-Yellow | J905-3 | Upper Right Flipper Opto |
| F7 | Black-Gray | J906-5 | Upper Left Flipper End of Stroke |
| F8 | Black-Blue | J905-5 | Upper Left Flipper Opto |

The matrix exchanges the wires of F2 and F6. PDF 128, 129, 131 and 132 all print F2 Black-Yellow at J905-1 and F6 Blue-Violet at J905-3, and the definition follows them.
## CPU Board A-12742-50022 (PDF 136, printed 3-26)

Playfield: columns 1 to 8 at J207-1 to -7 and -9, rows 1 to 8 at J209-1 to -5 and -7 to -9, with the wires above. J207-8 and J209-6 are keys. J206 and
J208 are `Not Used`. Coin door and cabinet:

| Pin | Wire | Use |
| --- | --- | --- |
| J212-1 | Green-Brown | Sw Col 1 to J1-1 |
| J212-2 | Green-Red | Sw Col 2 to J1-7 |
| J212-4 | White-Brown | Sw Row 1 to J1-6 |
| J212-6 | White-Red | Sw Row 2 to J1-5 |
| J212-7 | White-Orange | Sw Row 3 to J1-4 |
| J212-8 | White-Yellow | Sw Row 4 to J1-3 |
| J205-10 | Black | Ground to J1-15 |
| J205-12 | Orange-White | Enable to J1-18 |

The coin door page, PDF 139, names J207 and J209 as the origin of the same wires.

## Opto encoder of the wheel (PDF 122, printed 3-12)

J1-1 White-Blue, J209-7, OPTO1. J1-2 White-Violet, J209-8, OPTO2. J1-3 White-Gray, J209-9, OPTO3. J1-4 Green-Yellow, J207-4. +12 V from J118-2, ground from J118-3.
