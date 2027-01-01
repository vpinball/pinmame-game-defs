# What the retained Gilligan's Island table script binds

Source: `script.vbs` of `Gilligan's Island  (Bally 1991)_Modulated Flashers.vpx`, version 1.1, 1647 lines, SHA-256
9545ea02abb50f7cb0ba9ac908c57461ff6cffd6aa940595f95b3116e1bc5126. Read from the extraction; line numbers are the script's.

- ROM `gi_l9` (13), `LoadVPM "01560000", "WPC.VBS", 3.26` (51), `UseSolenoids = 1` (40), `.HandleMechanics = 0` (371). Switches 22 and 24 are set at the start.
- Trough: `InitSw` with 18, 17 and 16 and two balls (389 to 395). Top eject 67 (397). Ball popper 66 (403).
- Illumination: `UpdateGI` (87). String 0 left inserts, 1 playfield bottom, 2 playfield middle, 3 right inserts, 4 playfield top (122 to 231).

| Solenoid | Callback (54 to 85) |
| --- | --- |
| 1 | `SolLeftAutoPlunger` |
| 3 | `bsTrough.SolIn` |
| 4 | `SolVUKPopper` |
| 7 | knocker sound |
| 8 | `SolKickBack` |
| 9 | the island's `cvpmMech` object |
| 10 | `bsTrough.SolOut` |
| 11 | `SolHoldLock` |
| 12 | `Sol12`, the island light |
| 16 | `SolTopKicker` |
| 17, 22 | `Sol17`, `Head 1`; `Sol22`, `Head 2` |
| 18 to 21, 25 | `SetModLamp` 118 to 121 and 125 |
| 23, 24 | `SolRampUp`, `SolRampDown` |
| 26 to 28 | commented out |
| 31 | `SolGameOn` |

| Switch | Handler |
| --- | --- |
| 62 | 1 in `SolRampDown`, 0 in `SolRampUp` (305, 314) |
| 77 | the island's mechanism: 34 steps, 77 is 1 in the steps 1-6, 8-13, 15-20, 22-27 and 29-33 (410 to 430) |
| 76 | 0 while solenoid 11 holds the pin down, 1 afterwards, in `SolHoldLock` (715 to 721) |
| lanes, targets and exits | 519 to 612 |
| 41 to 43 | pulsed by the bumpers (909 to 919) |
| 44, 45 | pulsed by the slingshots (1012, 1031) |

The script's 76 agrees with the ROM's power-on search, in which the motor starts only after 76 went to 0.

**What the table does not show as the machine has it.** The flashers 26 to 28 are not bound. Its light for the island light 12 is a little off the hole. Its
illumination groups the six sockets at the flippers on string 1 and the eight at the rear with the jet bumpers on string 4, as the definition does. Of the 18 sockets in
the middle it puts six at the left edge on string 0 and five at the right edge on string 3. The wiring page sends those two strings to the backbox only.
