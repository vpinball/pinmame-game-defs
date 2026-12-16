# NASCAR — Cabinet / Coin Door Wiring Diagram

Transcribed from `Nascar_Manual.pdf`, PDF page 141 (Section 5, Chapter 3, printed page 114), "Cabinet / Coin Door
Wiring Diagram", read directly from a 150 dpi render.

## Cabinet & coin door matrix switches (`All Above Switches Normally Open (N.O.)`)

- Drive Column 7 (`CN5-P8`, `GRN-VIO`):
  - `SW. 56 PLUMB BOB TILT` (`N.O.`) -> `WHT-GRY` (`CN7-P1`, Return 8).
  - `SW. 55 TOURNIE BUTTON` (`N.O.`) -> `WHT-VIO` (`CN7-P2`, Return 7).
  - `SW. 54 START BUTTON` (`N.O.`) -> `WHT-BLU` (`CN7-P3`, Return 6).
- Drive Column 1 (`CN5-P1`, `GRN-BRN`):
  - `5th Coin Slot Future Use` (Sw. 7) -> `WHT-VIO` (`CN7-P2`, Return 7).
  - `Left Coin Slot` (Sw. 6) -> `WHT-BLU` (`CN7-P3`, Return 6).
  - `U.S. Bill Acceptor / Center Coin Slot` (Sw. 5) -> `WHT-GRN` (`CN7-P5`, Return 5).
  - `Right Coin Slot` (Sw. 4) -> `WHT-YEL` (`CN7-P6`, Return 4).
  - `6th Coin Slot Future Use` (Sw. 3) -> `WHT-ORG` (`CN7-P7`, Return 3).
  - `4th Coin Slot European Use` (Sw. 2) -> `WHT-RED` (`CN7-P8`, Return 2).
  - `UK ONLY` box at lower right: `LEFT BUTTON` (`N.O.`, `WHT-BRN` `CN7-P9`, Sw. 1) and `RIGHT BUTTON` (`N.O.`, `WHT-GRY` `CN7-P1`, Sw. 8), both driven by `GRN-BRN` `CN5-P1`. Note: `UK ONLY: 2 Extra Cabinet Buttons for the Post Save™ Feature are used. The Left Button operates the Left Outlane Ball Deflector. The Right Button operates the Right Outlane Ball Deflector. Both buttons pushed together operate the Center Up/Down Post. Both buttons are located under the Flipper Buttons.`

## Dedicated switches (`CPU/SND BD. CN6`, ground via `BLK`)

- `CN6-P12` (`BLK-RED`): `Memory Protect Switch` (`N.O.`, on coin door).
- `CN6-P10` (`GRY-BLK`): `D.S. 8` `BEGIN TEST / ENTER: BLACK BUTTON` (`N.O.`).
- `CN6-P9` (`GRY-VIO`): `D.S. 7` `SERVICE CREDITS / RT.: GREEN BUTTON` (`N.O.`).
- `CN6-P8` (`GRY-BLU`): `D.S. 6` `VOLUME / LEFT: RED BUTTON` (`N.O.`).
- `CN6-P7` (`GRY-GRN`): `D.S. 5` `NOT USED`.
- `CN6-P6` (`GRY-YEL`): `D.S. 4` (Right Flipper EOS, on playfield).
- `CN6-P4` (`GRY-ORG`): `D.S. 3` `RIGHT FLIPPER BUTTON` (`N.O.`).
- `CN6-P3` (`GRY-RED`): `D.S. 2` (Left Flipper EOS, on playfield).
- `CN6-P2` (`GRY-BRN`): `D.S. 1` `LEFT FLIPPER BUTTON` (`N.O.`).

## Coin door G.I., Start/Tournie lamps, coin meter, speakers & interlock

- `G.I. LAMPS on COIN DOOR`: 2 bulbs wired to `I/O PWR DRVR BD. J15` pins 3 (`WHT-GRN`) and 8 (`GRN`), transitioning to `YEL-WHT` and `YEL` on the coin door.
- `START / TOURNIE BUTTON LAMPS`: `Lamp 80 Start` (`RED` `J12-P11` / `YEL-GRY` `J13-P1`) and `Lamp 79 Tournie` (`RED` `J12-P11` / `YEL-VIO` `J13-P3`).
- `TO COIN METER`: 3-pin connector carrying `J16-7 +5V DC` (`22 RED`) on pin 1 and `J7-10 Q24` (`78 VIO-GRY`) on pin 2 (pin 3 `N/C`).
- `COIL POWER INTERLOCK SWITCH`: dual-pole switch cutting `20v DC COILS` (`RED-WHT`/`WHT-RED` 16V AC to `J17-P7`) and `50v DC COILS` (`BLK-YEL` 48V AC to `J11-P3`) when the coin door is open unless pulled out.
- `MONO SPEAKERS X3` (`CPU/SND BD. CN4`): two `4" 8-ohm` backbox speakers in series on `CN4-P3/P4` (`RED-BLK`/`RED-WHT`) and one `8" 4-ohm` cabinet bottom speaker on `CN4-P6/P7` (`YEL-BLK`/`YEL-WHT`).
