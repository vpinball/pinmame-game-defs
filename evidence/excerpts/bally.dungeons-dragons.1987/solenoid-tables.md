# Dungeons & Dragons - solenoid tables

## Solenoid identification table

Operating manual PDF page 16 (printed 1-10).

| Self test # | Sequence |
|---|---|
| 1 | TOP THUMPER BUMPER |
| 2 | LEFT THUMPER BUMPER |
| 3 | RIGHT THUMPER BUMPER |
| 4 | BOTTOM THUMPER BUMPER |
| 5 | LEFT SLINGSHOT |
| 6 | RIGHT SLINGSHOT |
| 7 | RESET DROP TARGET |
| 8 | KICKER LEFT |
| 9 | KICKER RIGHT |
| 10 | TELEPORT LEFT |
| 11 | TELEPORT RIGHT |
| 12 | KICK TO PLAYFIELD |
| 13 | RESERVED FOR GERMAN USE |
| 14 | OUTHOLE |
| 15 | KNOCKER |
| 16 | FLEXSAVE RIGHT (RIGHT GATE) |
| 17 | FLEXSAVE LEFT (LEFT GATE) |
| 18 | FLIPPER |

The manual prints one FLIPPER position for the enable output that serves all three flippers.

## Solenoid driver locations

Operating manual PDF pages 87-88, DUNGEONS & DRAGONS LAMP & SOLENOID DRIVER LOCATIONS LISTING M051-00H06-A012.

| Transistor | Connector | Pin | Wire | Description |
|---|---|---|---|---|
| Q11 | J6 | 1 | 31 | BUMPER TOP |
| Q12 | J6 | 2 | 32 | BUMPER LEFT |
| Q13 | J6 | 3 | 34 | BUMPER RIGHT |
| Q14 | J6 | 4 | 35 | BUMPER BOTTOM |
| Q16 | J8 | 7 | 27 | SLING LEFT |
| Q15 | J8 | 6 | 25 | SLING RIGHT |
| Q17 | J6 | 5 | 36 | RESET DTS |
| Q18 | J9 | 1 | 51 | KICKER LEFT |
| Q19 | J9 | 2 | 52 | KICKER RIGHT |
| Q20 | J9 | 3 | 53 | TELEPORT LEFT |
| Q21 | J9 | 4 | 54 | TELEPORT RIGHT |
| Q22 | J9 | 6 | 56 | OUTHOLE CONTROLLER |
| Q38 | J9 | 7 | 57 | RESERVED FOR GERMAN USE |
| Q39 | J9 | 8 | 58 | OUTHOLE |
| Q40 | J9 | 11 | 59 | KNOCKER |
| Q10 | J6 | 7 | 311 | RETURN RIGHT |
| Q7 | J6 | 8 | 90 | LEFT FLIPPER |
| Q7 | J6 | 9 | 95 | RIGHT FLIPPER |
| Q8 | J9 | 10 | 24 | RETURN LEFT |

WIRE COLOR CODE on the same page: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 grey, 0 no trace, 11 violet, J jumper. The first number is the body colour, the second the tracer: "50-WHITE", "51-WHITE/RED".

## Solenoid wiring

Preliminary manual PDF page 43 (printed 2-2), PLAYFIELD DIAGRAM M051-00H06-A005 sheet 1 of 3.

| Coil | Wire | Connection |
|---|---|---|
| LEFT FLIPPER | 90 | CJ6-8 |
| RIGHT FLIPPER | 95 | CJ6-9 |
| RIGHT TOP FLIPPER | 98, from the second contact of the bottom right flipper | on CJ6-9 |
| LEFT FLEXSAVE | 24 | CJ9-10 |
| RIGHT FLEXSAVE | 311 | CJ6-7 |
| LEFT KICKBACK | 51 | CJ9-1 |
| RESERVED FOR GERMAN USE | 57 | CJ9-7 |
| KICK TO PLAYFIELD | 56 | CJ9-6 |
| LEFT HIDE A BALL | 53 | CJ6-9 (misprint; the driver listing prints J9 pin 3, the ROM J09-03) |
| BOTTOM BUMPER | 35 | CJ6-4 |
| OUTHOLE | 58 | CJ9-8 |
| LEFT SLINGSHOT | 27 | CJ8-7 |
| RIGHT BUMPER | 34 | CJ6-3 |
| LEFT BUMPER | 32 | CJ6-2 |
| TOP BUMPER | 31 | CJ6-1 |
| RIGHT KICKBACK | 52 | CJ9-2 |
| KNOCKER | 59 | CJ9-11 |
| DROP TARGET RESET | 36 | CJ6-5 |
| RIGHT HIDE A BALL | 54 | CJ9-4 |
| RIGHT SLINGSHOT | 25 | CJ8-6 |

All coils share the +43V supply, wire 60 on PJ1-7. A 1A/250V SLOW BLOW fuse feeds the two flexsave coils and a second one feeds the remaining coils other than the flippers. Each flipper coil has two windings with a normally closed contact and a .01UF/500V capacitor across one of them. The contact between CJ6-9 and wire 98 is marked "(PART OF BOTTOM RIGHT FLIPPER)", so the upper right flipper only gets its ground once the lower right one has moved.
