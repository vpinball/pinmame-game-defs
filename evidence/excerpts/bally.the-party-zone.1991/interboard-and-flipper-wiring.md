# The Party Zone (Bally 1991) — Interboard, Solenoid, G.I. & Flipper Wiring (Manual pp. 3-2, 3-6 to 3-10 / PDF pp. 110, 114-118)

Source: `Bally_1991_Party_Zone_Manual.pdf`, PDF pages 110 (`3-2`), 114 (`3-6`), 115 (`3-7`), 116 (`3-8`), 117 (`3-9`), and 118 (`3-10`).
Transcribed visually from the rendered scans.

## Flipper and Lane Change Circuit (p. 3-2 / PDF p. 110)

Conventional WPC-DMD relay-switched flipper circuit (pre-Fliptronic): 50VDC from `J102` (pins 5, 6, 8, 9) through `F112` and `BR3` supplies the playfield flipper coils through `J109` (`J109-5` Gray/Yellow Left Flipper Power, `J109-7` Blue/Yellow Right Flipper Power), routed to cabinet flipper switches via `J110` (`J110-7` Blue/Gray Lower Left, `J110-6` Blue/Violet Lower Right, `J110-2,1` Orange/Gray Left Ground, `J110-4,3` Orange/Violet Right Ground) and gated by the Power Driver Board flipper-enable relay (controlled by CPU `U4` via `J211`/`J113`). Opto lane-change switches on the Power Driver Board feed CPU switch matrix positions 11 (Right Flipper) and 12 (Left Flipper).

## Solenoid Wiring (p. 3-6 / PDF p. 114) & Interboard Solenoid Circuits (p. 3-8 / PDF p. 116)

- High Power 50V (`J107-3`, Violet/Yellow) feeds Solenoids 1-7 (`J130-1,2,4,5,6,7,8`; note p. 3-6 diagram prints `J130` pins `1,2,4,5,6,8,9` while p. 2.42 and p. 3-8 print `J130-1,2,4,5,6,7,8`).
- Low Power 50V (`J107-2`, Violet/Orange) feeds Solenoids 9-13, 15-16 (`J127-1,3,4,5,6,8,9`).
- Flasher 20V (`J107-6`, Red/White) feeds Flashers 17-22 (`J125`/`J126`) and 25-28 (`J122`/`J123`).
- Analog +12VDC (`J118-2`, Gray/Yellow) and Ground (`J118-3`, Black) feed the High Current Driver Board (`A-14768`, pins 5 and 4), controlled by Sol 23 (`J126-7`, Blue/Violet -> J1-1) and Sol 24 (`J126-8`, Blue/Gray -> J1-2).
- Note on p. 3-8 `To Backbox` vs `To Playfield` columns: `J126-1..8` and `J123-3..5` are listed under `To Backbox` and `J125-1,2,5,6,7` and `J122-1..4` under `To Playfield`.

## General Illumination Circuits (p. 3-9 / PDF p. 117)

| Wire Color | Function | To Playfield | To Cabinet | To Insert | Triac | Return Wire | Return Pin | Fuse |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Brown | Illum. String 1 | J120-1 | (blank) | (blank) | Q18 | White/Brown | J120-7 (Playfield) | F110 |
| Orange | Illum. String 2 | J120-2 | (blank) | (blank) | Q10 | White/Orange | J120-8 (Playfield) | F109 |
| Yellow | Illum. String 3 | J120-3 | (blank) | (blank) | Q14 | White/Yellow | J120-9 (Playfield) | F108 |
| Green | Illum. String 4 | (blank) | (blank) | J121-5 | Q16 | White/Green | J121-10 (Insert) | F107 |
| Violet | Illum. String 5 | (blank) | J-119-3 | J121-6 | Q12 | White/Violet | J-119-1 (Cabinet), J120-11 (Insert) | F106 |

(Note: Return 5 `To Insert` prints `J120-11`, a typographic misprint for `J121-11`.)

## Lamp Circuits Cabinet Branch (p. 3-7 / PDF p. 115)

Lamp Column 7 (`Yellow/Violet`, Q92) branches to Cabinet on `J136-2`, and Lamp Row 8 (`Red/Gray`, Q83) branches to Cabinet on `J134-9`, powering Lamp 78 (`Credit Button`, `20-9663-1`) on the front cabinet.

## Display & Sound Circuits (p. 3-10 / PDF p. 118)

- Dot Matrix Controller Board `A-14039` (`J601` ribbon from CPU `J202` and Sound `J506`; `J602` ribbon from CPU `J201`; `J603` ribbon to/from Dot Matrix Display/Driver Board `5901-12784-00`; `J604` high-voltage/logic power `-125V, -113V, GND, +5V, +12V, +62V`).
- WPC Sound Board `A-12738-20004` (`J506` ribbon, `J504-2` cabinet speaker, `J505-3` backbox speaker).
