# Laser War coil chart, location drawing, wiring and the switched circuits

Sources: `A` is the English instruction manual (42 pages), `B` the second scan with complete wiring pages (51 pages). Read from renders; the text layer of `A` gave a second reading.

## Coil I.D. Chart (A, PDF page 23, printed page 21)

| Coil Number | Coil Description | Drive Wire | Power Wire | Drive Transistor | Device Type |
| --- | --- | --- | --- | --- | --- |
| 1L | EXPLOSION | VIO-BRN | BRN | Q46 | #89 BULBS |
| 2L | RAMP MULTIPLIER | BLK-BRN | ORN | Q46 | #89 BULBS |
| 2L | RED HOT DOG | VIO-RED | BRN | Q45 | #89 BULBS |
| 2R | GREEN SHIELD | BLK-RED | ORN | Q45 | #89 BULBS |
| 3L | YELLOW HOT DOG | VIO-ORN | BRN | Q44 | #89 BULBS |
| 3R | WARRIORS (Back Glass) | BLK-ORN | ORN | Q44 | #89 BULBS |
| 4L | BLUE HOT DOG | VIO-YEL | BRN | Q43 | #89 BULBS |
| 4R | LASER WIRE (Back Glass) | BLK-YEL | ORN | Q43 | #89 BULBS |
| 5L | ION CANNON | VIO-GRN | BRN | Q42 | #89 BULBS |
| 5R | KNOCKER | BLK-GRN | ORN | Q42 | COIL: 23-800 |
| 6L | MARS YELLOW | VIO-BLU | BRN | Q41 | COIL: 23-800 |
| 6R | NOT USED | BLK-BLU | ORN | Q41 | (blank) |
| 7L | MARS RED | VIO-BLK | BRN | Q40 | #89 BULBS |
| 7R | NOT USED | BLK-VIO | ORN | Q40 | (blank) |
| 8L | MARS BLUE | VIO-GRY | BRN | Q39 | #89 BULBS |
| 8R | NOT USED | BLK-GRY | ORN | Q39 | (blank) |
| 9 | BALL TROUGH EJECT | BLK-BRN | RED | Q30 | COIL: 23-840 |
| 10 | L/R POWER RELAY | BRN-RED | RED | Q29 | RELAY: 24 VDC |
| 11 | G.I. RELAY | BRN-ORN | RED | Q28 | RELAY: 24 VDC |
| 12 | RED EJECT | BRN-YEL | RED | Q27 | COIL: 27-1500 |
| 13 | YELLOW EJECT | BRN-GRN | RED | Q26 | COIL: 27-1500 |
| 14 | BLUE EJECT | BRN-BLU | RED | Q25 | COIL: 27-1500 |
| 15 | LASER KICK RELAY | BRN-VIO | RED | Q24 | RELAY: 24 VDC |
| 16 | OUTHOLE | BRN-GRY | RED | Q23 | COIL: 23-840 |

The second row is printed `2L`; it stands between `1L` and `2L` with the drive wire and the transistor of `1R`, and the list on the next page prints `1R RAMP MULTIPLIER`.

The page's words: `Data East Pinball uses 22 transistors that when energized will apply ground to an associated coil or flash lamp device. Circuits 1 through 8 are split through the left/right diode board allowing each circuit to control 2 devices which have isolated power sources that are switched by a relay.` And: `Pop bumpers and slingshots are controlled by switched coil circuits 1 through 6. These circuits may be tested by activating their associated switches.`

## Playfield Coil Location Illustration (A, PDF page 24, printed page 22)

Its list repeats the chart without `4R`. In the drawing a number with `A` is the L circuit and with `B` the R circuit:

| Callout | Points at |
| --- | --- |
| 1A | the large insert in the middle of the board |
| 2A, 3A, 4A | the red, the yellow and the blue hot dog insert |
| 5A | the cannon |
| 6A, twice | the yellow dome at the rear; the yellow dome in front of it |
| 7A, twice | the red dome in the left rear corner; the red dome at the left edge |
| 8A, twice | the right lens on the back panel; the blue dome at the right edge |
| 1B, twice | the middle lens on the back panel; the Ramp Multiplier insert |
| 2B, twice | the left lens on the back panel; the Green Shield insert |
| 9, 16 | the end of the trough at the shooter lane; the outhole |
| 12, 13, 14 | the red, the yellow and the blue eject |
| 15 | the foot of the left outlane |
| 20, 21 | the left and the right slingshot |

