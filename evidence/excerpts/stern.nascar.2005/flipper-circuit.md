# NASCAR — 2-Flipper Circuit Wiring Diagram

Accompanying crop: `flipper-circuit.webp`, rendered from `Nascar_Manual.pdf`, PDF page 139 (Section 5, Chapter 2,
printed page 112), "2-Flipper Circuit Wiring Diagram".

## Dedicated switch wiring (CPU-Sound Board CN6)

- `DS-1` (`LEFT FLIPPER IN CABINET DEDICATED SWITCH`): `N.O.`, wired `GRY-BRN` to `CN6` pin 2, returned via `BLK (GROUND)` to `I/O Power Driver Board J16` pin 11.
- `DS-2` (`LEFT E.O.S. ON ASSY. DEDICATED SWITCH`): `N.C.`, wired `GRY-RED` to `CN6` pin 3, returned via `BLK (GROUND)`.
- `DS-3` (`RIGHT FLIPPER IN CABINET DEDICATED SWITCH`): `N.O.`, wired `GRY-ORG` to `CN6` pin 4, returned via `BLK (GROUND)`.
- `DS-4` (`RIGHT E.O.S. ON ASSY. DEDICATED SWITCH`): `N.C.`, wired `GRY-YEL` to `CN6` pin 6, returned via `BLK (GROUND)`.
- `NOTE: N.C. = Normally Closed, N.O. = Normally Open`
- `The Outside LEFT FLIPPER BUTTON located on the Cabinet operates the Left Flipper. The Outside RIGHT FLIPPER BUTTON located on the Cabinet operates the Right Flipper.`

## Flipper coil wiring (I/O Power Driver Board J9 & J10)

- Supply: `J10` pins 1-2 (`RED-YEL 50V DC`) splits through two `3A SLO-BLO (Located under Playfield)` fuses:
  - `RED-YEL 50V DC` -> 3A fuse -> `GRY-YEL` -> `LOWER LEFT FLIPPER COIL` (`23-1100`, `Coil Wrap: ORANGE`, with 1N4004 diode) -> `ORG-GRY` -> `J9` pin 8 -> `Q15` (`STP20N10L`).
  - `RED-YEL 50V DC` -> 3A fuse -> `BLU-YEL` -> `LOWER RIGHT FLIPPER COIL` (`23-1100`, `Coil Wrap: ORANGE`, with 1N4004 diode) -> `ORG-VIO` -> `J9` pin 9 -> `Q16` (`STP20N10L`).

## Technical Overview (verbatim)

> Our Flipper System uses one supply voltage (50v DC) for both kick & hold. Once the Game CPU detects a Flipper
> Cabinet Switch closure (during game play) it applies a 40msec pulse to the gate of the Flipper Drive Transistor
> (STP20N10L). If it continues to detect a Flipper Cabinet Switch closure (the player holding the button in) it will
> continue to pulse the flipper drive transistor 1msec every 12msecs for the duration of the hold cycle.
>
> The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player has
> the flipper energized to capture balls. The E.O.S. Switch is a normally closed switch which opens approximately
> 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back
> by a high velocity shot or rebound on the playfield and will apply another 40msec pulse of 50v DC to the coil.
