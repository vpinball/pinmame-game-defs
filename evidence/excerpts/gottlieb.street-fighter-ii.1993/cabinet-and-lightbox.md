# Street Fighter II: lightbox and cabinet diagrams (printed pages 59-62 and 72)

Source: Street Fighter II (Game #735) instruction manual, scan published as Scribd document 413307342, 68 page images.

Lightbox/Playboard Schematic Diagram 29579, image 53: the auxiliary driver board 1A11 takes DRV.0 to DRV.7 from A1J6 and drives the lamps of the lightbox insert, fed from +20 VDC (588) through R1, .33 ohm 5 W, on wire 555:

| Driver | Pin | Wire | Lamps |
| --- | --- | --- | --- |
| DRV.0 | 1A11J2-8 | 600 | (2) 67, #1 |
| DRV.1 | 1A11J2-1 | 611 | (2) 67, #2 |
| DRV.2 | 1A11J2-2 | 622 | (2) 67, #3 |
| DRV.3 | 1A11J2-3 | 633 | (2) 67, #4 |
| DRV.4 | 1A11J2-4 | 644 | (2) 67, #5 |
| DRV.5 | 1A11J2-5 | 655 | (2) 67, #6 |
| DRV.6 | 1A11J2-10 | 666 | (2) 67, #7 |
| DRV.7 | 1A11J2-9 | 677 | (1) 67, #8 |

"LIGHTBOX INSERT ILLUMINATION (42)", 6 VAC on wire 488. The optos of boards 1A25 and 2A25 each have an emitter pair (TRANS) and a receiver pair (RECVR): L. TROUGH RAMP, R. TROUGH RAMP, TOP L. RAMP, TOP R. RAMP; CAR SMASHED, L. WIRE RAMP, C. WIRE
RAMP, R. WIRE RAMP.

"LIGHTBOX INSERT LAMP IDENTIFICATION", image 64, printed page 72, places the fifteen #67 lamps: DRV.0 twice at the upper left corner, DRV.1 on either side of the notch in the upper edge, DRV.2 twice at the upper right corner, DRV.3 twice on the left
below that row, DRV.4 twice below the middle, DRV.5 at the lower left and on the right, DRV.6 in the middle and right of it, DRV.7 below the notch.

Cabinet/Front Door Schematic Diagram 29578, image 54 (upside down in the scan):

- Mechanical front door: left, right and center coin chute switch and the slam switch, all normally open, and (3) coin chute lamps.
- Electronic Front Door - 4 Output, diagram 28541: a coin acceptor with four outputs on returns 0 to 3 in place of the chutes.
- FRONT DOOR, SW06, wire 577 and return 666, is drawn normally closed. CREDIT BUTTON, wire 555, is normally open; the credit lamp L1 is on strobe 400 and return 811.
- PENDULUM TILT and BALL ROLL TILT, both normally open, in parallel on wire 744.
- TEST SWITCH, wire 777, normally open. TOURNAMENT SWITCH, wires 533 and 655: a changeover switch, its NO contact used.
- Two LEFT FLIPPER SW (wires 022 and 044) and one RIGHT FLIPPER SW (033), each with a 0.1 uF capacitor.
- KNOCKER ASSEMBLY: coil A-5195, +48 VDC on 288 and SOL.29 on 555.
- SOL.26 on 522 goes to the coin meter or the ticket dispenser, with +12 VDC.