The back panel is drawn as a strip behind the board, with its three lenses spaced evenly.

## Playfield coil wiring diagram (B, PDF pages 28-29, printed page 26)

- Every flash circuit of the playfield is drawn with two bulbs in parallel behind one 5 ohm, 10 W resistor; Explosion has four, as two pairs. Behind the bulbs of Mars Yellow, Mars Red and Mars Blue a 660 ohm, 7 W resistor also leads to ground. **Mars Yellow is drawn as two flash lamps, not as a coil.** The page calls 5L `ION FLASH`.
- No load is drawn for 6R, 7R and 8R: the splitter board has diodes for the eight L circuits and for 1R-5R only. 3R and 4R leave through plug 3F1 `TO BACKBOX DOOR FOR FLASH LAMP DRIVES`, 5R `TO KNOCKER COIL`.
- The drive wires from the CPU board to the splitter board are GRY-BRN, GRY-RED, GRY-ORN, GRY-YEL, GRY-GRN, GRY-BLU, GRY-VIO and GRY-BLK for drives 1-8 at CN11 pins 1, 3, 4, 5, 6, 7, 8 and 9. Drives 9, 12, 13, 14, 15 and 16 leave CN12 at pins 1, 5, 6, 7, 8 and 9; drive 9 is BRN-BLK here. CPU sheet 3 (B, PDF page 42, printed page 31) also gives the two relays their pins: `CN12 2 SOL. DRV. 10` and `CN12 4 SOL. DRV. 11`.
- The kickback: relay L15 is on a board of its own (`SMIG BOARD`), +32 V and BRN-VIO (CN12-8). Its contact grounds the kickback coil, whose other end goes through a 5 A slow-blow fuse to +50 V (BLU-YEL).
- The switched circuits:

| Circuit | Device | Coil wire | CPU output | Trigger wire | CPU input |
| --- | --- | --- | --- | --- | --- |
| L17 (SW. SOL. DRIVE 1) | RED POP BUMPER | BLU-BRN | CN19-7 | ORN-BRN | CN18-5 |
| L18 | YELLOW POP BUMPER | BLU-RED | CN19-4 | ORN-RED | CN18-3 |
| L19 | BLUE POP BUMPER | BLU-ORN | CN19-3 | ORN-BLK | CN18-2 |
| L20 | LEFT SLING SHOT | BLU-YEL | CN19-6 | ORN-YEL | CN18-4 |
| L21 | RIGHT SLING SHOT | BLU-GRN | CN19-8 | ORN-GRN | CN18-8 |

Each trigger wire goes to ground through a contact of its own at the bumper or slingshot; a slingshot has two in parallel.

- Each flipper is one tapped coil with an end-of-stroke contact across its hold winding. The cabinet button grounds it: BLU-VIO at the right (4M/F1 pin 21), BLU-GRY at the left (pin 23); the supply is +50 V. No transistor of the CPU board drives a flipper winding.

## CPU board sheet 3 of 4 (B, PDF pages 41-42, printed page 31)

| Input | Gate | Transistor | Output |
| --- | --- | --- | --- |
| CN18-2 SW. SOL. 1 | 7402 with EN BLNK | Q8 | CN19-3 |
| CN18-3 SW. SOL. 2 | 7402 with EN BLNK | Q9 | CN19-4 |
| CN18-4 SW. SOL. 3 | 7402 with EN BLNK | Q10 | CN19-6 |
| CN18-5 SW. SOL. 4 | 7402 with EN BLNK | Q11 | CN19-7 |
| CN18-8 SW. SOL. 5 | 7402 with EN BLNK | Q12 | CN19-8 |
| CN18-9 SW. SOL. 6 | 7402 with EN BLNK | Q13 | CN19-9 |

Only the trigger and the enable line reach a gate. No PIA output does.
