# NASCAR — Stern Service Bulletins #158-#161

Summarized and quoted from the four official Stern Pinball Service Bulletins retained beside `Nascar_Manual.pdf`
(downloaded from `https://www.sternpinball.com/wp-content/uploads/2018/10/sb158.pdf` through `sb161.pdf`).

## Service Bulletin #158 (August 26, 2005) — 2-Pin OPTO Ground Connector in Backbox

- Applies to: Early production NASCAR games (prior to Mfg. Date 08-22-05).
- Symptom: Ball launches into the Race Track and drains back into the trough instead of being accelerated around the track.
- Cause: The 2-pin OPTO Ground Connector in the backbox supplies ground to the Pit Stop and Accelerator Magnet OPTO boards; if disconnected while lowering the backbox it disables those opto boards and magnets, and must never be plugged into the unused 2-pin 48VAC motor connector (`BLK-YEL` / `BLK-ORG`).
- Hardware note: Confirms the 48VAC motor connector is unused on NASCAR and that all Pit Stop and Accelerator Magnet opto boards share the dedicated OPTO ground cable (`036-5505-03-86`).

## Service Bulletin #159 (August 31, 2005) — T-Nut Cover & Target Foam Kit (502-5042-00)

- Applies to: Early production NASCAR games (prior to Mfg. Date 08-22-05).
- Adds clear mylar over exposed T-nuts in the outer race track and updates standup-target foam pads.

## Service Bulletin #160 (November 8, 2005) — Software Update (CPU/Game ROM U210)

- Applies to: `ONLY FOR NASCAR GAMES with CPU Version 3.30 or LOWER` (covers the PinMAME `nas301` / `nas301l` 3.01 ROM sets).
- Symptom: `The Car Target Up-Down Assembly will not latch in the up position or may get stuck in the up position.`
- Explanation: `The Coil #5 (Garage Release) coil strength was set too high which can cause the Coil Stop to bend.`
- Solution: `Replace CPU/Sound EPROM (U210) to V3.40+ and Display EPROM (U5) with V3.00+, if necessary. This will reduce the coil strength of Coil #5 (Garage Release).`
- Explains the firmware progression between PinMAME drivers `nas301`/`nas301l` (3.01) and `nas340`/`nas340l` (3.40) and later (`3.50`, `3.52`, `4.00`, `4.50`) on unchanged physical hardware.

## Service Bulletin #161 (March 21, 2006) — NASCAR / Grand Prix Enter/Exit Scoop & 1-Way Gate Update Kit (502-5048-86)

- Applies to: NASCAR games with serial numbers `< 195160` and Grand Prix games `< 19620`.
- Procedure 1: Replaces the four `#8 x 5/8"` green wood screws on the raised 4-Ball Trough Enter/Exit Scoop (mounted on four 1/4" gray spacers) with `#8 x 3/4"` screws.
- Procedure 2: Replaces the Shooter Lane Exit 1-Way Gate Bracket where oversized holes allowed the wire form to drop out near the Right Return Lane.
- Procedure 3 (Preventative Maintenance): Recommends applying Magnalube to the flat top-side of the Garage Up/Down Mechanism Latch Plunger and adjacent bracket wall.
