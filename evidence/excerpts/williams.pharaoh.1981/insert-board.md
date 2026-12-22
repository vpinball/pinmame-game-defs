# Pharaoh — Insert Board Wiring Diagram (`16P-504-101`, PDF pages 27-28 / printed 19)

## Backbox matrix lamps on `9P1` (page 28)
- Column 1 (`9P1-5`):
  - Row 1 (`9P1-8`, diode `9D1`): `9B1` `SHOOT AGAIN` — drawn as **two bulbs in parallel** (public lamp 1).
  - Row 2 (`9P1-9`, diode `9D2`): `9B2` `BALL "IN PLAY"` (public lamp 2).
  - Row 3 (`9P1-10`, diode `9D3`): `9B3` `TILT` (public lamp 3).
  - Row 4 (`9P1-11`, diode `9D4`): `9B4` `GAME OVER` (public lamp 4).
  - Row 5 (`9P1-12`, diode `9D5`): `9B5` `MATCH` (public lamp 5).
  - Row 6 (`9P1-13`, diode `9D6`): `9B6` `HIGH SCORE` (public lamp 6).
  - Row 7 (`9P1-14`, diode `9D7`): `9B7` `BONUS BALL TIMER` (public lamp 7).
- Column 5 (`9P1-6`):
  - Row 4 (`9P1-11`, diode `9D36`): `9B36` `"P"` (public lamp 36).
  - Row 5 (`9P1-12`, diode `9D37`): `9B37` `"H"` (public lamp 37).
  - Row 6 (`9P1-13`, diode `9D38`): `9B38` `"A"` (public lamp 38).
  - Row 7 (`9P1-14`, diode `9D39`): `9B39` `"R"` (public lamp 39).
  - Row 8 (`9P1-15`, diode `9D40`): `9B40` `"A"` (public lamp 40).
- Column 6 (`9P1-7`):
  - Row 1 (`9P1-8`, diode `9D41`): `9B41` `"O"` (public lamp 41).
  - Row 2 (`9P1-9`, diode `9D42`): `9B42` `"H"` (public lamp 42).

## Backbox General Illumination Relay (page 27)
- `9L3` (with diode `9D67`) on `9P2`: pin 1 `SOL. B+` (`RED`), pin 2 `SOL. 03` (printed `GRY-VIO` on this sheet; Table 4 and Playfield Solenoid Wiring print `GRY-ORN`).
- `9L3` opens a normally-closed contact in series with the 6.3 VAC backbox G.I. bus (`9P1-1,3` and `9P1-4,2`; drawn with solid and dashed bulbs, no total count printed). Energizing Solenoid 3 extinguishes backbox G.I.

## Displays (pages 27-28)
- C 8363 Master Display driving four 7-digit C 8364 Slave Displays (Players 1-4) and one C 8365 Credits / Ball in Play display (2+2 digits).
