# Time Machine program: the PIA control registers and the service buttons

Static scan of the CPU programs of tmac_a24 (tmach2-4.c5, CRC b61035f5, and tmach2-4.b5, CRC 6ef3cf07), tmac_a18 (tmach1-8.c5, CRC 5a348def, and tmach1-8.b5, CRC 5dabdc4c) and tmac_g18 (tmachg18.c5, CRC 5a348def, and tmachg18.b5, CRC 513d70ad). The whole listing is retained at `external:pinmame-review-artifacts/data-east.time-machine.1988/rom-scan-20270101/pia-control-registers.txt`.

## Who writes the control registers

PinMAME publishes the special solenoids at 17 to 22 from the CA2 and CB2 lines of the PIAs at $2400, $2C00 and $3000. Those lines are set by the control registers $2401, $2403, $2C01, $2C03, $3001 and $3003.

The program keeps a copy of each control register in RAM and writes a register only from its copy:

| Copy | Register | Copy | Register |
| --- | --- | --- | --- |
| $0100 | $2101 | $0106 | $2C01 |
| $0101 | $2103 | $0107 | $2C03 |
| $0102 | $2401 | $0108 | $3001 |
| $0103 | $2403 | $0109 | $3003 |
| $0104 | $2801 | $010B | $3403 |
| $0105 | $2803 | | |

The start-up routine at 42C7 to 42E9, the same in all three programs, loads $30 into $0104 and $0105 and $38 into all the others.

Nothing else writes the copies $0102, $0103, $0106, $0107, $0108 and $0109. They stay at $38. Two routines at 4B09 and 4B16 change $0100 and $0101 between $30 and $38: $2103 holds the Game On line, public solenoid 23.

A register is written first as its copy without bit 2, to reach the direction register, and then with bit 2 set (44AA to 44CC for $2C01 and $2C03, 4B3A to 4B5C for $2101 and $2103, 4B65 to 4BEE for the others). So the six registers only ever hold $38 and $3C. With bits 5, 4 and 3 set, CA2 and CB2 are outputs that stay high. PinMAME turns an address of 17 to 22 on when the line falls, so these addresses always read 0. The lines drive nothing on the board either: only the trigger switch and the enable line reach a gate of the six transistors (excerpt coil-and-flipper).

One hit of the scan lies inside a table, not code: `C86E STX $0102` in tmac_a24, `BF4E` in the other two. So do the lines `CMPB` that name $2401 or $2403.

## The service buttons

The interrupt routine stores $2801 and $2803, whose bit 7 is the falling-edge flag of CA1 (Advance) and of CB1 (Up/Down), alike in all three programs:

```text
434D LDAB $2801
4350 STAB $CE
4352 LDAB $2803
4355 STAB $CF
```
