# System 7 Power Supply and Sound Board Drawings

The Laser Cue manual contains no schematics. These two board sheets come from the Firepower II manual (`16-521-101`, July 1983), the Williams System 7 game before it. They support board-internal facts only; which wires Laser Cue plugs in comes from Laser Cue's own Solenoid Table.

## Power Wiring Diagram, PDF page 35 / printed 33

- `DRIVER BOARD SOL. 11 (Q35)`, `BRN-ORN`, enters the power supply board at `3P7`/`3J7` pin 1 and drives the coil of `K1 SPECIAL RELAY`. Pin 2 is `N.C.`; pin 3 returns to the `RED` +28 VDC line at `3P3`-8.
- The linked contact is drawn closed. It carries the `3P9`/`3J9`-1 AC leg to `3J8` pins 1, 2, 3 and 4, the common side of all four general-illumination branches on `3P8`.
- Energizing K1 therefore opens the contact and removes the general illumination; at rest the general illumination is on.

Laser Cue's Solenoid Table row 11 prints the same connector, wire, transistor and relay: `General Illumination`, `BRN-ORN`, `2P9-1, 3P7-1`, `Q35`, `5580-09555`. Its page 2 requires the power-supply board "equipped with relay".

## Sound Board assembly, PDF page 36 / printed 34

- `DS1`, a two-position DIP switch (`1`, `2`, `ON`/`OFF`), beside connector `10J3`.
- `SW1`, a pushbutton at the board edge.
- `SOUND BOARD JUMPERS`: `W1, W2, W5, W7, W9, W10, W15`, `2K x 8`, `Sound Only`. Laser Cue's page 2 requires exactly these seven jumpers.
