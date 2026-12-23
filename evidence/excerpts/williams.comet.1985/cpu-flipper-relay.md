# Drawing excerpt — CPU board flipper relay K1

`reviewed: true`; read by the curator from the rendered crop and the whole sheet on 2026-12-23
`source: Instruction Manual PDF page 34, printed folio 28, "SCHEMATIC, CPU SYS 9", sheet 1 of 3, part no. 16-8923`

Image: `cpu-flipper-relay.webp` beside this file (crop box and resolution in the source record's `image_derivation`).

What the crop shows, as drawn:

- A dashed box labelled `K1` with a relay coil and four contact pairs, annotated `RELAY SA-8994`.
- The coil runs from the supply rail to the collector of transistor `Q86 2N4401`, whose emitter is grounded. Diode
  `D1 1N4001` and resistor `SR11-2 4.7K` run from the supply rail to that node, `R34 10K` from the node to ground.
- Q86's base is driven from pin 10 of a `7402` gate `U7`, with `R35 2.7K` pulling it up.
- The contacts carry `SOLENOID GND` (to `2A1`) onto `1J19-1` (`FGR1`) and `1J19-2` (`FGR2`), the flipper-button grounds.

Context outside the crop, from the same sheet: the six special-solenoid stages `Q75`/`Q77`/`Q79`/`Q81`/`Q83`/`Q85`
(outputs `1J19-7`, `-4`, `-3`, `-6`, `-8`, `-9`) are gated by `7402` gates `U6`/`U7` from the same enable line as
`U7`/`Q86`, with trigger inputs `1J18-5`/`-3`/`-2`/`-4`/`-8`/`-9` labelled `SS1T`-`SS6T`. PIA `U5 6821` at `2800` has
`PA7` pulled up through `SR14-10 4.7K` and tied to ground through jumper `W5`. `SW1 DIAGNOSTIC SWITCH` is on the
processor's `NMI`. `1J14-4` is `MANUAL UP/DWN`, `1J14-3` `ADVANCE`, `1J14-1` `MEM PROTECT`.

The sheet does not name the PinMAME address of the K1 drive; the gameplay run shows public 23 asserting at game start
and dropping on tilt, which is how `s11.c` publishes the special-solenoid and flipper enable (`S11_GAMEONSOL`).
