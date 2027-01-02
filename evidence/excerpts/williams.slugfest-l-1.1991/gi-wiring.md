# General illumination wiring printed by the ROM

`sf_l1`, test T.6 GEN'L. ILLUM., read from the frames that
`evidence/runtime/wpc-alpha/slugfest-mechanisms-and-service-tests.json` pins. Holding Start on a circuit steps through
its wires, connector pins, fuse and driver.

| Callback | Display | Wires | P.F. | B.B. | Fuse | Driver |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | G.I. Infield Top | WHT-BRN BRN | J120-7 120-1 | J121-7 121-1 | F110 5 AMP S.B. | Q18 |
| 1 | G.I. BackBox | WHT-ORN ORN | J120-8 120-2 | J121-8 121-2 | F109 5 AMP S.B. | Q10 |
| 2 | G.I. Pitch Lamps | WHT-YEL YEL | J120-9 120-3 | J121-9 121-3 | F108 5 AMP S.B. | Q14 |
| 3 | G.I. Outfield | WHT-GRN GRN | J120-10 120-5 | J121-10 121-5 | F107 5 AMP S.B. | Q16 |
| 4 | G.I. Infield Bot. | WHT-VIO VIO | J120-11 120-6 | J121-11 121-6 | F106 5 AMP S.B. | Q12 |

The ROM prints the pins of both headers for every string and does not say which one a harness uses. The manual's table
(`manual-io.md`) gives one header per string and puts the Outfield string on J121-11. That pin belongs to the Infield
Bottom string on both headers, and the Outfield string is on pin 10.
