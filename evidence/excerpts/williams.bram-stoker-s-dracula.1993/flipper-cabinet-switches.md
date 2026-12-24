# Bram Stoker's Dracula — Fliptronic II Flipper Cabinet Switches

Transcribed from `Dracula_Bram_Stoker_OPS.pdf`, PDF page 132, printed page 3-20, "Fliptronic II
Flipper Cabinet Switches", read from the committed crop `flipper-cabinet-switches.webp` (the page's
native scan is 150 dpi). Like the other Fliptronic II pages it is a generic drawing: it includes the
upper-flipper positions this machine does not fit.

## Connections drawn

Four optos on two dashed "Flipper Opto Switch Boards", the first with F2 and F6, the second with F4
and F8. Each opto's transistor side goes to `J905` on the Fliptronic II board and to the common
`Orange` wire; each light source is fed from `+12V` through a resistor.

| Printed | Key on the page | J905 pin | IC pin | Wire |
| --- | --- | --- | --- | --- |
| F2 | Lower Right Flipper | 1 | U4B-7 | Blue-Violet |
| F6 | Upper Right Flipper | 3 | U6B-7 | Black-Yellow |
| F4 | Lower Left Flipper | 2 | U4D-11 | Blue-Gray |
| F8 | Upper Left Flipper | 5 | U6D-11 | Black-Blue |
| (ground) | | 6 | | Orange |

## Input circuit

"Flipper Opto Switch Board", "Cabinet Switch": opto between `J1-X` (`Blue-xxx`, `Black-xxx`, to
`J905-X`) and `J1-3` (`Orange`, to `J905-6`, ground); light source from `J1-6` (`Gray-Yellow`, from
Power Driver Board `J116-2`, `+12V`) through `470Ω`. On the Fliptronic II board the input passes a
`1N4004`, with `1K` to `+12V`, to point A, the `+` input of an `LM339`; its output, point B, with
`10K` to `+5V`, goes to a `74HCT244`. The block is labelled "Dedicated Input".

| Switch | A | B | |
| --- | --- | --- | --- |
| Open | H | H | Off |
| Closed | L | L | On |

## Text printed below the drawing

> The flipper switch circuits operate similar to the dedicated switch circuit. The circuits are
> active low and tied to ground through the switch.
>
> When a switch closes the row side (dedicated input) of the circuit activates. The "+" input to the
> LM339 drops below +5V therefore its output is low. Since the row (dedicated input) circuit is tied
> directly to ground through the switch, the switch is considered closed by the microprocessor. When
> the switch opens, the "+" input to the LM339 is above +5V, its output is high and the row
> (dedicated input) is inactive.
