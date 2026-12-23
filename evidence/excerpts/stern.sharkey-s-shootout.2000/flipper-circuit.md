# Sharkey's Shootout — 3-Flipper Circuit Wiring Diagram

Transcribed from `manual.pdf` (Stern *Sharkey's Shootout* game manual, 156-page scan), PDF page 102, printed page 88.
The crop `flipper-circuit.webp` shows the page.

- 50v DC serves both kick and hold. On button closure the CPU applies power for 40 ms, then 1 ms pulses every 12 ms for as
  long as the button is held.
- Each lower flipper's E.O.S. switch is drawn N.C. on the assembly and opens about 1/16" when the flipper is energized. If
  a ball forces the bat back and the switch closes again, the CPU repeats the 40 ms pulse.
- Upper, right and left cabinet switches are drawn N.O.
- The black common of both E.O.S. switches and of the three cabinet switches ends at pin 10 of J16, POWER OUT, on the I/O
  power driver board, `BLK (GROUND)`.
- Drivers: Q14 upper (J9-P7), Q15 left (J9-P8), Q16 right (J9-P9), STP20N10L.
- The left cabinet button is double-stacked: pressed half-way it operates only the lower flipper, pressed all the way it
  operates the lower and the upper flipper.
- The upper left flipper has no E.O.S. switch. Its assembly page (PDF 82) reads: "The Upper Left Flipper does not require
  the Power (End of Stroke) Switch; The Switch is replaced with two (2) Spacers".
