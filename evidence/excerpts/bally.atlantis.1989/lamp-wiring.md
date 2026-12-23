# Atlantis lamp wiring

- Source: `Bally_1989_Atlantis_Manual.pdf` (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`), PDF page 124 (printed 6-28), "ATLANTIS PLAYFIELD DIAGRAM", W. Stone, 3/23/88, REV D: FEATURE LIGHTS and BRIGHT LIGHTS.
- Region: every connector pin with its wire code, the branches marked N/U, and the bright light fuse board. Wire codes as in the coil wiring sheet.

## Feature lights: connector pin and wire

| Pin | Wire | Pin | Wire | Pin | Wire |
|---|---|---|---|---|---|
| CJ10-1 | 12 | CJ10-13 | 36 | CJ11-9 | 67 |
| CJ10-2 | 13 | CJ10-14 | 37 | CJ11-10 | 68 |
| CJ10-3 | 14 | CJ10-16 | 38 | CJ11-11 | 71 |
| CJ10-4 | 15 | CJ10-17 | 41 | CJ11-12 | 72 |
| CJ10-5 | 18 | CJ10-18 | 43 | CJ11-13 | 73 |
| CJ10-6 | 21 | CJ10-19 | 45 | CJ11-14 | 74 |
| CJ10-7 | 24 | CJ11-2 | 58 | CJ11-15 | 75 |
| CJ10-8 | 25 | CJ11-3 | 59 | CJ11-16 | 78 |
| CJ10-9 | 26 | CJ11-4 | 61 | CJ13-4 | 85 |
| CJ10-10 | 28 | CJ11-6 | 62 | CJ13-7 | 91 |
| CJ10-11 | 31 | CJ11-7 | 63 | CJ13-10 | 94 |
| CJ10-12 | 32 | CJ11-8 | 64 | CJ13-11 | 95 |
|  |  |  |  | CJ13-12 | 96 |

Branches marked N/U: the B half of CJ10-2, CJ10-6, CJ13-4, CJ13-7, CJ13-10 and CJ13-11, and both halves of CJ11-7. The CJ11-7 marking contradicts the lamp table's lamps 32 and 77 and the ROM, which lights both there. The feature lights use 1N4004 diodes.

## Bright lights: through the bright light fuse board in the backbox

Every fuse is printed 3/4A MDQ 250V.

| Control pin | Wire | Fuse board J1 | Fuse | J2 pin | Load |
|---|---|---|---|---|---|
| CJ11-1 | 48 | J1-1 | F1 | J2-1 | L TGTS |
| CJ11-1 | 48 | J1-1 | F2 | J2-2 | R HOLD BONUS |
| CJ13-1 | 81 | J1-2 | F3 | J2-3 | DT TIMER |
| CJ13-1 | 81 | J1-2 | F4 | J2-4 | JACKPOT |
| CJ13-8 | 93 | J1-4 | F5 | J2-6 | BBOX #6 |
| CJ13-8 | 93 | J1-4 | F6 | J2-17 | R TGTS |
| CJ13-6 | 87 | J1-5 | F7 | J2-16 | BBOX #1 |
| CJ13-6 | 87 | J1-5 | F8 | J2-15 | SAUCER |
| CJ13-2 | 83 | J1-6 | F9 | J2-14 | L HOLD BONUS |
| CJ13-2 | 83 | J1-6 | F10 | J2-13 | BBOX #2 |
| CJ13-13 | 97 | J1-7 | F11 | J2-12 | BBOX #3 |
| CJ13-13 | 97 | J1-7 | F12 | J2-11 | LANE A |
| CJ13-5 | 86 | J1-8 | F13 | J2-7 | POPPER |
| CJ13-5 | 86 | J1-8 | F14 | J2-8 | BBOX #4 |
| CJ13-3 | 84 | J1-9 | F15 | J2-9 | BBOX #5 |
| CJ13-3 | 84 | J1-9 | F16 | J2-10 | LANE B |

The sheet draws the three relays only as loads; it shows no relay contacts and no general illumination bulbs.
