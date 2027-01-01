# Laser War program: the PIA control registers and the service buttons

Static scan of the CPU programs of lwar_a83 (lwar8-3.c5, CRC eee158ee), lwar_a81 (c100_g8.256, CRC fe63ef04) and lwar_e90 (lwar9-0.e5). The whole listing is retained at `external:pinmame-review-artifacts/data-east.laser-war.1987/rom-scan-20270101/pia-control-registers.txt`.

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

The start-up routine loads the copies, in all three programs alike. lwar_a83:

```text
F6B6 SEI
F6B7 LDS #$077F
F6BA CLR $0001
F6BD LDAA #$30
F6BF STAA $0104
F6C2 STAA $0105
F6C5 LDAA #$38
F6C7 STAA $0106
F6CA STAA $0107
F6CD STAA $0100
F6D0 STAA $0101
F6D3 STAA $0102
F6D6 STAA $0103
F6D9 STAA $0108
F6DC STAA $0109
F6DF STAA $010B
```

Nothing else writes the copies $0102, $0103, $0106, $0107, $0108 and $0109. They stay at $38. Two routines change $0100 and $0101 between $30 and $38: $2103 holds the Game On line, public solenoid 23 (lwar_a83 and lwar_e90 FE56-FE6F, lwar_a81 FE35-FE4E).

A register is written first as its copy without bit 2, to reach the direction register, and then with bit 2 set. For $2C01 in lwar_a83:

```text
F89B LDAA $0106
F89E ANDA #$FB
F8A0 STAA $2C01
F8A3 LDAB #$FF
F8A5 STAB $2C00
F8A8 LDAA $0106
F8AB ORAA #$04
F8AD STAA $2C01
```

So the six registers only ever hold $38 and $3C. With bits 5, 4 and 3 set, CA2 and CB2 are outputs that stay high. PinMAME turns an address of 17 to 22 on when the line falls, so these addresses always read 0. The lines drive nothing on the board either: only the trigger switch and the enable line reach a gate of the six transistors (excerpt coil-chart).

Some hits of the scan lie inside tables, not code: `BCA5 ANDB ext $0101` in lwar_a83 and `BDA8 STAB ext $0101` in lwar_a81, and the lines below F700 that name $2101, $2401 or $2403.

## The service buttons

The interrupt routine stores $2801 and $2803, whose bit 7 is the falling-edge flag of CA1 (Advance) and of CB1 (Up/Down):

```text
lwar_a83 and lwar_e90
F743 LDAB $2801
F746 STAB $CE
F748 LDAB $2803
F74B STAB $CF
F74D LDAB $2800
F750 LDAB $2802

lwar_a81
F73E LDAB $2801
F741 STAB $CE
F743 LDAB $2803
F746 STAB $CF
F748 LDAB $2800
F74B LDAB $2802
```
