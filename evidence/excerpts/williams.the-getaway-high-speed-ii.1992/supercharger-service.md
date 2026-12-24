# The Getaway: High Speed II — Supercharger tests, fault adjustments and error messages

Transcribed from `Getaway_HSII_OPS.pdf` (text layer, checked against the rendered pages). Only the passages on the
Supercharger, the diverter, the up/down ramp and the shifter are copied.

## PDF page 35, printed 1-16: T.12 Supercharger Test

> Once the test name is shown under the Test Menu, press the Enter button. This test allows the operator to check the
> magnets of the Supercharger individually. At the start all of the magnets are disabled. The Up and Down buttons allow
> the operator to cycle through the eight different combinations of magnets enabled or disabled. The magnets and
> corresponding optos are numbered across the device 1, 2, 3 from left to right.

Example of the screen:

| | Coils | Switches |
| --- | --- | --- |
| # 1) | Disabled | Closed |
| # 2) | Enabled | Closed |
| # 3) | Disabled | Closed |

## PDF page 36, printed 1-17: T.12 continued, T.13 Supercharger Time Test

> In this example, Coil # 2 (middle coil) is enabled and the remaining two coils are disabled. All of the switches
> (optos) are closed. If the ball was in the Supercharger one of the optos may be open and only Coil #2 would effect the
> ball.

> This test allows the operator to check the Supercharger Ramp as a whole. A ball inserted into the Supercharger should
> start to circle it. The "Last Time" is a measure of time that the ball spent in the last cycle. If this number is
> consistently higher than 145 there may be a problem with the Supercharger Ramp.

The causes printed below it: optos 1, 2 or 3 are bad; magnets 1, 2 or 3 are bad; the diverter is not operating
properly; a wire has come loose from a magnet or opto; the ramp is not mounted properly; the leg of the ramp below the
bottom Jet Bumper is not fastened properly.

## PDF page 49, printed 1-30: adjustments

- **A.2 15 Diverter Broken**: "When set to On, the operator is telling the game software that something is wrong with the
  Diverter or the Supercharger and he/she does not want the diverter to open. The game still works as best as possible."
  On: "Diverter or Supercharger is broken: Diverter do not open." Off: "Diverter and Supercharger are not broken:
  Diverter does open."
- **A.2 16 Up/Down Ramp Broken**: "When set to On, the operator is telling the game software that something is wrong with
  the Up/Down Ramp and he/she does not want the ramp to drop down. The game still works as best as possible." On:
  "Up/Down Ramp is broken: Ramp do not drop down." Off: "Up/Down Ramp is not broken: Ramp does drop down."

## PDF pages 56 and 57, printed 1-37 and 1-38: error messages

- **Opto #1 - #2 - #3 Is stuck open.** "The - First, Second, Third - opto on the Supercharger is stuck open. The game
  software disables the corresponding magnet until the opto is fixed."
- **Adjustment A.2 15 is set to On.** / **Adjustment A.2 16 is set to On.** Reminders that the adjustment is On; it "must
  be set to Off once the diverter is fixed" / "once the Up/Down Ramp is fixed".
- **Ramp Error -- Will Not Lower or Will Not Raise.** "The game software has detected that the ramp is not operating
  properly and needs attention. The ramp switch may be the problem."
- **Diverter Error -- Will Not Open or Will Not Close.** "The game software has detected that the diverter is not
  operating properly and needs attention. The Enter Ramp opto switch may be the problem."
- **Up/Down Shifter, (Gear Shifter), Error.** "The game software has detected that the Up/Down Shifter, (Gear Shifter),
  is not operating properly and needs attention. The Shift Up and/or Shift Down switches may be the problem."
