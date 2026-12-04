# Apollo 13 — Trough Up-Kicker OPTO theory and single trough opto alignment

Read from `Apollo_13_Manual.pdf` (IPDB 3592): PDF page 104 (printed page 94, Section 5 Chapter 2 "Playfield Wiring",
"Trough Up-Kicker OPTO Theory of Operation & Schematic"), PDF page 105 (printed page 95, "Troubleshooting Continued")
and PDF page 106 (printed page 96, "Single Trough OPTO Alignment / Test"). Read from 200 dpi renders; the OCR text was used
only to find the pages. Quotations are as printed (including the `560W` in the bench test, which is the page's own
spelling of the 560 ohm resistor).

## Theory of Operation (PDF 104)

"As light from the Transmitter falls on the Receiver LED, it generates a Positive Bias Voltage (0.7v to 1.5v) which is
applied to the gate of Q1, turning Q1 off. When Q1 is held off, no current flows through Q2's Base, the transistor is off
acting as an OPEN SWITCH. When the light is interrupted (BLOCKED) R1 bleeds the gate voltage off of Q1 allowing it to
conduct, switching Q2 on, which acts as a CLOSED SWITCH."

## Schematic Fig. 1 (PDF 104)

- Transmitter board `520-5124-00`: `+5v` pin 2, LED `MT5000UR` "(See Note)", `R1 180`, `GND` pin 1.
- Receiver board `520-5125-00`: LED `MT5000UR`, `R1 1M`, `R2 5.6K`, `R3 10K`, `Q1 2N5460` (G, D, S), `Q2 2N3906`; test
  points `A` and `B`; pin 1 "SWITCH ROW / RETURN WHT/XXX WIRE", pin 2 "SWITCH COL / DRIVE GRN/XXX WIRE".
- Legend: an arrow symbol "= Light". Note: "The RADIO SHACK part number for the LED MT5000UR is 276-087."

## Troubleshooting (PDF 104)

"(The following tests indicate normal operating conditions)"

1. Volt Meter Test:
   - "A. OPEN OPTO (Light Falling on LED) = SWITCH OPEN. Place meter leads across points A and B (Refer to Schematic
     Drawing Fig. 1 above). It should read approximately 0.8 - 1.2v DC."
   - "B. CLOSED OPTO (Light Blocked) = SWITCH CLOSED. Place meter leads across points A and B (Refer to Schematic Drawing
     Fig. 1 above). It should read approximately 0.0 - 0.1v DC."

## Troubleshooting Continued (PDF 105)

2. Oscilloscope Test:
   - "A. OPEN OPTO (Light Falling on LED) = SWITCH OPEN. Place Scope lead at Pin-1 of OPTO Rec. Bd. with Scope Grounded.
     (See Fig. 1). The Scope should display a STEADY +5v as shown in Fig. 2A, Wave Form Diagram."
   - "B. CLOSED OPTO (Light Blocked) = SWITCH CLOSED. Place Scope lead at Pin-1 of OPTO Rec. Bd. with Scope Grounded.
     (See Fig. 1). The Scope should display a PULSE STREAM indicating Q2 has switched "On" as shown in Fig. 2B, Wave Form
     Diagram. This is your Switch Drive Pulse."
   - Fig. 2A and 2B waveforms: both start at 0, rise to +5v; the 2B trace has a narrow low pulse in the marked "T1 =
     Switch Read Period" window.
3. Bench Test (See Fig. 3 Below): "Disconnect the OPTO Transmitter / Receiver Board from the circuit. Connect one side of
   a 560W Pull-up Resistor to Pin-1 of the OPTO Receiver Bd. and the other side of the resistor to a 5v DC source. Connect
   Pin-2 to Ground. Connect a +5v DC source to Pin-1 of the Transmitter and GND to Pin-2. Align with the Receiver OPTO
   approximately 3" distance. Using your Volt-Meter or an Oscilloscope, monitor Pin-1 while BLOCKING and UN-BLOCKING the
   BEAM from the Transmitter. The output will be approximately +5v DC when the BEAM is not BLOCKED and approximately 0
   volts when the BEAM is BLOCKED."
   Fig. 3 prints `+5v`, `560Ω`, "OPEN +5v" and "BLOCKED 0v" with the pin-1 and pin-2 labels.

## Single Trough OPTO Alignment / Test (PDF 106)

"When a working OPTO is installed and connected in a game, the transmitter should light when the power is switched on.
With the playfield in Service Position #1 (playfield pulled forward resting on the playfield support brackets) and the
game on, the light should show up as a "RED RING" through the back of the Receiver Board around the Receiver LED. With
the game in Switch Test Mode, lifting the Trough Plunger with a fingertip should block the Beam and cause the Switch
Position to trigger."

Drawing labels: "VIEW FACING TROUGH (PLAYFIELD IN SERVICE POSITION #1)", "RECEIVER BOARD", "BRIGHT RING", "PLUNGER";
"LIFT PLUNGER TO CHECK SWITCH AS SHOWN", "PLUNGER BLOCKS BEAM"; "SECTIONAL VIEW FROM RIGHT", "LIGHT PATH (NOTE
ALIGNMENT)", "PINBALL", "TRANSMITTER", "RECEIVER". Note: "If replacement of L.E.D. is required, insure that it is
mounted correctly before and after soldering. See example below:" (two drawings, one with a check mark and one crossed
out).

## Notes

- The opto in this section is the single trough opto, switch 15 "5-BALL TROUGH VUK OPTO" (transmitter `520-5124-00`,
  receiver `520-5125-00`, the same part numbers as the Switch Matrix table on printed page 21).
- The page states that a received (unblocked) beam is an OPEN switch and a blocked beam is a CLOSED switch.
